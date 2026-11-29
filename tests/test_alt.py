"""Works-everywhere alternatives (availability_alt.tsv): the file format, its validation (probelib.parse_alt,
probelib.substitute) and its coverage of the words that decide a "not on every system" key-command badge.
Pure tests: no network, no Docker, no VM, nothing from the handbook or the alternatives is executed.

Run: python3 -m unittest tests.test_alt -v
Design: docs/superpowers/specs/2026-11-29-availability-alternatives-design.md (sections 3 and 5).
"""
import os
import sys
import unittest
from pathlib import Path

ROOT = str(Path(__file__).resolve().parents[1])
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "labs", "vm"))
import avail_site as A  # noqa: E402
import command_decoder as cd  # noqa: E402
import probelib as P  # noqa: E402

ALT_FILE = "availability_alt.tsv"

# a synthetic availability.tsv table: three made-up systems, never the real ones
TABLE = {
    "cat": {"a-1": "y", "b-2": "y", "c-3": "bb"},
    "getent": {"a-1": "y", "b-2": "y", "c-3": "y"},
    "grep": {"a-1": "y", "b-2": "bb", "c-3": "bb"},
    "command": {"a-1": "sh", "b-2": "sh", "c-3": "sh"},
    "rootonly": {"a-1": "y", "b-2": "root", "c-3": "y"},
    "bashonly": {"a-1": "sh", "b-2": "sh", "c-3": "bash"},
    "halfway": {"a-1": "y", "b-2": "pkg:halfway", "c-3": "y"},
    "unchecked": {"a-1": "y", "b-2": "y", "c-3": "?"},
    "clashy": {"a-1": "y", "b-2": "clash:-", "c-3": "y"},
    "sudo": {"a-1": "y", "b-2": "y", "c-3": "y"},
    "doas": {"a-1": "y", "b-2": "y", "c-3": "y"},
    "su": {"a-1": "y", "b-2": "y", "c-3": "y"},
    "lsb_release": {"a-1": "y", "b-2": "pkg:lsb-release", "c-3": "-"},
    "systemctl": {"a-1": "y", "b-2": "y", "c-3": "-"},
    "dig": {"a-1": "y", "b-2": "pkg:dnsutils", "c-3": "pkg:bind-tools"},
    "ss": {"a-1": "y", "b-2": "y", "c-3": "pkg:iproute2-ss"},
}


def row(name, alternative, values="", note="x"):
    return f"{name}\t{alternative}\t{values}\t{note}\n"


class Format(unittest.TestCase):
    def test_valid_row_and_dash_row(self):
        rows = P.parse_alt("lsb_release\tcat /etc/os-release\t\tsame facts, no codename line\n"
                           "systemctl\t-\t-\tAlpine uses OpenRC: rc-service NAME status\n", TABLE)
        self.assertEqual(rows[0], {"name": "lsb_release", "alternative": "cat /etc/os-release", "values": {},
                                   "note": "same facts, no codename line"})
        self.assertEqual(rows[1]["alternative"], "-")
        self.assertEqual(rows[1]["values"], {})
        self.assertEqual(rows[1]["note"], "Alpine uses OpenRC: rc-service NAME status")

    def test_comments_and_blank_lines_are_skipped(self):
        text = "# a comment\n\n" + row("ss", "cat /proc/net/tcp") + "   \n# another\n"
        self.assertEqual([r["name"] for r in P.parse_alt(text, TABLE)], ["ss"])
        self.assertEqual(P.parse_alt("", TABLE), [])

    def test_every_field_is_present(self):
        for bad in ("ss\tcat /proc/net/tcp\t\n",                       # three fields
                    "ss\tcat /proc/net/tcp\t\tnote\textra\n",          # five fields
                    "ss\tcat /proc/net/tcp\n",
                    row("ss", ""),                                      # empty alternative
                    row("", "cat /proc/net/tcp"),                       # empty name
                    row("ss", "cat /proc/net/tcp", note="")):           # empty note
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                P.parse_alt(bad, TABLE)

    def test_errors_name_the_line(self):
        with self.assertRaisesRegex(ValueError, r"line 3\b"):
            P.parse_alt("# head\n" + row("ss", "cat /proc/net/tcp") + row("ss", "cat /proc/net/udp"), TABLE)

    def test_dash_rows(self):
        self.assertEqual(P.parse_alt(row("systemctl", "-", "-", "use rc-service on Alpine"), TABLE)[0]["values"], {})
        for bad in (row("systemctl", "-", "", "reason"),                # values must be "-" too
                    row("systemctl", "-", "NAME=x", "reason"),
                    row("systemctl", "cat /proc/1/comm", "-", "reason"),  # "-" values need a "-" alternative
                    row("systemctl", "-", "-", ""),                     # the reason is required
                    row("systemctl", "-", "-", "   ")):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                P.parse_alt(bad, TABLE)

    def test_placeholders_need_exactly_matching_values(self):
        ok = P.parse_alt("dig\tgetent hosts HOST\tHOST=localhost\tno DNS server detail\n", TABLE)
        self.assertEqual(ok[0]["values"], {"HOST": "localhost"})
        self.assertEqual(P.substitute(ok[0]["alternative"], ok[0]["values"]), "getent hosts localhost")
        for bad in ("dig\tgetent hosts HOST\t\tx\n", "dig\tgetent hosts HOST\tHOST=localhost X=1\tx\n",
                    "dig\tgetent hosts HOST\tHOST=a;b\tx\n", "dig\tgetent hosts HOST\tHOST=$(id)\tx\n"):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                P.parse_alt(bad, TABLE)

    def test_values_field_shape(self):
        two = P.parse_alt(row("dig", "getent ahosts HOST PORT_NO", "PORT_NO=53 HOST=a.b-c/d:1_x"), TABLE)
        self.assertEqual(two[0]["values"], {"HOST": "a.b-c/d:1_x", "PORT_NO": "53"})
        for bad in ("HOST", "HOST=", "=localhost", "HOST=a HOST=b", "host=localhost", "HOST=a  ", " HOST=a",
                    "HOST=a b", "HOST='a'", "HOST=a\"b", "HOST=a*", "HOST=a`b`", "HOST=a|b", "HOST=a>b",
                    "HOST=a&b", "HOST=~", "HOST=a=b"):
            with self.subTest(values=bad), self.assertRaises(ValueError):
                P.parse_alt(row("dig", "getent hosts HOST", bad), TABLE)

    def test_placeholder_rule(self):
        # capitals of two or more characters are placeholders; a single capital option letter is not
        alt = "getent -H HOST A"
        self.assertEqual(P.parse_alt(row("dig", alt, "HOST=localhost"), TABLE)[0]["values"], {"HOST": "localhost"})
        self.assertEqual(P.substitute("cat FILE_1 X FILE_1 FILEs aFILE", {"FILE_1": "/etc/hosts"}),
                         "cat /etc/hosts X /etc/hosts FILEs aFILE")
        # one pass: a value that looks like a placeholder is not substituted again
        self.assertEqual(P.substitute("getent hosts HOST OTHER", {"HOST": "OTHER", "OTHER": "z"}),
                         "getent hosts OTHER z")
        with self.assertRaises(ValueError):
            P.substitute("getent hosts HOST", {})

    def test_note_length(self):
        self.assertEqual(P.ALT_NOTE_MAX, 110)
        P.parse_alt(row("ss", "cat /proc/net/tcp", note="n" * 110), TABLE)
        with self.assertRaises(ValueError):
            P.parse_alt(row("ss", "cat /proc/net/tcp", note="n" * 111), TABLE)
        with self.assertRaises(ValueError):
            P.parse_alt(row("systemctl", "-", "-", "n" * 111), TABLE)

    def test_value_re(self):
        for good in ("localhost", "/etc/hosts", "a.b-c_d:80", "127.0.0.1", "A9"):
            self.assertTrue(P.VALUE_RE.match(good), good)
        for bad in ("", "a b", "a;b", "$(id)", "a\n", "é"):
            self.assertFalse(P.VALUE_RE.match(bad), bad)

    def test_control_characters_are_refused(self):
        for bad in (row("ss", "cat /proc/net/tcp\x1b[2J"), row("ss", "cat /proc/net/tcp", note="bell\x07"),
                    row("ss", "cat /proc/net/tcp\r")):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                P.parse_alt(bad, TABLE)


class FirstWord(unittest.TestCase):
    def test_first_word_must_be_y_bb_or_sh_everywhere(self):
        for ok in ("cat /etc/os-release", "grep -c . /etc/passwd", "command -v cat", "getent passwd root"):
            with self.subTest(ok=ok):
                self.assertEqual(P.parse_alt(row("ss", ok), TABLE)[0]["alternative"], ok)
        for bad in ("rootonly --list",          # root on one system
                    "bashonly -x",              # a bash builtin where the shell is not bash
                    "halfway x",                # not installed on one system
                    "unchecked x",              # "?" on one system: never checked
                    "clashy x",                 # another program answers to the name on one system
                    "missingword x",            # no row in availability.tsv
                    "./cat x",                  # not a plain name
                    "FILE x"):                  # a placeholder as the program
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                P.parse_alt(row("ss", bad, "FILE=cat" if "FILE" in bad else ""), TABLE)

    def test_a_word_with_no_probed_cell_is_refused(self):
        table = dict(TABLE, empty={}, never={"a-1": "?", "b-2": "?", "c-3": "?"})
        for word in ("empty", "never"):
            with self.subTest(word=word), self.assertRaises(ValueError):
                P.parse_alt(row("ss", f"{word} x"), table)


class ForbiddenShapes(unittest.TestCase):
    def test_forbidden_shapes(self):
        for bad in (row("ss", "sudo cat /proc/net/tcp"), row("ss", "doas cat /proc/net/tcp"),
                    row("ss", "su -c id"), row("ss", "cat /proc/net/tcp | sudo cat"),
                    row("ss", "cat /proc/1/comm; doas id"), row("ss", "cat x && su root"),
                    row("ss", "cat /proc/net/tcp > /etc/x"), row("ss", "cat /proc/net/tcp >/etc/x"),
                    row("ss", "cat /proc/net/tcp >> /var/log/x"), row("ss", "cat x 2>/usr/x"),
                    row("ss", "cat x &>/root/x"), row("ss", "cat x >| /etc/x"),
                    row("ss", "cat FILE", "FILE=x>/etc/y"),
                    row("ss", "cat /proc/net/tcp", note="n" * 111),
                    row("nosuchname", "cat /proc/net/tcp"),               # name without a row
                    row("Bad Name", "cat /proc/net/tcp"),                 # not a plain name
                    row("ss", "cat /proc/net/tcp") + row("ss", "cat /proc/net/udp")):  # duplicate name
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                P.parse_alt(bad, TABLE)

    def test_harmless_lookalikes_pass(self):
        for ok in ("cat /proc/net/tcp 2>/dev/null", "cat x >/dev/null 2>&1", "grep -c sum /etc/sudoers.d/x",
                   "cat /etc/sudo.conf", "grep -v '^su' /etc/passwd"):
            with self.subTest(ok=ok):
                P.parse_alt(row("ss", ok), TABLE)


def differ_words(here):
    """The words that decide a "not on every system" ("n") key-command badge, the way avail_site.payload and
    command_badge decide it over roadmap.json: the wrapper named when a wrapper decides, else the key
    command's effective word."""
    data = A.load(here)
    _, cards = cd.load_cards(here)
    index, sub_tools = cd.key_index(cards)
    words = set()
    for cmd in A._key_commands(here):
        k, wrapper = A.command_badge(cmd, index, sub_tools, data)
        if k == "n":
            words.add(wrapper or A.effective_word(cmd, index, sub_tools))
    return data, words


class CommittedData(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data, cls.words = differ_words(ROOT)
        with open(os.path.join(ROOT, ALT_FILE), encoding="utf-8-sig") as f:
            cls.text = f.read()

    def test_committed_file_parses(self):
        P.parse_alt(self.text, self.data["table"])

    def test_differ_words_are_found(self):
        self.assertTrue(self.words)
        for w in self.words:
            self.assertEqual(A.kind(self.data["table"][w]), "differ", w)

    @unittest.expectedFailure       # Task 2 writes the rows and removes this marker
    def test_every_differ_word_has_a_row(self):
        have = {r["name"] for r in P.parse_alt(self.text, self.data["table"])}
        self.assertEqual(sorted(self.words - have), [])


if __name__ == "__main__":
    unittest.main()
