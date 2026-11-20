"""Command availability probe (labs/vm/probelib.py): which command names are probed. Pure tests: no Docker,
no VM, no network, nothing from the handbook is executed."""
import sys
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

    def test_windows_and_macos_cards_are_excluded(self):
        names = set(self.pl["names"])
        for n in ("ipconfig", "netsh", "diskutil", "get-process"):
            self.assertNotIn(n, names)
        self.assertTrue(self.pl["excluded_cards"])

    def test_only_plain_names(self):
        for n in self.pl["names"]:
            self.assertRegex(n, P.PLAIN_NAME)
        for word, reason in self.pl["skipped"]:
            self.assertIsNone(P.PLAIN_NAME.match(word), word)
            self.assertEqual(reason, "not a plain name")
        self.assertEqual(P.split_plain(["ss", "/var/ossec/bin/agent_control", "Get-Process", "g++", "ss"]),
                         (["g++", "ss"], ["/var/ossec/bin/agent_control", "Get-Process"]))
        self.assertTrue(P.PLAIN_NAME.match("g++") and P.PLAIN_NAME.match("ld.so"))
        self.assertFalse(P.PLAIN_NAME.match("Get-Process") or P.PLAIN_NAME.match("/usr/bin/x") or P.PLAIN_NAME.match("!"))


if __name__ == "__main__":
    unittest.main()
