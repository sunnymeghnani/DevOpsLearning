"""Command availability probe (labs/vm/probelib.py): which command names are probed. Pure tests: no Docker,
no VM, no network, nothing from the handbook is executed."""
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "labs" / "vm"))
import probelib as P  # noqa: E402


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


if __name__ == "__main__":
    unittest.main()
