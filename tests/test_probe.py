"""Command availability probe (labs/vm/probelib.py): which command names are probed. Pure tests: no Docker,
no VM, no network, nothing from the handbook is executed."""
import contextlib
import importlib.util
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "labs" / "vm"))
import probelib as P  # noqa: E402


def vmctl():
    spec = importlib.util.spec_from_file_location("vmctl", ROOT / "labs" / "vm" / "vmctl.py")
    X = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(X)                  # constants and functions only: nothing starts on import
    return X


class ProbeList(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pl = P.probe_list(str(ROOT))

    def test_card_names_and_key_command_words(self):
        names = set(self.pl["names"])
        for n in ("lsb_release", "hostnamectl", "ss", "df", "docker", "kubectl"):
            self.assertIn(n, names)
        self.assertEqual(self.pl["names"], sorted(names))          # sorted, no duplicates

    def test_wrappers_are_probed(self):
        self.assertIn("sudo", self.pl["names"])                    # 94 key commands start with sudo
        self.assertEqual(P.wrappers_used("sudo -u postgres psql -c 'select 1'"), ["sudo"])
        self.assertEqual(P.wrappers_used("FOO=1 timeout 5 curl -s x | sudo tee f"), ["timeout", "sudo"])
        self.assertEqual(P.wrappers_used("df -h"), [])
        self.assertEqual(P.wrappers_used("timeout 5 sudo ss -ltnp"), ["timeout", "sudo"])
        self.assertEqual(P.wrappers_used("watch -n 1 sudo ss -s"), ["watch", "sudo"])
        self.assertEqual(P.wrappers_used("if true; then sudo x; fi"), ["sudo"])
        self.assertEqual(P.wrappers_used("docker exec web ls"), [])   # a subcommand named like a wrapper

    def test_windows_and_macos_cards_are_excluded(self):
        names = set(self.pl["names"])
        for n in ("ipconfig", "netsh", "diskutil", "get-process"):
            self.assertNotIn(n, names)
        self.assertNotIn("log", names)                             # macOS "log show" key command
        skipped = {w for w, _ in self.pl["skipped"]}
        for w in ("Get-Service", "Get-NetTCPConnection", "Sort-Object", "Where-Object"):
            self.assertNotIn(w, skipped)                           # they belong to the excluded cards
        self.assertTrue(self.pl["excluded_cards"])
        self.assertEqual(self.pl["excluded_cards"], sorted(self.pl["excluded_cards"]))

    def test_only_plain_names(self):
        for n in self.pl["names"]:
            self.assertRegex(n, P.PLAIN_NAME)
        for word, reason in self.pl["skipped"]:
            self.assertIsNone(P.PLAIN_NAME.match(word), word)
            self.assertEqual(reason, "not a plain name")
            self.assertFalse(word.startswith("-"), word)           # an option is not a command
        self.assertEqual(P.split_plain(["ss", "/var/ossec/bin/agent_control", "Get-Process", "g++", "ss"]),
                         (["g++", "ss"], ["/var/ossec/bin/agent_control", "Get-Process"]))
        self.assertTrue(P.PLAIN_NAME.match("g++") and P.PLAIN_NAME.match("ld.so"))
        self.assertFalse(P.PLAIN_NAME.match("Get-Process") or P.PLAIN_NAME.match("/usr/bin/x") or P.PLAIN_NAME.match("!"))


class GuestScript(unittest.TestCase):
    def run_script(self, names, path=None, shell="sh", root_path=None):
        env = dict(os.environ, **({"PATH": path} if path else {}), **({"PROBE_ROOT_PATH": root_path} if root_path else {}))
        p = subprocess.run([shell, str(P.GUEST_SCRIPT)], input="\n".join(names) + "\n",
                           capture_output=True, text=True, env=env, timeout=30)
        self.assertEqual(p.returncode, 0, p.stderr)
        return P.parse_presence(p.stdout)

    def test_syntax_is_posix(self):
        self.assertEqual(subprocess.run(["sh", "-n", str(P.GUEST_SCRIPT)]).returncode, 0)
        src = P.GUEST_SCRIPT.read_text()
        for bashism in ("[[", "local ", "function ", "<<<", "${!", "declare "):
            self.assertNotIn(bashism, src)

    def test_program_builtin_and_missing(self):
        facts, pres = self.run_script(["sh", "cd", "no-such-command-zz9"])
        self.assertEqual(pres, {"sh": "y", "cd": "sh", "no-such-command-zz9": "missing"})
        self.assertTrue(facts["shell"] and facts["path"])

    def test_busybox_link_chain_and_plain_link(self):
        with tempfile.TemporaryDirectory() as d:
            real = shutil.which("true")
            shutil.copy(real, f"{d}/busybox")                      # a real file named busybox (a stand-in)
            os.symlink(f"{d}/busybox", f"{d}/hop"); os.symlink(f"{d}/hop", f"{d}/wget")   # two-step chain
            os.symlink(real, f"{d}/othertool")
            _, pres = self.run_script(["wget", "othertool"], path=f"{d}:/usr/bin:/bin")
        self.assertEqual(pres, {"wget": "bb", "othertool": "y"})

    def test_root_only_path(self):
        with tempfile.TemporaryDirectory() as d:
            shutil.copy(shutil.which("true"), f"{d}/fdisk-zz9")
            _, pres = self.run_script(["fdisk-zz9", "sh"], path="/usr/bin:/bin", root_path=d)
        self.assertEqual(pres, {"fdisk-zz9": "root", "sh": "y"})

    def test_alias_output_counts_as_shell(self):
        self.assertEqual(P.parse_presence("S\tshell\tbash\nP\twhich\tsh\nnoise line\nP\tbad\n")[1], {"which": "sh"})

    def test_names_with_plus_and_dot(self):
        _, pres = self.run_script(["g++-no-such", "ld.so-no-such"])
        self.assertEqual(set(pres.values()), {"missing"})

    def test_literal_plus_and_dot_and_slash(self):
        with tempfile.TemporaryDirectory() as d:
            shutil.copy(shutil.which("true"), f"{d}/g++x")
            shutil.copy(shutil.which("true"), f"{d}/gax")              # decoy: a regex or glob "g.x"/"g?x" finds it
            slash = shutil.which("true")                               # command -v resolves a path: still missing
            _, pres = self.run_script(["g++x", "g.x", slash], path=f"{d}:/usr/bin:/bin")
        self.assertEqual(pres, {"g++x": "y", "g.x": "missing", slash: "missing"})

    def run_sourced(self, setup, names, path=None):
        """Run the script sourced by `sh -c` after `setup` (aliases, functions), as a login profile would."""
        env = dict(os.environ, **({"PATH": path} if path else {}))
        p = subprocess.run(["sh", "-c", setup + '; . "$1"', "sh", str(P.GUEST_SCRIPT)],
                           input="\n".join(names) + "\n", capture_output=True, text=True, env=env, timeout=30)
        self.assertEqual(p.returncode, 0, p.stderr)
        return P.parse_presence(p.stdout)[1]

    def test_alias_without_program_and_function_are_shell(self):
        self.assertEqual(self.run_sourced('alias zz9x="true -x"; zz9f() { :; }', ["zz9x", "zz9f"]),
                         {"zz9x": "sh", "zz9f": "sh"})

    def test_alias_for_a_real_program_is_classified_as_the_program(self):
        with tempfile.TemporaryDirectory() as d:
            shutil.copy(shutil.which("true"), f"{d}/zz9prog")
            shutil.copy(shutil.which("true"), f"{d}/busybox")
            os.symlink(f"{d}/busybox", f"{d}/zz9bb")
            pres = self.run_sourced('alias zz9prog="zz9prog -v"; alias zz9bb="zz9bb -v"', ["zz9prog", "zz9bb"],
                                    path=f"{d}:/usr/bin:/bin")
        self.assertEqual(pres, {"zz9prog": "y", "zz9bb": "bb"})

    @unittest.skipUnless(shutil.which("bash"), "bash not installed here")
    def test_interactive_login_bash_reports_profile_alias(self):
        with tempfile.TemporaryDirectory() as home:
            with open(f"{home}/.bash_profile", "w") as f:
                f.write("alias zz9x='true'\n")
            p = subprocess.run(["bash", "-il", str(P.GUEST_SCRIPT)], input="zz9x\n", capture_output=True,
                               text=True, env=dict(os.environ, HOME=home), timeout=30)
        # stderr is not checked: interactive bash without a terminal warns about job control there
        self.assertEqual(p.returncode, 0)
        self.assertEqual(P.parse_presence(p.stdout)[1], {"zz9x": "sh"})

    def test_shell_fact_falls_back_to_SHELL_then_unknown(self):
        sh = shutil.which("sh")
        with tempfile.TemporaryDirectory() as d:                       # an empty PATH dir: no readlink, no sed
            for shell_var, want in (("/opt/zz9/zz9shell", "zz9shell"), ("", "unknown")):
                p = subprocess.run([sh, str(P.GUEST_SCRIPT)], input="", capture_output=True, text=True,
                                   env=dict(os.environ, PATH=d, SHELL=shell_var), timeout=30)
                self.assertEqual(p.returncode, 0, p.stderr)
                self.assertEqual(P.parse_presence(p.stdout)[0]["shell"], want)

    @unittest.skipUnless(shutil.which("busybox"), "busybox not installed here")
    def test_runs_under_busybox_ash(self):
        p = subprocess.run(["busybox", "ash", str(P.GUEST_SCRIPT)], input="cd\n", capture_output=True, text=True,
                           timeout=30)
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertEqual(P.parse_presence(p.stdout)[1], {"cd": "sh"})


class Status(unittest.TestCase):
    def test_resolve(self):
        self.assertEqual(P.resolve("y", [], "ss"), "y")
        self.assertEqual(P.resolve("missing", [("default", "lsb-release")], "lsb_release"), "pkg:lsb-release")
        self.assertEqual(P.resolve("missing", [("epel", "htop")], "htop"), "extra:epel:htop")
        self.assertEqual(P.resolve("missing", [("epel", "x"), ("default", "y")], "x"), "pkg:y")   # default repo wins
        self.assertEqual(P.resolve("missing", [], "nope"), "-")

    def test_pick_package(self):
        self.assertEqual(P.pick_package("dig", ["bind9-dnsutils", "dig", "knot-dnsutils"]), "dig")
        self.assertEqual(P.pick_package("nc", ["netcat-traditional", "ncat", "netcat-openbsd"]), "ncat")
        self.assertEqual(P.pick_package("x", ["bb", "aa"]), "aa")

    def test_derive_bash(self):
        t = {"shopt": {"deb": "sh", "alp": "-"}, "htop": {"deb": "pkg:htop", "alp": "pkg:htop"},
             "time": {"deb": "sh", "alp": "bb"}}
        P.derive_bash(t, {"deb": "bash", "alp": "ash"})
        self.assertEqual(t["shopt"], {"deb": "sh", "alp": "bash"})
        self.assertEqual(t["htop"]["alp"], "pkg:htop")             # not a builtin anywhere: untouched
        self.assertEqual(t["time"]["alp"], "bb")                    # present: untouched

    def test_overrides(self):
        t = {"kubectl": {"a": "-", "b": "y"}, "apt": {"a": "y", "b": "pkg:apt"}, "docker": {"a": "pkg:podman-docker", "b": "?"}}
        ov = P.parse_overrides("# c\nkubectl\t*\tvendor\tinstalled from the Kubernetes repository\n"
                               "apt\tb\tother\tDebian-family package manager\n"
                               "docker\t*\tvendor\tinstalled from Docker's repository\n")
        applied = P.apply_overrides(t, ov)
        self.assertEqual(t["kubectl"], {"a": "vendor", "b": "y"})   # never overrides a present command
        self.assertEqual(t["apt"], {"a": "y", "b": "other"})
        self.assertEqual(t["docker"], {"a": "vendor", "b": "?"})    # never overrides an unprobed cell
        self.assertEqual(len(applied), 3)
        with self.assertRaises(ValueError):
            P.parse_overrides("x\t*\ty\tcannot claim presence\n")
        with self.assertRaises(ValueError):
            P.parse_overrides("x\t*\tvendor\t" + "r" * 111 + "\n")

    def test_universal(self):
        self.assertTrue(P.is_universal({"a": "y", "b": "bb", "c": "sh"}))
        for s in ("root", "pkg:x", "-", "vendor", "other", "bash", "?"):
            self.assertFalse(P.is_universal({"a": "y", "b": s}))

    def test_tsv_round_trip_and_validation(self):
        systems = [{"id": "debian-12", "label": "Debian 12", "image": "d.qcow2", "sha256": "a" * 64,
                    "check": "https-sums", "date": "2026-11-20", "shell": "bash", "install": "sudo apt install {pkg}"}]
        table = {"ss": {"debian-12": "y"}, "g++": {"debian-12": "pkg:g++"}}
        text = P.render_tsv(systems, table)
        self.assertEqual(P.parse_tsv(text), (systems, table))
        self.assertLess(text.index("\ng++\t"), text.index("\nss\t"))            # rows sorted by name
        with self.assertRaises(ValueError):
            P.parse_tsv(text.replace("\tpkg:g++", "\tinstalled"))                # not a status code

    def test_merge_keeps_unprobed_columns(self):
        old = {"ss": {"a": "y", "b": "y"}}
        new = {"ss": {"a": "root"}, "new": {"a": "y"}}
        got = P.merge_columns(old, new, probed_ids=["a"], all_ids=["a", "b"], names=["new", "ss"])
        self.assertEqual(got, {"new": {"a": "y", "b": "?"}, "ss": {"a": "root", "b": "y"}})

    def test_write_atomic_leaves_no_partial_file(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "availability.tsv"
            p.write_text("old")
            P.write_atomic(p, "new")
            self.assertEqual(p.read_text(), "new")
            self.assertEqual([f.name for f in Path(d).iterdir()], ["availability.tsv"])


class StatusRulings(unittest.TestCase):
    """The rulings recorded for Task 3 that the plan's tests above do not pin down."""

    def test_applied_overrides_name_concrete_cells(self):          # ruling 1
        t = {"kubectl": {"a": "-", "b": "y", "c": "extra:epel:kubectl"}}
        ov = P.parse_overrides("kubectl\t*\tvendor\tfrom the Kubernetes repository\n")
        applied = P.apply_overrides(t, ov)
        self.assertEqual(applied, [
            {"name": "kubectl", "system": "a", "status": "vendor", "reason": "from the Kubernetes repository"},
            {"name": "kubectl", "system": "c", "status": "vendor", "reason": "from the Kubernetes repository"}])

    def test_which_cells_each_override_may_change(self):           # ruling 2
        cells = ("y", "root", "bb", "sh", "?", "bash", "-", "pkg:a", "extra:epel:a", "vendor", "other",
                 "clash:vendor", "clash:-", "clash:pkg:a")
        allowed = {"vendor": {"-", "pkg:a", "extra:epel:a"}, "pkg:z": {"-", "pkg:a", "extra:epel:a"},
                   "-": {"-", "pkg:a", "extra:epel:a"},
                   "other": {"bash", "-", "pkg:a", "extra:epel:a", "vendor", "other"},
                   "clash:vendor": {"y", "root", "bb"}, "clash:pkg:z": {"y", "root", "bb"},
                   "clash:-": {"y", "root", "bb"}}                # owner decisions, 21 Nov: the one present-cell row
        for status, ok in allowed.items():
            t = {"n": {f"s{i}": c for i, c in enumerate(cells)}}
            rows = (f"n\t*\t{status}\twhy\n" if not status.startswith("clash:") else   # clash: never with *
                    "".join(f"n\ts{i}\t{status}\twhy\n" for i in range(len(cells))))
            applied = P.apply_overrides(t, P.parse_overrides(rows))
            changed = {cells[int(a["system"][1:])] for a in applied}
            self.assertEqual(changed, ok, status)
            for i, c in enumerate(cells):
                self.assertEqual(t["n"][f"s{i}"], status if c in ok else c, (status, c))

    def test_override_for_unknown_name_or_system_is_not_applied(self):
        t = {"n": {"a": "-"}}
        self.assertEqual(P.apply_overrides(t, P.parse_overrides("m\t*\tvendor\twhy\nn\tzz\tvendor\twhy\n")), [])
        self.assertEqual(t, {"n": {"a": "-"}})

    def test_parse_overrides_rejects_bad_rows_naming_the_line(self):   # ruling 3
        good = "# comment\n\nkubectl\t*\tvendor\twhy\n"
        self.assertEqual(P.parse_overrides(good + "x\ta\tpkg:x-y.z\twhy\n")[1],
                         {"name": "x", "system": "a", "status": "pkg:x-y.z", "reason": "why"})
        self.assertEqual(len(P.parse_overrides(good + "x\t*\tvendor\t" + "r" * 110 + "\n")), 2)
        for bad in ("x\t*\ty\twhy", "x\t*\tbash\twhy", "x\t*\textra:epel:x\twhy", "x\t*\tpkg:\twhy",
                    "x\t*\tvendor\t", "x\t*\tvendor\t   ", "x\t*\tvendor", "x\t*\tvendor\twhy\textra",
                    "x\t*\tvendor\t" + "r" * 111):
            with self.assertRaisesRegex(ValueError, r"\bline 4\b", msg=repr(bad)):
                P.parse_overrides(good + bad + "\n")

    def test_dash_override_is_applied_over_a_package_answer(self):   # owner decisions, 21 Nov
        t = {"smem": {"alp": "pkg:cfitsio", "deb": "pkg:smem"}}
        applied = P.apply_overrides(t, P.parse_overrides("smem\talp\t-\tcfitsio is an unrelated library\n"))
        self.assertEqual(t["smem"], {"alp": "-", "deb": "pkg:smem"})
        self.assertEqual(applied, [{"name": "smem", "system": "alp", "status": "-",
                                    "reason": "cfitsio is an unrelated library"}])

    def test_dash_override_never_touches_a_present_or_builtin_cell(self):
        for cell in ("y", "root", "bb", "sh", "bash", "?"):
            t = {"n": {"a": cell}}
            for system in ("a", "*"):
                self.assertEqual(P.apply_overrides(t, P.parse_overrides(f"n\t{system}\t-\twhy\n")), [], cell)
                self.assertEqual(t["n"]["a"], cell)

    def test_extra_override_is_refused_for_every_system(self):
        with self.assertRaisesRegex(ValueError, r"line 2\b.*single system"):
            P.parse_overrides("# c\nzfs\t*\textra:contrib:zfsutils-linux\twhy\n",
                              extra_repos={"deb": "contrib"})

    def test_extra_override_must_name_the_systems_own_repo(self):
        repos = {"deb": "contrib", "rocky": "epel", "fed": None}
        for row, why in (("zfs\tdeb\textra:epel:zfsutils-linux\twhy", r"line 2\b.*epel.*deb.*contrib"),
                         ("zfs\tfed\textra:epel:zfs\twhy", r"line 2\b.*fed.*no extra repository"),
                         ("zfs\tzz\textra:epel:zfs\twhy", r"line 2\b.*zz.*no extra repository")):
            with self.assertRaisesRegex(ValueError, why, msg=row):
                P.parse_overrides("# c\n" + row + "\n", extra_repos=repos)
        with self.assertRaisesRegex(ValueError, r"line 1\b.*systems"):   # no silent pass without the systems
            P.parse_overrides("zfs\tdeb\textra:contrib:zfsutils-linux\twhy\n")

    def test_extra_override_for_the_systems_own_repo_is_applied_where_absent(self):
        ov = P.parse_overrides("zfs\tdeb\textra:contrib:zfsutils-linux\tzfs-fuse is ZFS on FUSE\n",
                               extra_repos={"deb": "contrib", "rocky": "epel"})
        self.assertEqual(ov, [{"name": "zfs", "system": "deb", "status": "extra:contrib:zfsutils-linux",
                               "reason": "zfs-fuse is ZFS on FUSE"}])
        for cell, want in (("pkg:zfs-fuse", "extra:contrib:zfsutils-linux"), ("-", "extra:contrib:zfsutils-linux"),
                           ("y", "y"), ("root", "root"), ("bb", "bb"), ("sh", "sh"), ("bash", "bash"), ("?", "?")):
            t = {"zfs": {"deb": cell}}
            P.apply_overrides(t, ov)
            self.assertEqual(t["zfs"]["deb"], want, cell)

    def test_vmctl_checks_extra_overrides_against_systems_json(self):
        X = vmctl()
        systems = [{"id": "deb", "extra_repo": {"id": "contrib", "enable": "x"}}, {"id": "alp", "extra_repo": None}]
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "availability_overrides.tsv"
            path.write_text("zfs\tdeb\textra:contrib:zfsutils-linux\twhy\n", encoding="utf-8")
            self.assertEqual(X.read_overrides(systems, path)[0]["status"], "extra:contrib:zfsutils-linux")
            path.write_text("zfs\talp\textra:contrib:zfsutils-linux\twhy\n", encoding="utf-8")
            with self.assertRaisesRegex(X.Abort, "alp.*no extra repository"):
                X.read_overrides(systems, path)

    def test_tsv_layout(self):                                      # ruling 4
        systems = [{"id": i, "label": i.upper(), "image": f"{i}.qcow2", "sha256": "b" * 64, "check": "https-sums",
                    "date": "2026-11-20", "shell": sh, "install": "x {pkg}"} for i, sh in (("deb", "bash"), ("alp", "busybox"))]
        text = P.render_tsv(systems, {"zz": {"deb": "y", "alp": "bb"}, "aa": {"deb": "-", "alp": "?"}})
        self.assertTrue(text.endswith("\n") and not text.endswith("\n\n"))
        lines = text.split("\n")[:-1]
        comments = [ln for ln in lines if ln.startswith("# ")]
        self.assertEqual(lines[:len(comments)], comments)          # comments come first
        body = lines[len(comments):]
        self.assertEqual(body, [
            "#system\tdeb\tDEB\tdeb.qcow2\t" + "b" * 64 + "\thttps-sums\t2026-11-20\tbash\tx {pkg}",
            "#system\talp\tALP\talp.qcow2\t" + "b" * 64 + "\thttps-sums\t2026-11-20\tbusybox\tx {pkg}",
            "name\tdeb\talp", "aa\t-\t?", "zz\ty\tbb"])
        head = "\n".join(comments)
        for word in ("vmctl.py probe", "availability_overrides.tsv", "pkg:NAME", "extra:REPO:NAME", "vendor", "other"):
            self.assertIn(word, head)
        got_systems, _ = P.parse_tsv(text)
        for s in got_systems:
            self.assertEqual(list(s), ["id", "label", "image", "sha256", "check", "date", "shell", "install"])

    def test_parse_tsv_rejects_wrong_cell_count_naming_the_row(self):
        systems = [{"id": "a", "label": "A", "image": "i", "sha256": "c" * 64, "check": "k", "date": "d",
                    "shell": "bash", "install": "x"}]
        text = P.render_tsv(systems, {"ss": {"a": "y"}})
        with self.assertRaisesRegex(ValueError, "ss"):
            P.parse_tsv(text.replace("ss\ty\n", "ss\ty\ty\n"))
        with self.assertRaisesRegex(ValueError, "ss"):
            P.parse_tsv(text.replace("ss\ty\n", "ss\tinstalled\n"))
        with self.assertRaises(ValueError):
            P.parse_tsv(text.replace("#system\ta\tA\t", "#system\ta\t"))   # a system line with a field missing

    def test_write_atomic_cleans_up_when_writing_fails(self):       # ruling 5
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "availability.tsv"
            p.write_text("old")
            with self.assertRaises(UnicodeEncodeError):
                P.write_atomic(p, "new \udc80")                    # a lone surrogate cannot be encoded
            self.assertEqual(p.read_text(), "old")
            self.assertEqual([f.name for f in Path(d).iterdir()], ["availability.tsv"])
            real_replace = P.os.replace
            P.os.replace = lambda *a: (_ for _ in ()).throw(OSError("disk gone"))
            try:
                with self.assertRaises(OSError):
                    P.write_atomic(p, "new")
            finally:
                P.os.replace = real_replace
            self.assertEqual(p.read_text(), "old")
            self.assertEqual([f.name for f in Path(d).iterdir()], ["availability.tsv"])

    def test_derive_bash_busybox_shell_is_not_bash(self):          # ruling 6
        t = {"shopt": {"deb": "sh", "alp": "pkg:bash", "fed": "-"}, "type": {"deb": "-", "alp": "sh", "fed": "-"}}
        P.derive_bash(t, {"deb": "bash", "alp": "busybox", "fed": "/bin/bash"})
        self.assertEqual(t["shopt"], {"deb": "sh", "alp": "bash", "fed": "bash"})   # "/bin/bash" is not "bash"
        self.assertEqual(t["type"], {"deb": "-", "alp": "sh", "fed": "-"})         # sh only where shell is not bash

    def test_resolve_picks_among_extra_packages_and_rejects_unknown_presence(self):
        self.assertEqual(P.resolve("missing", [("epel", "nc-x"), ("epel", "nc")], "nc"), "extra:epel:nc")
        self.assertEqual(P.resolve("root", [("default", "x")], "x"), "root")
        with self.assertRaises(ValueError):
            P.resolve("maybe", [], "x")

    # fix round 1
    SYS = {"id": "a", "label": "A", "image": "i", "sha256": "c" * 64, "check": "k", "date": "d",
           "shell": "bash", "install": "sudo x install {pkg}"}

    def test_render_tsv_refuses_what_parse_tsv_would_reject(self):
        for table in ({"ss": {"a": "pkg:a\tb"}}, {"ss": {"a": "installed"}}, {"ss": {"a": "y\n"}},
                      {"Get-Process": {"a": "y"}}, {"a\tb": {"a": "y"}}, {"x\ny": {"a": "y"}}, {"": {"a": "y"}}):
            with self.assertRaises(ValueError, msg=repr(table)):
                P.render_tsv([self.SYS], table)
        for key in P.SYSTEM_KEYS:
            for bad in ("x\ty", "x\ny", "x\ry"):
                with self.assertRaisesRegex(ValueError, key, msg=(key, bad)):
                    P.render_tsv([dict(self.SYS, **{key: bad})], {"ss": {"a": "y"}})
        with self.assertRaisesRegex(ValueError, "a"):
            P.render_tsv([self.SYS, dict(self.SYS, label="B")], {"ss": {"a": "y"}})   # duplicate id

    def test_round_trip_still_holds_for_a_valid_table(self):
        systems = [self.SYS, dict(self.SYS, id="alpine-3", shell="busybox", install="apk add {pkg}")]
        table = {"g++": {"a": "pkg:g++", "alpine-3": "extra:community:g++"}, "ld.so": {"a": "y", "alpine-3": "?"},
                 "shopt": {"a": "sh", "alpine-3": "bash"}, "kubectl": {"a": "vendor", "alpine-3": "-"}}
        self.assertEqual(P.parse_tsv(P.render_tsv(systems, table)), (systems, table))

    def test_round_trip_with_no_systems_or_no_names(self):
        self.assertEqual(P.parse_tsv(P.render_tsv([], {})), ([], {}))
        self.assertEqual(P.parse_tsv(P.render_tsv([], {"ss": {}})), ([], {"ss": {}}))
        self.assertEqual(P.parse_tsv(P.render_tsv([self.SYS], {})), ([self.SYS], {}))

    def test_parse_tsv_rejects_duplicate_system_ids(self):
        text = P.render_tsv([self.SYS, dict(self.SYS, id="b")], {"ss": {"a": "y", "b": "y"}})
        with self.assertRaisesRegex(ValueError, "'a'"):
            P.parse_tsv(text.replace("#system\tb\t", "#system\ta\t").replace("name\ta\tb", "name\ta\ta"))

    def test_missing_cell_renders_as_unprobed(self):
        text = P.render_tsv([self.SYS, dict(self.SYS, id="b")], {"ss": {"b": "y"}})
        self.assertIn("\nss\t?\ty\n", text)
        self.assertEqual(P.parse_tsv(text)[1], {"ss": {"a": "?", "b": "y"}})

    def test_parse_overrides_rejects_a_repeated_name_and_system(self):
        for dup in ("kubectl\t*\tother\twhy\n", "kubectl\ta\tother\twhy\n"):
            first = "kubectl\t" + dup.split("\t")[1] + "\tvendor\twhy\n"
            with self.assertRaisesRegex(ValueError, r"\bline 3\b", msg=dup):
                P.parse_overrides("# c\n" + first + dup)
        self.assertEqual(len(P.parse_overrides("kubectl\t*\tvendor\twhy\nkubectl\ta\tother\twhy\n"
                                               "kubectl\tb\tother\twhy\nhtop\t*\tvendor\twhy\n")), 4)

    def test_specific_system_override_wins_over_star(self):
        for order in ((0, 1), (1, 0)):
            rows = ["n\t*\tvendor\tfrom the vendor\n", "n\tb\tpkg:n-tools\tthe real package\n"]
            t = {"n": {"a": "-", "b": "-", "c": "pkg:x"}, "m": {"b": "-"}}
            applied = P.apply_overrides(t, P.parse_overrides("".join(rows[i] for i in order)))
            self.assertEqual(t, {"n": {"a": "vendor", "b": "pkg:n-tools", "c": "vendor"}, "m": {"b": "-"}})
            self.assertEqual(sorted((a["system"], a["status"], a["reason"]) for a in applied),
                             [("a", "vendor", "from the vendor"), ("b", "pkg:n-tools", "the real package"),
                              ("c", "vendor", "from the vendor")])
        t = {"n": {"a": "-", "b": "bash"}}                          # the specific row is not allowed: no fallback to *
        applied = P.apply_overrides(t, P.parse_overrides("n\t*\tother\twhy\nn\tb\tvendor\twhy\n"))
        self.assertEqual(t, {"n": {"a": "other", "b": "bash"}})
        self.assertEqual([a["system"] for a in applied], ["a"])

    def test_universal_needs_at_least_one_cell(self):
        self.assertFalse(P.is_universal({}))

    def test_derive_bash_leaves_a_system_without_a_shell_alone(self):
        t = {"shopt": {"deb": "sh", "alp": "-", "new": "-", "new2": "pkg:bash"}}
        P.derive_bash(t, {"deb": "bash", "alp": "busybox"})
        self.assertEqual(t["shopt"], {"deb": "sh", "alp": "bash", "new": "-", "new2": "pkg:bash"})

    def test_no_committed_cell_names_the_pg_wrapper_shim(self):      # Task 7 fix round 1
        # postgresql-client-common only links psql, pg_dump, ... to pg_wrapper, which needs a versioned client
        _, table = P.parse_tsv((ROOT / "availability.tsv").read_text(encoding="utf-8"))
        shim = sorted((n, i) for n, row in table.items() for i, c in row.items() if c == "pkg:postgresql-client-common")
        self.assertEqual(shim, [])
        for i in ("ubuntu-24.04", "debian-12"):
            self.assertEqual(table["psql"][i], "pkg:postgresql-client")
            self.assertEqual(table["pgbench"][i], "pkg:postgresql")

    # Override rows added since the last run that probed their system: availability.tsv is only ever written by
    # the probe, so they are applied by the next full run (owner decisions, Task 3), which removes them from here.
    # Until then each must be one the probe WILL apply to the committed cell, and must not be applied already.
    NOT_YET_RUN: set = set()             # none: the full run of 21 Nov (owner decisions, Task 3) applied every row

    def test_committed_overrides_are_valid_and_applied(self):         # ruling 7, now with the seeded rows
        text = (ROOT / "availability_overrides.tsv").read_text(encoding="utf-8")
        repos = {s["id"]: (s["extra_repo"] or {}).get("id") for s in vmctl().load_systems()}
        rows = P.parse_overrides(text, extra_repos=repos)           # valid statuses, reasons of <= 110 characters
        self.assertTrue(rows)
        systems, table = P.parse_tsv((ROOT / "availability.tsv").read_text(encoding="utf-8"))
        ids = [s["id"] for s in systems]
        for ov in rows:
            self.assertIn(ov["name"], table, ov)
            self.assertIn(ov["system"], ids + ["*"], ov)
            cells = [table[ov["name"]][i] for i in (ids if ov["system"] == "*" else [ov["system"]])]
            if (ov["name"], ov["system"]) in self.NOT_YET_RUN:
                self.assertNotIn(ov["status"], cells, ov)           # applied now: drop it from NOT_YET_RUN
                self.assertEqual(P.apply_overrides({ov["name"]: dict(table[ov["name"]])}, [ov])[0]["status"],
                                 ov["status"], ov)
                continue
            self.assertIn(ov["status"], cells, ov)                  # the probe applied it to the committed data
        self.assertLessEqual(self.NOT_YET_RUN, {(ov["name"], ov["system"]) for ov in rows})
        example = [ln[1:].strip() for ln in text.splitlines() if ln.startswith("#") and ln.count("\t") == 3]
        self.assertEqual(len(example), 1)                           # the commented-out example row stays
        self.assertEqual(len(P.parse_overrides(example[0] + "\n")), 1)


class NameClash(unittest.TestCase):
    """clash:HOW (owner decisions, 21 Nov): a program IS there under the name, but it is not the tool the handbook
    means; HOW is how to get the intended tool (vendor, -, pkg:NAME, extra:REPO:NAME). Set by an override only."""
    REPOS = {"rocky": "epel", "deb": "contrib", "alp": None}
    HOWS = ("vendor", "-", "pkg:packer", "extra:epel:packer")

    def test_status_codes_round_trip(self):
        systems = [header(i) for i in ("rocky", "deb")]
        for how in self.HOWS:
            self.assertTrue(P.STATUS_RE.match("clash:" + how), how)
            table = {"packer": {"rocky": "clash:" + how, "deb": "vendor"}, "ss": {"rocky": "y", "deb": "y"}}
            text = P.render_tsv(systems, table)
            self.assertIn("\npacker\tclash:" + how + "\tvendor\n", text)
            self.assertEqual(P.parse_tsv(text), (systems, table))
        self.assertIn("clash:HOW", P.TSV_HEAD)                      # the data file explains the code
        for bad in ("clash:", "clash:y", "clash:root", "clash:sh", "clash:bash", "clash:other", "clash:?",
                    "clash:clash:vendor", "clash:pkg:", "clash:extra:epel", "clash:vendor:x", "clashvendor"):
            self.assertIsNone(P.STATUS_RE.match(bad), bad)
            with self.assertRaises(ValueError, msg=bad):
                P.parse_tsv(P.render_tsv(systems, {"packer": {"rocky": "y", "deb": "y"}}).replace(
                    "\npacker\ty", "\npacker\t" + bad))

    def test_parse_overrides_accepts_every_how_on_one_system(self):
        for how in self.HOWS:
            ov = P.parse_overrides(f"# c\npacker\trocky\tclash:{how}\tcracklib's packer\n", extra_repos=self.REPOS)
            self.assertEqual(ov, [{"name": "packer", "system": "rocky", "status": "clash:" + how,
                                   "reason": "cracklib's packer"}])
        for bad in ("clash:other", "clash:y", "clash:bash", "clash:clash:-", "clash:pkg:", "clash:"):
            with self.assertRaisesRegex(ValueError, r"\bline 2\b", msg=bad):
                P.parse_overrides(f"# c\npacker\trocky\t{bad}\twhy\n", extra_repos=self.REPOS)

    def test_refused_with_star(self):
        for how in self.HOWS:
            with self.assertRaisesRegex(ValueError, r"line 2\b.*single system", msg=how):
                P.parse_overrides(f"# c\npacker\t*\tclash:{how}\twhy\n", extra_repos=self.REPOS)

    def test_clash_extra_must_name_the_systems_own_repo(self):
        for row, why in (("packer\tdeb\tclash:extra:epel:packer\twhy", r"line 2\b.*epel.*deb.*contrib"),
                         ("packer\talp\tclash:extra:epel:packer\twhy", r"line 2\b.*alp.*no extra repository"),
                         ("packer\tzz\tclash:extra:epel:packer\twhy", r"line 2\b.*zz.*no extra repository")):
            with self.assertRaisesRegex(ValueError, why, msg=row):
                P.parse_overrides("# c\n" + row + "\n", extra_repos=self.REPOS)
        with self.assertRaisesRegex(ValueError, r"line 1\b.*systems"):   # no silent pass without the systems
            P.parse_overrides("packer\trocky\tclash:extra:epel:packer\twhy\n")
        self.assertEqual(len(P.parse_overrides("packer\trocky\tclash:vendor\twhy\n")), 1)   # needs no repo

    def test_applied_on_a_present_cell(self):
        for cell in ("y", "root", "bb"):
            t = {"packer": {"rocky": cell, "deb": "y"}}
            applied = P.apply_overrides(t, P.parse_overrides("packer\trocky\tclash:vendor\tcracklib's packer\n"))
            self.assertEqual(t["packer"], {"rocky": "clash:vendor", "deb": "y"}, cell)
            self.assertEqual(applied, [{"name": "packer", "system": "rocky", "status": "clash:vendor",
                                        "reason": "cracklib's packer"}])

    def test_refused_on_a_missing_builtin_or_unprobed_cell(self):
        for cell in ("-", "pkg:packer", "extra:epel:packer", "sh", "bash", "?", "vendor", "other",
                     "clash:-", "clash:vendor"):
            t = {"packer": {"rocky": cell}}
            self.assertEqual(P.apply_overrides(t, P.parse_overrides("packer\trocky\tclash:vendor\twhy\n")), [], cell)
            self.assertEqual(t["packer"]["rocky"], cell)

    def test_no_other_override_changes_a_clash_cell(self):
        for status in ("other", "vendor", "-", "pkg:packer"):
            t = {"packer": {"rocky": "clash:vendor", "deb": "-"}}
            P.apply_overrides(t, P.parse_overrides(f"packer\t*\t{status}\twhy\n"))
            self.assertEqual(t["packer"]["rocky"], "clash:vendor", status)

    def test_never_universal(self):
        for how in self.HOWS:
            self.assertFalse(P.is_universal({"a": "y", "b": "clash:" + how}), how)
            self.assertFalse(P.is_universal({"a": "clash:" + how}), how)

    def test_derive_bash_never_touches_a_clash_cell(self):
        for how in self.HOWS:
            t = {"x": {"deb": "sh", "alp": "clash:" + how}}
            P.derive_bash(t, {"deb": "bash", "alp": "busybox"})
            self.assertEqual(t["x"]["alp"], "clash:" + how)
            t = {"x": {"deb": "clash:" + how, "rocky": "sh", "alp": "-"}}  # a clash on a bash system is no builtin
            P.derive_bash(t, {"deb": "bash", "rocky": "bash", "alp": "busybox"})
            self.assertEqual(t["x"], {"deb": "clash:" + how, "rocky": "sh", "alp": "-"})

    def test_assemble_keeps_a_clash_from_this_run_and_from_a_kept_column(self):
        ov = P.parse_overrides("packer\trocky\tclash:vendor\tcracklib's packer\n")
        table, applied = P.assemble({}, {"packer": {"rocky": "y"}}, ["rocky"], ["rocky", "alp"], ["packer"],
                                    {"rocky": "bash", "alp": "busybox"}, ov)
        self.assertEqual(table["packer"], {"rocky": "clash:vendor", "alp": "?"})
        self.assertEqual([a["status"] for a in applied], ["clash:vendor"])
        table, applied = P.assemble({"packer": {"rocky": "clash:vendor", "alp": "y"}}, {"packer": {"alp": "pkg:p"}},
                                    ["alp"], ["rocky", "alp"], ["packer"], {"rocky": "bash", "alp": "busybox"}, ov)
        self.assertEqual(table["packer"], {"rocky": "clash:vendor", "alp": "pkg:p"})
        self.assertEqual(applied, [])

    def test_report_lists_name_clashes_with_their_reason(self):
        systems = PackagesAndReportRulings.SYSTEMS
        pl = {"names": [], "skipped": [], "excluded_cards": []}
        table = {"packer": {"deb": "clash:vendor", "alp": "vendor"}, "ss": {"deb": "y", "alp": "bb"},
                 "kept": {"deb": "y", "alp": "clash:-"}}
        overrides = [{"name": "packer", "system": "deb", "status": "clash:vendor", "reason": "a\x1b[2Jb\nc|d"},
                     {"name": "kept", "system": "alp", "status": "clash:-", "reason": "kept from an earlier run"}]
        applied = overrides[:1]
        md = P.render_report("2026-11-21", systems, table, {"01-a.md": {"packer"}}, pl, applied, {}, overrides)
        section = report_section(md, "Name clashes")
        self.assertIn("| Name | System | Status | Reason |", section)
        self.assertIn("| packer | deb | clash:vendor | a[2Jb c\\|d |", section)   # cleaned, one line, escaped
        self.assertIn("| kept | alp | clash:- | kept from an earlier run |", section)
        self.assertNotRegex(section, CONTROL_RE)
        self.assertLess(section.index("| kept |"), section.index("| packer |"))   # sorted by name
        self.assertIn("`packer`", report_section(md, "Not on every system, by module"))
        self.assertIn("`kept`", report_section(md, "Not on every system, used by no module"))
        none = P.render_report("2026-11-21", systems, {"ss": {"deb": "y", "alp": "bb"}}, {}, pl, [], {})
        self.assertEqual(report_section(none, "Name clashes").strip(), "None.")
        lost = P.render_report("2026-11-21", systems, {"p": {"deb": "clash:vendor", "alp": "y"}}, {}, pl, [], {})
        self.assertIn("| p | deb | clash:vendor | (no override row gives a reason) |", lost)

    def test_totals_count_every_cell_once(self):
        codes = ("y", "root", "bb", "sh", "bash", "other", "vendor", "-", "?", "pkg:a", "extra:epel:a",
                 "clash:vendor", "clash:-", "clash:pkg:a", "clash:extra:epel:a")
        for c in codes:
            self.assertEqual(sum(P._in_group(c, group) for _, group in P.TOTALS), 1, c)
        self.assertEqual([h for h, g in P.TOTALS if any(P._in_group(c, g) for c in codes[-4:])], ["name clash"])

    def test_write_outputs_reports_the_clash_reason_scrubbed(self):
        X = vmctl()
        X.log = lambda *a, **k: None
        systems = [{"id": i, "label": i.upper(), "image_name": f"{i}.img", "check": {"kind": "https-sums"},
                    "install": "x {pkg}"} for i in ("rocky", "alp")]
        home = str(Path.home())
        ov = P.parse_overrides(f"packer\trocky\tclash:vendor\tcracklib's packer, see {home}/x\n")
        results = {"rocky": {"sha256": "b" * 64, "facts": {"shell": "bash"}, "presence": {}, "packages": {},
                             "status": {"packer": "y"}}}
        with tempfile.TemporaryDirectory() as d:
            rep = X.write_outputs(systems, results, {}, {"names": ["packer"], "skipped": [], "excluded_cards": []},
                                  ([], {}), ov, "2026-11-21", 1.0, uses={}, avail=Path(d) / "availability.tsv",
                                  reports=Path(d))
            text = rep.read_text()
            _, table = P.parse_tsv((Path(d) / "availability.tsv").read_text())
        self.assertEqual(table["packer"]["rocky"], "clash:vendor")
        self.assertIn("| packer | rocky | clash:vendor | cracklib's packer, see ~/x |", report_section(text, "Name clashes"))
        self.assertNotIn(home, text)

    def test_committed_packer_row(self):
        rows = P.parse_overrides((ROOT / "availability_overrides.tsv").read_text(encoding="utf-8"),
                                 extra_repos={s["id"]: (s["extra_repo"] or {}).get("id") for s in vmctl().load_systems()})
        row = next(r for r in rows if (r["name"], r["system"]) == ("packer", "rocky-9"))
        self.assertEqual(row["status"], "clash:vendor")
        for word in ("/usr/sbin/packer", "cracklib", "HashiCorp"):
            self.assertIn(word, row["reason"])
        self.assertEqual([r for r in rows if r["status"].startswith("clash:") and r["system"] == "*"], [])


class PackagesAndReport(unittest.TestCase):
    def test_file_paths_are_literal(self):
        self.assertEqual(P.file_paths("g++"), ["/usr/bin/g++", "/bin/g++", "/usr/sbin/g++", "/sbin/g++"])

    def test_parse_packages(self):
        text = "K\tdig\tdefault\tbind9-dnsutils\nK\tdig\tdefault\tbind9-dnsutils\nK\thtop\tepel\thtop\njunk\nK\tbad\n"
        self.assertEqual(P.parse_packages(text), {"dig": [("default", "bind9-dnsutils")], "htop": [("epel", "htop")]})

    def test_modules_using(self):
        uses = P.modules_using(str(ROOT))
        self.assertIn("lsb_release", set().union(*uses.values()))
        self.assertTrue(all(re.fullmatch(r"\d\d-[\w.-]+\.md|README\.md", m) for m in uses))

    def test_report_sections(self):
        systems = [{"id": "a", "label": "System A", "image": "a.img", "sha256": "0" * 64, "check": "gpg-detached",
                    "date": "2026-11-20", "shell": "bash", "install": "x {pkg}"}]
        md = P.render_report("2026-11-20", systems, {"ss": {"a": "y"}, "lsb_release": {"a": "pkg:lsb-release"}},
                             {"27-learn-linux.md": {"ss", "lsb_release"}}, {"names": [], "skipped": [("/x/y", "not a plain name")],
                             "excluded_cards": ["ipconfig"]}, [], {"alpine": "image check failed"})
        for needle in ("# Command availability report, 2026-11-20", "System A", "gpg-detached", "## Not probed",
                       "alpine", "image check failed", "### `27-learn-linux.md`", "lsb_release", "pkg:lsb-release",
                       "## Skipped words", "/x/y", "## Excluded cards", "ipconfig"):
            self.assertIn(needle, md)
        section = report_section(md, "Not on every system, by module")      # ruling 4: the whole section
        self.assertNotIn("`ss`", section)                                    # universal names are not listed
        self.assertIn("`lsb_release`", section)


def report_section(md, title):
    """The lines after `## TITLE` up to the next line starting with "## " (a "### " line does not end it)."""
    lines = md.split("\n")
    start = lines.index("## " + title) + 1
    end = next((i for i in range(start, len(lines)) if lines[i].startswith("## ")), len(lines))
    return "\n".join(lines[start:end])


class PackagesAndReportRulings(unittest.TestCase):
    """The rulings recorded for Task 4 that the plan's tests above do not pin down."""
    SYSTEMS = [{"id": i, "label": label, "image": f"{i}.img", "sha256": "0" * 64, "check": "https-sums",
                "date": "2026-11-20", "shell": sh, "install": "x {pkg}"}
               for i, label, sh in (("deb", "Debian 12", "bash"), ("alp", "Alpine 3", "busybox"))]

    def report(self, table, uses=None, pl=None, applied=(), not_probed=None):
        return P.render_report("2026-11-20", self.SYSTEMS, table, uses or {},
                               pl or {"names": [], "skipped": [], "excluded_cards": []}, list(applied), not_probed or {})

    def test_parse_packages_keeps_only_well_formed_lines(self):    # ruling 1
        good = "K\tg++\tdefault\tg++\nK\tg++\tcommunity\tg++-12\nK\tg++\tdefault\tgcc-c++\n"
        bad = ("K\tx\tdefault\tpkg\textra\n", "K\tx\tdefault\n", "K\tGet-X\tdefault\tpkg\n",
               "K\t/bin/x\tdefault\tpkg\n", "K\tx\tEPEL\tpkg\n", "K\tx\tepel repo\tpkg\n", "K\tx\t\tpkg\n",
               "K\tx\tdefault\t\n", "K\tx\tdefault\t-pkg\n", "K\tx\tdefault\tpk:g\n", "K\tx\tdefault\tp kg\n",
               "k\tx\tdefault\tpkg\n", "P\tx\tmissing\n", "Welcome to the system\n")
        got = P.parse_packages(good + "".join(bad))
        self.assertEqual(got, {"g++": [("default", "g++"), ("community", "g++-12"), ("default", "gcc-c++")]})
        for answers in got.values():                                # every kept answer forms a valid status
            for repo, pkg in answers:
                self.assertTrue(P.STATUS_RE.match(P.resolve("missing", [(repo, pkg)], "g++")))
        self.assertEqual(P.parse_packages("K\tss\tdefault\tiproute2\r\n"), {"ss": [("default", "iproute2")]})

    def test_modules_using_takes_names_as_written(self):           # ruling 2
        with tempfile.TemporaryDirectory() as d:
            Path(d, "01-a.md").write_text("Text ss -lt\n\n```bash\nsudo lsb_release -a | Grep x\n"
                                          "Get-Process\n/usr/bin/env\n```\n", encoding="utf-8")
            Path(d, "README.md").write_text("```\n$ df -h\n```\n", encoding="utf-8")
            Path(d, "notes.md").write_text("```bash\nhtop\n```\n", encoding="utf-8")
            uses = P.modules_using(d)
        self.assertEqual(uses["01-a.md"], {"sudo", "lsb_release"})   # "Grep" is not lower-cased into grep
        self.assertEqual(uses["README.md"], {"df"})
        self.assertNotIn("notes.md", uses)

    def test_totals_columns_in_order(self):                         # ruling 3
        table = {n: {"deb": d, "alp": a} for n, d, a in (
            ("a1", "y", "bb"), ("a2", "root", "sh"), ("b1", "pkg:b", "pkg:b"), ("c1", "extra:epel:c", "extra:x:c"),
            ("d1", "sh", "bash"), ("e1", "vendor", "other"), ("e2", "other", "-"), ("f1", "-", "?"), ("g1", "?", "y"),
            ("h1", "clash:vendor", "clash:extra:community:h"), ("h2", "clash:-", "y"))}
        md = self.report(table)
        rows = [ln for ln in md.split("\n") if ln.startswith("| ")]
        head = next(ln for ln in rows if "needs install" in ln)
        cols = [c.strip() for c in head.strip("|").split("|")]
        self.assertEqual(cols, ["System", "present", "name clash", "needs install", "extra repository",
                                "bash builtin", "vendor or other", "not packaged", "not probed"])
        self.assertIn("| Debian 12 | 3 | 2 | 1 | 1 | 0 | 2 | 1 | 1 |", md)
        self.assertIn("| Alpine 3 | 4 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |", md)

    def test_module_section_sorted_and_omits_empty_modules(self):
        table = {"ss": {"deb": "y", "alp": "bb"}, "htop": {"deb": "pkg:htop", "alp": "-"},
                 "curl": {"deb": "y", "alp": "pkg:curl"}}
        uses = {"30-b.md": {"htop", "curl", "nope"}, "02-a.md": {"curl"}, "05-c.md": {"ss", "nope"}}
        section = report_section(self.report(table, uses), "Not on every system, by module")
        self.assertNotIn("05-c.md", section)                        # only universal or unknown names
        self.assertNotIn("nope", section)
        self.assertLess(section.index("### `02-a.md`"), section.index("### `30-b.md`"))
        b = section[section.index("### `30-b.md`"):]
        self.assertLess(b.index("`curl`"), b.index("`htop`"))
        line = next(ln for ln in b.split("\n") if "`htop`" in ln)
        self.assertTrue(line.startswith("- `htop`"))
        self.assertLess(line.index("Debian 12"), line.index("pkg:htop"))
        self.assertLess(line.index("pkg:htop"), line.index("Alpine 3"))
        self.assertIn("`Alpine 3` `-`", line)

    def test_overrides_skipped_and_excluded_sections(self):
        md = self.report({"kubectl": {"deb": "vendor", "alp": "-"}})
        for title in ("Overrides applied", "Skipped words", "Excluded cards"):
            self.assertEqual(report_section(md, title).strip(), "None.", title)
        self.assertNotIn("## Not probed", md)
        applied = [{"name": "kubectl", "system": "deb", "status": "vendor", "reason": "from the Kubernetes repository"}]
        section = report_section(self.report({"kubectl": {"deb": "vendor", "alp": "-"}}, applied=applied),
                                 "Overrides applied")
        row = next(ln for ln in section.split("\n") if "kubectl" in ln)
        for cell in ("kubectl", "deb", "vendor", "from the Kubernetes repository"):
            self.assertIn(cell, row)

    def test_report_section_order(self):
        md = self.report({"ss": {"deb": "y", "alp": "-"}}, {"01-a.md": {"ss"}},
                         {"names": ["ss"], "skipped": [("/x", "not a plain name")], "excluded_cards": ["c"]},
                         not_probed={"fed": "image check failed"})
        heads = [ln for ln in md.split("\n") if ln.startswith("# ") or ln.startswith("## ")]
        self.assertEqual(heads[0], "# Command availability report, 2026-11-20")
        order = [h[3:] for h in heads[1:]]
        want = ["Not probed", "Totals", "Name clashes", "Not on every system, by module",
                "Not on every system, used by no module",
                "Overrides applied", "Skipped words", "Excluded cards"]
        self.assertEqual([h for h in order if h in want], want)
        self.assertLess(md.index("Debian 12"), md.index("## Not probed"))   # the systems table comes first

    def test_tsv_round_trips_labels_with_unusual_line_separators(self):   # ruling 5
        systems = [dict(self.SYSTEMS[0], label="Debian\x0c12"), dict(self.SYSTEMS[1], label="Alpine\u20283")]
        table = {"ss": {"deb": "y", "alp": "bb"}}
        self.assertEqual(P.parse_tsv(P.render_tsv(systems, table)), (systems, table))

    # fix round 1
    def test_modules_using_records_wrappers(self):                 # ruling A
        with tempfile.TemporaryDirectory() as d:
            Path(d, "01-a.md").write_text("```bash\nsudo ss -ltnp\ntimeout 5 curl -s x | sudo tee f\n```\n",
                                          encoding="utf-8")
            uses = P.modules_using(d)
        self.assertEqual(uses["01-a.md"], {"ss", "sudo", "timeout", "curl", "tee"})

    def test_section_for_names_used_by_no_module(self):            # ruling B
        table = {"sudo": {"deb": "y", "alp": "-"}, "ss": {"deb": "y", "alp": "bb"}, "zz": {"deb": "pkg:zz", "alp": "-"}}
        md = self.report(table, {"01-a.md": {"zz"}})
        section = report_section(md, "Not on every system, used by no module")
        self.assertEqual([ln for ln in section.split("\n") if ln], ["- `sudo`: `Debian 12` `y`; `Alpine 3` `-`"])
        md = self.report({"ss": {"deb": "y", "alp": "bb"}, "zz": {"deb": "-", "alp": "-"}}, {"01-a.md": {"zz"}})
        self.assertEqual(report_section(md, "Not on every system, used by no module").strip(), "None.")
        heads = [ln for ln in md.split("\n") if ln.startswith("## ")]
        self.assertEqual(heads.index("## Not on every system, used by no module"),
                         heads.index("## Not on every system, by module") + 1)

    def test_every_non_universal_name_appears(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d, "01-a.md").write_text("```bash\nsudo lsb_release -a\n```\n", encoding="utf-8")
            uses = P.modules_using(d)
        table = {"lsb_release": {"deb": "pkg:lsb-release", "alp": "-"}, "sudo": {"deb": "y", "alp": "-"},
                 "htop": {"deb": "pkg:htop", "alp": "pkg:htop"}, "ss": {"deb": "y", "alp": "bb"}}
        md = self.report(table, uses)
        listed = set()
        for title in ("Not on every system, by module", "Not on every system, used by no module"):
            listed |= set(re.findall(r"^- `([^`]+)`:", report_section(md, title), re.M))
        self.assertEqual(listed, {n for n, row in table.items() if not P.is_universal(row)})
        self.assertEqual(listed, {"lsb_release", "sudo", "htop"})
        self.assertNotIn("`ss`", md)

    def test_labels_are_code_spans(self):                          # small 1
        systems = [dict(self.SYSTEMS[0], label="Deb`ian | 12")]
        md = P.render_report("d", systems, {"zz": {"deb": "-"}}, {"01-a.md": {"zz"}},
                             {"names": [], "skipped": [], "excluded_cards": []}, [], {})
        self.assertIn("- `zz`: `` Deb`ian | 12 `` `-`", md)

    def test_code_span_fence_is_longer_than_any_backtick_run(self):   # small 2
        self.assertEqual(P._code("ss"), "`ss`")
        self.assertEqual(P._code("a`b"), "`` a`b ``")
        self.assertEqual(P._code("a``b"), "``` a``b ```")
        self.assertEqual(P._code("```"), "```` ``` ````")

    def test_module_section_none_when_empty(self):                 # small 3
        md = self.report({"ss": {"deb": "y", "alp": "bb"}}, {"01-a.md": {"ss"}})
        self.assertEqual(report_section(md, "Not on every system, by module").strip(), "None.")

    def test_reasons_stay_on_one_line(self):                       # small 4
        applied = [{"name": "n", "system": "deb", "status": "vendor", "reason": "two\nlines\r\nhere"}]
        md = self.report({"n": {"deb": "vendor", "alp": "-"}}, applied=applied, not_probed={"fed": "bad\rcheck\nhere"},
                         pl={"names": [], "skipped": [("/x", "not\na plain name")], "excluded_cards": []})
        self.assertIn("| n | deb | vendor | two lines here |", md)
        self.assertIn("- `fed`: bad check here", md)
        self.assertIn("- `/x`: not a plain name", md)
        self.assertNotIn("\r", md)

    def test_parse_packages_splits_on_newline_only(self):          # small 5
        self.assertEqual(P.parse_packages("noise\x0cK\tx\tdefault\tpkg\n"), {})
        self.assertEqual(P.parse_packages("noise\u2028K\tx\tdefault\tpkg\n"), {})
        self.assertEqual(P.parse_packages("K\tx\tdefault\tpkg\r\nK\ty\tepel\tq"), {"x": [("default", "pkg")],
                                                                                   "y": [("epel", "q")]})


class Systems(unittest.TestCase):
    def test_systems_file(self):
        systems = json.loads((ROOT / "labs/vm/systems.json").read_text())["systems"]
        self.assertEqual([s["id"] for s in systems][:5], ["ubuntu-24.04", "debian-12", "rocky-9", "fedora", "alpine"])
        for s in systems:
            self.assertEqual(set(s), {"id", "label", "os_release", "family", "image_url", "image_name", "check",
                                      "user", "seed", "install", "extra_repo", "source"})
            self.assertIn(s["family"], ("apt", "dnf", "apk"))
            self.assertIn(s["check"]["kind"], ("gpg-detached", "gpg-clearsign", "gpg-image", "https-sums"))
            self.assertTrue(s["image_url"].startswith("https://") and s["check"]["sums_url"].startswith("https://"))
            self.assertTrue(s["source"].startswith("https://"))
            self.assertIn("{pkg}", s["install"])
            if s["check"]["kind"] in ("gpg-detached", "gpg-clearsign", "gpg-image"):
                self.assertTrue(s["check"]["keyring"])
            if s["check"]["kind"] in ("gpg-detached", "gpg-image"):
                self.assertTrue(s["check"]["sig_url"].startswith("https://"))
        # Alpine signs the image itself, not its checksum file (controller's ruling): the fourth kind
        self.assertEqual({s["id"]: s["check"]["kind"] for s in systems}["alpine"], "gpg-image")

    def test_extra_repositories(self):        # owner decisions, 21 Nov: Debian's contrib, the same way as EPEL
        repos = {s["id"]: s["extra_repo"] for s in json.loads((ROOT / "labs/vm/systems.json").read_text())["systems"]}
        self.assertEqual({i: (r or {}).get("id") for i, r in repos.items()},
                         {"ubuntu-24.04": None, "debian-12": "contrib", "rocky-9": "epel", "fedora": None,
                          "alpine": None})
        # the fresh Debian 12 cloud image has a deb822 /etc/apt/sources.list.d/debian.sources whose two entries
        # say "Components: main" (read in a throwaway VM); the edit matches only that exact line, so running it
        # twice adds contrib once
        self.assertEqual(repos["debian-12"]["enable"],
                         "sudo sed -i 's/^Components: main$/Components: main contrib/' "
                         "/etc/apt/sources.list.d/debian.sources && sudo apt update")
        self.assertTrue(repos["rocky-9"]["enable"].endswith("sudo dnf install -y epel-release"))

    def test_probe_is_wired_and_locked(self):
        src = (ROOT / "labs/vm/vmctl.py").read_text()
        self.assertIn('sub.add_parser("probe"', src)
        self.assertRegex(src, r'if args\.cmd in \([^)]*"probe"[^)]*\):\s*\n\s*lock = take_lock\(\)')
        self.assertRegex(src, r'if _state\["container"\] or \(args\.cmd in \([^)]*"probe"[^)]*\) and container_exists\(\)\)')
        self.assertIn("start_container(network=True)", src[src.index("def cmd_probe"):])

    def test_load_systems_validates(self):
        X = vmctl()
        ids = [s["id"] for s in X.load_systems()]
        self.assertEqual(ids[:5], ["ubuntu-24.04", "debian-12", "rocky-9", "fedora", "alpine"])
        good = json.loads((ROOT / "labs/vm/systems.json").read_text())
        for bad in ({"id": "Ubuntu 24"}, {"image_name": "../x.img"}, {"image_name": "a b"},
                    {"extra_repo": {"id": "EPEL", "enable": "x"}}, {"extra_repo": {"id": "-epel", "enable": "x"}},
                    {"extra_repo": {"id": "default", "enable": "x"}}, {"check": {**good["systems"][0]["check"], "kind": "md5"}},
                    {"check": {**good["systems"][0]["check"], "algo": "md5"}},
                    {"image_url": "http://example.org/x.img"},
                    {"check": {**good["systems"][0]["check"], "kind": "gpg-image", "sig_url": None}},
                    {"check": {**good["systems"][0]["check"], "kind": "gpg-image", "keyring": None}},
                    {"user": "-oProxyCommand=x"}, {"user": "ubuntu x"}, {"user": "Ubuntu"}, {"user": ""},
                    {"os_release": None}, {"os_release": {"ID": "ubuntu"}},
                    {"os_release": {"ID": "ubuntu", "VERSION_ID": 24.04}},
                    {"os_release": {"ID": "ubuntu", "VERSION_ID": "24.04", "NAME": "x"}},
                    {"os_release": {"ID": "ubuntu;x", "VERSION_ID": "24.04"}}):
            data = json.loads(json.dumps(good))
            data["systems"][0].update(bad)
            with tempfile.TemporaryDirectory() as d:
                path = Path(d) / "systems.json"
                path.write_text(json.dumps(data))
                with self.assertRaises(X.Abort, msg=bad):
                    X.load_systems(path)
        data = json.loads(json.dumps(good))
        data["systems"].append(dict(data["systems"][0]))                 # duplicate id
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "systems.json"
            path.write_text(json.dumps(data))
            with self.assertRaises(X.Abort):
                X.load_systems(path)

    def test_gpg_image_kind_is_accepted(self):
        X = vmctl()
        self.assertIn("gpg-image", X.CHECK_KINDS)
        good = json.loads((ROOT / "labs/vm/systems.json").read_text())
        good["systems"][0]["check"].update(kind="gpg-image")              # sig_url + keyring already set
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "systems.json"
            path.write_text(json.dumps(good))
            self.assertEqual(X.load_systems(path)[0]["check"]["kind"], "gpg-image")

    def test_select_systems(self):
        X = vmctl()
        systems = X.load_systems()
        self.assertEqual([s["id"] for s in X.select_systems(systems, None)], [s["id"] for s in systems])
        self.assertEqual([s["id"] for s in X.select_systems(systems, "alpine, debian-12,alpine")],
                         ["alpine", "debian-12"])
        with self.assertRaises(X.Abort) as cm:
            X.select_systems(systems, "debian-12,gentoo")
        self.assertIn("gentoo", str(cm.exception))
        self.assertIn("ubuntu-24.04", str(cm.exception))                # names the valid ids

    def test_sums_lookup_formats(self):
        X = vmctl()
        h256, h512 = "a" * 64, "b" * 128
        self.assertEqual(X.sums_lookup(f"{h256} *x.img\n{'c' * 64}  y.img\n", "x.img", "sha256"), h256)   # GNU
        self.assertEqual(X.sums_lookup(f"{'c' * 64}  y.img\n{h256}  x.img\n", "x.img", "sha256"), h256)
        self.assertEqual(X.sums_lookup(f"# x.img: 9 bytes\nSHA256 (x.img) = {h256}\n", "x.img", "sha256"), h256)  # BSD
        self.assertIsNone(X.sums_lookup(f"SHA512 (x.img) = {h512}\n", "x.img", "sha256"))          # other algo
        self.assertEqual(X.sums_lookup(f"{h512}  x.qcow2\n", "x.qcow2", "sha512"), h512)
        self.assertEqual(X.sums_lookup(f"{h512}\n", "x.qcow2", "sha512"), h512)                    # hash only
        self.assertIsNone(X.sums_lookup(f"{h512}\n{h512}\n", "x.qcow2", "sha512"))                # ambiguous
        self.assertIsNone(X.sums_lookup(f"{h256}  x.img.part\n", "x.img", "sha256"))
        self.assertIsNone(X.sums_lookup(f"{h256[:-1]}  x.img\n", "x.img", "sha256"))             # wrong length
        self.assertIsNone(X.sums_lookup(f"{h256}  x.img\n{'c' * 64}  x.img\n", "x.img", "sha256"))  # conflicting
        self.assertEqual(X.sums_lookup(f"{h256.upper()}  x.img\n", "x.img", "sha256"), h256)


def fake_dx(X, *, gpg_ok=True, files=None, digests=None, fail=None):
    """Replace vmctl's `dx` (a command in the runner container) with a recorder. `files`: file basename -> text
    for `cat`; `digests`: (algo, path) -> hex for `<algo>sum PATH`; `fail`: a substring -> stderr, making a
    command containing it exit 22 like a failed curl. Returns the list the commands are recorded in."""
    cmds, files, digests, fail = [], files or {}, digests or {}, fail or {}

    def dx(cmd, input=None, timeout=600, check=False):
        cmds.append(cmd)
        out, err, rc = "", "", 0
        hit = next((v for k, v in fail.items() if k in cmd), None)
        if hit is not None:
            rc, err = 22, hit
        elif cmd.startswith("gpgv") or " gpgv " in cmd:
            rc, out = (0, "Good signature") if gpg_ok else (1, "BAD signature")
        elif re.search(r"(sha256|sha512)sum (\S+)", cmd):
            m = re.search(r"(sha256|sha512)sum (\S+)", cmd)
            out = digests.get((m.group(1), m.group(2)), "")
        elif re.search(r"\bcat (\S+)", cmd):
            out = files.get(re.search(r"\bcat (\S+)", cmd).group(1).rsplit("/", 1)[-1], "")
        if check and rc:
            raise X.Abort(f"failed: {cmd}")
        return subprocess.CompletedProcess(cmd, rc, out, err)
    X.dx, X.log = dx, lambda *a, **k: None
    return cmds


def first(cmds, *needles):
    return next(i for i, c in enumerate(cmds) if all(n in c for n in needles))


class FetchImageGpgImage(unittest.TestCase):
    """fetch_image for check.kind gpg-image, with the runner container replaced by a fake `dx` that records
    every command: the image's own detached signature gates its use, then its sha256 is computed locally."""
    H512, H256 = "b" * 128, "c" * 64
    IMG = "/vm/cache/alpine/a.qcow2"
    SYS = {"id": "alpine", "image_name": "a.qcow2", "image_url": "https://example.org/a.qcow2",
           "check": {"kind": "gpg-image", "sums_url": "https://example.org/a.qcow2.sha512",
                     "sig_url": "https://example.org/a.qcow2.asc", "keyring": "/k/alpine.gpg", "algo": "sha512"}}

    def fake(self, X, cached: bool, sig_ok: bool):
        digests = {("sha512", self.IMG + ".part"): self.H512, ("sha256", self.IMG): self.H256}
        if cached:
            digests[("sha512", self.IMG)] = self.H512
        sums = self.H512 + "\n"
        return fake_dx(X, gpg_ok=sig_ok, files={"SUMS": sums, "SUMS.new": sums}, digests=digests)

    def test_download_is_signature_checked_before_use(self):
        X = vmctl()
        cmds = self.fake(X, cached=False, sig_ok=True)
        self.assertEqual(X.fetch_image(self.SYS, download=True), self.H256)
        get_sig = first(cmds, "curl", "SUMS.sig.new", "a.qcow2.asc")
        gpg = first(cmds, "gpgv", "--keyring /k/alpine.gpg", "SUMS.sig", "a.qcow2.part")
        use = first(cmds, "mv /vm/cache/alpine/a.qcow2.part /vm/cache/alpine/a.qcow2")
        self.assertLess(get_sig, gpg)
        self.assertLess(gpg, use)
        self.assertTrue(any("sha256sum" in c for c in cmds[use:]), "the sha256 is computed locally")

    def test_bad_signature_deletes_the_download(self):
        X = vmctl()
        cmds = self.fake(X, cached=False, sig_ok=False)
        with self.assertRaises(X.Abort) as cm:
            X.fetch_image(self.SYS, download=True)
        self.assertIn("alpine", str(cm.exception))
        self.assertIn("gpg-image", str(cm.exception))
        self.assertTrue(any("rm -f" in c and "a.qcow2.part" in c for c in cmds))
        self.assertFalse(any(c.startswith("mv ") and "a.qcow2.part" in c for c in cmds))

    def test_cached_image_is_signature_checked_every_time(self):
        X = vmctl()
        cmds = self.fake(X, cached=True, sig_ok=True)
        self.assertEqual(X.fetch_image(self.SYS, download=False), self.H256)
        self.assertTrue(any("gpgv" in c and self.IMG in c and ".part" not in c for c in cmds))
        self.assertFalse(any("curl" in c for c in cmds))
        self.fake(X, cached=True, sig_ok=False)
        with self.assertRaises(X.Abort) as cm:
            X.fetch_image(self.SYS, download=False)
        self.assertIn("gpg-image", str(cm.exception))

    def test_mismatch_names_the_publishers_unsigned_checksum_file(self):
        X = vmctl()
        self.fake(X, cached=False, sig_ok=True)
        with self.assertRaises(X.Abort) as cm:
            X.fetch_image(self.SYS, download=False)
        self.assertIn("the publisher's checksum file", str(cm.exception))
        self.assertNotIn("checked checksum file", str(cm.exception))


class FetchImageChecks(unittest.TestCase):
    """fetch_image's negative paths for the other kinds, and its downloads, with the same fake `dx`."""
    D, H, BAD = "/vm/cache/sys", "a" * 64, "d" * 64

    def system(self, kind, sig=True):
        return {"id": "sys", "image_name": "x.img", "image_url": "https://example.org/x.img",
                "check": {"kind": kind, "sums_url": "https://example.org/SUMS",
                          "sig_url": "https://example.org/SUMS.gpg" if sig else None,
                          "keyring": None if kind == "https-sums" else "/k/x.gpg", "algo": "sha256"}}

    def test_detached_bad_signature_stops_before_anything_is_used(self):
        X = vmctl()
        cmds = fake_dx(X, gpg_ok=False, files={"SUMS.new": f"{self.H}  x.img\n"})
        with self.assertRaises(X.Abort) as cm:
            X.fetch_image(self.system("gpg-detached"), download=True)
        self.assertIn("sys", str(cm.exception))
        self.assertIn("gpg-detached", str(cm.exception))
        self.assertFalse(any("mv SUMS.new" in c for c in cmds))
        self.assertFalse(any("x.img.part" in c for c in cmds), "no image download")
        self.assertFalse(any("example.org/x.img" in c for c in cmds))

    def test_clearsign_digest_comes_only_from_the_signed_text(self):
        X = vmctl()
        raw = ("-----BEGIN PGP SIGNED MESSAGE-----\nHash: SHA256\n\n"
               f"SHA256 (x.img) = {self.H}\n-----BEGIN PGP SIGNATURE-----\nAAAA\n-----END PGP SIGNATURE-----\n"
               f"{self.BAD}  x.img\n")                                      # unsigned, outside the signature
        files = {"SUMS": raw, "SUMS.new": raw, "SUMS.signed": f"SHA256 (x.img) = {self.H}\n"}
        cmds = fake_dx(X, files=files, digests={("sha256", f"{self.D}/x.img"): self.H})
        self.assertEqual(X.fetch_image(self.system("gpg-clearsign", sig=False), download=False), self.H)
        self.assertTrue(any("gpgv" in c and "--output SUMS.signed" in c for c in cmds))
        self.assertFalse(any(re.search(r"\bcat \S*SUMS(\s|$)", c) for c in cmds), "never reads the raw file")
        fake_dx(X, files=files, digests={("sha256", f"{self.D}/x.img"): self.BAD})
        with self.assertRaises(X.Abort) as cm:                              # the unsigned line is ignored
            X.fetch_image(self.system("gpg-clearsign", sig=False), download=False)
        self.assertIn("does not match", str(cm.exception))

    def test_https_sums_mismatching_download_is_deleted(self):
        X = vmctl()
        sums = f"{self.H}  x.img\n"
        cmds = fake_dx(X, files={"SUMS": sums, "SUMS.new": sums},
                       digests={("sha256", f"{self.D}/x.img.part"): self.BAD})
        with self.assertRaises(X.Abort) as cm:
            X.fetch_image(self.system("https-sums", sig=False), download=True)
        self.assertIn("deleted, not used", str(cm.exception))
        self.assertTrue(any(c.startswith("rm -f") and "x.img.part" in c for c in cmds))
        self.assertFalse(any(c.startswith("mv ") and "x.img.part" in c for c in cmds))

    def test_both_downloads_show_errors_and_give_up_on_a_stall(self):
        X = vmctl()
        sums = f"{self.H}  x.img\n"
        cmds = fake_dx(X, files={"SUMS": sums, "SUMS.new": sums},
                       digests={("sha256", f"{self.D}/x.img.part"): self.H})          # nothing cached yet
        X.fetch_image(self.system("https-sums", sig=False), download=True)
        curls = [c for c in cmds if "curl" in c]
        self.assertEqual(len(curls), 2)                                     # checksum file, image
        for c in curls:
            self.assertRegex(c, r"curl -fsSL? ")                            # -S: curl's error reaches stderr
            self.assertIn("--connect-timeout 30 --speed-limit 10240 --speed-time 120", c)

    def test_https_sums_checksum_file_is_not_fetched_through_a_redirect(self):
        # https-sums trusts the publisher's own domain: its checksum file must come from there, never from
        # wherever a redirect points (the image itself is then checked against that file)
        X = vmctl()
        sums = f"{self.H}  x.img\n"
        cmds = fake_dx(X, files={"SUMS": sums, "SUMS.new": sums},
                       digests={("sha256", f"{self.D}/x.img.part"): self.H})
        X.fetch_image(self.system("https-sums", sig=False), download=True)
        (get_sums,) = [c for c in cmds if "curl" in c and "-o SUMS.new" in c]
        self.assertIn("curl -fsS --proto =https --tlsv1.2 ", get_sums)
        self.assertNotRegex(get_sums, r"(^|\s)-[A-Za-z]*L|--location")
        self.assertTrue(get_sums.endswith("-o SUMS.new https://example.org/SUMS"), get_sums)
        for kind in ("gpg-detached", "gpg-clearsign"):                     # a signature covers these: unchanged
            cmds = fake_dx(X, files={"SUMS": sums, "SUMS.new": sums, "SUMS.signed": sums},
                           digests={("sha256", f"{self.D}/x.img"): self.H})
            X.fetch_image(self.system(kind, sig=kind == "gpg-detached"), download=True)
            (get_sums,) = [c for c in cmds if "curl" in c and "-o SUMS.new" in c]
            self.assertIn("curl -fsSL --proto =https", get_sums, kind)

    def test_failed_downloads_name_what_failed_with_curls_error(self):
        X = vmctl()
        err = "curl: (22) The requested URL returned error: 404"
        fake_dx(X, fail={"example.org/SUMS": err})
        with self.assertRaises(X.Abort) as cm:
            X.fetch_image(self.system("https-sums", sig=False), download=True)
        self.assertIn("sys: download of checksum file failed", str(cm.exception))
        self.assertIn("404", str(cm.exception))
        sums = f"{self.H}  x.img\n"
        fake_dx(X, files={"SUMS": sums, "SUMS.new": sums}, fail={"example.org/x.img": err})
        with self.assertRaises(X.Abort) as cm:
            X.fetch_image(self.system("https-sums", sig=False), download=True)
        self.assertIn("sys: download of image failed", str(cm.exception))
        self.assertIn("404", str(cm.exception))


GUEST_OUT = "S\tshell\tbash\nS\tpath\t/usr/bin:/bin\nS\tos\tDebian GNU/Linux 12 (bookworm)\nS\tid\tdebian\n" \
            "S\tversion_id\t{ver}\n{rows}"


def vmctl_abort(msg):
    return FakeVM.Abort(msg)


class FakeVM:
    """Stands in for vmctl.VM: records how it was made and what it was asked; answers the presence run.
    boot_fails(name) -> True makes wait_ssh raise Abort; copy_fails makes copy_logs time out."""
    made = []
    Abort = Exception
    missing = ""
    pkg = staticmethod(lambda vm, remote: (0, f"D\tdone\t{len(vm.missing.split())}\n"))   # no package found
    copy_fails = False
    boot_fails = staticmethod(lambda name: False)

    def __init__(self, run_dir, name, backing, restrict=True, seed=None, cache="unsafe", user="lab", vga="none"):
        self.kw = dict(run_dir=run_dir, name=name, backing=backing, restrict=restrict, seed=seed, user=user, vga=vga)
        self.calls, self.stopped, self.started, self.events = [], False, False, []
        FakeVM.made.append(self)

    def start(self):
        self.started = True

    def wait_ssh(self, timeout=0):
        self.events.append("wait_ssh")
        if FakeVM.boot_fails(self.kw["name"]):
            raise vmctl_abort(f"{self.kw['name']}: no SSH after {timeout}s; serial log tail:\n(empty)")

    def ssh(self, remote, input=None, timeout=300):
        self.calls.append((remote, input))
        if remote == "cat > /tmp/probe_missing":
            self.missing = input
        if remote.startswith("sh /tmp/probe_pkg.sh "):
            rc, out = FakeVM.pkg(self, remote)
            return subprocess.CompletedProcess(remote, rc, out, "")
        out = FakeVM.answer(remote) if "probe_guest.sh <" in remote else ""
        return subprocess.CompletedProcess(remote, 0, out, "bash: no job control in this shell\n")

    def copy_logs(self, host_dir, results=True):
        self.events.append("copy_logs")
        if FakeVM.copy_fails:
            raise subprocess.TimeoutExpired("docker exec cat", 120)

    def stop(self, delete=True):
        self.events.append("stop")
        self.stopped = True


class ProbeRun(unittest.TestCase):
    def test_seed_adds_only_the_key(self):
        X = vmctl()
        seed = X.probe_seed({"id": "debian-12", "seed": "cloud-init", "user": "debian"}, "ssh-ed25519 AAAA test")
        text = "\n".join(seed.values())
        self.assertIn("ssh-ed25519 AAAA test", text)
        for banned in ("users:", "shell:", "packages:", "runcmd:", "sudo:"):
            self.assertNotIn(banned, text)

    def test_one_failing_system_does_not_stop_the_rest(self):
        X = vmctl()
        X.log = lambda *a, **k: None
        def fake(system, names, host_dir=None):
            if system["id"] == "alpine":
                raise X.Abort("alpine: image check failed")
            return {"sha256": "0" * 64, "facts": {"shell": "bash"}, "presence": {n: "y" for n in names}, "packages": {}}
        results, not_probed = X.run_probe([{"id": "debian-12"}, {"id": "alpine"}, {"id": "fedora"}], ["ss"], probe_one=fake)
        self.assertEqual(sorted(results), ["debian-12", "fedora"])
        self.assertEqual(not_probed, {"alpine": "alpine: image check failed"})

    def test_tiny_cloud_seed_adds_only_the_key(self):
        X = vmctl()
        seed = X.probe_seed({"id": "alpine", "seed": "tiny-cloud", "user": "alpine"}, "ssh-ed25519 AAAA test")
        self.assertEqual(set(seed), {"meta-data", "user-data"})          # the NoCloud seed's two files
        self.assertIn("ssh-ed25519 AAAA test", seed["meta-data"])
        for banned in ("users:", "shell:", "packages:", "runcmd:", "sudo:", "doas", "write_files:"):
            self.assertNotIn(banned, "\n".join(seed.values()))

    def test_os_release_is_what_each_real_boot_reported(self):
        X = vmctl()
        self.assertEqual({s["id"]: s["os_release"] for s in X.load_systems()},
                         {"ubuntu-24.04": {"ID": "ubuntu", "VERSION_ID": "24.04"},
                          "debian-12": {"ID": "debian", "VERSION_ID": "12"},
                          "rocky-9": {"ID": "rocky", "VERSION_ID": "9.9"},
                          "fedora": {"ID": "fedora", "VERSION_ID": "45"},
                          "alpine": {"ID": "alpine", "VERSION_ID": "3.24.4"}})

    def test_release_mismatch_aborts(self):
        X = vmctl()
        system = {"id": "fedora", "label": "Fedora 45 Cloud", "os_release": {"ID": "fedora", "VERSION_ID": "45"}}
        X.check_release(system, {"id": "fedora", "version_id": "45"})            # matches: no error
        for facts, field in (({"id": "rhel", "version_id": "45"}, "ID"),        # same version, other system
                             ({"id": "fedora", "version_id": "44"}, "VERSION_ID"),
                             ({"id": "fedora", "version_id": "45.1"}, "VERSION_ID"),
                             ({"id": "fedora", "version_id": ""}, "VERSION_ID"),
                             ({"id": "", "version_id": "45"}, "ID"),
                             ({}, "ID")):
            with self.assertRaises(X.Abort, msg=facts) as cm:
                X.check_release(system, facts)
            msg = str(cm.exception)
            self.assertTrue(msg.startswith("fedora: "), msg)
            self.assertIn(field, msg)
            self.assertIn("45", msg)

    def test_ssh_logs_in_as_the_vms_user(self):
        X = vmctl()
        self.assertTrue(X.ssh_cmd("b").endswith(" lab@127.0.0.1"))                 # verify / prepare: unchanged
        self.assertTrue(X.ssh_cmd("b", user="debian").endswith(" debian@127.0.0.1"))
        cmds = fake_dx(X)
        X.VM("/vm/runs/p", "alpine", "/vm/cache/alpine/a.qcow2", restrict=False, user="alpine").ssh("true")
        self.assertIn(" alpine@127.0.0.1 ", cmds[-1])
        self.assertEqual(X.VM("/vm/runs/x", "m01-1", X.PREPARED).user, "lab")
        self.assertTrue(X.ssh_cmd("b", user="a b").endswith(" 'a b@127.0.0.1'"))   # quoted: never two words

    def test_vga_device_only_where_asked(self):
        X = vmctl()
        def vga(vm):
            a = vm.qemu_args()
            return a[a.index("-vga") + 1]
        self.assertEqual(vga(X.VM("/vm/runs/x", "m01-1", X.PREPARED)), "none")          # verify VMs: unchanged
        self.assertEqual(vga(X.VM("/vm/runs/p", "rocky-9", "/b", restrict=False, vga="std")), "std")
        self.assertIn("-display none", " ".join(X.VM("/vm/runs/p", "rocky-9", "/b", vga="std").qemu_args()))

    def fake_probe(self, X, ver="12", rows=None, fetch=None):
        names = ["lsb_release", "ss", "cd"]
        rows = rows if rows is not None else "P\tlsb_release\tmissing\nP\tss\ty\nP\tcd\tsh\n"
        FakeVM.made, FakeVM.Abort, FakeVM.copy_fails = [], X.Abort, False
        FakeVM.boot_fails = staticmethod(lambda name: False)
        FakeVM.answer = staticmethod(lambda remote: GUEST_OUT.format(ver=ver, rows=rows))
        FakeVM.pkg = staticmethod(lambda vm, remote: (0, f"D\tdone\t{len(vm.missing.split())}\n"))
        cmds = fake_dx(X)
        X.VM, X.ensure_key = FakeVM, lambda: "ssh-ed25519 AAAA test"
        X.fetch_image = fetch or (lambda system, download: "a" * 64)
        system = {"id": "debian-12", "label": "Debian 12 (bookworm)", "seed": "cloud-init", "user": "debian",
                  "image_name": "d.qcow2", "os_release": {"ID": "debian", "VERSION_ID": "12"},
                  "family": "apt", "extra_repo": None}
        return system, names, cmds

    def test_probe_system_runs_the_guest_script_in_the_login_shell(self):
        X = vmctl()
        system, names, cmds = self.fake_probe(X)
        with tempfile.TemporaryDirectory() as d:
            got = X.probe_system(system, names, Path(d) / "debian-12")
            raw = (Path(d) / "debian-12" / "presence.txt").read_text()
        self.assertEqual(got["sha256"], "a" * 64)
        self.assertEqual(got["presence"], {"lsb_release": "missing", "ss": "y", "cd": "sh"})
        self.assertEqual((got["facts"]["shell"], got["facts"]["version_id"]), ("bash", "12"))
        self.assertEqual(got["packages"], {})
        self.assertIn("P\tss\ty", raw)
        (vm,) = FakeVM.made
        self.assertEqual((vm.kw["user"], vm.kw["restrict"], vm.kw["backing"], vm.kw["vga"]),
                         ("debian", False, "/vm/cache/debian-12/d.qcow2", "std"))   # Rocky's GRUB hangs without one
        self.assertTrue(vm.kw["seed"].endswith("seed.iso"))
        self.assertTrue(vm.started and vm.stopped)
        remotes = [r for r, _ in vm.calls]
        self.assertIn('exec "$SHELL" -il /tmp/probe_guest.sh < /tmp/probe_names', remotes)
        sent = dict(vm.calls)
        self.assertEqual(sent["cat > /tmp/probe_guest.sh"], P.GUEST_SCRIPT.read_text())
        self.assertEqual(sent["cat > /tmp/probe_names"], "lsb_release\nss\ncd\n")
        self.assertTrue(any("genisoimage" in c and "cidata" in c for c in cmds))
        self.assertTrue(any(c.startswith("rm -rf /vm/runs/probe-") for c in cmds[-2:]))   # run dir removed

    def test_a_wrong_release_or_a_short_answer_records_nothing(self):
        X = vmctl()
        for ver, rows, want in (("11", None, "VERSION_ID"),
                                ("12", "P\tss\ty\n", "answered 1 of 3")):
            system, names, _ = self.fake_probe(X, ver=ver, rows=rows)
            results, not_probed = X.run_probe([system], names)
            self.assertEqual(results, {})
            self.assertIn(want, not_probed["debian-12"])
            self.assertTrue(FakeVM.made[0].stopped)                         # powered off and deleted anyway

    def test_a_failed_image_check_boots_nothing(self):
        X = vmctl()
        def bad(system, download):
            raise X.Abort("debian-12: downloaded image sha512 aaaa... != the checked checksum file's bbbb...")
        system, names, _ = self.fake_probe(X, fetch=bad)
        results, not_probed = X.run_probe([system, dict(system, id="other")], names)
        self.assertEqual(FakeVM.made, [])
        self.assertEqual((results, sorted(not_probed)), ({}, ["debian-12", "other"]))
        self.assertIn("checksum file", not_probed["debian-12"])

    def test_run_probe_gives_each_system_its_own_log_dir_and_survives_a_timeout(self):
        X = vmctl()
        X.log = lambda *a, **k: None
        seen = []
        def fake(system, names, host_dir=None):
            seen.append(host_dir)
            if system["id"] == "b":
                raise subprocess.TimeoutExpired("ssh", 600)
            return {"sha256": "0" * 64, "facts": {}, "presence": {}, "packages": {}}
        results, not_probed = X.run_probe([{"id": "a"}, {"id": "b"}, {"id": "c"}], [], probe_one=fake,
                                          host_dir=Path("/x/probe-1"))
        self.assertEqual(seen, [Path("/x/probe-1/a"), Path("/x/probe-1/b"), Path("/x/probe-1/c")])
        self.assertEqual(sorted(results), ["a", "c"])
        self.assertTrue(not_probed["b"].startswith("b: "))
        self.assertIn("timed out", not_probed["b"])

    def test_a_system_that_cannot_boot_is_skipped_and_the_next_still_runs(self):
        X = vmctl()
        system, names, cmds = self.fake_probe(X)
        FakeVM.boot_fails = staticmethod(lambda name: name == "debian-12")
        second = dict(system, id="debian-12b")
        with tempfile.TemporaryDirectory() as d:
            results, not_probed = X.run_probe([system, second], names, host_dir=Path(d))
        self.assertEqual(list(results), ["debian-12b"])
        self.assertIn("no SSH", not_probed["debian-12"])
        first_vm, second_vm = FakeVM.made
        self.assertTrue(first_vm.stopped and second_vm.stopped)
        self.assertNotIn("copy_logs", first_vm.events[:first_vm.events.index("stop")])   # stop() comes first
        self.assertIn("rm -rf /vm/runs/probe-debian-12", cmds)                              # its run dir removed
        self.assertIn("rm -rf /vm/runs/probe-debian-12b", cmds)
        self.assertEqual(X._state["runs"], [])

    def test_a_failed_log_copy_still_stops_the_vm_and_removes_the_run_dir(self):
        X = vmctl()
        system, names, cmds = self.fake_probe(X)
        FakeVM.copy_fails = True
        with tempfile.TemporaryDirectory() as d:
            got = X.probe_system(system, names, Path(d) / "debian-12")
        self.assertEqual(got["presence"]["ss"], "y")                      # the answer is kept: only a log is lost
        (vm,) = FakeVM.made
        self.assertEqual(vm.events[-2:], ["stop", "copy_logs"])
        self.assertEqual(cmds[-1], "rm -rf /vm/runs/probe-debian-12")
        self.assertEqual(X._state["runs"], [])

    def test_guest_facts_lose_control_characters_on_the_terminal(self):
        X = vmctl()
        line = X.counts_line("alpine", {"facts": {"shell": "bu\x1b]0;x\x07sybox", "os": "Alpine\x1b[2J\r\nLinux"},
                                        "presence": {}})
        self.assertNotRegex(line, r"[\x00-\x1f\x7f-\x9f]")
        self.assertIn("Alpine[2JLinux", line)
        self.assertEqual(X.clean_text("a\tb\x00c\u009bd"), "abcd")

    def test_counts_line(self):
        X = vmctl()
        line = X.counts_line("debian-12", {"facts": {"shell": "bash"}, "presence": {"a": "y", "b": "y", "c": "missing"}})
        self.assertTrue(line.startswith("debian-12: y 2 root 0 bb 0 sh 0 missing 1"), line)


class GuestReleaseFacts(unittest.TestCase):
    def test_reports_os_release_id_and_version_id(self):
        p = subprocess.run(["sh", str(P.GUEST_SCRIPT)], input="", capture_output=True, text=True, timeout=30)
        self.assertEqual(p.returncode, 0, p.stderr)
        facts = P.parse_presence(p.stdout)[0]
        self.assertIn("id", facts)
        self.assertIn("version_id", facts)
        if os.path.exists("/etc/os-release"):
            want = {}
            for ln in Path("/etc/os-release").read_text().splitlines():
                k, _, v = ln.partition("=")
                want[k] = v.strip().strip('"').strip("'")
            self.assertEqual((facts["id"], facts["version_id"]), (want.get("ID", ""), want.get("VERSION_ID", "")))



class Outputs(unittest.TestCase):
    def test_guest_package_scripts_are_posix_and_literal(self):
        for fam in ("apt", "dnf", "apk"):
            path = ROOT / f"labs/vm/probe_pkg_{fam}.sh"
            self.assertEqual(subprocess.run(["sh", "-n", str(path)]).returncode, 0, fam)

    def test_recorded_package_output_parses(self):
        for f in sorted((ROOT / "tests/fixtures/probe").glob("packages-*.txt")):
            got = P.parse_packages(f.read_text())
            self.assertTrue(got, f.name)
            for name, answers in got.items():
                self.assertRegex(name, P.PLAIN_NAME)
                for repo, pkg in answers:
                    self.assertRegex(P.resolve("missing", [(repo, pkg)], name), P.STATUS_RE)

    def test_committed_data_is_valid_and_covers_key_commands(self):
        systems, table = P.parse_tsv((ROOT / "availability.tsv").read_text())
        self.assertGreaterEqual(len(systems), 1)
        # Spec 6.4: the data may ship with a system that was never probed. Its #system line then has "?" for the
        # sha256, the date and the shell, and its whole column is "?". A system with a probe date must name its
        # image's full sha256.
        probed = [s for s in systems if s["date"] != "?"]
        self.assertGreaterEqual(len(probed), 1)
        for s in systems:
            if s["date"] == "?":
                self.assertEqual((s["sha256"], s["shell"]), ("?", "?"), s["id"])
                self.assertEqual({row[s["id"]] for row in table.values()}, {"?"}, s["id"])
            else:
                self.assertRegex(s["date"], r"\d{4}-\d{2}-\d{2}\Z", s["id"])
                self.assertRegex(s["sha256"], r"[0-9a-f]{64}\Z", s["id"])
        roadmap = json.loads((ROOT / "roadmap.json").read_text(encoding="utf-8-sig"))
        import command_decoder as C
        # Deviation from the plan's text (spec section 5 is binding): a name that only the Windows / macOS cards
        # carry is deliberately not probed (Get-Service, Sort-Object, macOS "log show"), so it has no row.
        _, cards = C.load_cards(str(ROOT))
        heads = lambda cs: {k.split()[0] for c in cs for k in c["keys"]}
        excluded_only = (heads(c for c in cards if c["file"] in P.EXCLUDED_FAMILIES)
                         - heads(c for c in cards if c["file"] not in P.EXCLUDED_FAMILIES))
        self.assertIn("get-service", excluded_only)
        for node in roadmap["nodes"]:
            for cmd in node.get("commands") or []:
                for words in C.segments(cmd):
                    w = words[0].lower()
                    if P.PLAIN_NAME.match(w) and w not in excluded_only:
                        self.assertIn(w, table, cmd)
                for w in P.wrappers_used(cmd):
                    if P.PLAIN_NAME.match(w) and w not in excluded_only:
                        self.assertIn(w, table, cmd)


def shim(d, name, body):
    """An executable stand-in named `name` in directory `d` (a fake sudo, dnf, apk ... for the guest scripts)."""
    path = Path(d) / name
    path.write_text("#!/bin/sh\n" + body)
    path.chmod(0o755)
    return path


SUDO = '[ "$1" = -n ] && shift\nexec "$@"\n'           # sudo -n / doas -n: run the command as it is


class PackageScripts(unittest.TestCase):
    """The three guest package scripts, run here with stand-ins for sudo/doas and the package manager: what they
    look up and how they read the answer. Nothing is installed or downloaded; the stand-ins print canned text."""
    NAMES = "g++\nld.so\nwith\nnosuch\nBad;Name\n"           # the last one is not a plain name: never looked up

    def run_pkg(self, fam, bindir, extra="", env=None):
        e = dict(os.environ, PATH=f"{bindir}:{os.environ['PATH']}", **(env or {}))
        p = subprocess.run(["sh", str(ROOT / f"labs/vm/probe_pkg_{fam}.sh"), extra], input=self.NAMES,
                           capture_output=True, text=True, env=e, timeout=60)
        return p

    def done_line(self, p, count=4):
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertEqual(p.stdout.rstrip("\n").split("\n")[-1], f"D\tdone\t{count}")

    def test_apt_reads_contents_literally(self):
        with tempfile.TemporaryDirectory() as d:
            contents = Path(d) / "Contents-amd64"
            contents.write_text("usr/bin/g++\t\t\tdevel/g++,universe/devel/pentium-builder\n"
                                "usr/bin/gxx\t\t\tdevel/decoy-regex\n"        # "g++" as a regex matches "gxx"? no: "g+" does
                                "usr/bin/ggg\t\t\tdevel/decoy-plus\n"
                                "usr/lib/ldXso\t\t\tlibs/decoy-dot\n"
                                "usr/bin/ldXso\t\t\tlibs/decoy-dot2\n"
                                "sbin/ld.so\t\t\tlibs/libc-bin\n"
                                "usr/bin/with space\t\t\tdevel/spacey\n"      # another file: not /usr/bin/with
                                "usr/bin/nosuch-extra\t\t\tdevel/prefix\n")
            log = Path(d) / "log"
            shim(d, "sudo", SUDO)
            shim(d, "apt-get", f'echo "apt-get $*" >> {log}\ncase "$*" in *indextargets*) echo {contents} ;; esac\n')
            helper = shim(d, "apt-helper", 'cat "$2"\n')
            p = self.run_pkg("apt", d, env={"PROBE_APT_HELPER": str(helper)})
            calls = log.read_text()
        self.done_line(p)
        self.assertEqual(P.parse_packages(p.stdout), {"g++": [("default", "g++"), ("default", "pentium-builder")],
                                                      "ld.so": [("default", "libc-bin")]})
        self.assertIn(" update", calls)
        self.assertIn("Identifier: Contents-probe", calls)
        # no extra component (Ubuntu): one update and one indextargets, both with the one temporary apt.conf
        self.assertEqual(len(calls.splitlines()), 2, calls)
        self.assertEqual(len(re.findall(r"-c \S*/apt\.conf ", calls)), 2, calls)
        self.assertNotIn("extra", calls)

    # Debian 12's cloud image, as read in a throwaway VM (owner decisions, Task 3): deb822 debian.sources with
    # mirror+file URIs; indextargets prints each configured deb entry once per index target, so lines repeat.
    DEB_REPOS = ("mirror+file:/etc/apt/mirrors/debian.list/ bookworm\n"
                 "mirror+file:/etc/apt/mirrors/debian.list/ bookworm\n"
                 "mirror+file:/etc/apt/mirrors/debian.list/ bookworm-updates\n"
                 "mirror+file:/etc/apt/mirrors/debian.list/ bookworm-backports\n"
                 "mirror+file:/etc/apt/mirrors/debian-security.list/ bookworm-security\n")

    def apt_extra_shims(self, d, extra_files=True):
        """Stand-ins for the Debian case: the default config's Contents and the extra component's, told apart by
        the -c file. Each update call snapshots the temporary directory, so the test can read what was written."""
        d = Path(d)
        (d / "Contents-amd64").write_text("usr/bin/g++\t\t\tdevel/g++\n")
        (d / "Contents-contrib").write_text("usr/bin/nosuch\t\t\tcontrib/admin/nosuch-tools\n"
                                            "usr/bin/nosuchX\t\t\tcontrib/admin/decoy-prefix\n"
                                            "usr/bin/g++\t\t\tcontrib/devel/g++-contrib\n")
        (d / "repos").write_text(self.DEB_REPOS)
        log = d / "log"
        listed = f"echo {d / 'Contents-contrib'}" if extra_files else ":"
        shim(d, "sudo", SUDO)
        shim(d, "apt-get", f'echo "apt-get $*" >> {log}\n'
                           f'case "$*" in\n'
                           f'  *extra.conf*update*) cp -r "$(dirname "$2")" {d}/snap ;;\n'
                           f'  *extra.conf*indextargets*) {listed} ;;\n'
                           f'  *indextargets*Created-By*) cat {d}/repos ;;\n'
                           f'  *indextargets*) echo {d / "Contents-amd64"} ;;\n'
                           f'esac\n')
        return log, shim(d, "apt-helper", 'cat "$2"\n')

    def test_apt_asks_an_extra_component_in_its_own_temporary_config(self):
        with tempfile.TemporaryDirectory() as d:
            log, helper = self.apt_extra_shims(d)
            p = self.run_pkg("apt", d, extra="contrib", env={"PROBE_APT_HELPER": str(helper)})
            calls = log.read_text().splitlines()
            snap = Path(d) / "snap"
            conf = (snap / "extra.conf").read_text()
            sources = (snap / "extra" / "sources.list").read_text()
            parts = sorted((snap / "extra" / "parts").iterdir())
            tmp = re.search(r"-c (/tmp/probe-pkg\.\w+)/extra\.conf", "\n".join(calls)).group(1)
        self.done_line(p)
        self.assertEqual({k: sorted(v) for k, v in P.parse_packages(p.stdout).items()},
                         {"g++": [("contrib", "g++-contrib"), ("default", "g++")],
                          "nosuch": [("contrib", "nosuch-tools")]})      # literal: the "nosuchX" line is not nosuch
        # the default pass first, exactly as without an extra component; then the deb entries it configured
        self.assertRegex(calls[0], r"-c \S*/apt\.conf .* update$")
        self.assertRegex(calls[1], r"-c \S*/apt\.conf indextargets .*Identifier: Contents-probe")
        self.assertRegex(calls[2], r"-c \S*/apt\.conf indextargets .*Created-By: Packages")
        self.assertRegex(calls[3], r"-c \S*/extra\.conf .* update$")
        self.assertRegex(calls[4], r"-c \S*/extra\.conf indextargets .*Identifier: Contents-probe")
        self.assertEqual(len(calls), 5)
        # the component's own sources: the same archives and suites, once each, that component only
        self.assertEqual(sources, "deb mirror+file:/etc/apt/mirrors/debian-security.list/ bookworm-security contrib\n"
                                  "deb mirror+file:/etc/apt/mirrors/debian.list/ bookworm contrib\n"
                                  "deb mirror+file:/etc/apt/mirrors/debian.list/ bookworm-backports contrib\n"
                                  "deb mirror+file:/etc/apt/mirrors/debian.list/ bookworm-updates contrib\n")
        self.assertEqual(parts, [])                                      # the guest's sources.list.d is not read
        # the guest's own configuration, lists and caches are never used for it, and the Contents targets are
        # those of the default pass
        self.assertIn('Acquire::IndexTargets::deb::Contents-probe {', conf)
        for line in (f'Dir::Etc::sourcelist "{tmp}/extra/sources.list";',
                     f'Dir::Etc::sourceparts "{tmp}/extra/parts";',
                     f'Dir::State::lists "{tmp}/extra/lists";',
                     'Dir::Cache::pkgcache "";', 'Dir::Cache::srcpkgcache "";'):
            self.assertIn(line, conf.splitlines())
        self.assertFalse(Path(tmp).exists())                             # removed afterwards

    def test_recorded_debian_contrib_answer(self):
        # the real output of `sh probe_pkg_apt.sh contrib` for Debian 12's 304 missing names (a throwaway VM,
        # owner decisions Task 3): the default answers are the earlier fixture's, plus two contrib answers
        got = P.parse_packages((ROOT / "tests/fixtures/probe/packages-apt-contrib.txt").read_text())
        default = P.parse_packages((ROOT / "tests/fixtures/probe/packages-apt.txt").read_text())
        self.assertEqual({n for n, a in got.items() if any(r == "contrib" for r, _ in a)}, {"zfs", "zpool"})
        for n in ("zfs", "zpool"):
            self.assertEqual(sorted(got[n]), [("contrib", "zfsutils-linux"), ("default", "zfs-fuse")])
            self.assertEqual(P.resolve("missing", got[n], n), "pkg:zfs-fuse")   # the override points at contrib
        self.assertEqual({n: [x for x in a if x[0] == "default"] for n, a in got.items()}, default)

    def test_apt_extra_component_must_exist_and_be_a_plain_id(self):
        with tempfile.TemporaryDirectory() as d:
            log, helper = self.apt_extra_shims(d, extra_files=False)    # e.g. "epel": no archive has it
            p = self.run_pkg("apt", d, extra="epel", env={"PROBE_APT_HELPER": str(helper)})
            self.assertEqual((p.returncode, "D\t" in p.stdout), (1, False))
            self.assertIn("component 'epel'", p.stderr)
            log.write_text("")
            for bad in ("Bad;id", "-x", "con trib", "../x"):
                p = self.run_pkg("apt", d, extra=bad, env={"PROBE_APT_HELPER": str(helper)})
                self.assertEqual((p.returncode, "D\t" in p.stdout), (1, False), bad)
            self.assertEqual(log.read_text(), "")                        # refused before apt is called

    def test_apt_fails_without_contents_or_update(self):
        with tempfile.TemporaryDirectory() as d:
            shim(d, "sudo", SUDO)
            shim(d, "apt-get", 'case "$*" in *update*) exit 0 ;; esac\n')     # no Contents file offered
            p = self.run_pkg("apt", d, env={"PROBE_APT_HELPER": "/bin/false"})
            self.assertEqual(p.returncode, 1)
            self.assertNotIn("D\t", p.stdout)
            shim(d, "apt-get", 'case "$*" in *update*) exit 100 ;; esac\n')
            self.assertEqual(self.run_pkg("apt", d).returncode, 1)
            self.assertEqual(self.run_pkg("apt", d, extra="contrib").returncode, 1)  # the default pass fails first

    ANSWER = ("gcc-c++\n/usr/bin/c++\n/usr/bin/g++\n/usr/share/man/man1/g++.1.gz\n\n"
              "decoy-regex\n/usr/bin/gxx\n/usr/bin/ggg\n\ndecoy-dot\n/usr/bin/ldXso\n\n"
              "glibc\n/sbin/ld.so\n/usr/sbin/ld.so\n\nspacey\n/usr/bin/with space\n\n")

    def dnf_shims(self, d, version):
        log = Path(d) / "log"
        shim(d, "sudo", SUDO)
        shim(d, "dnf", f'case "$*" in --version*) echo "{version}" ;; *makecache*) exit 0 ;;\n'
                       f'*repoquery*) printf "%s\\n" "$*" >> {log}; printf "%s" "$DNF_ANSWER" ;; esac\n')
        return log

    def test_dnf5_and_dnf4_query_every_path_in_one_process_and_match_literally(self):
        for version, want in (("dnf5 version 5.4.6.0", "--file=/usr/bin/g++,/bin/g++,/usr/sbin/g++,/sbin/g++,"),
                              ("4.14.0", "--file /usr/bin/g++ /bin/g++ /usr/sbin/g++ /sbin/g++ /usr/bin/ld.so")):
            with tempfile.TemporaryDirectory() as d:
                log = self.dnf_shims(d, version)
                p = self.run_pkg("dnf", d, env={"DNF_ANSWER": self.ANSWER})
                calls = log.read_text().splitlines()
            self.done_line(p)
            self.assertEqual(P.parse_packages(p.stdout), {"g++": [("default", "gcc-c++")],
                                                          "ld.so": [("default", "glibc")]}, version)
            self.assertEqual(len(calls), 1, version)                   # one repoquery for all names
            self.assertIn(want, calls[0], version)
            self.assertNotIn("Bad;Name", calls[0])

    OS_RELEASE = ROOT / "tests/fixtures/probe/os-release-rocky-9"     # never the host's own /etc/os-release

    def test_dnf_asks_the_extra_repository_in_a_second_query(self):
        with tempfile.TemporaryDirectory() as d:
            log = self.dnf_shims(d, "dnf5 version 5.4.6.0")
            p = self.run_pkg("dnf", d, extra="epel", env={"DNF_ANSWER": self.ANSWER,
                                                           "PROBE_OS_RELEASE": str(self.OS_RELEASE)})
            calls = log.read_text().splitlines()
        self.done_line(p)
        self.assertEqual(P.parse_packages(p.stdout)["g++"], [("default", "gcc-c++"), ("epel", "gcc-c++")])
        self.assertEqual(len(calls), 2)
        self.assertRegex(calls[1], r"--repofrompath=epel,https://dl\.fedoraproject\.org/pub/epel/9/Everything/")
        self.assertIn("--repo=epel", calls[1])
        self.assertNotIn("--repo", calls[0])

    def test_dnf_extra_repository_needs_a_release_number(self):     # a host without VERSION_ID is not asked
        with tempfile.TemporaryDirectory() as d:
            log = self.dnf_shims(d, "dnf5 version 5.4.6.0")
            rel = Path(d) / "os-release"
            rel.write_text('ID="rolling"\n')
            p = self.run_pkg("dnf", d, extra="epel", env={"DNF_ANSWER": self.ANSWER, "PROBE_OS_RELEASE": str(rel)})
        self.assertEqual((p.returncode, "D\t" in p.stdout), (1, False))
        self.assertIn("cannot read the release", p.stderr)

    def test_dnf_failures_give_no_done_line(self):
        with tempfile.TemporaryDirectory() as d:
            shim(d, "sudo", SUDO)
            shim(d, "dnf", 'case "$*" in *makecache*) exit 1 ;; esac\n')
            p = self.run_pkg("dnf", d)
            self.assertEqual((p.returncode, "D\t" in p.stdout), (1, False))
            shim(d, "dnf", 'case "$*" in *repoquery*) exit 1 ;; esac\n')
            self.assertEqual(self.run_pkg("dnf", d).returncode, 1)
            self.assertEqual(self.run_pkg("dnf", d, extra="rpmfusion").returncode, 1)   # an unknown extra repo

    def test_apk_queries_cmd_provides_and_matches_literally(self):
        answer = ("# 4 items\n- name: g++\n  provides: # 2 items\n    - cmd:c++=15.2.0-r5\n    - cmd:g++=15.2.0-r5\n"
                  "- name: decoy-regex\n  provides: # 1 items\n    - cmd:gxx=1.0-r0\n"
                  "- name: decoy-dot\n  provides: # 1 items\n    - cmd:ldXso=1.0-r0\n"
                  "- name: musl-utils\n  provides: # 1 items\n    - cmd:ld.so\n")
        with tempfile.TemporaryDirectory() as d:
            log = Path(d) / "log"
            shim(d, "doas", SUDO)
            shim(d, "apk", f'case "$1" in update) exit 0 ;; query) printf "%s\\n" "$*" >> {log}; printf "%s" "$APK_ANSWER" ;; esac\n')
            p = self.run_pkg("apk", d, env={"APK_ANSWER": answer})
            calls = log.read_text().splitlines()
            self.done_line(p)
            self.assertEqual(P.parse_packages(p.stdout), {"g++": [("default", "g++")], "ld.so": [("default", "musl-utils")]})
            self.assertEqual(len(calls), 1)
            self.assertIn("--match provides", calls[0])
            self.assertTrue(calls[0].endswith("cmd:g++ cmd:ld.so cmd:with cmd:nosuch"), calls[0])
            shim(d, "apk", 'case "$1" in update) exit 1 ;; esac\n')
            self.assertEqual(self.run_pkg("apk", d).returncode, 1)
            self.assertEqual(self.run_pkg("apk", d, extra="testing").returncode, 1)

    def test_scripts_look_in_the_same_four_places_as_file_paths(self):
        for fam in ("apt", "dnf", "apk"):
            src = (ROOT / f"labs/vm/probe_pkg_{fam}.sh").read_text()
            for path in P.file_paths("NAME"):
                d = path[:-len("NAME")]                                # "/usr/bin/", "/bin/", ...
                want = {"apt": f'"{d[1:]}" $0', "dnf": f'"{d}" $0', "apk": f" {d[1:]}"}[fam]   # apk: cmd: provides
                self.assertIn(want, src, fam)
            self.assertNotRegex(src, r"\b(apt-get|apt|dnf|apk) (-\S+ )*(install|add)\b", fam)   # nothing installed


class PackagePass(unittest.TestCase):
    """probe_system's package pass with a fake VM: what is sent, and how the guest's answer is trusted."""

    def setUp(self):
        self.X = vmctl()

    def probe(self, rows, pkg_answer, system=None, shell="bash"):
        X = self.X
        FakeVM.made, FakeVM.Abort, FakeVM.copy_fails = [], X.Abort, False
        FakeVM.boot_fails = staticmethod(lambda name: False)
        out = GUEST_OUT.replace("S\tshell\tbash", f"S\tshell\t{shell}")
        FakeVM.answer = staticmethod(lambda remote: out.format(ver="12", rows=rows))
        FakeVM.pkg = staticmethod(pkg_answer)
        fake_dx(X)
        X.VM, X.ensure_key = FakeVM, lambda: "ssh-ed25519 AAAA test"
        X.fetch_image = lambda system, download: "a" * 64
        system = dict({"id": "debian-12", "label": "Debian 12", "seed": "cloud-init", "user": "debian",
                       "image_name": "d.qcow2", "os_release": {"ID": "debian", "VERSION_ID": "12"},
                       "family": "apt", "extra_repo": None}, **(system or {}))
        names = [ln.split("\t")[1] for ln in rows.splitlines()]
        return system, names

    ROWS = "P\tlsb_release\tmissing\nP\tss\ty\nP\tg++\tmissing\nP\tcd\tsh\n"

    def test_only_missing_names_are_asked_and_answers_become_statuses(self):
        system, names = self.probe(self.ROWS, lambda vm, remote: (0, "K\tlsb_release\tdefault\tlsb-release\n"
                                                                     "D\tdone\t2\n"))
        with tempfile.TemporaryDirectory() as d:
            got = self.X.probe_system(system, names, Path(d) / "debian-12")
            kept = (Path(d) / "debian-12" / "packages.txt").read_text()
        (vm,) = FakeVM.made
        sent = dict(vm.calls)
        self.assertEqual(sent["cat > /tmp/probe_missing"], "lsb_release\ng++\n")
        self.assertEqual(sent["cat > /tmp/probe_pkg.sh"], (ROOT / "labs/vm/probe_pkg_apt.sh").read_text())
        self.assertIn("sh /tmp/probe_pkg.sh '' < /tmp/probe_missing", [r for r, _ in vm.calls])
        self.assertEqual(got["packages"], {"lsb_release": [("default", "lsb-release")]})
        self.assertEqual(got["status"], {"lsb_release": "pkg:lsb-release", "ss": "y", "g++": "-", "cd": "sh"})
        self.assertIn("K\tlsb_release\tdefault\tlsb-release", kept)

    def test_the_extra_repository_id_is_passed_and_its_answers_kept(self):
        system, names = self.probe(self.ROWS, lambda vm, remote: (0, "K\tg++\tepel\tgcc-c++\nD\tdone\t2\n"),
                                   system={"family": "dnf", "extra_repo": {"id": "epel", "enable": "x"}})
        got = self.X.probe_system(system, names, None)
        (vm,) = FakeVM.made
        self.assertIn("sh /tmp/probe_pkg.sh epel < /tmp/probe_missing", [r for r, _ in vm.calls])
        self.assertEqual(dict(vm.calls)["cat > /tmp/probe_pkg.sh"], (ROOT / "labs/vm/probe_pkg_dnf.sh").read_text())
        self.assertEqual(got["status"]["g++"], "extra:epel:gcc-c++")

    def test_debian_contrib_is_passed_to_the_apt_script_and_a_default_answer_still_wins(self):
        answer = ("K\tg++\tcontrib\tg++-contrib\nK\tlsb_release\tcontrib\tlsb-contrib\n"
                  "K\tlsb_release\tdefault\tlsb-release\nD\tdone\t2\n")
        system, names = self.probe(self.ROWS, lambda vm, remote: (0, answer),
                                   system={"extra_repo": {"id": "contrib", "enable": "x"}})
        got = self.X.probe_system(system, names, None)
        (vm,) = FakeVM.made
        self.assertIn("sh /tmp/probe_pkg.sh contrib < /tmp/probe_missing", [r for r, _ in vm.calls])
        self.assertEqual(dict(vm.calls)["cat > /tmp/probe_pkg.sh"], (ROOT / "labs/vm/probe_pkg_apt.sh").read_text())
        self.assertEqual((got["status"]["g++"], got["status"]["lsb_release"]),
                         ("extra:contrib:g++-contrib", "pkg:lsb-release"))

    def test_guest_answers_are_validated_before_use(self):
        answer = ("K\tlsb_release\tevil\tlsb-release\n"            # a repository this system does not have
                  "K\tss\tdefault\tiproute2\n"                     # a name that was not asked (present)
                  "K\tnot-asked\tdefault\tx\n"
                  "K\tg++\tdefault\t$(reboot)\n"                   # not a package name
                  "K\tg++\tdefault\tg++\textra\n"                  # five fields
                  "K\tg++\tdefault\tg++\n"
                  "D\tdone\t2\n")
        system, names = self.probe(self.ROWS, lambda vm, remote: (0, answer))
        got = self.X.probe_system(system, names, None)
        self.assertEqual(got["packages"], {"g++": [("default", "g++")]})
        self.assertEqual(got["status"], {"lsb_release": "-", "ss": "y", "g++": "pkg:g++", "cd": "sh"})

    def test_an_unfinished_package_pass_records_nothing(self):
        many = "".join(f"P\tn{i}\tmissing\n" for i in range(25))
        for rows, answer, want in (
                (self.ROWS, (1, "K\tg++\tdefault\tg++\n"), "package pass exited 1"),
                (self.ROWS, (0, "K\tg++\tdefault\tg++\n"), "did not finish"),            # no D line
                (self.ROWS, (0, "D\tdone\t1\n"), "did not finish"),                     # answered 1 of 2
                (self.ROWS, (0, "D\tdone\t2\nK\tg++\tdefault\tg++\n"), "did not finish"),  # D is not last
                (many, (0, "D\tdone\t25\n"), "no package for any")):                   # an empty answer for 25
            system, names = self.probe(rows, lambda vm, remote, a=answer: a)
            results, not_probed = self.X.run_probe([system], names)
            self.assertEqual(results, {}, want)
            self.assertIn(want, not_probed["debian-12"])
            self.assertTrue(FakeVM.made[0].stopped)

    def test_no_missing_name_skips_the_package_pass(self):
        system, names = self.probe("P\tss\ty\nP\tcd\tsh\n", lambda vm, remote: self.fail("asked"))
        got = self.X.probe_system(system, names, None)
        self.assertEqual((got["packages"], got["status"]), ({}, {"ss": "y", "cd": "sh"}))
        self.assertFalse(any("probe_pkg" in r for r, _ in FakeVM.made[0].calls))

    def test_a_shell_name_that_is_not_plain_is_not_recorded(self):
        for shell in ("ba sh", "bash;x", "/bin/bash", "", "BASH"):
            system, names = self.probe(self.ROWS, lambda vm, remote: (0, "D\tdone\t2\n"), shell=shell)
            results, not_probed = self.X.run_probe([system], names)
            self.assertEqual(results, {}, shell)
            self.assertIn("shell", not_probed["debian-12"], shell)
        self.assertTrue(P.SHELL_RE.match("busybox") and P.SHELL_RE.match("bash") and P.SHELL_RE.match("ksh93+x"))
        for bad in ("ba\tsh", "a b", "", "/bin/sh", "Bash"):
            self.assertIsNone(P.SHELL_RE.match(bad), bad)


def header(i, shell="bash", sha="a"):
    return {"id": i, "label": i.upper(), "image": f"{i}.img", "sha256": sha * 64, "check": "https-sums",
            "date": "2026-11-20", "shell": shell, "install": "x {pkg}"}


class Assemble(unittest.TestCase):
    """Building the table: resolve -> apply_overrides -> merge_columns -> derive_bash (on the merged table)."""
    IDS = ["deb", "alp"]

    def test_a_partial_run_derives_bash_from_the_kept_columns(self):
        old = {"shopt": {"deb": "sh", "alp": "bash"}, "ss": {"deb": "y", "alp": "bb"}}
        new = {"shopt": {"alp": "pkg:bash"}, "ss": {"alp": "bb"}}             # only Alpine probed this run
        table, applied = P.assemble(old, new, ["alp"], self.IDS, ["shopt", "ss"], {"deb": "bash", "alp": "busybox"}, [])
        self.assertEqual(table["shopt"], {"deb": "sh", "alp": "bash"})      # Debian's kept "sh" is the evidence
        self.assertEqual(applied, [])
        alone = {"shopt": {"alp": "pkg:bash"}}
        P.derive_bash(alone, {"alp": "busybox"})                            # deriving on this run's table alone
        self.assertEqual(alone["shopt"]["alp"], "pkg:bash")                 # would leave the wrong note

    def test_a_system_not_probed_keeps_its_column(self):
        old = {"ss": {"deb": "y", "alp": "bb"}, "htop": {"deb": "pkg:htop", "alp": "pkg:htop"}}
        new = {"ss": {"deb": "root"}, "htop": {"deb": "y"}, "new": {"deb": "y"}}
        table, _ = P.assemble(old, new, ["deb"], self.IDS, ["htop", "new", "ss"], {"deb": "bash", "alp": "busybox"}, [])
        self.assertEqual(table, {"ss": {"deb": "root", "alp": "bb"}, "htop": {"deb": "y", "alp": "pkg:htop"},
                                 "new": {"deb": "y", "alp": "?"}})

    def test_overrides_stay_authoritative_after_derive_bash(self):
        ov = P.parse_overrides("shopt\talp\tpkg:bash\tthe bash package gives shopt\n"
                               "kubectl\t*\tvendor\tfrom the Kubernetes repository\n"
                               "apt\talp\tother\tDebian-family package manager\n")
        old = {"shopt": {"deb": "sh", "alp": "-"}, "kubectl": {"deb": "-", "alp": "-"}, "apt": {"deb": "y", "alp": "-"}}
        new = {"shopt": {"alp": "-"}, "kubectl": {"alp": "pkg:kubectl"}, "apt": {"alp": "pkg:apt"}}
        table, applied = P.assemble(old, new, ["alp"], self.IDS, ["apt", "kubectl", "shopt"],
                                    {"deb": "bash", "alp": "busybox"}, ov)
        self.assertEqual(table["shopt"]["alp"], "pkg:bash")                 # derive_bash did not clobber it
        self.assertEqual(table["kubectl"], {"deb": "-", "alp": "vendor"})   # this run's column only
        self.assertEqual(table["apt"], {"deb": "y", "alp": "other"})
        self.assertEqual(sorted((a["name"], a["system"], a["status"]) for a in applied),
                         [("apt", "alp", "other"), ("kubectl", "alp", "vendor"), ("shopt", "alp", "pkg:bash")])

    def test_an_earlier_override_in_a_kept_column_is_not_clobbered(self):
        ov = P.parse_overrides("shopt\talp\tpkg:bash\tthe bash package gives shopt\n")
        old = {"shopt": {"deb": "-", "alp": "pkg:bash"}}
        new = {"shopt": {"deb": "sh"}}                                      # Debian probed: shopt is a builtin
        table, applied = P.assemble(old, new, ["deb"], self.IDS, ["shopt"], {"deb": "bash", "alp": "busybox"}, ov)
        self.assertEqual(table["shopt"], {"deb": "sh", "alp": "pkg:bash"})
        self.assertEqual(applied, [])
        table, _ = P.assemble(old, new, ["deb"], self.IDS, ["shopt"], {"deb": "bash", "alp": "busybox"}, [])
        self.assertEqual(table["shopt"]["alp"], "bash")                     # without the override: derived


class WriteOutputs(unittest.TestCase):
    """cmd_probe's last step: one atomic write of availability.tsv and a scrubbed report."""

    def setUp(self):
        self.X = vmctl()
        self.X.log = lambda *a, **k: None
        self.systems = [{"id": i, "label": i.upper(), "image_name": f"{i}.img", "check": {"kind": "https-sums"},
                         "install": "x {pkg}"} for i in ("deb", "alp", "new")]
        self.pl = {"names": ["shopt", "ss"], "skipped": [], "excluded_cards": []}

    def result(self, shell, status):
        return {"sha256": "b" * 64, "facts": {"shell": shell}, "presence": {}, "packages": {}, "status": status}

    def write(self, old, results, not_probed, overrides=()):
        with tempfile.TemporaryDirectory() as d:
            avail = Path(d) / "availability.tsv"
            writes = []
            real = P.write_atomic
            P.write_atomic = lambda path, text: (writes.append(path), real(path, text))
            try:
                rep = self.X.write_outputs(self.systems, results, not_probed, self.pl, old, list(overrides),
                                           "2026-11-21", 125.0, uses={}, avail=avail, reports=Path(d) / "reports")
            finally:
                P.write_atomic = real
            return writes, P.parse_tsv(avail.read_text()), rep.name, rep.read_text()

    def test_one_write_and_kept_columns(self):
        old = ([header("deb", sha="c"), header("alp", shell="busybox", sha="c")],
               {"shopt": {"deb": "sh", "alp": "bash"}, "ss": {"deb": "y", "alp": "bb"}, "gone": {"deb": "y", "alp": "y"}})
        home = str(Path.home())
        writes, (systems, table), name, text = self.write(
            old, {"alp": self.result("busybox", {"shopt": "pkg:bash", "ss": "-"})},
            {"deb": f"deb: timed out in {home}/x"})
        self.assertEqual([w.name for w in writes], ["availability.tsv", "availability-2026-11-21.md"])   # both atomic
        self.assertEqual([s["id"] for s in systems], ["deb", "alp", "new"])
        self.assertEqual(systems[0], header("deb", sha="c"))               # not probed this run: header kept
        self.assertEqual((systems[1]["sha256"], systems[1]["date"], systems[1]["shell"]), ("b" * 64, "2026-11-21", "busybox"))
        self.assertEqual((systems[2]["sha256"], systems[2]["shell"]), ("?", "?"))   # never probed: column of ?
        self.assertEqual(table, {"shopt": {"deb": "sh", "alp": "bash", "new": "?"},
                                 "ss": {"deb": "y", "alp": "-", "new": "?"}})     # "gone" left the probe list
        self.assertEqual(name, "availability-2026-11-21.md")
        self.assertNotIn(home, text)
        self.assertIn("timed out in ~/x", text)
        self.assertIn("2 min 5 s", text)

    def test_probe_check_lists_names_without_a_result_and_needs_no_docker(self):
        X = self.X
        X.run = lambda *a, **k: self.fail("docker was called")
        X.P = P
        names = P.probe_list(str(ROOT))["names"]
        with tempfile.TemporaryDirectory() as d:
            avail = Path(d) / "availability.tsv"
            table = {n: {"deb": "y"} for n in names}
            avail.write_text(P.render_tsv([header("deb")], table))
            X.AVAILABILITY = avail
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(X.main(["probe", "--check"]), 0)
            table[names[0]] = {"deb": "?"}
            del table[names[1]]
            avail.write_text(P.render_tsv([header("deb")], table))
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                self.assertEqual(X.main(["probe", "--check"]), 1)
            self.assertIn(f"{names[0]}: not probed on any system", buf.getvalue())
            self.assertIn(f"{names[1]}: no row", buf.getvalue())
            avail.unlink()
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(X.main(["probe", "--check"]), 1)


CONTROL_RE = r"[\x00-\x09\x0b-\x1f\x7f-\x9f]"          # every control character except the line feed


class FinalReviewFixes(unittest.TestCase):
    """The final whole-branch review's fix wave (a863f09..cccbcb9)."""

    def setUp(self):
        self.X = vmctl()
        self.X.log = lambda *a, **k: None

    # I3: a guest's serial console (wait_ssh's Abort carries 25 lines of it) never reaches the public report raw
    def test_report_reasons_lose_terminal_control_characters(self):
        reason = "fed: no SSH after 420s; serial log tail:\n\x1b[1;31mFAILED\x1b[0m boot\x07\r\n\x00tab\there\x9b"
        md = P.render_report("2026-11-21", PackagesAndReportRulings.SYSTEMS, {"n": {"deb": "vendor", "alp": "-"}},
                             {}, {"names": [], "skipped": [], "excluded_cards": []},
                             [{"name": "n", "system": "deb", "status": "vendor", "reason": "a\x1b[2Jb\x07"}],
                             {"fed": reason})
        self.assertNotRegex(md, CONTROL_RE)
        self.assertIn("- `fed`: fed: no SSH after 420s; serial log tail: [1;31mFAILED[0m boot tab here", md)
        self.assertIn("| n | deb | vendor | a[2Jb |", md)

    def test_an_aborted_systems_serial_tail_is_clean_in_the_written_report(self):
        X = self.X
        def fake(system, names, host_dir=None):
            if system["id"] == "deb":
                raise X.Abort("deb: no SSH after 420s; serial log tail:\n\x1b[1;31m[FAILED]\x1b[0m sshd\x07\n")
            return {"sha256": "b" * 64, "facts": {"shell": "busybox"}, "presence": {}, "packages": {},
                    "status": {"shopt": "pkg:bash", "ss": "bb"}}
        systems = [{"id": i, "label": i.upper(), "image_name": f"{i}.img", "check": {"kind": "https-sums"},
                    "install": "x {pkg}"} for i in ("deb", "alp")]
        results, not_probed = X.run_probe(systems, ["shopt", "ss"], probe_one=fake)
        with tempfile.TemporaryDirectory() as d:
            rep = X.write_outputs(systems, results, not_probed, {"names": ["shopt", "ss"], "skipped": [],
                                  "excluded_cards": []}, ([], {}), [], "2026-11-21", 1.0, uses={},
                                  avail=Path(d) / "availability.tsv", reports=Path(d))
            text = rep.read_text()
        self.assertNotRegex(text, CONTROL_RE)
        self.assertIn("[1;31m[FAILED][0m sshd", text)

    # M-host-test is in PackageScripts (PROBE_OS_RELEASE)

    # cheap 1: the host user name is scrubbed from free text only, never from table data, ids or image names
    def test_a_host_user_named_like_a_system_does_not_corrupt_the_report(self):
        X = self.X
        systems = [{"id": "ubuntu-24.04", "label": "Ubuntu 24.04 LTS",
                    "image_name": "ubuntu-24.04-server-cloudimg-amd64.img", "check": {"kind": "gpg-detached"},
                    "install": "sudo apt install {pkg}"},
                   {"id": "debian-12", "label": "Debian 12", "image_name": "debian-12.qcow2",
                    "check": {"kind": "https-sums"}, "install": "sudo apt install {pkg}"}]
        results = {"ubuntu-24.04": {"sha256": "b" * 64, "facts": {"shell": "bash"}, "presence": {}, "packages": {},
                                    "status": {"ubuntu": "-", "ss": "y"}}}
        home = str(Path.home())
        not_probed = {"debian-12": f"debian-12: a log in {home}/x was written by ubuntu"}
        pl = {"names": ["ss", "ubuntu"], "skipped": [], "excluded_cards": []}
        ov = P.parse_overrides("ubuntu\tubuntu-24.04\tvendor\tthe ubuntu word in a reason\n")
        with mock.patch("getpass.getuser", return_value="ubuntu"), tempfile.TemporaryDirectory() as d:
            self.assertEqual(X.scrub("ubuntu ran it"), "user ran it")            # logs: still scrubbed
            rep = X.write_outputs(systems, results, not_probed, pl, ([], {}), ov, "2026-11-21", 1.0,
                                  uses={"01-a.md": {"ubuntu"}}, avail=Path(d) / "availability.tsv", reports=Path(d))
            text = rep.read_text()
            tsv = (Path(d) / "availability.tsv").read_text()
        for kept in ("| Ubuntu 24.04 LTS | ubuntu-24.04-server-cloudimg-amd64.img |", "- `ubuntu`: `Ubuntu 24.04 LTS`",
                     "| ubuntu | ubuntu-24.04 | vendor |", "`ubuntu-24.04`"):
            self.assertIn(kept, text)
        self.assertIn("a log in ~/x was written by user", text)                  # the free-text reason
        self.assertNotIn(home, text)
        self.assertIn("#system\tubuntu-24.04\tUbuntu 24.04 LTS\tubuntu-24.04-server-cloudimg-amd64.img", tsv)

    # cheap 2: a byte that is not UTF-8 does not end the run
    def test_run_decodes_utf8_with_replacement(self):
        p = self.X.run([sys.executable, "-c", "import sys; sys.stdout.buffer.write(b'a\\xffb'); "
                                              "sys.stderr.buffer.write(b'\\xfe')"])
        self.assertEqual((p.stdout, p.stderr), ("a�b", "�"))

    def test_an_unexpected_error_skips_only_that_system(self):
        X = self.X
        def fake(system, names, host_dir=None):
            if system["id"] == "b":
                raise UnicodeDecodeError("utf-8", b"\xff", 0, 1, "invalid start byte")
            return {"sha256": "0" * 64, "facts": {}, "presence": {}, "packages": {}}
        results, not_probed = X.run_probe([{"id": "a"}, {"id": "b"}, {"id": "c"}], [], probe_one=fake)
        self.assertEqual(sorted(results), ["a", "c"])
        self.assertTrue(not_probed["b"].startswith("b: "), not_probed["b"])
        self.assertIn("UnicodeDecodeError", not_probed["b"])
        def interrupted(system, names, host_dir=None):
            raise KeyboardInterrupt
        with self.assertRaises(KeyboardInterrupt):                              # Ctrl-C still stops the run
            X.run_probe([{"id": "a"}], [], probe_one=interrupted)

    # cheap 3: "sh" is evidence of a bash builtin only when it is "sh" on every probed bash system
    def test_derive_bash_needs_sh_on_every_probed_bash_system(self):
        shells = {"ubu": "bash", "rocky": "bash", "alp": "busybox"}
        t = {"which": {"ubu": "y", "rocky": "sh", "alp": "-"},        # Rocky: an exported shell function
             "shopt": {"ubu": "sh", "rocky": "sh", "alp": "pkg:bash"},
             "late": {"ubu": "sh", "rocky": "?", "alp": "-"},          # not probed on Rocky yet: Ubuntu decides
             "none": {"ubu": "?", "rocky": "?", "alp": "-"}}
        P.derive_bash(t, shells)
        self.assertEqual(t["which"]["alp"], "-")
        self.assertEqual(t["shopt"]["alp"], "bash")
        self.assertEqual(t["late"]["alp"], "bash")
        self.assertEqual(t["none"]["alp"], "-")

    # cheap 6: a label or install command with a tab or line break is refused before anything runs
    def test_load_systems_refuses_tabs_and_line_breaks_in_label_and_install(self):
        X = self.X
        good = json.loads((ROOT / "labs/vm/systems.json").read_text())
        for bad in ({"label": "Ubuntu\t24.04"}, {"label": "Ubuntu\n24.04"}, {"label": "Ubuntu\r"},
                    {"install": "sudo apt install {pkg}\n"}, {"install": "sudo\tapt install {pkg}"}, {"label": 5}):
            data = json.loads(json.dumps(good))
            data["systems"][0].update(bad)
            with tempfile.TemporaryDirectory() as d:
                path = Path(d) / "systems.json"
                path.write_text(json.dumps(data))
                with self.assertRaises(X.Abort, msg=bad):
                    X.load_systems(path)

    def test_a_table_that_cannot_be_rendered_is_a_clean_error(self):
        X = self.X
        systems = [{"id": "deb", "label": "Deb\tian", "image_name": "d.img", "check": {"kind": "https-sums"},
                    "install": "x {pkg}"}]
        results = {"deb": {"sha256": "b" * 64, "facts": {"shell": "bash"}, "presence": {}, "packages": {},
                           "status": {"ss": "y"}}}
        with tempfile.TemporaryDirectory() as d:
            avail = Path(d) / "availability.tsv"
            with self.assertRaises(X.Abort) as cm:
                X.write_outputs(systems, results, {}, {"names": ["ss"], "skipped": [], "excluded_cards": []},
                                ([], {}), [], "2026-11-21", 1.0, uses={}, avail=avail, reports=Path(d))
            self.assertFalse(avail.exists())
            self.assertEqual(sorted(p.name for p in Path(d).iterdir()), [])
        self.assertIn("tab", str(cm.exception))

    # cheap 9: availability.tsv's systems are systems.json's, in order, with the same images
    def test_committed_data_names_the_systems_json_entries(self):
        systems, _ = P.parse_tsv((ROOT / "availability.tsv").read_text(encoding="utf-8"))
        entries = self.X.load_systems()
        self.assertEqual([(s["id"], s["image"]) for s in systems], [(s["id"], s["image_name"]) for s in entries])
        self.assertEqual([(s["label"], s["check"], s["install"]) for s in systems],
                         [(s["label"], s["check"]["kind"], s["install"]) for s in entries])

    # I1, I2 and cheap 8: the committed cells the review found wrong
    def test_committed_cells_name_the_handbooks_program(self):
        _, t = P.parse_tsv((ROOT / "availability.tsv").read_text(encoding="utf-8"))
        want = {("mc", i): "vendor" for i in ("ubuntu-24.04", "debian-12", "rocky-9", "fedora", "alpine")}
        want.update({("httpd", "ubuntu-24.04"): "other", ("httpd", "debian-12"): "other",
                     ("needs-restarting", "ubuntu-24.04"): "other", ("needs-restarting", "debian-12"): "other",
                     ("update-alternatives", "alpine"): "other",
                     ("apache2", "ubuntu-24.04"): "pkg:apache2", ("apache2", "debian-12"): "pkg:apache2",
                     ("zfs", "ubuntu-24.04"): "pkg:zfsutils-linux", ("zpool", "ubuntu-24.04"): "pkg:zfsutils-linux"})
        for i in ("rocky-9", "fedora"):                  # the umbrella package carries the systemd unit
            want.update({("nginx", i): "pkg:nginx", ("httpd", i): "pkg:httpd", ("apachectl", i): "pkg:httpd"})
        for n in ("pveum", "pvesubscription", "canonical-livepatch", "multipass", "sqlcmd", "flyway", "liquibase"):
            want.update({(n, i): "vendor" for i in t[n] if t[n][i] in ("-", "vendor")})
        got = {k: t[k[0]][k[1]] for k in want}
        self.assertEqual(got, want)
        for n in ("pct", "qm", "pvecm", "pvesm", "pveversion", "pveum", "pvesubscription", "proxmox-backup-manager"):
            self.assertEqual(set(t[n].values()), {"vendor"}, n)                # the Proxmox tools agree


# --------------------------------------------------------------------------- the per-system commands (tips) in the
# alternatives pass (design 2026-12-16): a made-up table of two systems, never the real files
TIP_IDS = ["ubuntu-24.04", "alpine"]
TIP_TABLE = {"systemctl": {"ubuntu-24.04": "y", "alpine": "-"},
             "getent": {"ubuntu-24.04": "y", "alpine": "y"},
             "dig": {"ubuntu-24.04": "y", "alpine": "pkg:bind-tools"}}
TIP_ALTS = ("dig\tgetent hosts HOST\tHOST=localhost\taddresses only\n"
            "systemctl\t-\t-\tAlpine uses OpenRC\n")
TIP_ROWS = ("# a comment\n"
            "systemctl\talpine\trc-service NAME status\tis one service running\tNAME=sshd\tcommand -v rc-service\n"
            "systemctl\talpine\trc-status -a\tevery service in every runlevel\t\t=\n")
TIP_SHA = "c" * 64


class TipsPass(unittest.TestCase):
    def setUp(self):
        self.X = X = vmctl()
        X.log = lambda *a, **k: None
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, True)
        X.ALT_FILE, X.TIPS_FILE = self.tmp / "availability_alt.tsv", self.tmp / "availability_tips.tsv"
        X.ALT_PROOF, X.TIPS_PROOF = self.tmp / "availability_alt_proof.tsv", self.tmp / "availability_tips_proof.tsv"
        X.AVAIL_REPORTS = self.tmp / "reports"
        X.ALT_FILE.write_text(TIP_ALTS)
        X.TIPS_FILE.write_text(TIP_ROWS)
        self.ran = []

        def fake(system, commands, host_dir=None):           # stands in for one offline VM: records its commands
            self.ran.append((system["id"], list(commands)))
            status = {n: ("fail" if n == "systemctl.2" else "ok") for n, _ in commands}
            return {"sha256": TIP_SHA, "facts": {}, "status": status,
                    "fails": {n: ("1", "rc-status: not found") for n, v in status.items() if v == "fail"}}
        X.prove_system = fake

    def run_pass(self):
        systems = [{"id": i} for i in TIP_IDS]
        with contextlib.redirect_stdout(io.StringIO()):
            return self.X.alts_pass(systems, systems, TIP_TABLE, self.tmp / "runs")

    def test_tip_commands_from_file(self):
        self.assertEqual(self.X.TIPS_PROOF.name, "availability_tips_proof.tsv")
        self.assertEqual(vmctl().TIPS_PROOF, ROOT / "availability_tips_proof.tsv")
        self.assertEqual(vmctl().TIPS_FILE, ROOT / "availability_tips.tsv")
        self.assertEqual(self.X.tip_commands(TIP_TABLE),
                         [("systemctl.1", "command -v rc-service", ["alpine"]),
                          ("systemctl.2", "rc-status -a", ["alpine"])])
        self.X.TIPS_FILE.unlink()                                    # no tips file: no tips
        self.assertEqual(self.X.tip_commands(TIP_TABLE), [])
        self.X.TIPS_FILE.write_text("systemctl\tgentoo\trc-status -a\tevery service\t\t=\n")
        with self.assertRaises(self.X.Abort) as cm:                  # a file that does not parse stops the pass
            self.X.tip_commands(TIP_TABLE)
        self.assertIn("availability_tips.tsv line 1", str(cm.exception))

    def test_each_system_runs_only_its_tips(self):
        self.assertEqual(self.run_pass(), 0)
        self.assertEqual(self.ran, [("ubuntu-24.04", [("dig", "getent hosts localhost")]),
                                    ("alpine", [("dig", "getent hosts localhost"),
                                                ("systemctl.1", "command -v rc-service"),
                                                ("systemctl.2", "rc-status -a")])])

    def test_tips_proof_written_and_alt_proof_unchanged(self):
        self.X.TIPS_FILE.unlink()
        self.run_pass()
        without = self.X.ALT_PROOF.read_text()
        self.assertFalse(any(n.startswith("systemctl") for n in P.parse_proof(without)[1]))
        self.X.ALT_PROOF.unlink()
        self.X.TIPS_PROOF.unlink(missing_ok=True)
        self.X.TIPS_FILE.write_text(TIP_ROWS)
        self.run_pass()
        self.assertEqual(self.X.ALT_PROOF.read_text(), without)
        text = self.X.TIPS_PROOF.read_text()
        self.assertTrue(text.startswith("# availability_tips_proof.tsv:"), text[:80])
        systems, rows = P.parse_proof(text, file="availability_tips_proof.tsv")
        self.assertEqual([s["id"] for s in systems], TIP_IDS)
        self.assertEqual(rows, {"systemctl.1": {"command": "command -v rc-service",
                                                "status": {"ubuntu-24.04": "?", "alpine": "ok"}},
                                "systemctl.2": {"command": "rc-status -a",
                                                "status": {"ubuntu-24.04": "?", "alpine": "fail"}}})
        report = next((self.tmp / "reports").glob("alternatives-*.md")).read_text()
        self.assertIn("`systemctl.2`", report)                       # a tip's fail, under its id, in the one report
        self.assertIn("rc-status: not found", report)

    def test_render_proof_names_its_file(self):
        systems = [{"id": "alpine", "date": "2026-12-16", "sha256": TIP_SHA}]
        good = {"systemctl.1": {"command": "command -v rc-service", "status": {"alpine": "ok"}}}
        text = P.render_proof(systems, good, head=P.TIPS_PROOF_HEAD)
        self.assertTrue(text.startswith("# availability_tips_proof.tsv:"))
        self.assertEqual(P.parse_proof(text, file="availability_tips_proof.tsv"), (systems, good))
        bad = text.replace("\tok\n", "\tmaybe\n")
        with self.assertRaises(ValueError) as cm:
            P.parse_proof(bad, file="availability_tips_proof.tsv")
        self.assertTrue(str(cm.exception).startswith("availability_tips_proof.tsv line"), str(cm.exception))
        with self.assertRaises(ValueError) as cm:                    # render refuses it, naming the same file
            P.render_proof(systems, {"systemctl.1": dict(good["systemctl.1"], status={"alpine": "maybe"})},
                           head=P.TIPS_PROOF_HEAD)
        self.assertTrue(str(cm.exception).startswith("availability_tips_proof.tsv line"), str(cm.exception))
        with self.assertRaises(ValueError) as cm:                    # the alternatives' file keeps its own name
            P.parse_proof(bad)
        self.assertTrue(str(cm.exception).startswith("availability_alt_proof.tsv line"), str(cm.exception))


if __name__ == "__main__":
    unittest.main()
