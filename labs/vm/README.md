# Verify VM: design

A throwaway Ubuntu 24.04 VM that runs the handbook's shell commands and every lab room, writes a pass/fail
checklist (`reports/verify/verify-YYYY-MM-DD.md` + `.json`) and deletes its disks. Nothing the handbook
says to run ever runs on the host.

```bash
python3 labs/vm/vmctl.py check              # docker, /dev/kvm, >= 15 GB free, KVM inside the runner
python3 labs/vm/vmctl.py prepare            # once: download + verify the cloud image, build the prepared image
python3 labs/vm/vmctl.py verify             # all modules + all 25 rooms (about 2 hours)
python3 labs/vm/vmctl.py verify --modules 27,41          # some modules only (implies --commands)
python3 labs/vm/vmctl.py verify --rooms 13,19            # some rooms only
python3 labs/vm/vmctl.py verify --commands               # the commands pass only
python3 labs/vm/vmctl.py report [--run STAMP]            # rewrite a report from a run's saved raw results
python3 labs/vm/vmctl.py clean [--runs]                  # remove the volume and the image (and local logs)
```

## Files

| File | What it is |
|---|---|
| `Dockerfile` | the runner image `devops-handbook-vm:local`: ubuntu:24.04 + qemu-system-x86, qemu-utils, genisoimage, openssh-client, gpgv, ubuntu-keyring, curl, python3, plus the probe's pinned publisher keys (Rocky, Fedora, Alpine; one key per keyring, the build fails on any other fingerprint). First step `RUN : devops-handbook-vm`, label `devops-handbook.project="vm"` (the janitor recognises both) |
| `vmctl.py` | the host orchestrator (Python stdlib + the docker CLI) |
| `systems.json` | the probe's systems: one entry per system (see "Command availability probe") |
| `probelib.py` | pure probe rules: the probe list, status codes, overrides, the `availability.tsv` format, the report text. Tested by `tests/test_probe.py` |
| `probe_guest.sh` | the presence check that runs inside each probe VM (POSIX sh, read-only) |
| `probe_pkg_apt.sh`, `probe_pkg_dnf.sh`, `probe_pkg_apk.sh` | the package lookup per family, inside the probe VM (refreshes the package index, installs nothing) |
| `probe_alt_guest.sh` | the alternatives proof inside each offline probe VM: runs each works-everywhere alternative as a user without sudo or doas rights (POSIX sh) |
| `verifylib.py` | pure rules: block extraction, statement splitter, placeholders, denylist, classifier, package-list parser. Tested by `tests/test_vm_verify.py` |
| `provision.sh` | the single source of truth for the prepared image (runs once, inside the VM) |
| `guest_runner.py` | runs the statements inside the guest (never on the host) |
| `runs/` | local run logs: serial consoles, raw results, provisioning log (git-ignored) |

## Where things run

- **Host:** only the docker CLI (for objects named `devops-handbook-vm` with label `devops-handbook.vm=1`
  or `devops-handbook.project=vm`), reading files, and `bash -n` (parse only) to split statements.
- **Runner container** `devops-handbook-vm`: `docker run --device /dev/kvm --cap-drop ALL
  --security-opt no-new-privileges:true --read-only --tmpfs /tmp --init --memory 3g --pids-limit 512`, the
  volume on `/vm`, **no published ports**, not privileged. Only `prepare` and `probe` run it on the default
  bridge (outbound, for the cloud images and the package archives); during `verify` it runs with
  `--network none`, so the container has nothing but loopback. It runs as root so it can open `/dev/kvm`
  (660 root:kvm on the host) as its owner.
  QEMU needs **no** capabilities: `check` proves it with KVM's API ioctl and a QEMU `query-kvm` in a
  container with every capability dropped and no network.
- **Guest:** QEMU/KVM, q35, 2 vCPU, 2 GB RAM, virtio disk and NIC, `-display none -serial file:...`
  (the headless equivalent of `-nographic`, which cannot be combined with `-daemonize`), serial console
  captured per VM. User-mode networking with `hostfwd=tcp:127.0.0.1:2222-:22` (inside the container);
  vmctl reaches the guest with `docker exec devops-handbook-vm ssh -p 2222 lab@127.0.0.1`.
  During `verify` the guest is **offline** twice over: `restrict=on` (slirp drops or resets everything that is
  not the SSH forward, even when a statement adds a default route) inside a container with no network. Only
  `prepare` (the Ubuntu archive) and `probe` (each system's package index) let the guest reach the network.

## Disks (one named volume `devops-handbook-vm`, label `devops-handbook.vm=1`)

```
/vm/cache/ubuntu-24.04-server-cloudimg-amd64.img   the official image, verified (~600 MB)
/vm/cache/SHA256SUMS, SHA256SUMS.gpg               checked with gpgv against ubuntu-cloudimage-keyring.gpg
/vm/prepared/prepared.qcow2                        overlay on the cloud image: packages installed
/vm/prepared/prepared.json                         provisioning hash (provision.sh + the lab package list + seed)
/vm/keys/id_ed25519                                ephemeral key, new with every prepared image
/vm/runs/<stamp>/*.qcow2                           per-VM overlays on prepared.qcow2: deleted after each VM
```

Every overlay is created with a **10G virtual size**. One VM runs at a time (a lock file in `runs/` and the
fixed container name). `prepare` and `verify` refuse to start below **15 GB free** on the filesystem that holds
Docker's data root, stop a run if it falls below 8 GB, and stop a VM whose overlay grows past 6.5 GB.
At rest the volume holds the cloud image and the prepared image only.

## prepare

1. Fetch `SHA256SUMS` and `SHA256SUMS.gpg` from `https://cloud-images.ubuntu.com/releases/noble/release/`,
   verify the signature with `gpgv --keyring /usr/share/keyrings/ubuntu-cloudimage-keyring.gpg`, download the
   image only if the cached one does not match, check its sha256 **before** use (a mismatch is deleted).
2. If `prepared.json` holds the current hash, stop. Otherwise boot a 10G overlay of the cloud image with a
   cloud-init NoCloud seed (user `lab`, uid 1000, groups sudo/adm/systemd-journal, the new SSH key, no
   password, hostname `lab`), wait for SSH, and pipe `provision.sh` to `sudo bash -s` with
   `BASE_PACKAGES` parsed from `labs/base/Dockerfile` (so the VM always has the lab machine's tools).
3. `provision.sh` installs those packages plus the tools the modules use that Ubuntu's archive has
   (docker.io, nmap, iperf3, sysstat, smartmontools, nftables, wireguard-tools, restic, mysql-client, ...),
   `linux-tools-$(uname -r)` for perf, and builds command-not-found's database. Boot-time services follow
   the lab image (nginx, apache2, dnsmasq, postgresql, cron off; ttyd masked), except what a VM needs:
   ssh and systemd-resolved stay on, and the container-only masks (udevd, logind, getty, ...) are not
   applied. docker/containerd are off at boot so rooms see one NIC; cloud-init is disabled for later boots.
4. Power off; the overlay becomes `prepared.qcow2`.

## verify: pass 1, commands

- **Extraction** (`verifylib.py`): every ` ```bash ` block of the `NN-*.md` modules except 17 (Windows) and
  20 (macOS); a block that is mostly sample output is skipped. Lines are joined into complete statements:
  accumulate until no heredoc is open, the chunk does not end in `\`, `|`, `&&` or `||`, and `bash -n`
  accepts it; a line that never parses is emitted alone (the guest then reports its syntax error).
- **Skipped, never run:** placeholders (`<...>`, `...`, `…`, stand-ins such as `CONTAINER`, `PID`, `NS`,
  `OLD_IP`, `USER@HOST`), text that is not shell (SQL, YAML, INI), a whole block whose first line is the
  handbook's macOS label (`# macOS (Terminal), not Linux`, `# macOS client ...`), and a denylist of VM-killers and run-breakers
  (reboot/poweroff/isolate, stopping ssh or networkd, mkfs/wipefs/fdisk/dd onto the VM's own disk, rm -rf of
  system dirs, firewall rule changes, link down / address flush / route changes, netplan apply/try, tc
  netem, kill -1, pkill sshd/python, SysRq, swapoff -a, recursive chmod/chown of /, changes to the lab or
  root account, fork bombs, disk fillers, and removing docker.io: the VM is offline, so a lab that swaps it for
  Docker CE would leave the rest of the module without docker). The rules and their tests are in one place.
- **Running:** one fresh VM per module. A prelude starts containerd, docker, cron, nginx and postgresql and
  loads an nft table `vfy_offline` that refuses outbound connections at once (otherwise every offline curl
  or ssh would wait for its own timeout). `guest_runner.py` is started as a transient systemd unit, so it
  survives anything a statement does to SSH. One bash session per block (variables and `cd` carry over),
  as root, in `/root/work`, stdin `/dev/null`, 20 s per statement (then SIGTERM and SIGKILL of what it
  started), output truncated to 4 KB per stream. Each session is its own process group, so `kill 0` (for
  example `kill -9 "$(systemctl show -p MainPID --value app)"` when the unit does not exist) ends only that
  session. Results leave the guest through a **virtio-serial port**
  that QEMU writes to a file in the container, not through the network. Before each block the runner resets
  docker/containerd's failed state and restarts them if an earlier block stopped them (multi-host labs such as
  `systemctl stop docker.socket docker.service   # on dok-02` would otherwise leave the rest of the module with
  "Cannot connect to the Docker daemon"); the first statement of that block carries a note. Each result lists
  the processes the statement left running in the background (`bg`).
- **A broken VM:** if no record arrives for 75 s, QEMU exits, or the overlay passes 6.5 GB, the statement
  that was running is recorded as `BROKE_VM`, the VM is destroyed and the rest of the module continues in a
  fresh VM. If an earlier statement of the same block left a job running in the background (`stress-ng ... &`),
  the BROKE_VM detail names it: the statement that was running is often only the victim.
- **Classes** (`verifylib.classify`): `PASS` (exit 0), `USAGE` (unknown/invalid option, usage text, bash
  syntax error: a candidate doc error), `MISSING` (command not found, with command-not-found's package hint),
  `EXTERNAL` (cloud/Kubernetes/IaC clients and other platforms' tools, e.g. kubectl, aws, terraform, helm,
  ansible, dnf, qm), `CONTEXT` (non-zero for lack of a service/file/host/cluster/network: informational),
  `TIMEOUT`, `SKIPPED(reason)`. A "command not found" or usage complaint on stderr counts even when a
  pipeline turned the exit status into 0. Refinements: usage text printed after a context error (no such
  pid/file/user, not a git repository, an empty `$(...)` or `xargs` input) is CONTEXT; a "command" that is
  config or list text (`Host *`, `- echo`, `Unattended-Upgrade::...`, a list of sysctl keys) is USAGE; a
  shell function defined in another block is CONTEXT; `env: 'x': No such file or directory` is MISSING x; an
  exit 127 whose error went to a file is EXTERNAL when the command is, else CONTEXT; `git diff --staged` outside
  a repository (git falls back to `--no-index`) is CONTEXT.
- **Report** (`reports/verify/verify-YYYY-MM-DD.md` + `.json`; `-partial` when only some modules or rooms ran):
  summary counts, a rooms checklist, a modules checklist, then every USAGE, MISSING and BROKE_VM item with
  file, nearest heading, line, statement, stderr excerpt and package hint. The raw results stay in
  `runs/<stamp>/run.json`, so `vmctl.py report` re-applies changed classifier rules without a new run (the
  default is the newest run directory, which may be a partial one: pass `--run STAMP` for the full run). The
  report is named after the run's date. Skip decisions are not re-applied: they decided what ran.
  Host paths and the host user name are scrubbed from everything written.

## verify: pass 2, rooms

For every room in `labs/rooms`, on a fresh VM: `labs/test_rooms.py`'s `validate_room` and
`run_room_steps` (shared with the container test): setup.sh twice, every check fails, solve.sh, every check
passes, answer hashes match. Scripts are piped to `sudo bash -s` over SSH as `lab`. Rooms were written for
the container lab; a step that behaves differently on a real VM is reported as **DIFFERS** with the failing
step, not patched (for example room 14 uses a stand-in for systemd-resolved's stub, which a real VM runs).

## Command availability probe

**What it does.** For every command name the handbook uses (the Command Decoder's Linux cards plus the
roadmap's key commands and their wrappers such as `sudo`: 566 names at the last run), it records whether the
command is there on a fresh install of each system in `systems.json`, and which package provides it where it
is not. For each system, one after another, it:

1. downloads the system's official generic cloud image into the volume and checks it (below); a failed check
   means that system is not booted;
2. boots it on a throwaway overlay with a seed that only adds the SSH key to the image's own default user (no
   new user, no shell change);
3. sends `probe_guest.sh` over SSH and runs it through that user's own login shell (`exec "$SHELL" -il`), so
   the PATH, builtins and aliases are the ones a person gets after logging in: each name is `y`, `root` (only
   on root's PATH), `bb` (BusyBox applet), `sh` (shell builtin) or missing;
4. for the missing names only, runs the family's `probe_pkg_*.sh`: one batched query of the package index
   (apt's Contents files, `dnf repoquery --file`, apk's `cmd:` provides), then the extra repository if the
   entry names one (EPEL on Rocky, `contrib` on Debian 12). Nothing is installed, and the guest's own package
   configuration is not changed: EPEL is added for one query (`--repofrompath`), and `contrib` is read through a
   temporary apt configuration (a sources list naming the configured Debian archives and suites with that
   component only, its own lists directory, no package cache) that is deleted afterwards;
5. powers the VM off and deletes its overlay.

No handbook command runs, in the VM or on the host.

```bash
python3 labs/vm/vmctl.py probe --fetch-only [--systems ID,ID]   # download + check the images only, boot nothing
python3 labs/vm/vmctl.py probe [--systems ID,ID]                # the whole probe (all systems: about 5 minutes)
python3 labs/vm/vmctl.py probe --check                          # no Docker, no VM: names without a result
```

**Where the outputs go.**

| Output | What it holds |
|---|---|
| `availability.tsv` (repository root, committed) | one `#system` line per system (label, image, sha256, check method, probe date, login shell, install command), then one row per name with one status code per system. Codes are listed in the file's header |
| `reports/availability/availability-YYYY-MM-DD.md` (committed) | totals per system (a `name clash` column counts the `clash:` cells), a "Name clashes" section listing each `clash:` cell with its override's reason, the names that are not on every system grouped by module, every override applied with its reason, and the run's time |
| `labs/vm/runs/probe-STAMP/<id>/` (git-ignored) | the scrubbed raw answers (`presence.txt`, `packages.txt`) and the serial console |
| `availability_overrides.tsv` (repository root, hand-kept) | corrections applied to the columns a run probes (a column kept from an earlier run keeps the effects it had then): `other` (another family's tool), `vendor` (from its vendor's repository), `-` (not packaged: the only package answer is an unrelated program, as `smem` on Alpine, where only cfitsio answers), a checked `pkg:NAME`, `extra:REPO:NAME` (the right package is in the system's extra repository), or `clash:HOW` (see below). `vendor`, `-`, `pkg:` and `extra:` change only a cell the probe found absent (`-`, `pkg:`, `extra:`), never `y`, `root`, `bb`, `sh`, `bash` or `?`. An `extra:` row names one system, never `*`, and REPO must be that system's own `extra_repo` id in `systems.json`; any other row, or one for a system without an extra repository, stops the probe before anything boots. An override can never turn a missing command into a present one |

**Name clashes (`clash:HOW`).** A program is there under the name, but it is a different tool from the one the
handbook means: on Rocky 9, `/usr/sbin/packer` is a link to cracklib's `cracklib-packer` (package
`cracklib-dicts`), not HashiCorp Packer. The cell keeps the fact that something answers to the name and says
how to get the intended tool: `HOW` is `vendor`, `-`, `pkg:NAME` or `extra:REPO:NAME`, as for a missing name
(the row for `packer` on `rocky-9` is `clash:vendor`). It is set only by an override, and it is the one override allowed on a
present cell: only on `y`, `root` or `bb` (never `sh`, `bash`, `?` or a missing cell), on one system (never
`*`), with a reason that names the program really there; a `clash:extra:REPO:NAME` uses that system's own
`extra_repo` id. No other override changes a `clash:` cell. A `clash:` cell is never universal and is never
turned into `bash`, and the report counts and lists it separately from the present names.

A run with `--systems` rewrites only those columns; the others keep their cells and their `#system` line. A
system that has never been probed has `?` in its `#system` line and in its whole column. A system that fails
(bad image check, no SSH, wrong `/etc/os-release`, a failed query) is listed as not probed with the reason,
and its column is left as it was. A status is never written from memory.

**Where the site shows it.** `avail_site.py` reads `availability.tsv`, `systems.json` (enable commands) and
the `clash:` reasons in `availability_overrides.tsv` at build time and ships one compact copy in the page. The
page script draws, from that copy only: on each Linux Command Decoder card, one line per name that is not
fine everywhere (or "On every system checked ✓"), with "Show all N systems" opening a table of every system's
status or exact install command; on each "Decode the commands used here" box, a count of its cards that need
installing first or are not on every system; and on each roadmap key command (the map panel and focus mode's
end card), an `install first` or `not on every system` badge. The badge opens the command's card, or, for a
wrapper such as `sudo` or a word with no card (`pvesm`), a small popover with the same line and table. The
systems, their order and labels come from the TSV header, so a new probe run changes the site on the next
build with no code change. Design: `docs/superpowers/specs/2026-11-27-availability-site-design.md`.

**Image checks** (the strongest each publisher offers; the method is recorded in `availability.tsv` and the
report):

| Kind | What is checked | Used by |
|---|---|---|
| `gpg-detached` | the checksum file's detached signature, against a keyring in the runner image, then the image's checksum | Ubuntu (Ubuntu's cloud-image keyring), Rocky |
| `gpg-clearsign` | the clear-signed checksum file; only the signed text is read | Fedora |
| `gpg-image` | a detached signature over the image itself, then the publisher's checksum file | Alpine |
| `https-sums` | a checksum file fetched over HTTPS from the publisher's own domain, without following a redirect (no signature is published) | Debian |

**The probe VM is online.** Unlike `verify`, the runner container is on the default bridge and the guest
uses QEMU user networking without `restrict=on`, because the package pass has to download the package index.
That is acceptable because no handbook command runs in a probe VM. The container keeps every other
restriction (`--cap-drop ALL`, read-only, no published ports, 3 GB of memory, one VM at a time).

**Adding a system** is one entry in `systems.json` (and a key in the `Dockerfile` if its publisher signs
with a key the runner image does not have yet):

| Field | Meaning |
|---|---|
| `id`, `label` | the column name and the name shown to readers |
| `os_release` | `{"ID": ..., "VERSION_ID": ...}`: the guest's `/etc/os-release` must match both, or the system is refused |
| `family` | `apt`, `dnf` or `apk` (the package script to use) |
| `image_url`, `image_name` | the official cloud image (pin a dated release directory, not a moving `latest`) |
| `check` | `kind` (above), `sums_url`, `sig_url`, `keyring`, `algo` |
| `user`, `seed` | the image's default login user; `cloud-init` or `tiny-cloud` |
| `install` | the install command shown to readers, with `{pkg}` |
| `extra_repo` | `null`, or `{"id", "enable"}` for an extra repository the package pass also asks; `enable` is the command a reader runs to turn it on. For `dnf` the id names a repository the script knows (`epel`); for `apt` it names an archive component that a fresh install leaves off (`contrib` on Debian 12, whose cloud image has a deb822 `/etc/apt/sources.list.d/debian.sources` with `Components: main`) |
| `source` | the publisher page the check method was taken from |

Then run `probe --fetch-only --systems ID` (the check must say `ok`), then `probe --systems ID`, then read
the new column. Overrides written for one system do not carry over to another, even to the next release of
the same distribution: a trial run of Ubuntu 26.04 needed its own rows in `availability_overrides.tsv` for the
`psql` shim, the `update-alternatives` names and the vendor tools (each `pkg:` row checked in a throwaway VM
from package metadata). A new family (zypper, pacman) needs its own `probe_pkg_*.sh`, and a new extra
repository needs a `case` branch in `probe_pkg_dnf.sh` (only `epel` is known). An apt component needs no
code: `probe_pkg_apt.sh` asks any component of the configured archives, and stops with an error when no
archive offers a Contents file for it.

Removing a system is deleting its entry: the next run drops its column and `#system` line from
`availability.tsv`. Its rows in `availability_overrides.tsv` must be removed by hand: the probe silently skips a
row for an unknown system, and only `tests/test_probe.py` (committed overrides) reports it. The exception is
an `extra:` or `clash:extra:` row for a removed system: it now stops the probe with "is not in systems.json";
other rows are skipped.

**Known limits.**

- apt's file index (Contents) lists only the real file, so a command made by `update-alternatives` (for
  example `nc`, `php`, `java` on Debian) is not found by the query. The ones found so far are fixed with
  checked `pkg:` overrides; others may remain among the `-` cells.
- A name clash is only found by a person: the probe sees that something answers to the name, not which
  program it is. Each `clash:` row is checked by hand (for `packer` on Rocky 9, `rpm -qf /usr/sbin/packer` in a
  throwaway VM of the fresh image).
- On Rocky, EPEL is queried; CRB (disabled by default) is not, so a package only in CRB shows as `-`.
- On Debian 12, `contrib` is queried; `non-free` and `non-free-firmware` are not. A name with a package in
  the default archive keeps that answer even when `contrib` also has one: `zfs` and `zpool` resolve to
  `zfs-fuse` (ZFS on FUSE 0.7.0, in `main`), so two checked `extra:contrib:zfsutils-linux` overrides point
  them at OpenZFS, as Debian's own ZFS guide does. A reader has to enable `contrib` first (the `enable`
  command in `systems.json`).
- Alpine packages built with `!tracedeps` have no `cmd:` provides, so their commands show as `-`.
- Hand-evidenced `pkg:`, `extra:` and `clash:` overrides are re-applied on every run that probes their system,
  without checking that the package still exists or that the program there is still the other one. So are
  `-` and `vendor` rows, and that matters because they would hide a real package that appears later: a
  future `pkg:smem` on Alpine would still show as `-`.
- Changing `availability_overrides.tsv` changes nothing until the affected systems are probed again
  (`probe --systems ID,ID`): a run applies the file only to the columns it probes, and a kept column keeps
  the effects it had. A partial run's report lists only the overrides applied in that run; a full run lists
  them all.
- `bash` (a bash builtin, missing on a non-bash system) is derived only from a name that is `sh` on every
  probed bash system: Rocky's `which` is an exported shell function there, a program elsewhere.

## Works-everywhere alternatives: the offline proof

`availability_alt.tsv` (hand-written) gives, for each word that is not on every system, one command that should
work on all of them, or `-` with a reason. The alternatives pass proves each one by running it in every system's
throwaway VM. Design: `docs/superpowers/specs/2026-11-29-availability-alternatives-design.md`.

```bash
python3 labs/vm/vmctl.py probe --alts [--systems ID,ID]   # the alternatives pass only
python3 labs/vm/vmctl.py probe [--systems ID,ID]          # a full probe runs it too, after the package pass
python3 labs/vm/vmctl.py probe --notes-reviewed           # no VM, no container: see "Notes are tied to the data"
```

Run time measured for the alternatives pass on all five systems: 5 min 40 s for the first run (three of the
images had to be downloaded and checked again), and 1 min 26 s for a second run with every image already cached.

For each system, one after another:

1. the image is checked as for the probe (a failed check boots nothing);
2. it boots on its **own offline boot** (QEMU `restrict=on`), never the package pass's online one, with the same
   seed (the SSH key for the default user, nothing else);
3. `probe_alt_guest.sh` and the commands (each alternative with its `values` substituted, one per line, as a file:
   never in a command line) are copied in, and the script runs with root rights through the default user's
   `sudo -n` (`doas -n` where there is no sudo);
4. the script creates a user `probealt` with a home and the default user's login shell (`useradd -m`, or
   BusyBox `adduser -D`) and checks it: `sudo -n true` and `doas -n true` must both fail for it, and its login
   environment must start in its home and print nothing. A control `true`, run exactly like the commands
   before and after them, must exit 0 with nothing on stdout. Otherwise the system is not proven;
5. each command runs in its own login shell of that user (`su -l -c COMMAND probealt`: its login PATH and
   profile, its home as the working directory), stdin `/dev/null`, at most 10 s (`timeout -s KILL` where the
   guest has it, otherwise a watchdog). Every process of the user is killed after each command (its systemd
   user manager excepted). `ok` = exit 0 and at least one byte on stdout; anything else is `fail` with the exit
   status and the first line of stderr (control characters removed); past 10 s it is `fail` with `timeout`;
6. the VM is powered off and its overlay deleted.

| Output | What it holds |
|---|---|
| `availability_alt_proof.tsv` (repository root, committed) | one `#system` line per system (id, date of its proof, image sha256; `?` when never proven), then one row per alternative: name, the exact command that ran, `ok` / `fail` / `?` per system. Written atomically |
| `reports/availability/alternatives-YYYY-MM-DD.md` (committed) | the systems proven, totals per system, every `fail` with its exit status and first stderr line, the systems that could not be proven and why, each system's unprivileged user (groups, login shell, login PATH) |
| `labs/vm/runs/alts-STAMP/<id>/` (or `probe-STAMP/alts/<id>/` in a full run; git-ignored) | the scrubbed raw answers (`alternatives.txt`) and the serial console |

A system that cannot be fetched, booted or reached offline, or whose unprivileged user is not unprivileged, is
`?` in every row of its column, and the report says why; the other systems still run. With `--systems`, a system
not selected keeps its `#system` line, and keeps its status in a row only when that row's command is unchanged
(otherwise `?`): a proof of another command line does not count. The site shows an alternative only when it is
`ok` on every system. A failing row is not changed by the pass: the report lists it for its author.

**Where the site shows it.** `avail_site.py` reads `availability_alt.tsv` and `availability_alt_proof.tsv` at
build time and ships each word's row in the same compact copy as part 2. Under the word's availability line, on
its Command Decoder card and in the key-command popover, the page writes "Works everywhere: `alternative` (note)"
or, for a `-` row, "No single command works everywhere: note". An alternative is shipped only when the proof file
proves every system of `availability.tsv`, says `ok` for each, and its command is exactly the alternative with
its values filled in; otherwise the word gets no line at all. The reader sees the alternative as written, with
its placeholders in capitals.

**Notes are tied to the data they describe.** A note in `availability_alt.tsv` often repeats a fact from
`availability.tsv`, such as "Only Alpine lacks it" or a package name. A probe run rewrites `availability.tsv`, so
a note can become false while its own row still parses and its alternative is still proven. Two tests in
`tests/test_alt.py` catch this:

- every word that decides a "not on every system" key-command badge must have a row, and every row must still be
  for such a word (a word now found on every system leaves a stale row, which fails the test);
- `availability_alt_reviewed.tsv` (repository root, committed) records, for each word of `availability_alt.tsv`
  and for every probed word that a note names (the `ss` note names `netstat`, the `curl` note names `wget`), its
  cells in `availability.tsv` as they were when the notes were last checked. A word counts as named when it has a
  row in `availability.tsv` and is not the row's own word; there is no stop-word list, so a common word such as
  `install` is watched too, which only costs a re-read. The test compares the file with the current cells and,
  when they differ, names each word whose cells changed and, for a named word, the rows whose notes name it.

When that test fails after a probe run: for each word it names, read the note in `availability_alt.tsv` against
the word's new cells (for a named word, the notes of the rows it lists) and correct the note if it is no longer
true. Then record the new cells as reviewed:

```bash
python3 labs/vm/vmctl.py probe --notes-reviewed     # rewrites availability_alt_reviewed.tsv; no VM, no container
```

Editing a note does not need a new proof, because the proof covers only the alternative and its values.

**The module lines repeat the note.** Since part 4, a module section that runs one of 13 of these words shows
the word's alternative and its note in the text, as one line after the code block and its explanation: a bold
lead-in that names the command, "On any system:", the alternative as inline code, and the note in round
brackets. A section that gets no line has a row in `availability_alt_exceptions.tsv` (repository root) with the
reason. `avail_content.py` (repository root) finds the places and guards them, and `tests/test_avail_content.py`
runs the guard in the Docker gate. Design: `docs/superpowers/specs/2026-12-01-availability-content-pass-design.md`.

- **When a note or an alternative changes in `availability_alt.tsv`,** the guard fails for every module line
  that still carries the old text. The old note is a unique string (the 13 notes all differ), so replace it
  with the new note across the module files. For a changed alternative, replace the command in those lines
  too, and keep any value a line has filled in for a capital placeholder. Then run the check:

  ```bash
  python3 avail_content.py --check     # prints each finding; exit 1 when there are any. No VM, no container
  ```

- **When a new section runs one of the words,** the guard fails until that place has a line or a row in the
  exceptions file. `python3 avail_content.py --todo` lists such places, with the line to add and the line
  number it goes after; `python3 avail_content.py` prints every place with the module, heading and word ready
  to copy into an exception row.

## Cleanup

Every VM's overlay is deleted when the VM stops; the run directory and the runner container are removed at
the end, on errors and on Ctrl-C/SIGTERM (try/finally, signal handlers). A container left by a `kill -9` is
removed by the next run. `clean` removes the volume (only if it carries `devops-handbook.vm=1`) and the image
(only if it carries `devops-handbook.project=vm`); old untagged builds and the build cache are removed by the
janitor (`docker/janitor/janitor.py` recognises `RUN : devops-handbook-vm`). Nothing else is selected:
no prune, no other container, image, volume or network.
