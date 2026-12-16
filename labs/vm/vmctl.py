#!/usr/bin/env python3
"""Verify VM: a throwaway Ubuntu 24.04 VM that runs the handbook's shell commands and all lab rooms,
writes a pass/fail checklist, and deletes its disks (labs/vm/README.md, DOCKER.md "Verify VM").

    python3 labs/vm/vmctl.py check                       prerequisites: docker, /dev/kvm, free space, KVM in QEMU
    python3 labs/vm/vmctl.py prepare                     download + verify the cloud image, build the prepared image
    python3 labs/vm/vmctl.py verify                      commands pass + rooms pass, then the report
    python3 labs/vm/vmctl.py verify --commands --modules 27,41
    python3 labs/vm/vmctl.py verify --rooms 13,19
    python3 labs/vm/vmctl.py report [--run STAMP]        rewrite the report from a run's saved raw results
    python3 labs/vm/vmctl.py clean [--runs]              remove the volume and the image (and local run logs)
    python3 labs/vm/vmctl.py probe --fetch-only [--systems ID,ID]   fetch + check each system's cloud image
    python3 labs/vm/vmctl.py probe [--systems ID,ID]                boot each checked image, record which commands are
                                                                    there and which package ships the rest: availability.tsv
    python3 labs/vm/vmctl.py probe --check                          no VM: probe-list names without a result
    python3 labs/vm/vmctl.py probe --alts [--systems ID,ID]         boot each checked image OFFLINE, run each
                                                                    works-everywhere alternative as a user without
                                                                    sudo/doas: availability_alt_proof.tsv; in the
                                                                    same run, each per-system command (tip) of
                                                                    availability_tips.tsv, only on the systems it
                                                                    lists: availability_tips_proof.tsv
                                                                    (a full probe runs this pass too)
    python3 labs/vm/vmctl.py probe --notes-reviewed                 no VM, no container: record the cells of each
                                                                    alternative and each word a note names as reviewed:
                                                                    availability_alt_reviewed.tsv

Nothing the handbook says to run ever runs on this machine. On the host this script only uses the docker
CLI (for its own objects, selected by name and label), reads files, and parses statements with `bash -n`.
QEMU runs inside the container devops-handbook-vm (--device /dev/kvm, all capabilities dropped, no
published ports, no network at all during `verify`); the guest's SSH is forwarded to 127.0.0.1 inside that
container only.
"""
from __future__ import annotations

import argparse
import datetime as dt
import fcntl
import getpass
import hashlib
import importlib.util
import json
import os
import re
import shlex
import signal
import subprocess
import sys
import time
from pathlib import Path

VMDIR = Path(__file__).resolve().parent
ROOT = VMDIR.parent.parent
RUNS = VMDIR / "runs"                          # local run logs (git-ignored)
REPORTS = ROOT / "reports" / "verify"
sys.path.insert(0, str(VMDIR))
import verifylib as V  # noqa: E402
import probelib as P  # noqa: E402

IMAGE = "devops-handbook-vm:local"
CONTAINER = "devops-handbook-vm"
VOLUME = "devops-handbook-vm"
LABEL_K, LABEL_V = "devops-handbook.vm", "1"
CLOUD_URL = "https://cloud-images.ubuntu.com/releases/noble/release/"
IMG_NAME = "ubuntu-24.04-server-cloudimg-amd64.img"
KEYRING = "/usr/share/keyrings/ubuntu-cloudimage-keyring.gpg"
BASE_IMG = f"/vm/cache/{IMG_NAME}"
PREPARED = "/vm/prepared/prepared.qcow2"
PREP_META = "/vm/prepared/prepared.json"
KEY = "/vm/keys/id_ed25519"
PREP_FORMAT = 1
MIN_FREE = 15e9                                # refuse to start below this
ABORT_FREE = 8e9                               # stop a run if free space falls below this
OVERLAY_MAX = 6.5e9                            # a run overlay larger than this is stopped (disk-filling statement)
DISK_SIZE = "10G"
MEM_MB, CPUS = 2048, 2
SSH_PORT = 2222
STMT_TIMEOUT = 20
STALL_S = 75                                   # no record from the guest for this long: the VM is gone
BOOT_TIMEOUT = 240
EXTERNAL_HINT = "not in Ubuntu's archive / another platform"

USER_DATA = """#cloud-config
hostname: lab
manage_etc_hosts: true
users:
  - name: lab
    uid: 1000
    shell: /bin/bash
    groups: [sudo, adm, systemd-journal]
    sudo: "ALL=(ALL:ALL) NOPASSWD: ALL"
    lock_passwd: true
    ssh_authorized_keys: [{key}]
ssh_pwauth: false
disable_root: true
package_update: false
package_upgrade: false
growpart: {{mode: auto, devices: ["/"]}}
"""
META_DATA = "instance-id: devops-handbook-vm-prepare\nlocal-hostname: lab\n"

# commands pass, once per module VM before the runner starts: the services most modules talk to, and an
# nft table that refuses outbound connections at once (the VM is offline: QEMU's restrict=on drops them,
# which would make every curl/ssh/dig wait for its own timeout)
COMMANDS_PRELUDE = r"""
for u in containerd docker cron nginx postgresql; do systemctl start "$u" >/dev/null 2>&1 || true; done
nft -f - <<'NFT'
table inet vfy_offline {
  chain out {
    type filter hook output priority 0; policy accept;
    ct state established,related accept
    tcp sport 22 accept
    oif "lo" accept
    ip daddr { 127.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16, 10.0.2.15 } accept
    ip6 daddr { ::1, fe80::/10, fd00::/8 } accept
    meta l4proto tcp reject with tcp reset
    reject with icmpx admin-prohibited
  }
}
NFT
install -d -m 700 /root/vfy /root/work
"""

_state = {"container": False, "vms": [], "runs": []}
_peak = {"free_min": None, "vol_max": 0}


class Abort(Exception):
    pass


def log(msg: str) -> None:
    print(time.strftime("%H:%M:%S"), msg, flush=True)


# --------------------------------------------------------------------------- docker helpers (our objects only)
def run(args, input=None, timeout=None, check=False):
    # UTF-8 whatever the host's locale, and a byte that is not UTF-8 (a guest's serial console) becomes U+FFFD
    # instead of an exception that would cost a probe run every system it had already finished
    p = subprocess.run(args, input=input, capture_output=True, text=True, encoding="utf-8", errors="replace",
                       timeout=timeout)
    if check and p.returncode != 0:
        raise Abort(f"{' '.join(args[:4])}... failed: {(p.stderr or p.stdout).strip()[-500:]}")
    return p


def dx(cmd: str, input=None, timeout=600, check=False):
    """A shell command inside the runner container (never on the host)."""
    return run(["docker", "exec", "-i", CONTAINER, "bash", "-c", cmd], input=input, timeout=timeout, check=check)


def free_bytes() -> float:
    root = run(["docker", "info", "-f", "{{.DockerRootDir}}"], check=True).stdout.strip() or "/var/lib/docker"
    for path in (root, os.path.dirname(root), "/"):
        try:
            s = os.statvfs(path)
            free = s.f_bavail * s.f_frsize
            if _peak["free_min"] is None or free < _peak["free_min"]:
                _peak["free_min"] = free
            return free
        except OSError:
            continue
    raise Abort("cannot read the free space of Docker's data root")


def volume_bytes() -> int:
    p = dx("du -s -B1 /vm 2>/dev/null | cut -f1", timeout=120)             # allocated bytes
    try:
        n = int(p.stdout.strip())
    except ValueError:
        return 0
    _peak["vol_max"] = max(_peak["vol_max"], n)
    return n


def ensure_image(rebuild=False):
    have = run(["docker", "image", "inspect", "-f", "{{index .Config.Labels \"devops-handbook.project\"}}", IMAGE])
    if have.returncode == 0 and have.stdout.strip() == "vm" and not rebuild:
        p = run(["docker", "build", "-q", "-t", IMAGE, str(VMDIR)], timeout=1800)   # cached: a no-op unless it changed
    else:
        log(f"building {IMAGE}")
        p = run(["docker", "build", "-t", IMAGE, str(VMDIR)], timeout=1800)
    if p.returncode != 0:
        raise Abort("docker build failed:\n" + p.stderr[-2000:])


def ensure_volume():
    p = run(["docker", "volume", "inspect", "-f", "{{index .Labels \"devops-handbook.vm\"}}", VOLUME])
    if p.returncode == 0:
        if p.stdout.strip() != LABEL_V:
            raise Abort(f"volume {VOLUME} exists but is not ours (no {LABEL_K}={LABEL_V} label): not touching it")
        return
    run(["docker", "volume", "create", "--label", f"{LABEL_K}={LABEL_V}", VOLUME], check=True)


def container_exists():
    p = run(["docker", "ps", "-aq", "--filter", f"name=^/{CONTAINER}$", "--filter", f"label={LABEL_K}={LABEL_V}"])
    return p.stdout.strip()


def container_args(network: bool):
    """`docker run` for the runner. Only `prepare` and `probe` get a network (the default bridge, outbound, for
    the cloud images and the package archives); during `verify` the container has none, so the guest stays
    offline even if QEMU's restrict=on were bypassed. The guest's SSH forward is on the container's loopback
    either way."""
    return ["docker", "run", "-d", "--name", CONTAINER, "--label", f"{LABEL_K}={LABEL_V}",
            "--device", "/dev/kvm", "--cap-drop", "ALL", "--security-opt", "no-new-privileges:true",
            "--read-only", "--tmpfs", "/tmp:rw,size=64m", "--init", "--memory", "3g", "--pids-limit", "512",
            *([] if network else ["--network", "none"]),
            "-e", "HOME=/tmp", "-v", f"{VOLUME}:/vm", IMAGE, "sleep", "infinity"]


def start_container(network: bool = False):
    if container_exists():
        log(f"removing a leftover {CONTAINER} container (an earlier run was killed)")
        run(["docker", "rm", "-f", CONTAINER])
    ensure_volume()
    run(container_args(network), check=True)
    _state["container"] = True
    dx("mkdir -p /vm/cache /vm/keys /vm/prepared /vm/runs && chmod 700 /vm/keys", check=True)


def stop_container():
    for run_dir in list(_state["runs"]):
        dx(f"rm -rf {shlex.quote(run_dir)}", timeout=120)
        _state["runs"].remove(run_dir)
    if container_exists():
        run(["docker", "rm", "-f", CONTAINER], timeout=120)
    _state["container"] = False


# --------------------------------------------------------------------------- base image
def verify_base(download: bool) -> str:
    """Check SHA256SUMS.gpg with the Ubuntu cloud-image keyring, then the image's sha256. Returns the sha."""
    q = shlex.quote
    if download:
        log("fetching SHA256SUMS and SHA256SUMS.gpg from cloud-images.ubuntu.com")
        dx(f"cd /vm/cache && curl -fsSL --retry 3 -o SHA256SUMS.new {q(CLOUD_URL + 'SHA256SUMS')} "
           f"&& curl -fsSL --retry 3 -o SHA256SUMS.gpg.new {q(CLOUD_URL + 'SHA256SUMS.gpg')}", check=True, timeout=300)
        p = dx(f"cd /vm/cache && gpgv --keyring {KEYRING} SHA256SUMS.gpg.new SHA256SUMS.new 2>&1", timeout=60)
        if p.returncode != 0:
            raise Abort("SHA256SUMS signature does NOT verify against the Ubuntu cloud-image keyring:\n" + p.stdout)
        dx("cd /vm/cache && mv SHA256SUMS.new SHA256SUMS && mv SHA256SUMS.gpg.new SHA256SUMS.gpg", check=True)
    p = dx(f"cd /vm/cache && gpgv --keyring {KEYRING} SHA256SUMS.gpg SHA256SUMS 2>&1", timeout=60)
    if p.returncode != 0:
        raise Abort("cached SHA256SUMS does not verify (run prepare): " + p.stdout[-300:])
    want = dx(f"cd /vm/cache && awk '$2==\"*{IMG_NAME}\"||$2==\"{IMG_NAME}\"{{print $1}}' SHA256SUMS").stdout.strip()
    if not re.fullmatch(r"[0-9a-f]{64}", want):
        raise Abort(f"{IMG_NAME} is not listed in SHA256SUMS")
    have = dx(f"test -f {BASE_IMG} && sha256sum {BASE_IMG} | cut -d' ' -f1", timeout=300).stdout.strip()
    if have != want:
        if not download:
            raise Abort("the cached cloud image does not match the signed SHA256SUMS (run prepare)")
        log(f"downloading {IMG_NAME} (~600 MB) into the volume")
        dx(f"cd /vm/cache && rm -f {IMG_NAME}.part && curl -fL --retry 3 -s -o {IMG_NAME}.part {q(CLOUD_URL + IMG_NAME)}",
           check=True, timeout=3600)
        have = dx(f"sha256sum /vm/cache/{IMG_NAME}.part | cut -d' ' -f1", timeout=300).stdout.strip()
        if have != want:
            dx(f"rm -f /vm/cache/{IMG_NAME}.part")
            raise Abort(f"downloaded image sha256 {have} != signed {want}: deleted, not used")
        dx(f"mv /vm/cache/{IMG_NAME}.part {BASE_IMG}", check=True)
    log(f"cloud image verified: SHA256SUMS signed by Ubuntu, {IMG_NAME} sha256 {want[:16]}...")
    return want


# --------------------------------------------------------------------------- probe: systems and their images
SYSTEMS = VMDIR / "systems.json"
SYSTEM_KEYS = {"id", "label", "os_release", "family", "image_url", "image_name", "check", "user", "seed", "install",
               "extra_repo", "source"}
CHECK_KINDS = ("gpg-detached", "gpg-clearsign", "gpg-image", "https-sums")   # gpg-image: sig_url signs the image
HEX_LEN = {"sha256": 64, "sha512": 128}
SAFE_NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9._+-]*")       # a file name used in shell commands: no / or spaces


def load_systems(path: Path = SYSTEMS) -> list[dict]:
    """The probe's systems (labs/vm/systems.json), checked before any value reaches a shell command."""
    try:
        systems = json.loads(Path(path).read_text())["systems"]
    except (OSError, ValueError, KeyError) as exc:
        raise Abort(f"cannot read {rel(Path(path))}: {exc}")
    seen = set()
    for s in systems:
        sid = s.get("id", "?") if isinstance(s, dict) else "?"
        def bad(why, _sid=sid):
            raise Abort(f"{rel(Path(path))}: system {_sid}: {why}")
        if not isinstance(s, dict) or set(s) != SYSTEM_KEYS or not isinstance(s["check"], dict):
            bad(f"keys must be exactly {sorted(SYSTEM_KEYS)}")
        if not re.fullmatch(r"[a-z0-9][a-z0-9.-]*", str(sid)) or sid in seen:
            bad("id must match [a-z0-9][a-z0-9.-]* and be unique")
        seen.add(sid)
        c = s["check"]
        for k in ("label", "install"):          # both go into availability.tsv's #system line, tab-separated
            if not isinstance(s[k], str) or not s[k].strip() or re.search(r"[\t\n\r]", s[k]):
                bad(f"{k} must be a non-empty string without tabs or line breaks")
        if not isinstance(s["user"], str) or not re.fullmatch(r"[a-z_][a-z0-9_-]*", s["user"]):
            bad("user must match [a-z_][a-z0-9_-]* (a login name, never an ssh option)")
        o = s["os_release"]
        if not (isinstance(o, dict) and set(o) == {"ID", "VERSION_ID"}
                and all(isinstance(v, str) for v in o.values())
                and re.fullmatch(r"[a-z0-9][a-z0-9._-]*", o["ID"])
                and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._~-]*", o["VERSION_ID"])):
            bad("os_release must be {ID, VERSION_ID} as /etc/os-release of the booted image gives them")
        if s["family"] not in ("apt", "dnf", "apk") or s["seed"] not in ("cloud-init", "tiny-cloud"):
            bad("family must be apt/dnf/apk and seed cloud-init/tiny-cloud")
        if not SAFE_NAME.fullmatch(s["image_name"]) or s["image_name"].endswith(".part"):
            bad("image_name must be a plain file name")
        urls = [s["image_url"], s["source"], c.get("sums_url")] + ([c.get("sig_url")] if c.get("sig_url") else [])
        if not all(isinstance(u, str) and re.fullmatch(r"https://[^\s'\"\\]+", u) for u in urls):
            bad("every URL must be https:// with no spaces or quotes")
        if c.get("kind") not in CHECK_KINDS or c.get("algo") not in HEX_LEN:
            bad(f"check.kind must be one of {CHECK_KINDS} and check.algo sha256/sha512")
        if c["kind"] != "https-sums" and not re.fullmatch(r"/[A-Za-z0-9._/-]+\.gpg", c.get("keyring") or ""):
            bad("a gpg check needs a keyring path inside the runner image")
        if (c["kind"] in ("gpg-detached", "gpg-image")) != bool(c.get("sig_url")):
            bad("sig_url is set for gpg-detached and gpg-image, and only then")
        if "{pkg}" not in s["install"]:
            bad("install must contain {pkg}")
        r = s["extra_repo"]
        if r is not None and not (isinstance(r, dict) and set(r) == {"id", "enable"}
                                  and re.fullmatch(r"[a-z0-9][a-z0-9-]*", str(r["id"])) and r["enable"]):
            bad("extra_repo must be null or {id: [a-z0-9][a-z0-9-]*, enable: command}")
        if r is not None and r["id"] == "default":
            bad("extra_repo.id must not be 'default': the default repositories' answers are labelled so")
    return systems


def select_systems(systems: list[dict], spec) -> list[dict]:
    """`--systems ID,ID`: those entries in the given order; None: all."""
    if not spec:
        return systems
    by_id = {s["id"]: s for s in systems}
    want = list(dict.fromkeys(x.strip() for x in str(spec).split(",") if x.strip()))
    unknown = [x for x in want if x not in by_id]
    if unknown:
        raise Abort(f"unknown system id(s): {', '.join(unknown)}; valid: {', '.join(by_id)}")
    return [by_id[x] for x in want]


def sums_lookup(text: str, name: str, algo: str) -> str | None:
    """The `algo` digest of `name` in a checksum file: GNU (`HEX  name`, `HEX *name`), BSD
    (`SHA256 (name) = HEX`) or a file holding just one digest. None when absent, ambiguous or malformed."""
    hx = f"[0-9A-Fa-f]{{{HEX_LEN[algo]}}}"
    lines = [ln.strip() for ln in text.splitlines() if ln.strip() and not ln.strip().startswith("#")]
    found = set()
    for ln in lines:
        m = re.fullmatch(rf"({hx}) [ *]?(\S+)", ln)
        if m and m.group(2) == name:
            found.add(m.group(1).lower())
        m = re.fullmatch(rf"{algo.upper()} \((\S+)\) = ({hx})", ln)
        if m and m.group(1) == name:
            found.add(m.group(2).lower())
    if len(found) == 1:
        return found.pop()
    if not found and len(lines) == 1 and re.fullmatch(hx, lines[0]):
        return lines[0].lower()
    return None


def fetch_image(system: dict, download: bool) -> str:
    """Check the publisher's checksum file by check.kind (gpgv against a keyring in the runner image, or HTTPS
    from the publisher), then the image's digest; download only what is missing or does not match. Files live
    in /vm/cache/<id>/. Returns the image's sha256. Raises Abort naming the system and the failed check.
    gpg-image (the publisher signs the image itself, e.g. Alpine): sig_url is a detached signature over the image,
    checked with gpgv on every use of the cached image and on a fresh download before it is moved into place; the
    checksum file is then only a second check, and the sha256 is computed locally."""
    q = shlex.quote
    sid, c, name = system["id"], system["check"], system["image_name"]
    d = f"/vm/cache/{sid}"
    kind, algo, kr = c["kind"], c["algo"], c.get("keyring")
    # -S: curl's own error reaches stderr; a mirror slower than 10 KB/s for 2 minutes is given up on by curl itself
    get = "curl -fsSL --proto =https --tlsv1.2 --retry 3 --connect-timeout 30 --speed-limit 10240 --speed-time 120"
    # https-sums has no signature: the trust is the publisher's own domain, so its checksum file is fetched
    # without following a redirect (no -L) and must come from the sums_url host itself
    get_sums = get.replace("curl -fsSL ", "curl -fsS ") if kind == "https-sums" else get
    sums_desc = "the publisher's checksum file" if kind == "gpg-image" else "the checked checksum file"  # unsigned

    def fetch(what: str, cmd: str, timeout: int):
        p = dx(cmd, timeout=timeout)
        if p.returncode != 0:
            raise Abort(f"{sid}: download of {what} failed: {scrub(' '.join((p.stderr or p.stdout).split()))[-400:]}")
    has_sig = kind in ("gpg-detached", "gpg-image")

    def image_sig(path: str):
        """gpg-image: the publisher's detached signature over the image file at `path`."""
        p = dx(f"gpgv --keyring {q(kr)} {d}/SUMS.sig {q(path)} 2>&1", timeout=600)
        if p.returncode != 0:
            raise Abort(f"{sid}: gpg-image: the image's signature does NOT verify against {kr}: "
                        f"{' '.join(p.stdout.split())[-400:]}")

    def verify(suffix: str) -> str:
        """Check SUMS<suffix> (and its signature); returns the text the digest may be taken from."""
        if kind in ("https-sums", "gpg-image"):     # gpg-image: the signature is checked on the image itself
            p = dx(f"cd {d} && test -s SUMS{suffix} && cat SUMS{suffix}")
            if p.returncode != 0:
                raise Abort(f"{sid}: no checksum file in the cache (run probe --fetch-only)")
            return p.stdout
        if kind == "gpg-detached":
            p = dx(f"cd {d} && gpgv --keyring {q(kr)} SUMS.sig{suffix} SUMS{suffix} 2>&1", timeout=60)
            if p.returncode != 0:
                raise Abort(f"{sid}: gpg-detached: the checksum file's signature does NOT verify against "
                            f"{kr}: {' '.join(p.stdout.split())[-400:]}")
            return dx(f"cat {d}/SUMS{suffix}", check=True).stdout
        # gpg-clearsign: only the signed part counts (gpgv --output), never text around the signature
        p = dx(f"cd {d} && rm -f SUMS.signed && gpgv --keyring {q(kr)} --output SUMS.signed SUMS{suffix} 2>&1",
               timeout=60)
        if p.returncode != 0:
            raise Abort(f"{sid}: gpg-clearsign: the checksum file does NOT verify against {kr}: "
                        f"{' '.join(p.stdout.split())[-400:]}")
        return dx(f"cat {d}/SUMS.signed && rm -f {d}/SUMS.signed", check=True).stdout

    dx(f"mkdir -p {d}", check=True)
    if download:
        log(f"{sid}: fetching the checksum file ({kind})")
        fetch("checksum file", f"cd {d} && rm -f SUMS.new SUMS.sig.new && {get_sums} -o SUMS.new {q(c['sums_url'])}",
              300)
        if has_sig:
            fetch("signature", f"cd {d} && {get} -o SUMS.sig.new {q(c['sig_url'])}", 300)
        verify(".new")
        dx(f"cd {d} && mv SUMS.new SUMS" + (" && mv SUMS.sig.new SUMS.sig" if has_sig else ""),
           check=True)
    want = sums_lookup(verify(""), name, algo)
    if want is None:
        raise Abort(f"{sid}: {name} has no single {algo} entry in the checksum file")

    def digest(path):
        return dx(f"test -f {path} && {algo}sum {path} | cut -d' ' -f1", timeout=600).stdout.strip()

    img = f"{d}/{name}"
    have = digest(img)
    if have == want and kind == "gpg-image":
        image_sig(img)                           # the cached copy, every time
    if have != want:
        if not download:
            raise Abort(f"{sid}: the cached image does not match {sums_desc} (run probe --fetch-only)")
        log(f"{sid}: downloading {name} into the volume")
        fetch("image", f"cd {d} && rm -f {q(name)}.part && {get} -o {q(name)}.part {q(system['image_url'])}", 3600)
        if kind == "gpg-image":
            try:
                image_sig(f"{img}.part")
            except Abort:
                dx(f"rm -f {img}.part")
                raise
        have = digest(f"{img}.part")
        if have != want:
            dx(f"rm -f {img}.part")
            raise Abort(f"{sid}: downloaded image {algo} {have[:16]}... != {sums_desc}'s {want[:16]}...: "
                        "deleted, not used")
        dx(f"mv {img}.part {img}", check=True)
    sha = have if algo == "sha256" else dx(f"sha256sum {img} | cut -d' ' -f1", timeout=600).stdout.strip()
    if not re.fullmatch(r"[0-9a-f]{64}", sha):
        raise Abort(f"{sid}: cannot compute the image's sha256")
    log(f"{sid}: image verified ({kind}, {algo}), sha256 {sha[:16]}...")
    return sha


# --------------------------------------------------------------------------- the VM
def ssh_cmd(boot_id: str, extra: str = "", user: str = "lab") -> str:
    return (f"ssh -i {KEY} -p {SSH_PORT} -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null "
            f"-o LogLevel=ERROR -o BatchMode=yes -o ConnectTimeout=10 -o ServerAliveInterval=15 "
            f"-o ServerAliveCountMax=4 -o ControlMaster=auto -o ControlPath=/tmp/cm-{boot_id} -o ControlPersist=900 "
            f"{extra} {shlex.quote(user + '@127.0.0.1')}")


class VM:
    """One QEMU process inside the runner container, on its own qcow2 overlay."""

    def __init__(self, run_dir: str, name: str, backing: str, restrict: bool = True, seed: str | None = None,
                 cache: str = "unsafe", user: str = "lab", vga: str = "none"):
        self.dir, self.name = run_dir, name
        self.overlay = f"{run_dir}/{name}.qcow2"
        self.pidfile = f"{run_dir}/{name}.pid"
        self.serial = f"{run_dir}/{name}.serial.log"
        self.results = f"{run_dir}/{name}.results.jsonl"
        self.boot_id = f"{name}-{os.getpid()}-{int(time.time())}"
        self.backing, self.restrict, self.seed, self.cache = backing, restrict, seed, cache
        self.user = user                         # the guest account SSH logs in as
        self.vga = vga                           # "std" for stock images whose boot loader needs a display device

    def start(self):
        q = shlex.quote
        dx(f"mkdir -p {q(self.dir)} && rm -f {q(self.overlay)} {q(self.results)} && "
           f"qemu-img create -q -f qcow2 -F qcow2 -b {q(self.backing)} {q(self.overlay)} {DISK_SIZE} && "
           f": > {q(self.results)}", check=True)
        p = dx(" ".join(q(a) for a in self.qemu_args()), timeout=60)
        if p.returncode != 0:
            raise Abort(f"QEMU did not start: {(p.stderr or p.stdout).strip()[-800:]}")
        _state["vms"].append(self)

    def qemu_args(self):
        net = f"user,id=n0,hostfwd=tcp:127.0.0.1:{SSH_PORT}-:22" + (",restrict=on" if self.restrict else "")
        args = ["qemu-system-x86_64", "-name", self.name, "-machine", "q35,accel=kvm", "-cpu", "host",
                "-smp", str(CPUS), "-m", str(MEM_MB), "-nodefaults", "-display", "none", "-vga", self.vga,
                "-drive", f"file={self.overlay},if=virtio,format=qcow2,discard=unmap,cache={self.cache}",
                "-netdev", net, "-device", "virtio-net-pci,netdev=n0,romfile=",
                "-device", "virtio-rng-pci",
                "-device", "virtio-serial-pci",
                "-chardev", f"file,id=vfyres,path={self.results}",
                "-device", "virtserialport,chardev=vfyres,name=vfy.results",
                "-serial", f"file:{self.serial}", "-daemonize", "-pidfile", self.pidfile]
        if self.seed:
            args += ["-drive", f"file={self.seed},if=virtio,format=raw,readonly=on"]
        return args

    def alive(self) -> bool:
        return dx(f"kill -0 $(cat {self.pidfile} 2>/dev/null) 2>/dev/null").returncode == 0

    def ssh(self, remote: str, input=None, timeout=300):
        return dx(f"{ssh_cmd(self.boot_id, user=self.user)} {shlex.quote(remote)}", input=input, timeout=timeout)

    def wait_ssh(self, timeout=BOOT_TIMEOUT):
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            if not self.alive():
                raise Abort(f"{self.name}: QEMU exited during boot; serial log tail:\n{self.serial_tail()}")
            try:
                if self.ssh("true", timeout=30).returncode == 0:
                    return
            except subprocess.TimeoutExpired:
                pass
            time.sleep(3)
        raise Abort(f"{self.name}: no SSH after {timeout}s; serial log tail:\n{self.serial_tail()}")

    def serial_tail(self, n=25) -> str:
        return dx(f"tail -n {n} {shlex.quote(self.serial)} 2>/dev/null | tr -d '\\r'").stdout

    def size(self) -> int:
        try:
            return int(dx(f"du -B1 {shlex.quote(self.overlay)} | cut -f1").stdout.strip() or 0)   # allocated bytes
        except ValueError:
            return 0

    def stop(self, delete=True):
        dx(f"p=$(cat {self.pidfile} 2>/dev/null); [ -n \"$p\" ] && kill $p 2>/dev/null; "
           f"for i in $(seq 50); do kill -0 $p 2>/dev/null || break; sleep 0.2; done; "
           f"kill -9 $p 2>/dev/null; ssh -O exit -o ControlPath=/tmp/cm-{self.boot_id} x 2>/dev/null; "
           f"rm -f /tmp/cm-{self.boot_id}", timeout=60)
        if delete:
            dx(f"rm -f {shlex.quote(self.overlay)}", timeout=60)
        if self in _state["vms"]:
            _state["vms"].remove(self)

    def copy_logs(self, host_dir: Path, results=True):
        host_dir.mkdir(parents=True, exist_ok=True)
        names = [self.serial] + ([self.results] if results else [])
        for path in names:
            p = run(["docker", "exec", CONTAINER, "cat", path], timeout=120)
            if p.returncode == 0:
                (host_dir / Path(path).name).write_text(scrub(p.stdout.replace("\r", "")))


# --------------------------------------------------------------------------- keys, hash, prepare
def provision_text() -> str:
    pkgs = V.base_packages((ROOT / "labs" / "base" / "Dockerfile").read_text())
    if not pkgs:
        raise Abort("no package list found in labs/base/Dockerfile")
    return f'BASE_PACKAGES={shlex.quote(" ".join(pkgs))}\n' + (VMDIR / "provision.sh").read_text()


def prep_hash(base_sha: str) -> str:
    h = hashlib.sha256()
    for part in (str(PREP_FORMAT), provision_text(), USER_DATA, META_DATA, base_sha):
        h.update(part.encode())
        h.update(b"\0")
    return h.hexdigest()


def prepared_ok(base_sha: str) -> bool:
    p = dx(f"cat {PREP_META} 2>/dev/null && test -f {PREPARED}")
    if p.returncode != 0:
        return False
    try:
        meta = json.loads(p.stdout)
    except ValueError:
        return False
    return meta.get("hash") == prep_hash(base_sha)


def ensure_key():
    dx(f"test -f {KEY} || ssh-keygen -q -t ed25519 -N '' -C devops-handbook-vm -f {KEY}", check=True)
    return dx(f"cat {KEY}.pub", check=True).stdout.strip()


def prepare(force=False) -> str:
    base_sha = verify_base(download=True)
    if prepared_ok(base_sha) and not force:
        log("prepared image is up to date (provisioning hash matches)")
        return base_sha
    log("building the prepared image (boot the cloud image once, install packages, shut down)")
    dx(f"rm -f {PREPARED} {PREP_META} && rm -rf /vm/keys/* && ls /vm", check=True)
    pub = ensure_key()                       # a new keypair for every prepared image
    run_dir = "/vm/runs/prepare"
    _state["runs"].append(run_dir)
    dx(f"rm -rf {run_dir} && mkdir -p {run_dir}/seed", check=True)
    dx(f"cat > {run_dir}/seed/user-data", input=USER_DATA.format(key=json.dumps(pub)), check=True)
    dx(f"cat > {run_dir}/seed/meta-data", input=META_DATA, check=True)
    dx(f"cd {run_dir}/seed && genisoimage -quiet -output ../seed.iso -volid cidata -joliet -rock user-data meta-data",
       check=True)
    vm = VM(run_dir, "prepare", BASE_IMG, restrict=False, seed=f"{run_dir}/seed.iso", cache="writeback")
    host_log = RUNS / f"prepare-{time.strftime('%Y%m%d-%H%M%S')}"
    host_log.mkdir(parents=True, exist_ok=True)
    try:
        vm.start()
        vm.wait_ssh(timeout=420)
        log("guest is up; provisioning (apt inside the VM, several minutes)")
        p = vm.ssh("sudo bash -s", input=provision_text(), timeout=3600)
        (host_log / "provision.log").write_text(scrub(p.stdout + "\n--- stderr ---\n" + p.stderr))
        notes = [ln for ln in p.stdout.splitlines() if ln.startswith("VFY-NOTE")]
        for n in notes:
            log("  " + n)
        if p.returncode != 0 or "VFY-PROVISION-OK" not in p.stdout:
            raise Abort(f"provisioning failed (exit {p.returncode}); log: {rel(host_log / 'provision.log')}\n"
                        + p.stderr[-1500:])
        log("provisioned; shutting the VM down")
        vm.ssh("sudo systemctl poweroff", timeout=60)
        deadline = time.monotonic() + 180
        while vm.alive() and time.monotonic() < deadline:
            time.sleep(2)
        if vm.alive():
            raise Abort("the prepare VM did not power off")
        vm.copy_logs(host_log, results=False)
        vm.stop(delete=False)
        dx(f"mv {vm.overlay} {PREPARED} && qemu-img check -q {PREPARED}", check=True)
        meta = {"hash": prep_hash(base_sha), "base_sha256": base_sha, "created": dt.datetime.now().isoformat(),
                "notes": notes}
        dx(f"cat > {PREP_META}", input=json.dumps(meta, indent=1), check=True)
        size = dx(f"du -b {PREPARED} | cut -f1").stdout.strip()
        log(f"prepared image ready: {int(size) / 1e9:.2f} GB on top of the cloud image")
    finally:
        if vm in _state["vms"]:
            vm.copy_logs(host_log, results=False)
            vm.stop(delete=True)
        dx(f"rm -rf {run_dir}")
        if run_dir in _state["runs"]:
            _state["runs"].remove(run_dir)
    return base_sha


# --------------------------------------------------------------------------- probe: boot each system, presence pass
PROBE_BOOT_TIMEOUT = 420                         # first boot of a stock cloud image (cloud-init, key setup)
PROBE_RUN = 'exec "$SHELL" -il /tmp/probe_guest.sh < /tmp/probe_names'   # the login user's own shell, as after SSH
PKG_SCRIPTS = {fam: VMDIR / f"probe_pkg_{fam}.sh" for fam in ("apt", "dnf", "apk")}   # package pass, per family
PKG_TIMEOUT = 1800                               # metadata download (Ubuntu's Contents files: ~260 MB) + the query
PKG_EMPTY_MIN = 20                               # this many missing names and not one package found: not trusted
AVAILABILITY = ROOT / "availability.tsv"
OVERRIDES = ROOT / "availability_overrides.tsv"
AVAIL_REPORTS = ROOT / "reports" / "availability"


def probe_seed(system: dict, pubkey: str) -> dict[str, str]:
    """The NoCloud first-boot seed (file name -> text, volume label cidata): it adds `pubkey` to the image's own
    default user and does nothing else (no user, no shell, no package, no command). cloud-init takes the key from
    user-data. For Alpine's Tiny Cloud, meta-data public-keys carries the same key as well; Tiny Cloud 3.4.1 ran
    its ssh_authorized_keys step and the alpine user ended up with exactly one key."""
    key = json.dumps(pubkey)                     # a YAML double-quoted scalar
    meta = f"instance-id: probe-{system['id']}\n"
    if system["seed"] == "tiny-cloud":
        meta += f"public-keys:\n  - {key}\n"
    return {"meta-data": meta, "user-data": f"#cloud-config\nssh_authorized_keys:\n  - {key}\n"}


def check_release(system: dict, facts: dict) -> None:
    """The guest's /etc/os-release ID and VERSION_ID must be the system's os_release in systems.json: a system
    that booted something else (a moved image, a wrong entry) is not recorded under that entry."""
    sid, want = system["id"], system["os_release"]
    have = {"ID": facts.get("id") or "", "VERSION_ID": facts.get("version_id") or ""}
    wrong = [k for k in ("ID", "VERSION_ID") if have[k] != want[k]]
    if wrong:
        raise Abort(f"{sid}: the guest's /etc/os-release has " +
                    ", ".join(f"{k} {have[k] or '(none)'!r}" for k in ("ID", "VERSION_ID")) +
                    f", but systems.json says ID {want['ID']!r}, VERSION_ID {want['VERSION_ID']!r} "
                    f"({' and '.join(wrong)} differ): not recorded")


def probe_system(system: dict, names: list[str], host_dir: Path | None) -> dict:
    """Check the image, boot it on a throwaway overlay (online: Task 7's package pass needs it; only the probe
    scripts run there), log in as the image's default user and run probe_guest.sh through that user's login
    shell. Returns {"sha256", "facts", "presence", "packages"}; raises Abort naming the system when anything
    fails. The VM is stopped and its overlay deleted either way; serial log and raw output go to host_dir."""
    q = shlex.quote
    sid = system["id"]
    sha = fetch_image(system, download=True)    # an Abort here: nothing is booted
    pub = ensure_key()
    run_dir = f"/vm/runs/probe-{sid}"
    _state["runs"].append(run_dir)
    vm = None
    try:
        seed = probe_seed(system, pub)
        dx(f"rm -rf {q(run_dir)} && mkdir -p {q(run_dir)}/seed", check=True)
        for fname, text in seed.items():
            dx(f"cat > {q(run_dir)}/seed/{fname}", input=text, check=True)
        dx(f"cd {q(run_dir)}/seed && genisoimage -quiet -output ../seed.iso -volid cidata -joliet -rock "
           + " ".join(seed), check=True)
        vm = VM(run_dir, sid, f"/vm/cache/{sid}/{system['image_name']}", restrict=False,
                seed=f"{run_dir}/seed.iso", user=system["user"], vga="std")   # Rocky's GRUB hangs with none
        log(f"{sid}: booting {system['image_name']} as {system['user']}")
        vm.start()
        vm.wait_ssh(timeout=PROBE_BOOT_TIMEOUT)
        for path, text in (("/tmp/probe_guest.sh", P.GUEST_SCRIPT.read_text()),
                           ("/tmp/probe_names", "".join(n + "\n" for n in names))):
            p = vm.ssh(f"cat > {path}", input=text, timeout=60)
            if p.returncode != 0:
                raise Abort(f"{sid}: could not copy {path} into the guest: {(p.stderr or p.stdout).strip()[-300:]}")
        p = vm.ssh(PROBE_RUN, timeout=600)
        if host_dir is not None:
            host_dir.mkdir(parents=True, exist_ok=True)
            (host_dir / "presence.txt").write_text(scrub(f"$ {PROBE_RUN}\n# exit {p.returncode}\n{p.stdout}"
                                                         f"--- stderr ---\n{p.stderr}"))
        if p.returncode != 0:                    # bash's job-control warnings on stderr alone are not a failure
            raise Abort(f"{sid}: the presence script exited {p.returncode}: {(p.stderr or p.stdout).strip()[-300:]}")
        facts, presence = P.parse_presence(p.stdout)
        check_release(system, facts)
        unanswered = [n for n in names if n not in presence]
        if unanswered:
            raise Abort(f"{sid}: the guest answered {len(names) - len(unanswered)} of {len(names)} names "
                        f"(first unanswered: {', '.join(unanswered[:5])})")
        if not P.SHELL_RE.match(facts.get("shell") or ""):     # it goes into the committed #system line
            raise Abort(f"{sid}: the guest's login shell name {clean_text(facts.get('shell') or '')[:60]!r} is not "
                        "a plain name ([a-z0-9._+-]+): not recorded")
        presence = {n: presence[n] for n in names}
        packages = package_pass(vm, system, [n for n in names if presence[n] == "missing"], host_dir)
        try:
            status = {n: P.resolve(presence[n], packages.get(n, []), n) for n in names}
        except ValueError as exc:
            raise Abort(f"{sid}: {exc}")
        return {"sha256": sha, "facts": facts, "presence": presence, "packages": packages, "status": status}
    finally:
        try:
            if vm is not None:
                vm.stop()                        # first: frees 127.0.0.1:SSH_PORT; deletes only the overlay
                if host_dir is not None:
                    try:                         # the serial log is still in run_dir
                        vm.copy_logs(host_dir, results=False)
                    except Exception as exc:     # noqa: BLE001  a lost log must not cost the next system its port
                        log(f"{sid}: could not keep the serial log: {clean_text(str(exc))[:200]}")
        finally:
            dx(f"rm -rf {q(run_dir)}", timeout=120)
            if run_dir in _state["runs"]:
                _state["runs"].remove(run_dir)


def package_pass(vm, system: dict, missing: list[str], host_dir: Path | None) -> dict:
    """Ask the guest's package manager which package ships each missing name (probe_pkg_<family>.sh, online,
    one query for all names; nothing is installed). Returns name -> [(repo, package)] for the names that got an
    answer. The guest's output is untrusted: only well-formed K lines (parse_packages) for a name that was asked
    and a repository this system has ("default" or its extra_repo id) are kept. Raises Abort when the script
    failed, did not finish with `D done COUNT` for every name, or found nothing for PKG_EMPTY_MIN or more names."""
    sid = system["id"]
    if not missing:
        return {}
    extra = (system.get("extra_repo") or {}).get("id") or ""
    for path, text in (("/tmp/probe_pkg.sh", PKG_SCRIPTS[system["family"]].read_text()),
                       ("/tmp/probe_missing", "".join(n + "\n" for n in missing))):
        p = vm.ssh(f"cat > {path}", input=text, timeout=60)
        if p.returncode != 0:
            raise Abort(f"{sid}: could not copy {path} into the guest: {(p.stderr or p.stdout).strip()[-300:]}")
    cmd = f"sh /tmp/probe_pkg.sh {shlex.quote(extra)} < /tmp/probe_missing"
    log(f"{sid}: package pass: {len(missing)} missing names ({system['family']}"
        + (f", extra repository {extra}" if extra else "") + ")")
    p = vm.ssh(cmd, timeout=PKG_TIMEOUT)
    if host_dir is not None:
        host_dir.mkdir(parents=True, exist_ok=True)
        (host_dir / "packages.txt").write_text(scrub(f"$ {cmd}\n# exit {p.returncode}\n{p.stdout}"
                                                     f"--- stderr ---\n{p.stderr[-20000:]}"))
    if p.returncode != 0:
        raise Abort(f"{sid}: the package pass exited {p.returncode}: {(p.stderr or p.stdout).strip()[-300:]}")
    lines = [ln for ln in p.stdout.split("\n") if ln.strip()]
    if not lines or lines[-1] != f"D\tdone\t{len(missing)}" or sum(ln.startswith("D\t") for ln in lines) != 1:
        raise Abort(f"{sid}: the package pass did not finish for all {len(missing)} names "
                    f"(last line {clean_text(lines[-1] if lines else '(none)')[:80]!r})")
    allowed = {"default"} | ({extra} if extra else set())
    asked = set(missing)
    got = {}
    for name, answers in P.parse_packages(p.stdout).items():
        kept = [(r, k) for r, k in answers if r in allowed]
        if name in asked and kept:
            got[name] = kept
    if len(missing) >= PKG_EMPTY_MIN and not got:
        raise Abort(f"{sid}: the package pass found no package for any of {len(missing)} names: not trusted")
    return got


def run_probe(systems: list[dict], names: list[str], probe_one=probe_system,
              host_dir: Path | None = None, verb: str = "probed") -> tuple[dict, dict]:
    """Probe each system in order, one VM at a time: (results by id, not_probed by id -> reason). A system that
    fails (Abort, a command that timed out, or any other error) is skipped with its reason and the others still
    run; only KeyboardInterrupt (Ctrl-C, SIGTERM) stops the run."""
    results, not_probed = {}, {}
    for s in systems:
        sid = s["id"]
        try:
            results[sid] = probe_one(s, names, host_dir / sid if host_dir is not None else None)
        except Abort as exc:
            not_probed[sid] = scrub(str(exc))
        except subprocess.TimeoutExpired as exc:
            not_probed[sid] = scrub(f"{sid}: timed out after {exc.timeout:.0f}s: {' '.join(str(exc.cmd).split())[-200:]}")
        except Exception as exc:                 # noqa: BLE001  anything else: this system only (Review Focus 5)
            not_probed[sid] = scrub(f"{sid}: unexpected {type(exc).__name__}: {str(exc)[-400:]}")
        if sid in not_probed:
            log(f"{sid}: NOT {verb}: {clean_text(' '.join(not_probed[sid].split()))[:600]}")
    return results, not_probed


CONTROL = re.compile(r"[\x00-\x1f\x7f-\x9f]")     # C0, DEL, C1: never sent to the terminal from the guest


def clean_text(text: str) -> str:
    """`text` without control characters (terminal escapes, line breaks, tabs): for guest-controlled values."""
    return CONTROL.sub("", text)


def counts_line(sid: str, result: dict) -> str:
    """`ID: y N root N bb N sh N missing N (shell, os)` for one probed system; the guest's facts are cleaned.
    With the package pass done: `, packaged N` (missing names that got a package answer). `status` is resolve()'s,
    before any override, so it never holds a clash: cell (an override's), and clash:pkg: is not counted."""
    pres, facts = result["presence"].values(), result["facts"]
    counts = " ".join(f"{c} {sum(v == c for v in pres)}" for c in P.PRESENCE_CODES)
    if "status" in result:
        counts += f", packaged {sum(1 for v in result['status'].values() if v.startswith(('pkg:', 'extra:')))}"
    shell, os_name = (clean_text(facts.get(k) or "") or "?" for k in ("shell", "os"))
    return f"{sid}: {counts} (shell {shell}, {os_name})"


# --------------------------------------------------------------------------- probe: availability.tsv and the report
def read_availability(path: Path | None = None) -> tuple[list[dict], dict]:
    """(systems, table) of availability.tsv, or ([], {}) when there is none yet. Abort when it does not parse."""
    path = Path(path or AVAILABILITY)
    if not path.exists():
        return [], {}
    try:
        return P.parse_tsv(path.read_text(encoding="utf-8"))
    except ValueError as exc:
        raise Abort(f"{rel(path)}: {exc}: fix it (or remove it) before probing")


def read_overrides(systems: list[dict], path: Path | None = None) -> list[dict]:
    """availability_overrides.tsv, checked; `systems` (load_systems) give each system's own extra repository,
    the only one an extra:REPO:NAME (or clash:extra:REPO:NAME) row may name."""
    path = Path(path or OVERRIDES)
    repos = {s["id"]: (s.get("extra_repo") or {}).get("id") for s in systems}
    try:
        return P.parse_overrides(path.read_text(encoding="utf-8"), extra_repos=repos) if path.exists() else []
    except ValueError as exc:
        raise Abort(f"{rel(path)}: {exc}")


def table_headers(all_systems: list[dict], old_systems: list[dict], results: dict, today: str) -> list[dict]:
    """One #system entry per systems.json entry, in that order: a system probed this run gets this run's image
    sha256, date and login shell; any other keeps its line from availability.tsv; a system never probed gets
    "?" for what only a probe can tell (its column is all "?"). A line for a system no longer in systems.json
    is dropped."""
    old = {s["id"]: s for s in old_systems}
    out = []
    for s in all_systems:
        sid = s["id"]
        if sid in results:
            out.append({"id": sid, "label": s["label"], "image": s["image_name"], "sha256": results[sid]["sha256"],
                        "check": s["check"]["kind"], "date": today, "shell": results[sid]["facts"]["shell"],
                        "install": s["install"]})
        elif sid in old:
            out.append(dict(old[sid]))
        else:
            out.append({"id": sid, "label": s["label"], "image": s["image_name"], "sha256": "?",
                        "check": s["check"]["kind"], "date": "?", "shell": "?", "install": s["install"]})
    gone = sorted(set(old) - {s["id"] for s in all_systems})
    if gone:
        log(f"dropping column(s) of systems no longer in systems.json: {', '.join(gone)}")
    return out


def duration(seconds: float) -> str:
    m, s = divmod(int(round(seconds)), 60)
    return f"{m} min {s} s"


def write_outputs(all_systems: list[dict], results: dict, not_probed: dict, pl: dict, old: tuple, overrides: list,
                  today: str, seconds: float, uses: dict | None = None, avail: Path | None = None,
                  reports: Path | None = None) -> Path:
    """Build the table (probelib.assemble), replace availability.tsv in ONE atomic write, then write the report,
    atomically too. Only systems in `results` (they finished this run) change their column. Returns the report's
    path. scrub(): the free-text reasons get the whole scrub (home path, host user name, tokens); the rest of the
    report only scrub(user=False), so a host user named like a system ("ubuntu") never rewrites ids, image names
    or rows. Raises Abort, before anything is written, when the table cannot be rendered."""
    avail, reports = Path(avail or AVAILABILITY), Path(reports or AVAIL_REPORTS)
    old_systems, old_table = old
    headers = table_headers(all_systems, old_systems, results, today)
    ids = [h["id"] for h in headers]
    names = pl["names"]
    new = {n: {sid: r["status"][n] for sid, r in results.items()} for n in names}
    shells = {h["id"]: h["shell"] for h in headers if P.SHELL_RE.match(h["shell"])}
    table, applied = P.assemble(old_table, new, list(results), ids, names, shells, overrides)
    try:
        tsv = P.render_tsv(headers, table)
    except ValueError as exc:
        raise Abort(f"{rel(avail)} not written: {exc}")
    P.write_atomic(avail, tsv)
    if uses is None:
        uses = P.modules_using(str(ROOT))
    kept = [i for i in ids if i not in results and any(table[n][i] != "?" for n in names)]
    applied = [dict(a, reason=scrub(a["reason"])) for a in applied]
    not_probed = {i: scrub(why) for i, why in not_probed.items()}
    text = P.render_report(today, headers, table, uses, pl, applied, not_probed,
                           [dict(o, reason=scrub(o["reason"])) for o in overrides])
    text += ("\n## This run\n\n"
             f"- Probed: {', '.join(f'`{i}`' for i in ids if i in results) or 'none'}\n"
             f"- Kept from an earlier run: {', '.join(f'`{i}`' for i in kept) or 'none'}\n"
             f"- Run time: {duration(seconds)}\n")
    reports.mkdir(parents=True, exist_ok=True)
    path = reports / f"availability-{today}.md"
    P.write_atomic(path, scrub(text, user=False))
    return path


# --------------------------------------------------------------------------- probe: the offline proof of each alternative
ALT_FILE = ROOT / "availability_alt.tsv"
ALT_PROOF = ROOT / "availability_alt_proof.tsv"
ALT_REVIEWED = ROOT / "availability_alt_reviewed.tsv"
TIPS_FILE = ROOT / P.TIPS_FILE                   # the per-system commands of the words with no alternative ("-")
TIPS_PROOF = ROOT / "availability_tips_proof.tsv"
ALT_TIMEOUT = P.ALT_TIMEOUT                      # seconds per alternative, inside the guest (one constant)
# root rights for the guest script through the default user's sudo, or doas where there is no sudo; the commands
# reach the guest only as the file /tmp/probe_alts (never in a command line)
ALT_RUN = ("if command -v sudo >/dev/null 2>&1; then sudo -n sh /tmp/probe_alt_guest.sh {user} {limit}; "
           "else doas -n sh /tmp/probe_alt_guest.sh {user} {limit}; fi < /tmp/probe_alts")


def alt_commands(table: dict, path: Path | None = None) -> list[tuple[str, str]]:
    """(name, substituted command) for each alternative in availability_alt.tsv (the "-" rows have none),
    sorted by name. `table` is availability.tsv's (parse_alt checks each first word against it). Abort when
    the file does not parse."""
    path = Path(path or ALT_FILE)
    try:
        rows = P.parse_alt(path.read_text(encoding="utf-8"), table)
    except (OSError, ValueError) as exc:
        raise Abort(f"{rel(path)}: {exc}")
    return sorted((r["name"], P.substitute(r["alternative"], r["values"])) for r in rows if r["alternative"] != "-")


def tip_commands(table: dict, path: Path | None = None, alt_path: Path | None = None,
                 system_ids: list[str] | None = None) -> list[tuple[str, str, list[str]]]:
    """(tip id, substituted check, systems it lists) for each row of availability_tips.tsv, sorted by id; [] when
    there is no such file. `table` is availability.tsv's; `system_ids` its systems, by default the ids its rows
    carry (parse_tsv gives every row one cell per system, in order). parse_tips also reads availability_alt.tsv
    (only words whose row there is "-" get tips). Abort when a file does not parse, or when a tip id is also
    a name of availability_alt.tsv (the proof of both runs in one guest run, its results split by name)."""
    path, alt_path = Path(path or TIPS_FILE), Path(alt_path or ALT_FILE)
    if not path.exists():
        return []
    if system_ids is None:
        system_ids = list(next(iter(table.values()), {}))
    try:
        alt_rows = P.parse_alt(alt_path.read_text(encoding="utf-8"), table)
    except (OSError, ValueError) as exc:
        raise Abort(f"{rel(alt_path)}: {exc}")
    try:
        tips = P.parse_tips(path.read_text(encoding="utf-8"), table, alt_rows, system_ids)
    except (OSError, ValueError) as exc:
        raise Abort(f"{rel(path)}: {exc}")
    clash = sorted({t["id"] for t in tips} & {r["name"] for r in alt_rows})
    if clash:
        raise Abort(f"{rel(path)}: tip id {clash[0]} is also a name in {rel(alt_path)}")
    return sorted((t["id"], t["check"], t["systems"]) for t in tips)


def read_proof(path: Path | None = None) -> tuple[list[dict], dict]:
    """(systems, rows) of availability_alt_proof.tsv (or of availability_tips_proof.tsv, same format, when
    `path` is TIPS_PROOF), or ([], {}) when there is none yet."""
    path = Path(path or ALT_PROOF)
    if not path.exists():
        return [], {}
    try:
        return P.parse_proof(path.read_text(encoding="utf-8"), file=path.name)
    except ValueError as exc:
        raise Abort(f"{rel(path)}: {exc}: fix it (or remove it) before probing")


def prove_system(system: dict, commands: list[tuple[str, str]], host_dir: Path | None) -> dict:
    """Check the image, boot it OFFLINE (restrict=on: its own boot, never the package pass's online one) on a
    throwaway overlay, and run probe_alt_guest.sh with root rights through the default user: it creates a user
    without sudo or doas rights and runs each command as that user. Returns {"sha256", "facts", "status":
    {name: "ok"|"fail"}, "fails": {name: (exit, first stderr line)}}; raises Abort naming the system when it
    cannot be proven. The VM is stopped and its overlay deleted either way; raw output goes to host_dir."""
    q = shlex.quote
    sid = system["id"]
    sha = fetch_image(system, download=True)    # an Abort here: nothing is booted
    pub = ensure_key()
    run_dir = f"/vm/runs/alts-{sid}"
    _state["runs"].append(run_dir)
    vm = None
    try:
        seed = probe_seed(system, pub)
        dx(f"rm -rf {q(run_dir)} && mkdir -p {q(run_dir)}/seed", check=True)
        for fname, text in seed.items():
            dx(f"cat > {q(run_dir)}/seed/{fname}", input=text, check=True)
        dx(f"cd {q(run_dir)}/seed && genisoimage -quiet -output ../seed.iso -volid cidata -joliet -rock "
           + " ".join(seed), check=True)
        vm = VM(run_dir, f"{sid}-alts", f"/vm/cache/{sid}/{system['image_name']}", restrict=True,
                seed=f"{run_dir}/seed.iso", user=system["user"], vga="std")
        log(f"{sid}: booting {system['image_name']} offline for the alternatives pass")
        vm.start()
        vm.wait_ssh(timeout=PROBE_BOOT_TIMEOUT)
        for path, text in (("/tmp/probe_alt_guest.sh", P.ALT_GUEST_SCRIPT.read_text()),
                           ("/tmp/probe_alts", "".join(c + "\n" for _, c in commands))):
            p = vm.ssh(f"cat > {path}", input=text, timeout=60)
            if p.returncode != 0:
                raise Abort(f"{sid}: could not copy {path} into the guest: {(p.stderr or p.stdout).strip()[-300:]}")
        cmd = ALT_RUN.format(user=q(system["user"]), limit=ALT_TIMEOUT)
        log(f"{sid}: running {len(commands)} alternatives as an unprivileged user")
        p = vm.ssh(cmd, timeout=len(commands) * (ALT_TIMEOUT + 10) + 300)
        if host_dir is not None:
            host_dir.mkdir(parents=True, exist_ok=True)
            (host_dir / "alternatives.txt").write_text(scrub(f"$ {cmd}\n# exit {p.returncode}\n{p.stdout}"
                                                             f"--- stderr ---\n{p.stderr[-20000:]}"))
        try:
            facts, answers = P.parse_alt_results(p.stdout, len(commands))
        except ValueError as exc:
            raise Abort(f"{sid}: {exc}" + (f" (exit {p.returncode}: {clean_text(p.stderr.strip()[-200:])})"
                                           if p.returncode != 0 else ""))
        if p.returncode != 0:
            raise Abort(f"{sid}: the alternatives script exited {p.returncode}: {(p.stderr or p.stdout).strip()[-300:]}")
        check_release(system, facts)
        status, fails = {}, {}
        for i, (name, _) in enumerate(commands, 1):
            st, code, err = answers[i]
            status[name] = st
            if st == "fail":
                fails[name] = (code, err)
        return {"sha256": sha, "facts": facts, "status": status, "fails": fails}
    finally:
        try:
            if vm is not None:
                vm.stop()                        # first: frees 127.0.0.1:SSH_PORT; deletes only the overlay
                if host_dir is not None:
                    try:
                        vm.copy_logs(host_dir, results=False)
                    except Exception as exc:     # noqa: BLE001  a lost log must not cost the next system its port
                        log(f"{sid}: could not keep the serial log: {clean_text(str(exc))[:200]}")
        finally:
            dx(f"rm -rf {q(run_dir)}", timeout=120)
            if run_dir in _state["runs"]:
                _state["runs"].remove(run_dir)


def proof_headers(all_systems: list[dict], chosen: set, results: dict, old_systems: list[dict],
                  today: str) -> list[dict]:
    """The #system entries of a proof file, one per systems.json entry in its order: a system proven this run
    takes today's date and its sha256; a chosen system that could not be proven is "?"; any other keeps its
    line from `old_systems` (the file as it was), or "?" when it has none."""
    old_by = {s["id"]: s for s in old_systems}
    headers = []
    for s in all_systems:
        sid = s["id"]
        if sid in results:
            headers.append({"id": sid, "date": today, "sha256": results[sid]["sha256"]})
        elif sid not in chosen and sid in old_by:
            headers.append(dict(old_by[sid]))
        else:
            headers.append({"id": sid, "date": "?", "sha256": "?"})
    return headers


def write_alt_outputs(all_systems: list[dict], selected: list[dict], results: dict, not_proven: dict,
                      commands: list[tuple[str, str]], today: str, seconds: float, old: tuple | None = None,
                      proof: Path | None = None, reports: Path | None = None,
                      tips: list[tuple[str, str, list[str]]] | None = None, old_tips: tuple | None = None,
                      tips_proof: Path | None = None) -> Path:
    """Replace availability_alt_proof.tsv in ONE atomic write, then write the report (atomically). A selected
    system proven this run takes this run's statuses, sha256 and date; a selected system that could not be
    proven is "?" everywhere (date and sha256 "?"); any other system keeps its #system line and, per row, its
    status only when the command is unchanged (probelib.assemble_proof). With `tips` (tip_commands), also
    replace availability_tips_proof.tsv in one atomic write, built the same way from the tips' statuses in
    `results` (a system's run holds its alternatives and its tips, split here by name), and "?" on every
    system a tip does not list; their fails go in the same report under their tip id. Raises Abort, before
    anything is written, when either file cannot be rendered. Returns the report's path."""
    proof, reports = Path(proof or ALT_PROOF), Path(reports or AVAIL_REPORTS)
    old_systems, old_rows = old if old is not None else read_proof(proof)
    chosen = {s["id"] for s in selected}
    headers = proof_headers(all_systems, chosen, results, old_systems, today)
    ids = [h["id"] for h in headers]
    proven = {sid: (results[sid]["status"] if sid in results else {}) for sid in chosen}
    rows = P.assemble_proof(old_rows, dict(commands), proven, ids)      # takes only the alternatives' names
    try:
        text = P.render_proof(headers, rows)
    except ValueError as exc:
        raise Abort(f"{rel(proof)} not written: {exc}")
    tip_rows = tip_text = None
    if tips is not None:
        tips_proof = Path(tips_proof or TIPS_PROOF)
        old_tip_systems, old_tip_rows = old_tips if old_tips is not None else read_proof(tips_proof)
        tip_headers = proof_headers(all_systems, chosen, results, old_tip_systems, today)
        listed = {t: set(systems) for t, _, systems in tips}
        tip_rows = P.assemble_proof(old_tip_rows, {t: c for t, c, _ in tips}, proven, ids)
        for t, r in tip_rows.items():           # a tip runs only on the systems it lists: "?" on the others
            r["status"] = {i: (st if i in listed[t] else "?") for i, st in r["status"].items()}
        try:
            tip_text = P.render_proof(tip_headers, tip_rows, head=P.TIPS_PROOF_HEAD)
        except ValueError as exc:
            raise Abort(f"{rel(tips_proof)} not written: {exc}")
    P.write_atomic(proof, text)
    if tip_text is not None:
        P.write_atomic(tips_proof, tip_text)
    fails = {(n, sid): (code, scrub(err)) for sid, r in results.items() for n, (code, err) in r["fails"].items()}
    kept = [i for i in ids if i not in chosen and any(r["status"][i] != "?" for r in rows.values())]
    report = P.render_alt_report(today, headers, rows, fails, {i: scrub(w) for i, w in not_proven.items()},
                                 {sid: r["facts"] for sid, r in results.items()}, kept, tip_rows=tip_rows)
    report += ("\n## This run\n\n"
               f"- Proven: {', '.join(f'`{i}`' for i in ids if i in results) or 'none'}\n"
               f"- Could not be proven: {', '.join(f'`{i}`' for i in ids if i in not_proven) or 'none'}\n"
               f"- Run time: {duration(seconds)}\n")
    reports.mkdir(parents=True, exist_ok=True)
    path = reports / f"alternatives-{today}.md"
    P.write_atomic(path, scrub(report, user=False))
    return path


def alts_pass(all_systems: list[dict], systems: list[dict], table: dict, host_dir: Path) -> int:
    """The alternatives pass of `probe --alts` and of a full probe: prove each alternative on each system, and
    each tip of availability_tips.tsv on each system it lists, one offline VM at a time (one boot and one
    guest run per system: its alternatives, then its tips), then write the two proof files and the report.
    Returns 1 when a system could not be proven, else 0."""
    commands = alt_commands(table)
    tips = tip_commands(table)
    old, old_tips = read_proof(), read_proof(TIPS_PROOF)
    runs = {s["id"]: commands + [(t, c) for t, c, listed in tips if s["id"] in listed] for s in systems}

    def prove(system, _commands, sys_dir):      # each system its own list; prove_system looked up at call time
        return prove_system(system, runs[system["id"]], sys_dir)
    t0 = time.monotonic()
    log(f"alternatives pass: {len(commands)} alternatives and {len(tips)} per-system commands on "
        f"{len(systems)} system(s), offline, one VM at a time")
    results, not_proven = run_probe(systems, commands, probe_one=prove, host_dir=host_dir, verb="proven")
    seconds = time.monotonic() - t0
    alt_names = {n for n, _ in commands}
    for s in systems:
        if s["id"] in results:
            st = results[s["id"]]["status"]
            alt, tip = [v for n, v in st.items() if n in alt_names], [v for n, v in st.items() if n not in alt_names]
            line = f"{s['id']}: ok {alt.count('ok')} fail {alt.count('fail')}"
            print(line + (f", tips ok {tip.count('ok')} fail {tip.count('fail')}" if tip else ""), flush=True)
    if not_proven:
        print(f"not proven: {', '.join(not_proven)}", flush=True)
    report = write_alt_outputs(all_systems, systems, results, not_proven, commands, dt.date.today().isoformat(),
                               seconds, old=old, tips=tips, old_tips=old_tips)
    log(f"wrote {rel(ALT_PROOF)}, {rel(TIPS_PROOF)} and {rel(report)} ({duration(seconds)}); "
        f"kept logs: {rel(host_dir)}")
    return 1 if not_proven else 0


def probe_check(path: Path | None = None) -> int:
    """`probe --check`: no container, no VM, no Docker. Prints each probe-list name that has no row in
    availability.tsv, or whose row is "?" on every system; exit status 1 when there is any."""
    names = P.probe_list(str(ROOT))["names"]
    systems, table = read_availability(path)
    gaps = [(n, "no row" if n not in table else "not probed on any system") for n in names
            if n not in table or all(c == "?" for c in table[n].values())]
    for n, why in gaps:
        print(f"{n}: {why}")
    print(f"probe --check: {len(names)} names in the probe list, {len(systems)} systems in "
          f"{rel(Path(path or AVAILABILITY))}, {len(gaps)} without a result")
    return 1 if gaps else 0


def probe_notes_reviewed() -> int:
    """`probe --notes-reviewed`: no container, no VM, no Docker. Rewrites availability_alt_reviewed.tsv (with
    write_atomic) from the current availability.tsv: each word of availability_alt.tsv, and each probed word a
    note names (P.note_words), with its cells, recorded as the cells its note was reviewed against. Run it only
    after re-reading the notes whose cells changed. Abort (the file kept) when availability.tsv is missing,
    either file does not parse, or render_reviewed refuses the rows."""
    systems, table = read_availability()
    if not systems:
        raise Abort(f"{rel(AVAILABILITY)}: not found; run a probe first")
    try:
        rows = P.parse_alt(Path(ALT_FILE).read_text(encoding="utf-8"), table)
    except (OSError, ValueError) as exc:
        raise Abort(f"{rel(ALT_FILE)}: {exc}")
    ids = [s["id"] for s in systems]
    reviewed = P.reviewed_rows(rows, table, ids)
    try:
        text = P.render_reviewed(ids, reviewed)
    except ValueError as exc:
        raise Abort(f"{rel(ALT_REVIEWED)}: not written: {exc}")
    P.write_atomic(Path(ALT_REVIEWED), text)
    print(f"probe --notes-reviewed: wrote {rel(ALT_REVIEWED)}: {len(reviewed)} words ({len(rows)} rows of "
          f"{rel(ALT_FILE)}, the rest named in their notes) on {len(ids)} systems")
    return 0


# --------------------------------------------------------------------------- statements
def module_files(filter_nums=None):
    files = sorted(p for p in ROOT.iterdir() if V.MODULE_RE.match(p.name) and p.name not in V.SKIP_MODULES)
    if filter_nums:
        files = [p for p in files if p.name[:2] in filter_nums]
    return files


def collect(filter_nums=None):
    """All statements of the selected modules: list of dicts (id, module, line, heading, block, text, skip)."""
    stmts, sid = [], 0
    for path in module_files(filter_nums):
        for b in V.iter_blocks(path.read_text(), path.name):
            output = V.is_output_block(b.lines)
            other = V.platform_reason(b.lines)
            for line, text in V.split_statements(b.lines, b.line):
                sid += 1
                reason = "sample output block" if output else other or V.skip_reason(text)
                stmts.append({"id": sid, "module": path.name, "line": line, "heading": b.heading,
                              "block": f"{path.name}#{b.index}", "text": text, "skip": reason})
    return stmts


def jobs_for(stmts):
    blocks, order = {}, []
    for s in stmts:
        if s["block"] not in blocks:
            blocks[s["block"]] = []
            order.append(s["block"])
        blocks[s["block"]].append({"id": s["id"], "text": s["text"]})
    return {"timeout": STMT_TIMEOUT, "limit": 4000,
            "blocks": [{"id": b, "statements": blocks[b]} for b in order]}


def commands_module(run_dir, module, todo, results, hints, host_dir, keep_going):
    """Run one module's statements in fresh VMs until all have a result (a VM that dies is replaced)."""
    remaining = list(todo)
    attempt = 0
    while remaining:
        attempt += 1
        if attempt > 6:
            for s in remaining:
                results[s["id"]] = {"cls": "BROKE_VM", "detail": "not run: the VM kept dying"}
            return
        vm = VM(run_dir, f"m{module[:2]}-{attempt}", PREPARED, restrict=True)
        try:
            vm.start()
            vm.wait_ssh()
            p = vm.ssh("sudo bash -s", input=COMMANDS_PRELUDE, timeout=300)
            if p.returncode != 0:
                raise Abort(f"prelude failed (exit {p.returncode}): {(p.stderr or p.stdout)[-400:]}")
            vm.ssh("sudo tee /root/vfy/guest_runner.py >/dev/null", input=(VMDIR / "guest_runner.py").read_text())
            vm.ssh("sudo tee /root/vfy/jobs.json >/dev/null", input=json.dumps(jobs_for(remaining)))
            # OOMPolicy=continue: when the kernel OOM-kills a statement's process (stress-ng --vm ...), systemd's
            # default policy (stop) would stop the whole unit, runner included
            p = vm.ssh("sudo systemd-run --quiet --unit vfy-runner --collect -p OOMScoreAdjust=-1000 "
                       "-p OOMPolicy=continue /usr/bin/python3 /root/vfy/guest_runner.py /root/vfy/jobs.json")
            if p.returncode != 0:
                raise Abort(f"could not start the guest runner: {p.stderr[-400:]}")
        except Abort as exc:
            log(f"  {module}: VM attempt {attempt} failed to start: {str(exc)[:300]}")
            vm.copy_logs(host_dir / module, results=False)
            vm.stop()
            if not keep_going and attempt >= 2:
                raise
            continue
        offset, buf, last, started, done = 0, "", time.monotonic(), None, False
        last_check = 0.0
        broke = None
        block_bg = []                 # (statement, names) of this block's statements that left processes running
        while True:
            time.sleep(2)
            p = dx(f"tail -c +{offset + 1} {shlex.quote(vm.results)}", timeout=60)
            chunk = p.stdout
            if chunk:
                offset += len(chunk.encode("utf-8"))
                buf += chunk
                last = time.monotonic()
            *lines, buf = buf.split("\n")
            for ln in lines:
                try:
                    rec = json.loads(ln)
                except ValueError:
                    continue
                t = rec.get("t")
                if t == "B":
                    block_bg = []
                elif t == "S":
                    started = rec["id"]
                elif t == "R":
                    results[rec["id"]] = rec
                    started = None
                    if rec.get("bg"):
                        block_bg.append((rec["id"], rec["bg"]))
                elif t == "HINT":
                    hints[rec["cmd"]] = rec.get("text", "")
                elif t == "DONE":
                    done = True
            if done:
                break
            now = time.monotonic()
            if now - last_check > 30:
                last_check = now
                if free_bytes() < ABORT_FREE:
                    vm.stop()
                    raise Abort(f"free space fell below {ABORT_FREE / 1e9:.0f} GB: stopped")
                volume_bytes()                                # peak disk use includes the live overlay
                if vm.size() > OVERLAY_MAX:
                    broke = "the VM's disk grew past the run limit"
                    break
                if not vm.alive():
                    broke = "the VM powered off or crashed"
                    break
            if now - last > STALL_S:
                try:
                    up = vm.ssh("systemctl is-active vfy-runner", timeout=30).stdout.strip()
                except subprocess.TimeoutExpired:
                    up = ""
                broke = (f"the guest runner died during this statement (the VM still answers; runner {up})"
                         if up in ("inactive", "failed") else f"no sign of life from the VM for {STALL_S}s")
                break
        if broke:
            sid = started
            log(f"  {module}: {broke}" + (f" (statement {sid})" if sid else ""))
            if sid is not None:
                detail = broke
                if block_bg:          # the statement may be a victim: name what an earlier one left running
                    bid, names = block_bg[-1]
                    src = next((s for s in todo if s["id"] == bid), None)
                    detail += (f"; still running in the background: {', '.join(names)}, started by line "
                               f"{(src or {}).get('line', '?')} `{((src or {}).get('text') or '?').splitlines()[0][:80]}`")
                results[sid] = {"cls": "BROKE_VM", "detail": detail, "rc": None, "out": "",
                                "err": vm.serial_tail(15)}
        vm.copy_logs(host_dir / module, results=True)
        vm.stop()
        remaining = [s for s in remaining if s["id"] not in results]
        if remaining and not broke:
            log(f"  {module}: runner ended with {len(remaining)} statements unrun; retrying in a fresh VM")


def classify_all(stmts, results, hints):
    funcs = {}
    for s in stmts:
        funcs.setdefault(s["module"], []).append(s["text"])
    funcs = {m: V.defined_functions(t) for m, t in funcs.items()}
    for s in stmts:
        if s["skip"]:
            s["cls"], s["detail"] = "SKIPPED", s["skip"]
            continue
        r = results.get(s["id"])
        if r is None:
            s["cls"], s["detail"] = "NOT_RUN", "no result"
            continue
        if r.get("cls") == "BROKE_VM":
            s.update(cls="BROKE_VM", detail=r.get("detail", ""), rc=None, out="", err=r.get("err", ""))
            continue
        v = V.classify(r.get("rc"), r.get("out", ""), r.get("err", ""), r.get("timeout", False), s["text"],
                       funcs.get(s["module"], frozenset()))
        s.update(cls=v.cls, detail=v.detail, rc=r.get("rc"), dur=r.get("dur"), out=r.get("out", ""),
                 err=r.get("err", ""), note=r.get("note", ""))
        if v.cls == "MISSING":
            s["hint"] = "; ".join(f"{c}: {hint_line(hints.get(c))}" for c in v.commands)
        if v.cls == "EXTERNAL":
            s["hint"] = EXTERNAL_HINT


def hint_line(text) -> str:
    if text is None:                 # the guest never asked command-not-found about this name
        return "no package hint recorded"
    text = " ".join(ln.strip() for ln in text.splitlines() if ln.strip())
    m = re.search(r"(?:can be installed with|is in the package|Command '[^']+' not found, (?:but|did you)).*", text)
    return (m.group(0) if m else text or "no package in Ubuntu's archive provides it")[:300]


# --------------------------------------------------------------------------- rooms
def load_test_rooms():
    spec = importlib.util.spec_from_file_location("test_rooms", ROOT / "labs" / "test_rooms.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def rooms_pass(run_dir, filter_nums, host_dir, keep_going, out):
    """Every selected room on a fresh VM; appends one entry per room to `out`."""
    TR = load_test_rooms()
    dirs = sorted(d for d in (ROOT / "labs" / "rooms").iterdir() if (d / "room.json").is_file())
    if filter_nums:
        dirs = [d for d in dirs if d.name[:2] in filter_nums]
    for d in dirs:
        t0 = time.monotonic()
        entry = {"room": d.name, "result": "", "lines": [], "problems": []}
        try:
            room, answers, problems = TR.validate_room(d)
        except Exception as exc:  # noqa: BLE001
            entry.update(result="FAIL", problems=[f"cannot read room: {exc}"])
            out.append(entry)
            continue
        entry["problems"] = problems
        vm = VM(run_dir, f"r{d.name[:2]}", PREPARED, restrict=True)
        try:
            vm.start()
            vm.wait_ssh()
            st = vm.ssh("timeout 120 systemctl is-system-running --wait", timeout=180).stdout.strip()
            entry["lines"].append(f"  VM booted (systemd: {st or 'unknown'})")

            def run_script(path, _vm=vm):
                t1 = time.monotonic()
                try:
                    p = _vm.ssh("sudo bash -s", input=Path(path).read_text(), timeout=TR.SCRIPT_TIMEOUT_S)
                except subprocess.TimeoutExpired:
                    return 124, "", f"timeout after {TR.SCRIPT_TIMEOUT_S}s", time.monotonic() - t1
                return p.returncode, p.stdout, p.stderr, time.monotonic() - t1

            ok, lines = TR.run_room_steps(d, room, answers, run_script, setup_budget=TR.SETUP_BUDGET_S)
            entry["lines"] += lines
            if problems:
                entry["result"] = "FAIL"
            elif ok:
                entry["result"] = "PASS"
            elif all("took" in ln and "budget" in ln for ln in lines if ln.lstrip().startswith("FAIL")):
                entry["result"] = "PASS"
                entry["lines"].append("  note: only the setup.sh time budget was exceeded")
            else:
                entry["result"] = "DIFFERS"
        except Abort as exc:
            entry["result"] = "ERROR"
            entry["lines"].append(f"  FAIL infrastructure: {str(exc)[:600]}")
            if not keep_going:
                vm.copy_logs(host_dir / "rooms" / d.name, results=False)
                vm.stop()
                out.append(entry)
                raise
        finally:
            if vm in _state["vms"]:
                vm.copy_logs(host_dir / "rooms" / d.name, results=False)
                vm.stop()
        entry["seconds"] = round(time.monotonic() - t0, 1)
        log(f"  room {d.name}: {entry['result']} ({entry['seconds']:.0f}s)")
        out.append(entry)


# --------------------------------------------------------------------------- report
# A join token that `docker swarm init` / `join-token` printed in the guest (whole, or cut short by an excerpt
# limit). The handbook's own stand-ins (SWMTKN-1-TOKEN, SWMTKN-1-…) are upper case and stay as written.
SWARM_TOKEN = re.compile(r"SWMTKN-1-[0-9a-z]{8,}(?:-[0-9a-z]+)?")


def scrub(text: str, user: bool = True) -> str:
    """Never let the host's home path or user name, or a secret the guest printed, into a report or a kept log.
    user=False leaves bare words alone (the home path and tokens still go): for the probe report's table data,
    where a host user named "ubuntu" or "fedora" would otherwise rewrite system ids, image names and rows."""
    if not text:
        return text
    text = SWARM_TOKEN.sub("SWMTKN-1-REDACTED", text)
    home = str(Path.home())
    text = text.replace(home, "~")
    if not user:
        return text
    try:
        login = getpass.getuser()
    except Exception:  # noqa: BLE001
        login = ""
    if login and login not in ("root", "lab"):
        text = re.sub(rf"\b{re.escape(login)}\b", "user", text)
    return text


def rel(p: Path) -> str:
    try:
        return str(Path(p).resolve().relative_to(ROOT))
    except ValueError:
        return scrub(str(p))


CLASSES = ["PASS", "USAGE", "MISSING", "EXTERNAL", "CONTEXT", "TIMEOUT", "BROKE_VM", "NOT_RUN", "SKIPPED"]


def excerpt(text: str, n=6, width=200) -> str:
    rows = [ln[:width] for ln in (text or "").strip().splitlines() if ln.strip()]
    return "\n".join(rows[:n]) + ("\n…" if len(rows) > n else "")


def fence(text: str, lang="") -> str:
    ticks = "````" if "```" in text else "```"
    return f"{ticks}{lang}\n{text}\n{ticks}"


def write_report(meta, stmts, rooms, partial: bool):
    REPORTS.mkdir(parents=True, exist_ok=True)
    m = re.match(r"\d{4}-\d\d-\d\d", str(meta.get("Date", "")))
    day = m.group(0) if m else dt.date.today().isoformat()      # the run's day (`report` may run days later)
    stem = f"verify-{day}" + ("-partial" if partial else "")
    counts = {c: 0 for c in CLASSES}
    per_mod = {}
    for s in stmts:
        counts[s["cls"]] += 1
        m = per_mod.setdefault(s["module"], {c: 0 for c in CLASSES})
        m[s["cls"]] += 1
    rcount = {}
    for r in rooms:
        rcount[r["result"]] = rcount.get(r["result"], 0) + 1
    L = [f"# Verify VM report, {day}", "",
         "A throwaway Ubuntu 24.04 VM ran the handbook's shell commands and the hands-on lab rooms, then its disks "
         "were deleted. Generated by `python3 labs/vm/vmctl.py verify` (labs/vm/README.md).", "",
         "| | |", "|---|---|"]
    for k, v in meta.items():
        L.append(f"| {k} | {v} |")
    L += ["", "## Summary", ""]
    if stmts:
        ran = sum(counts[c] for c in CLASSES if c not in ("SKIPPED", "NOT_RUN"))
        L += [f"**Commands:** {len(stmts)} statements from {len(per_mod)} modules; {ran} ran in the VM.", "",
              "| " + " | ".join(CLASSES) + " |", "|" + "---|" * len(CLASSES),
              "| " + " | ".join(str(counts[c]) for c in CLASSES) + " |", ""]
    if rooms:
        L += [f"**Rooms:** {len(rooms)} rooms: " + ", ".join(f"{v} {k}" for k, v in sorted(rcount.items())), ""]
    L += ["What the classes mean: **PASS** exit 0. **USAGE** the tool rejected the command line (unknown option, "
          "usage text, bash syntax error): a candidate documentation error. **MISSING** command not found on Ubuntu "
          "24.04 with the VM's packages (hint from command-not-found). **EXTERNAL** a tool that is not part of "
          "Ubuntu (cloud/Kubernetes/IaC clients, other platforms). **CONTEXT** non-zero exit because a service, "
          "file, host, cluster or the network is not there: informational. **TIMEOUT** still running after "
          f"{STMT_TIMEOUT}s (often follow-mode commands such as `tail -f`). **BROKE_VM** the VM stopped answering "
          "during this statement; the run continued in a fresh VM. **SKIPPED** not run: a placeholder to fill in, "
          "a VM-killer on the denylist, or not shell (SQL/YAML typed into another program).", ""]
    if rooms:
        L += ["## Rooms checklist", "", "| | Room | Result | Notes |", "|---|---|---|---|"]
        for r in rooms:
            fails = [ln.strip()[5:] for ln in r["lines"] if ln.strip().startswith("FAIL")] + r["problems"]
            note = "; ".join(fails)[:400].replace("|", "/").replace("\n", " ")
            box = "x" if r["result"] == "PASS" else " "
            L.append(f"| [{box}] | `{r['room']}` | {r['result']} | {note} |")
        L += ["", "PASS: setup.sh twice, every check fails, solve.sh, every check passes, answer hashes match. "
              "DIFFERS: the room was written for the container lab and a step behaves differently on a real VM "
              "(the failing step is in Notes and in the details below). FAIL: room.json/answers problems.", ""]
    if stmts:
        L += ["## Modules checklist", "",
              "[x] = no USAGE, MISSING or BROKE_VM result.", "",
              "| | Module | " + " | ".join(CLASSES) + " |", "|---|---|" + "---|" * len(CLASSES)]
        for mod in sorted(per_mod):
            m = per_mod[mod]
            box = "x" if not (m["USAGE"] or m["MISSING"] or m["BROKE_VM"]) else " "
            L.append(f"| [{box}] | `{mod}` | " + " | ".join(str(m[c]) for c in CLASSES) + " |")
        L.append("")
        for cls, title in (("USAGE", "USAGE: candidate documentation errors"),
                           ("MISSING", "MISSING: commands Ubuntu 24.04 did not have"),
                           ("BROKE_VM", "BROKE_VM: statements the VM did not survive")):
            items = [s for s in stmts if s["cls"] == cls]
            L += [f"## {title} ({len(items)})", ""]
            if cls == "MISSING" and items:
                by = {}
                for s in items:
                    for c in (s.get("detail") or "").split(", "):
                        by.setdefault(c, []).append(s)
                L += ["| Command | Statements | Package hint |", "|---|---|---|"]
                for c, ss in sorted(by.items(), key=lambda kv: -len(kv[1])):
                    h = next((part[len(c) + 2:] for x in ss for part in (x.get("hint") or "").split("; ")
                              if part.startswith(f"{c}: ")), "")         # this command's hint, not the first one's
                    L.append(f"| `{c}` | {len(ss)} | {h.replace('|', '/')} |")
                L.append("")
            for s in items:
                L += [f"### `{s['module']}` line {s['line']}: {s['heading'] or '(no heading)'}", "",
                      fence(s["text"][:1500], "bash"), "",
                      f"exit {s.get('rc')}; {s.get('detail', '')}", ""]
                err = excerpt(s.get("err", "")) or excerpt(s.get("out", ""))
                if err:
                    L += [fence(err), ""]
                if s.get("hint"):
                    L += [f"Package hint: {s['hint']}", ""]
        ext = {}
        for s in stmts:
            if s["cls"] == "EXTERNAL":
                for c in (s.get("detail") or "").split(", "):
                    ext[c] = ext.get(c, 0) + 1
        L += [f"## EXTERNAL tools ({counts['EXTERNAL']} statements)", "",
              ", ".join(f"`{c}` {n}" for c, n in sorted(ext.items(), key=lambda kv: -kv[1])) or "none", ""]
        to = [s for s in stmts if s["cls"] == "TIMEOUT"]
        L += [f"## TIMEOUT ({len(to)})", "", "<details><summary>list</summary>", ""]
        L += [f"- `{s['module']}`:{s['line']} `{s['text'].splitlines()[0][:120]}`" for s in to]
        L += ["", "</details>", ""]
        sk = {}
        for s in stmts:
            if s["cls"] == "SKIPPED":
                key = re.sub(r"^(placeholder): .*", r"\1 (a stand-in to fill in)", s["detail"])
                sk[key] = sk.get(key, 0) + 1
        L += [f"## SKIPPED ({counts['SKIPPED']})", "", "| Reason | Statements |", "|---|---|"]
        L += [f"| {k} | {v} |" for k, v in sorted(sk.items(), key=lambda kv: -kv[1])]
        L.append("")
    if rooms:
        L += ["## Room details", ""]
        for r in rooms:
            L += [f"### `{r['room']}`: {r['result']}", "", fence("\n".join(r["problems"] + r["lines"])[:6000]), ""]
    md = scrub("\n".join(L))
    (REPORTS / f"{stem}.md").write_text(md)
    slim = []                       # keep the JSON small: full excerpts only where a reader needs them
    for s in stmts:
        s = dict(s)
        if s["cls"] in ("PASS", "CONTEXT", "EXTERNAL", "SKIPPED"):
            for k in ("out", "err"):
                if len(s.get(k) or "") > 300:
                    s[k] = s[k][:300] + " [...]"
        slim.append(s)
    data = {"meta": meta, "counts": counts, "rooms": rooms, "statements": slim}
    (REPORTS / f"{stem}.json").write_text(scrub(json.dumps(data, indent=1, ensure_ascii=False)))
    return REPORTS / f"{stem}.md"


# --------------------------------------------------------------------------- commands
def parse_nums(val):
    if val in (None, True):
        return None
    return {f"{int(x):02d}" for x in str(val).split(",") if x.strip()}


def take_lock():
    RUNS.mkdir(parents=True, exist_ok=True)
    fh = open(RUNS / ".lock", "w")
    try:
        fcntl.flock(fh, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        raise Abort("another vmctl.py is running (one VM at a time)")
    return fh


def check_space():
    free = free_bytes()
    if free < MIN_FREE:
        raise Abort(f"only {free / 1e9:.1f} GB free on Docker's data root; the verify VM needs {MIN_FREE / 1e9:.0f} GB")
    return free


def cmd_check(_args):
    ok = True
    p = run(["docker", "version", "-f", "{{.Server.Version}}"])
    print(f"docker engine: {p.stdout.strip() or 'NOT reachable'}")
    ok &= p.returncode == 0
    kvm = os.path.exists("/dev/kvm")
    print(f"/dev/kvm: {'present' if kvm else 'MISSING (enable virtualisation in the BIOS / load kvm_intel or kvm_amd)'}")
    ok &= kvm
    free = free_bytes()
    print(f"free on Docker's data root: {free / 1e9:.1f} GB (needs {MIN_FREE / 1e9:.0f} GB) "
          f"{'ok' if free >= MIN_FREE else 'TOO LOW'}")
    ok &= free >= MIN_FREE
    ensure_image()
    print(f"image {IMAGE}: ok")
    probe = ("python3 -c \"import os,fcntl; fd=os.open('/dev/kvm', os.O_RDWR); print('KVM API', fcntl.ioctl(fd, 0xAE00))\" && "
             "printf '{\"execute\":\"qmp_capabilities\"}\\n{\"execute\":\"query-kvm\"}\\n{\"execute\":\"quit\"}\\n' | "
             "timeout 30 qemu-system-x86_64 -accel kvm -M q35 -nodefaults -display none -m 64 -S -qmp stdio 2>&1 | "
             "grep -o '\"enabled\": true, \"present\": true'")
    p = run(["docker", "run", "--rm", "--label", f"{LABEL_K}={LABEL_V}", "--device", "/dev/kvm", "--cap-drop", "ALL",
             "--security-opt", "no-new-privileges:true", "--read-only", "--tmpfs", "/tmp", "--network", "none",
             IMAGE, "bash", "-c", probe], timeout=120)
    print("KVM inside the runner (no capabilities, no network): " + ("ok" if p.returncode == 0 else
          "FAILED\n" + (p.stdout + p.stderr)[-800:]))
    ok &= p.returncode == 0
    v = run(["docker", "volume", "inspect", VOLUME])
    print(f"volume {VOLUME}: {'exists' if v.returncode == 0 else 'not created yet (prepare creates it)'}")
    print("result: " + ("ready" if ok else "NOT ready"))
    return 0 if ok else 1


def cmd_prepare(args):
    check_space()
    ensure_image()
    start_container(network=True)            # the only networked step: cloud image + Ubuntu archive
    prepare(force=args.force)
    log(f"volume {VOLUME} now holds {volume_bytes() / 1e9:.2f} GB")
    return 0


def cmd_probe(args):
    if args.check:
        return probe_check()
    if args.alts and args.fetch_only:
        raise Abort("--alts and --fetch-only do not go together")
    all_systems = load_systems()
    systems = select_systems(all_systems, args.systems)
    if not args.fetch_only:                  # a broken data or overrides file stops the run before anything boots
        old, overrides = read_availability(), read_overrides(all_systems)
        if old[1] or args.alts:
            alt_commands(old[1])             # ... and so does a broken availability_alt.tsv
            tip_commands(old[1])             # ... or availability_tips.tsv
        read_proof()                         # ... or availability_alt_proof.tsv
        read_proof(TIPS_PROOF)               # ... or availability_tips_proof.tsv
    check_space()
    ensure_image()
    start_container(network=True)            # networked: the publishers' files. The package pass boots each VM
                                             # with restrict=False (online); the alternatives pass boots each
                                             # system again with restrict=True (offline), see prove_system
    if args.alts:                            # the alternatives only: each system on its own offline boot
        return alts_pass(all_systems, systems, old[1], RUNS / f"alts-{time.strftime('%Y%m%d-%H%M%S')}")
    if not args.fetch_only:
        t0 = time.monotonic()
        pl = P.probe_list(str(ROOT))
        names = pl["names"]
        host_dir = RUNS / f"probe-{time.strftime('%Y%m%d-%H%M%S')}"
        log(f"presence and package pass: {len(names)} names on {len(systems)} system(s), one VM at a time")
        results, not_probed = run_probe(systems, names, host_dir=host_dir)
        seconds = time.monotonic() - t0
        for s in systems:
            if s["id"] in results:
                print(counts_line(s["id"], results[s["id"]]), flush=True)
        if not_probed:                           # each reason was logged once, when its system failed
            print(f"not probed: {', '.join(not_probed)}", flush=True)
        if results:                              # only the systems that finished change their column
            report = write_outputs(all_systems, results, not_probed, pl, old, overrides,
                                   dt.date.today().isoformat(), seconds)
            log(f"wrote {rel(AVAILABILITY)} and {rel(report)} ({duration(seconds)})")
        else:
            log(f"no system finished: {rel(AVAILABILITY)} is unchanged")
        log(f"kept logs: {rel(host_dir)}")
        try:                                 # then the alternatives, on a separate offline boot of each system
            alts_rc = alts_pass(all_systems, systems, read_availability()[1], host_dir / "alts")
        except Abort as exc:                 # e.g. a first word the new availability.tsv no longer allows
            log(f"alternatives pass not run: {exc}")
            alts_rc = 1
        return 1 if not_probed or alts_rc else 0
    failed = 0
    for s in systems:
        try:
            sha = fetch_image(s, download=True)
            print(f"{s['id']}: ok sha256 {sha[:16]}... ({s['check']['kind']})", flush=True)
        except (Abort, subprocess.TimeoutExpired) as exc:
            failed += 1
            print(f"{s['id']}: FAILED {scrub(' '.join(str(exc).split()))[:600]}", flush=True)
    log(f"volume {VOLUME} now holds {volume_bytes() / 1e9:.2f} GB")
    return 1 if failed else 0


def cmd_verify(args):
    t_start = time.time()
    check_space()
    want_cmds = args.commands is not None or args.modules is not None or args.rooms is None
    want_rooms = args.rooms is not None or (args.commands is None and args.modules is None)
    mod_filter = parse_nums(args.modules)
    room_filter = parse_nums(args.rooms)
    ensure_image()
    start_container(network=False)           # no network at all during verify (verify_base reads the cache only)
    base_sha = verify_base(download=False)
    if not prepared_ok(base_sha):
        raise Abort("the prepared image is missing or out of date: run `python3 labs/vm/vmctl.py prepare`")
    stamp = time.strftime("%Y%m%d-%H%M%S")
    run_dir = f"/vm/runs/{stamp}"
    _state["runs"].append(run_dir)
    host_dir = RUNS / stamp
    host_dir.mkdir(parents=True, exist_ok=True)
    vol0 = volume_bytes()
    stmts, rooms, results, hints = [], [], {}, {}
    failure = None
    try:
        if want_cmds:
            stmts = collect(mod_filter)
            by_mod = {}
            for s in stmts:
                if not s["skip"]:
                    by_mod.setdefault(s["module"], []).append(s)
            total = sum(len(v) for v in by_mod.values())
            log(f"commands pass: {len(stmts)} statements, {total} to run in {len(by_mod)} module VMs")
            for i, (mod, todo) in enumerate(sorted(by_mod.items()), 1):
                t0 = time.monotonic()
                commands_module(run_dir, mod, todo, results, hints, host_dir / "modules", args.keep_going)
                got = sum(1 for s in todo if s["id"] in results)
                log(f"[{i}/{len(by_mod)}] {mod}: {got}/{len(todo)} results in {time.monotonic() - t0:.0f}s")
                volume_bytes()
                (host_dir / "results.partial.json").write_text(scrub(json.dumps({"results": results, "hints": hints})))
        if want_rooms:
            log("rooms pass")
            rooms_pass(run_dir, room_filter, host_dir, args.keep_going, rooms)
    except (Abort, KeyboardInterrupt) as exc:
        failure = exc
        log(f"run stopped early ({exc}); writing a partial report")
    finally:
        try:
            volume_bytes()
        except Exception:  # noqa: BLE001
            pass
    classify_all(stmts, results, hints)
    image_size = run(["docker", "image", "inspect", "-f", "{{.Size}}", IMAGE]).stdout.strip() or "0"
    meta = {
        "Date": dt.datetime.now().strftime("%Y-%m-%d %H:%M"),
        "Duration": f"{(time.time() - t_start) / 60:.0f} min",
        "Guest": f"Ubuntu 24.04 cloud image `{IMG_NAME}` (sha256 {base_sha[:16]}…, signature checked), "
                 f"{CPUS} vCPU, {MEM_MB // 1024} GB RAM, KVM, {DISK_SIZE} qcow2 overlay per VM",
        "Network": "offline (the runner container has no network, `--network none`; QEMU user networking with "
                   "restrict=on; outbound connections refused at once by an nft table `vfy_offline` in the commands pass)",
        "Selection": ("modules " + ",".join(sorted(mod_filter)) if mod_filter else "all modules") if want_cmds
        else "no commands pass",
        "Rooms": ("rooms " + ",".join(sorted(room_filter)) if room_filter else "all rooms") if want_rooms else "none",
        "Statement limit": f"{STMT_TIMEOUT}s each, as root, stdin /dev/null, one bash session per block",
        "Disk": f"volume {vol0 / 1e9:.2f} GB at start, peak {_peak['vol_max'] / 1e9:.2f} GB; runner image "
                f"{int(image_size) / 1e9:.2f} GB; lowest free space on Docker's data root "
                f"{(_peak['free_min'] or 0) / 1e9:.1f} GB",
    }
    if failure is not None:
        meta["Status"] = f"INCOMPLETE: stopped early ({str(failure)[:200]})"
    partial = bool(mod_filter or room_filter or not (want_cmds and want_rooms) or failure is not None)
    raw = [{k: v for k, v in s.items() if k in ("id", "module", "line", "heading", "block", "text", "skip")}
           for s in stmts]
    (host_dir / "run.json").write_text(scrub(json.dumps({"meta": meta, "partial": partial, "statements": raw,
                                                          "results": results, "hints": hints, "rooms": rooms})))
    path = write_report(meta, stmts, rooms, partial)
    log(f"report: {rel(path)} (+ .json); run logs: {rel(host_dir)}")
    if isinstance(failure, KeyboardInterrupt):
        raise failure
    return 1 if failure is not None else 0


def cmd_report(args):
    """Rewrite a report from a finished run's raw results (labs/vm/runs/<stamp>/run.json), e.g. after a
    classifier rule changed. Nothing is started."""
    runs = sorted(p for p in RUNS.glob("*/run.json"))
    path = RUNS / args.run / "run.json" if args.run else (runs[-1] if runs else None)
    if not path or not path.is_file():
        raise Abort("no run.json found in labs/vm/runs/")
    data = json.loads(path.read_text())
    results = {int(k): v for k, v in data["results"].items()}
    stmts = data["statements"]
    classify_all(stmts, results, data["hints"])
    out = write_report(data["meta"], stmts, data["rooms"], data["partial"])
    log(f"report rewritten from {rel(path)}: {rel(out)}")
    return 0


def cmd_clean(args):
    removed = []
    if container_exists():
        run(["docker", "rm", "-f", CONTAINER])
        removed.append(f"container {CONTAINER}")
    v = run(["docker", "volume", "inspect", "-f", "{{index .Labels \"devops-handbook.vm\"}}", VOLUME])
    if v.returncode == 0:
        if v.stdout.strip() == LABEL_V:
            run(["docker", "volume", "rm", VOLUME], check=True)
            removed.append(f"volume {VOLUME}")
        else:
            print(f"volume {VOLUME} has no {LABEL_K} label: left alone")
    img = run(["docker", "image", "inspect", "-f", "{{index .Config.Labels \"devops-handbook.project\"}}", IMAGE])
    if img.returncode == 0 and img.stdout.strip() == "vm":
        run(["docker", "image", "rm", IMAGE])
        removed.append(f"image {IMAGE}")
    old = run(["docker", "images", "-q", "--filter", "label=devops-handbook.project=vm", "--filter", "dangling=true"])
    for iid in old.stdout.split():
        if run(["docker", "image", "rm", iid]).returncode == 0:
            removed.append(f"old build {iid}")
    if args.runs and RUNS.exists():
        import shutil
        for p in RUNS.iterdir():
            if p.name != ".lock":
                shutil.rmtree(p) if p.is_dir() else p.unlink()
        removed.append(f"local run logs in {rel(RUNS)}")
    print("removed: " + (", ".join(removed) if removed else "nothing (already clean)"))
    print("build cache of this image is removed by the janitor after JANITOR_CACHE_KEEP_HOURS (DOCKER.md)")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check", help="prerequisites: docker, /dev/kvm, free space, KVM inside the runner")
    pp = sub.add_parser("prepare", help="download + verify the cloud image, build the prepared image")
    pp.add_argument("--force", action="store_true", help="rebuild the prepared image even if it is up to date")
    pv = sub.add_parser("verify", help="run the commands pass and/or the rooms pass, write the report")
    pv.add_argument("--commands", nargs="?", const=True, default=None, help="run the commands pass")
    pv.add_argument("--modules", help="only these modules, e.g. 27,41 (implies --commands)")
    pv.add_argument("--rooms", nargs="?", const=True, default=None, help="run the rooms pass (optionally: 13,19)")
    pv.add_argument("--keep-going", action="store_true", help="continue after a VM fails to boot")
    pr = sub.add_parser("report", help="rewrite the report from a finished run's raw results")
    pr.add_argument("--run", help="run directory name in labs/vm/runs/ (default: the latest)")
    pb = sub.add_parser("probe", help="command availability: check each system's cloud image (systems.json), boot it, "
                                      "record which commands are there")
    pb.add_argument("--systems", help="only these system ids, e.g. debian-12,alpine (default: all)")
    pb.add_argument("--fetch-only", action="store_true", help="download and check the images, boot nothing")
    pb.add_argument("--alts", action="store_true", help="only the alternatives pass: prove each alternative of "
                                                         "availability_alt.tsv, and each per-system command of "
                                                         "availability_tips.tsv on the systems it lists, offline, "
                                                         "as an unprivileged user")
    pb.add_argument("--check", action="store_true", help="no VM: list probe-list names without a result in "
                                                          "availability.tsv (exit 1 if any)")
    pb.add_argument("--notes-reviewed", action="store_true", help="no VM, no container: after re-reading the "
                    "notes of availability_alt.tsv, record their current cells in availability_alt_reviewed.tsv")
    pc = sub.add_parser("clean", help="remove the volume and the image")
    pc.add_argument("--runs", action="store_true", help="also delete local run logs in labs/vm/runs/")
    args = ap.parse_args(argv)
    if args.cmd == "probe" and (args.check or args.notes_reviewed):   # files only: no lock, container or docker
        try:
            if args.check and args.notes_reviewed or (args.notes_reviewed and (args.alts or args.fetch_only
                                                                               or args.systems)):
                raise Abort("--notes-reviewed goes alone")
            return probe_check() if args.check else probe_notes_reviewed()
        except Abort as exc:
            log(f"ERROR: {exc}")
            return 1

    def on_signal(signum, _frame):
        raise KeyboardInterrupt(f"signal {signum}")

    for sig in (signal.SIGTERM, signal.SIGHUP):
        signal.signal(sig, on_signal)
    lock = None
    try:
        if args.cmd in ("prepare", "verify", "clean", "probe"):
            lock = take_lock()
        return {"check": cmd_check, "prepare": cmd_prepare, "verify": cmd_verify, "report": cmd_report,
                "clean": cmd_clean, "probe": cmd_probe}[args.cmd](args)
    except Abort as exc:
        log(f"ERROR: {exc}")
        return 1
    except KeyboardInterrupt:
        log("interrupted: cleaning up")
        return 130
    finally:
        signal.signal(signal.SIGINT, signal.SIG_IGN)       # cleanup must not be interrupted half-way
        try:
            for vm in list(_state["vms"]):
                vm.stop()
            if _state["container"] or (args.cmd in ("prepare", "verify", "probe") and container_exists()):
                stop_container()
        finally:
            if lock:
                lock.close()


if __name__ == "__main__":
    sys.exit(main())
