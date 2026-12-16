"""Works-everywhere alternatives (availability_alt.tsv): the file format, its validation (probelib.parse_alt,
probelib.substitute) and its coverage of the words that decide a "not on every system" key-command badge.
Pure tests: no network, no Docker, no VM, nothing from the handbook or the alternatives is executed.

Run: python3 -m unittest tests.test_alt -v
Design: docs/superpowers/specs/2026-11-29-availability-alternatives-design.md (sections 3 and 5).
"""
import contextlib
import importlib.util
import io
import os
import shutil
import subprocess
import sys
import tempfile
import re
import time
import unittest
from unittest import mock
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
    "awk": {"a-1": "y", "b-2": "y", "c-3": "bb"},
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


class ReachedThroughValues(unittest.TestCase):
    """Each rule fires for its own reason, and the shape checks run on the SUBSTITUTED command."""

    def test_leftover_value_with_a_valid_name(self):
        with self.assertRaisesRegex(ValueError, r"value PORT is left over"):
            P.parse_alt(row("dig", "getent hosts HOST", "HOST=localhost PORT=1"), TABLE)

    def test_missing_value(self):
        with self.assertRaisesRegex(ValueError, r"placeholder HOST has no value"):
            P.parse_alt(row("dig", "getent hosts HOST PORT", "PORT=1"), TABLE)

    def test_redirect_through_a_value(self):
        with self.assertRaisesRegex(ValueError, r"writes into /etc/y"):
            P.parse_alt(row("ss", "cat x > FILE", "FILE=/etc/y"), TABLE)

    def test_sudo_through_a_value(self):
        with self.assertRaisesRegex(ValueError, r"runs sudo, doas or su"):
            P.parse_alt(row("ss", "cat x | CMD id", "CMD=sudo"), TABLE)


class IdentityValue(unittest.TestCase):
    def test_a_literal_capital_word_keeps_its_text(self):
        # every capital word of two or more characters is a placeholder; NF=NF keeps $NF literal
        for alt, values in (("awk '{print $NF}' /etc/hosts", "NF=NF"),
                            ("grep VERSION_ID /etc/os-release", "VERSION_ID=VERSION_ID")):
            with self.subTest(alt=alt):
                r = P.parse_alt(row("ss", alt, values), TABLE)[0]
                self.assertEqual(P.substitute(r["alternative"], r["values"]), alt)
        with self.assertRaisesRegex(ValueError, r"placeholder NF has no value"):
            P.parse_alt(row("ss", "awk '{print $NF}' /etc/hosts"), TABLE)

    def test_header_documents_the_escape(self):
        with open(os.path.join(ROOT, ALT_FILE), encoding="utf-8-sig") as f:
            head = f.read()
        self.assertIn("NF=NF", head)
        self.assertIn("VERSION_ID", head)


class ShapesRound1(unittest.TestCase):
    def test_more_redirect_forms(self):
        for alt in ("cat x >& /etc/y", "cat x >&/etc/y", 'cat x > "/etc/y"', "cat x >'/etc/y'",
                    "cat x 1>>/etc/y", "cat x &> /etc/y", "cat x>/etc/y", 'cat x >"/e"tc/y'):
            with self.subTest(alt=alt), self.assertRaisesRegex(ValueError, r"writes into /e"):
                P.parse_alt(row("ss", alt), TABLE)

    def test_redirect_lookalikes_pass(self):
        for alt in ("awk '$3 > /re/' /proc/net/tcp", "awk '$3 >/x/ {print}' /etc/passwd", "cat x 2>&1",
                    "cat x >&2", 'grep "a > /b" /etc/hosts', "cat x > /dev/null", "cat x 2> /dev/stderr"):
            with self.subTest(alt=alt):
                P.parse_alt(row("ss", alt), TABLE)

    def test_more_privileged_forms(self):
        for alt in ("cat x;sudo id", "cat x|sudo", "cat x && sudo;", "cat x | /usr/bin/sudo id",
                    "cat x | env sudo id", "cat x | env -i A=1 sudo id", "cat x; command sudo id",
                    "cat x | xargs sudo", "cat x | xargs -0 doas", "cat x | xargs -r su", "cat x & sudo id",
                    "cat x || 'sudo' id", "cat x $(sudo id)", "cat x `doas id`", 'cat "$(sudo id)"',
                    "cat x | timeout 5 sudo id", "cat x | /bin/su -", "cat x | sudo)"):
            with self.subTest(alt=alt), self.assertRaisesRegex(ValueError, r"runs sudo, doas or su"):
                P.parse_alt(row("ss", alt), TABLE)

    def test_privileged_lookalikes_pass(self):
        for alt in ("grep -E 'a|su b' /etc/passwd", "grep -c 'x; sudo' /etc/hosts", "grep su /etc/passwd",
                    "cat /etc/sudo.conf", "grep -c sum /etc/sudoers.d/x", "command -v sudo",
                    "grep -e sudo /etc/group"):
            with self.subTest(alt=alt):
                P.parse_alt(row("ss", alt), TABLE)

    def test_unbalanced_quote_is_refused(self):
        for alt in ("grep 'x /etc/hosts", 'grep "x /etc/hosts'):
            with self.subTest(alt=alt), self.assertRaisesRegex(ValueError, r"unbalanced quote"):
                P.parse_alt(row("ss", alt), TABLE)

    def test_alternative_is_printable_ascii(self):
        for alt in ("cat /etc/hosts","cat /etc/hösts", "cat /etc/hosts — x"):
            with self.subTest(alt=alt), self.assertRaisesRegex(ValueError, r"printable ASCII"):
                P.parse_alt(row("ss", alt), TABLE)
        P.parse_alt(row("ss", "cat /etc/hosts", note="same — notes may be any text"), TABLE)

    def test_leading_or_trailing_spaces_are_refused(self):
        for bad in (row(" ss", "cat x"), row("ss", " cat x"), row("ss", "cat x "), row("ss", "cat x", note=" n"),
                    row("ss", "cat x", note="n ")):
            with self.subTest(bad=bad), self.assertRaisesRegex(ValueError, r"leading or trailing space"):
                P.parse_alt(bad, TABLE)

    def test_clearer_messages(self):
        for values in ("HOST=a  PORT=1", "HOST=a ", " HOST=a", "HOST=a  "):
            with self.subTest(values=values), self.assertRaisesRegex(ValueError, r"separated by single spaces"):
                P.parse_alt(row("dig", "getent hosts HOST PORT", values), TABLE)
        for alt in ("./cat x", "FILE x", "/bin/cat x", "'cat' x"):
            with self.subTest(alt=alt), self.assertRaisesRegex(ValueError, r"is not a plain command name"):
                P.parse_alt(row("ss", alt, "FILE=cat" if "FILE" in alt else ""), TABLE)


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

    def test_every_differ_word_has_a_row(self):
        have = {r["name"] for r in P.parse_alt(self.text, self.data["table"])}
        self.assertEqual(sorted(self.words - have), [])

    def test_every_row_word_still_decides_a_badge(self):
        """The other direction: a row whose word no longer decides a "not on every system" badge (a probe run
        found it everywhere, or the key commands changed) is stale, and its note may be false."""
        have = {r["name"] for r in P.parse_alt(self.text, self.data["table"])}
        self.assertEqual(sorted(have - self.words), [], "these rows of availability_alt.tsv no longer decide a "
                         "'not on every system' badge: remove them, or re-check what they say")

    def test_notes_reviewed_against_the_current_cells(self):
        """Each note repeats facts from availability.tsv; availability_alt_reviewed.tsv records the cells it was
        last reviewed against. A probe run that changes a word's cells fails here, naming the word."""
        systems, table = P.parse_tsv(Path(ROOT, "availability.tsv").read_text(encoding="utf-8"))
        ids = [s["id"] for s in systems]
        rows = P.parse_alt(self.text, table)
        want = P.reviewed_rows(rows, table, ids)
        text = Path(ROOT, REVIEWED_FILE).read_text(encoding="utf-8")
        got_ids, got = P.parse_reviewed(text)
        self.assertEqual(got_ids, ids, f"{REVIEWED_FILE}: the systems are not availability.tsv's, in its order: "
                         "run python3 labs/vm/vmctl.py probe --notes-reviewed after re-reading every note")
        changed = sorted(n for n in set(want) | set(got) if want.get(n) != got.get(n))
        self.assertEqual(changed, [], reviewed_message(changed, got, want, P.note_words(rows, table)))
        self.assertEqual(text, P.render_reviewed(ids, want))

    def test_proof_systems_match_availability(self):
        """The proof's systems are availability.tsv's, in the same order, each proven on the same image."""
        systems, _ = P.parse_tsv(Path(ROOT, "availability.tsv").read_text(encoding="utf-8"))
        proven, _ = P.parse_proof(Path(ROOT, "availability_alt_proof.tsv").read_text(encoding="utf-8"))
        self.assertEqual([s["id"] for s in proven], [s["id"] for s in systems])
        for s, p in zip(systems, proven):
            with self.subTest(system=s["id"]):
                self.assertEqual(p["sha256"], s["sha256"])


# availability_tips.tsv (design 2026-12-16): a small table of made-up systems plus alpine, and its alt rows
TIPS_IDS = ["deb-1", "alpine"]
TIPS_TABLE = {
    "systemctl": {"deb-1": "y", "alpine": "-"},
    "curl": {"deb-1": "y", "alpine": "pkg:curl"},
    "dig": {"deb-1": "y", "alpine": "pkg:bind-tools"},
    "ss": {"deb-1": "y", "alpine": "pkg:iproute2-ss"},
    "getent": {"deb-1": "y", "alpine": "y"},
}
TIPS_ALT_ROWS = P.parse_alt("curl\t-\t-\tOnly Alpine lacks it\n"
                            "dig\tgetent hosts HOST\tHOST=localhost\taddresses only\n"
                            "systemctl\t-\t-\tAlpine uses OpenRC\n", TIPS_TABLE)


def tip(name="systemctl", systems="alpine", command="rc-status -a", label="every service", values="", check="="):
    return "\t".join((name, systems, command, label, values, check)) + "\n"


class TipsParse(unittest.TestCase):
    def parse(self, text):
        return P.parse_tips(text, TIPS_TABLE, TIPS_ALT_ROWS, TIPS_IDS)

    def refused(self, text, line=1):
        with self.assertRaises(ValueError) as cm:
            self.parse(text)
        self.assertTrue(str(cm.exception).startswith(f"availability_tips.tsv line {line}:"), str(cm.exception))
        return str(cm.exception)

    def test_constants(self):
        self.assertEqual((P.TIPS_FILE, P.TIPS_PER_WORD, P.TIP_LABEL_MAX), ("availability_tips.tsv", 4, 60))

    def test_valid_rows_parse(self):
        rows = self.parse("# head\n\n"
                          + tip(command="rc-service NAME status", label="is one service running", values="NAME=sshd",
                                check="command -v rc-service")
                          + tip(command="rc-status -a", label="every service, by runlevel"))
        self.assertEqual([r["id"] for r in rows], ["systemctl.1", "systemctl.2"])
        self.assertEqual([r["systems"] for r in rows], [["alpine"], ["alpine"]])
        self.assertEqual([r["check"] for r in rows], ["command -v rc-service", "rc-status -a"])
        self.assertEqual(rows[0], {"id": "systemctl.1", "name": "systemctl", "systems": ["alpine"],
                                   "command": "rc-service NAME status", "label": "is one service running",
                                   "values": {"NAME": "sshd"}, "check": "command -v rc-service"})
        self.assertEqual(rows[1]["values"], {})
        self.assertEqual(self.parse(""), [])

    def test_check_is_substituted(self):
        rows = self.parse(tip("curl", command="doas apk add curl", label="install it", values="PKG=curl",
                              check="apk info -e PKG") + tip("curl", command="wget -qO- URL", label="fetch a page",
                                                             values="URL=http://localhost/"))
        self.assertEqual([r["check"] for r in rows], ["apk info -e curl", "wget -qO- http://localhost/"])
        self.assertEqual(rows[1]["command"], "wget -qO- URL")

    def test_several_systems_and_ids_per_word(self):
        rows = self.parse(tip("curl", "deb-1,alpine", "wget -qO- URL", "fetch a page", "URL=localhost")
                          + tip("systemctl", "alpine", "rc-update show", "what starts at boot"))
        self.assertEqual([(r["id"], r["systems"]) for r in rows],
                         [("curl.1", ["deb-1", "alpine"]), ("systemctl.1", ["alpine"])])

    def test_wrong_field_count(self):
        self.refused("systemctl\talpine\trc-status -a\tevery service\t\n")
        self.refused(tip().rstrip("\n") + "\textra\n")

    def test_word_whose_alt_row_is_not_dash(self):
        self.assertIn("dig", self.refused(tip("dig", command="dig HOST", values="HOST=localhost")))

    def test_word_with_no_alt_row(self):
        self.assertIn("ss", self.refused(tip("ss", command="netstat -ltn")))

    def test_unknown_system_id(self):
        self.assertIn("rocky", self.refused(tip(systems="alpine,rocky")))
        self.refused(tip(systems="alpine,"))
        self.refused(tip(systems="alpine,alpine"))
        self.refused(tip(systems=""))

    def test_fifth_row_for_one_word(self):
        four = "".join(tip(command=f"rc-status -{c}") for c in "abcd")
        self.assertEqual(len(self.parse(four)), 4)
        self.refused(four + tip(command="rc-status -l"), line=5)

    def test_label_of_61_characters(self):
        self.assertEqual(self.parse(tip(label="l" * 60))[0]["label"], "l" * 60)
        self.refused(tip(label="l" * 61))
        self.refused(tip(label=""))
        self.refused(tip(label=" every service"))

    def test_non_ascii_command(self):
        self.refused(tip(command="rc-status –a"))
        self.refused(tip(command="doas rc-status –a", check="command -v rc-status"))
        self.refused(tip(command=""))
        self.refused(tip(check=""))

    def test_placeholder_without_value_and_value_left_over(self):
        self.assertIn("NAME", self.refused(tip(command="rc-service NAME status", check="command -v rc-service")))
        self.assertIn("NAME", self.refused(tip(command="rc-service sshd status", values="NAME=sshd")))
        self.assertIn("SVC", self.refused(tip(command="rc-service sshd status", values="SVC=sshd",
                                              check="command -v rc-service")))
        self.assertIn("DIR", self.refused(tip(command="rc-status -a", check="ls DIR")))
        self.refused(tip(command="rc-service NAME status", values="NAME=a;b"))
        # a placeholder only in the check counts too, and with = only the command counts
        self.assertEqual(self.parse(tip(command="doas rc-service NAME start", values="NAME=sshd DIR=/etc/init.d",
                                        check="ls DIR"))[0]["check"], "ls /etc/init.d")

    def test_check_equals_on_a_command_starting_doas(self):
        self.refused(tip(command="doas rc-service sshd start"))
        self.refused(tip(command="sudo systemctl restart sshd"))
        self.assertEqual(self.parse(tip(command="doas rc-service sshd start", check="command -v rc-service"))[0]
                         ["command"], "doas rc-service sshd start")

    def test_check_runs_privileged(self):
        self.refused(tip(command="doas rc-status -a", check="doas rc-status -a"))
        self.refused(tip(command="doas rc-status -a", check="command -v rc-status | CMD id", values="CMD=su"))

    def test_check_writes_into_a_system_path(self):
        self.assertIn("/etc/x", self.refused(tip(command="doas rc-status -a", check="rc-status -a > /etc/x")))
        self.refused(tip(command="rc-status -a > /etc/x"))
        self.assertTrue(self.parse(tip(command="rc-status -a 2>/dev/null")))

    def test_control_character(self):
        self.refused(tip(command="rc-status\x1b[2J -a"))
        self.refused(tip(label="every\x07 service"))

    def test_rows_not_sorted_by_name(self):
        self.refused(tip("systemctl") + tip("curl", command="wget -qO- URL", values="URL=localhost"), line=2)

    def test_committed_tips_parse(self):
        systems, table = P.parse_tsv(Path(ROOT, "availability.tsv").read_text(encoding="utf-8"))
        alt_rows = P.parse_alt(Path(ROOT, ALT_FILE).read_text(encoding="utf-8-sig"), table)
        text = Path(ROOT, P.TIPS_FILE).read_text(encoding="utf-8-sig")
        self.assertTrue(text.startswith("# availability_tips.tsv"))
        P.parse_tips(text, table, alt_rows, [s["id"] for s in systems])

    def test_committed_tips_proof_matches_the_tips(self):
        """availability_tips_proof.tsv ran exactly the current tips: one row per tip ({id: substituted check}),
        ok on every system the tip lists, and its systems and image sha256 are availability.tsv's. An edited or
        moved tip (its id NAME.K shifts) fails here until `python3 labs/vm/vmctl.py probe --alts` is re-run,
        instead of dropping off the page without a word."""
        systems, table = P.parse_tsv(Path(ROOT, "availability.tsv").read_text(encoding="utf-8"))
        alt_rows = P.parse_alt(Path(ROOT, ALT_FILE).read_text(encoding="utf-8-sig"), table)
        tips = P.parse_tips(Path(ROOT, P.TIPS_FILE).read_text(encoding="utf-8-sig"), table, alt_rows,
                            [s["id"] for s in systems])
        proven, rows = P.parse_proof(Path(ROOT, A.TIPS_PROOF_FILE).read_text(encoding="utf-8"),
                                     file=A.TIPS_PROOF_FILE)
        self.assertEqual({i: r["command"] for i, r in rows.items()}, {t["id"]: t["check"] for t in tips},
                         f"{A.TIPS_PROOF_FILE} does not hold the current checks: run python3 labs/vm/vmctl.py "
                         "probe --alts")
        for t in tips:
            with self.subTest(tip=t["id"]):
                self.assertEqual({i: rows[t["id"]]["status"].get(i) for i in t["systems"]},
                                 {i: "ok" for i in t["systems"]})
        self.assertEqual([s["id"] for s in proven], [s["id"] for s in systems])
        for s, p in zip(systems, proven):
            with self.subTest(system=s["id"]):
                self.assertEqual(p["sha256"], s["sha256"])


REVIEWED_FILE = "availability_alt_reviewed.tsv"


def reviewed_message(changed, got, want, named):
    """The failure message for words whose cells changed since their note was reviewed: one line per word in
    `changed`. `named` is P.note_words: {word: names of the rows whose note names it}."""
    lines = []
    for n in changed:
        if n not in want:
            lines.append(f"{n}: no longer a row of availability_alt.tsv and no note names it: nothing to re-read")
        elif n not in got:
            lines.append(f"{n}: not recorded yet: read the note that names it ({', '.join(named[n])}) against its cells"
                         if n in named else f"{n}: not recorded yet: read its note against its cells")
        else:
            lines.append(f"{n}: reviewed {got[n]}, now {want[n]}"
                         + (f" (named in the note of {', '.join(named[n])})" if n in named else ""))
    return ("\n".join(lines) + "\nFor each word above: re-read its note in availability_alt.tsv against the new "
            "cells, correct it if needed, then run python3 labs/vm/vmctl.py probe --notes-reviewed")


class ReviewedFile(unittest.TestCase):
    IDS = ["a-1", "b-2", "c-3"]
    ROWS = {"ss": {"a-1": "y", "b-2": "y", "c-3": "pkg:iproute2-ss"},
            "dig": {"a-1": "y", "b-2": "extra:contrib:x", "c-3": "?"}}

    def test_round_trip_sorted_with_header(self):
        text = P.render_reviewed(self.IDS, self.ROWS)
        self.assertEqual(P.parse_reviewed(text), (self.IDS, self.ROWS))
        body = [ln for ln in text.splitlines() if not ln.startswith("#")]
        self.assertEqual(body, ["name\ta-1\tb-2\tc-3", "dig\ty\textra:contrib:x\t?", "ss\ty\ty\tpkg:iproute2-ss"])
        self.assertIn("probe --notes-reviewed", text.split("\nname\t")[0])        # the header says how to refresh

    def test_reviewed_rows_take_the_cells_from_the_table(self):
        rows = P.parse_alt("ss\tcat x\t\tn\ndig\t-\t-\twhy\n", TABLE)
        got = P.reviewed_rows(rows, TABLE, ["a-1", "b-2", "c-3"])
        self.assertEqual(got, {"ss": TABLE["ss"], "dig": TABLE["dig"]})
        self.assertEqual(P.reviewed_rows(rows, TABLE, ["a-1", "zz"])["ss"], {"a-1": TABLE["ss"]["a-1"], "zz": "?"})

    def test_parse_reviewed_refuses_bad_files(self):
        good = P.render_reviewed(self.IDS, self.ROWS)
        head, rest = good.split("\nname\t", 1)
        bad = {"no header row": "# only a comment\n",
               "wrong header": head + "\nword\t" + rest,
               "a cell missing": good + "nc\ty\ty\n",
               "an empty cell": good + "nc\ty\t\ty\n",
               "a space in a cell": good + "nc\ty\ty y\ty\n",
               "a duplicate": good + "ss\ty\ty\ty\n",
               "not a plain name": good + "Bad Name\ty\ty\ty\n",
               "a bad id": good.replace("name\ta-1", "name\tA 1")}
        for why, text in bad.items():
            with self.subTest(why), self.assertRaisesRegex(ValueError, r"availability_alt_reviewed\.tsv"):
                P.parse_reviewed(text)
        with self.assertRaises(ValueError):
            P.render_reviewed(self.IDS, {"ss": {"a-1": "y\tz", "b-2": "y", "c-3": "y"}})

    def test_note_words_finds_probed_words_named_in_notes(self):
        rows = P.parse_alt("ss\t-\t-\tOnly c-3 lacks it: cat lists them. Or use grep.\n", TABLE)
        self.assertEqual(P.note_words(rows, TABLE), {"cat": ["ss"], "grep": ["ss"]})   # "grep." counts; "ss" itself does not

    def test_note_words_lists_every_row_that_names_a_word(self):
        rows = P.parse_alt("ss\t-\t-\tuse cat or dig\ndig\t-\t-\tcat, ss and getent+x\n", TABLE)
        self.assertEqual(P.note_words(rows, TABLE), {"cat": ["dig", "ss"], "dig": ["ss"], "ss": ["dig"]})

    def test_reviewed_rows_include_named_words(self):
        rows = P.parse_alt("ss\t-\t-\tuse cat\n", TABLE)
        self.assertEqual(set(P.reviewed_rows(rows, TABLE, ["a-1"])), {"ss", "cat"})

    def test_the_message_for_removed_and_new_words(self):
        msg = reviewed_message(["cat", "old"], {"old": {"a-1": "y"}}, {"cat": {"a-1": "y"}}, {"cat": ["ss"]})
        self.assertIn("old: no longer a row of availability_alt.tsv and no note names it: nothing to re-read", msg)
        self.assertIn("cat: not recorded yet: read the note that names it (ss) against its cells", msg)

    def test_the_message_names_each_word_and_the_fix(self):
        msg = reviewed_message(["cat", "ss"], {"ss": {"a-1": "y"}, "cat": {"a-1": "y"}},
                               {"ss": {"a-1": "-"}, "cat": {"a-1": "bb"}}, {"cat": ["dig", "ss"]})
        self.assertIn("ss: reviewed {'a-1': 'y'}, now {'a-1': '-'}\n", msg)
        self.assertIn("cat: reviewed {'a-1': 'y'}, now {'a-1': 'bb'} (named in the note of dig, ss)", msg)
        self.assertIn("re-read its note in availability_alt.tsv", msg)
        self.assertIn("python3 labs/vm/vmctl.py probe --notes-reviewed", msg)

    def test_probe_notes_reviewed_writes_the_file_without_docker(self):
        X = vmctl()
        X.run = lambda *a, **k: self.fail("docker was called")
        X.start_container = lambda *a, **k: self.fail("a container was started")
        X.take_lock = lambda *a, **k: self.fail("the VM lock was taken")
        with tempfile.TemporaryDirectory() as d:
            systems = [{"id": i, "label": i, "image": "img", "sha256": "0" * 64, "check": "c", "date": "2026-01-01",
                        "shell": "bash", "install": "pm {pkg}"} for i in ("a-1", "b-2", "c-3")]
            X.AVAILABILITY = Path(d, "availability.tsv")
            X.AVAILABILITY.write_text(P.render_tsv(systems, TABLE), encoding="utf-8")
            X.ALT_FILE = Path(d, "availability_alt.tsv")
            X.ALT_FILE.write_text("ss\tcat x\t\tn\ndig\t-\t-\twhy: use getent\n", encoding="utf-8")
            X.ALT_REVIEWED = Path(d, REVIEWED_FILE)
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(X.main(["probe", "--notes-reviewed"]), 0)
            self.assertEqual(P.parse_reviewed(X.ALT_REVIEWED.read_text(encoding="utf-8")),
                             (["a-1", "b-2", "c-3"], {"ss": TABLE["ss"], "dig": TABLE["dig"],
                                                      "getent": TABLE["getent"]}))   # getent: named in dig's note
            X.ALT_FILE.write_text("ss\tcat x\n", encoding="utf-8")          # a broken row: refused, file kept
            before = X.ALT_REVIEWED.read_text(encoding="utf-8")
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(X.main(["probe", "--notes-reviewed"]), 1)
            self.assertEqual(X.ALT_REVIEWED.read_text(encoding="utf-8"), before)

    def test_probe_notes_reviewed_reports_a_refused_file_as_an_error(self):
        X = vmctl()
        X.run = lambda *a, **k: self.fail("docker was called")
        with tempfile.TemporaryDirectory() as d:
            systems = [{"id": i, "label": i, "image": "img", "sha256": "0" * 64, "check": "c", "date": "2026-01-01",
                        "shell": "bash", "install": "pm {pkg}"} for i in ("a-1", "b-2", "c-3")]
            X.AVAILABILITY = Path(d, "availability.tsv")
            X.AVAILABILITY.write_text(P.render_tsv(systems, TABLE), encoding="utf-8")
            X.ALT_FILE = Path(d, "availability_alt.tsv")
            X.ALT_FILE.write_text("ss\tcat x\t\tn\n", encoding="utf-8")
            X.ALT_REVIEWED = Path(d, REVIEWED_FILE)
            X.ALT_REVIEWED.write_text("kept\n", encoding="utf-8")

            out, err = io.StringIO(), io.StringIO()
            with mock.patch.object(X.P, "render_reviewed", side_effect=ValueError("x")), \
                    contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                self.assertEqual(X.main(["probe", "--notes-reviewed"]), 1)
            text = out.getvalue() + err.getvalue()      # vmctl's log() prints to stdout
            self.assertEqual(len([ln for ln in text.splitlines() if "ERROR:" in ln]), 1, text)
            self.assertNotIn("Traceback", text)
            self.assertEqual(X.ALT_REVIEWED.read_text(encoding="utf-8"), "kept\n")


# --------------------------------------------------------------------------- the offline proof (Task 3)
def vmctl():
    spec = importlib.util.spec_from_file_location("vmctl", os.path.join(ROOT, "labs", "vm", "vmctl.py"))
    X = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(X)                  # constants and functions only: nothing starts on import
    return X


SHA_A, SHA_B = "a" * 64, "b" * 64
PROOF_SYSTEMS = [{"id": "a-1", "date": "2026-11-30", "sha256": SHA_A},
                 {"id": "b-2", "date": "2026-11-29", "sha256": SHA_B},
                 {"id": "c-3", "date": "?", "sha256": "?"}]
PROOF_ROWS = {"dig": {"command": "getent hosts localhost", "status": {"a-1": "ok", "b-2": "fail", "c-3": "?"}},
              "lsb_release": {"command": "cat /etc/os-release", "status": {"a-1": "ok", "b-2": "ok", "c-3": "?"}}}


class ProofFile(unittest.TestCase):
    def test_proof_round_trip(self):
        text = P.render_proof(PROOF_SYSTEMS, PROOF_ROWS)
        systems, rows = P.parse_proof(text)
        self.assertEqual(systems, PROOF_SYSTEMS)
        self.assertEqual(rows, PROOF_ROWS)
        body = [ln for ln in text.splitlines() if not ln.startswith("#")]
        self.assertEqual(body[0], "name\tcommand\ta-1\tb-2\tc-3")
        self.assertEqual(body[1], "dig\tgetent hosts localhost\tok\tfail\t?")      # sorted by name
        self.assertEqual(body[2].split("\t")[0], "lsb_release")
        self.assertIn("#system\ta-1\t2026-11-30\t" + SHA_A, text)

    def test_render_proof_refuses_what_parse_proof_rejects(self):
        def rows_with(**kw):
            r = {"dig": dict(PROOF_ROWS["dig"], status=dict(PROOF_ROWS["dig"]["status"]))}
            for k, v in kw.items():
                if k == "status":
                    r["dig"]["status"].update(v)
                else:
                    r["dig"][k] = v
            return r
        bad = [("status", PROOF_SYSTEMS, rows_with(status={"a-1": "maybe"})),
               ("tab in command", PROOF_SYSTEMS, rows_with(command="getent\thosts x")),
               ("newline in command", PROOF_SYSTEMS, rows_with(command="getent hosts x\nrm -rf /")),
               ("empty command", PROOF_SYSTEMS, rows_with(command="")),
               ("never proven, yet ok", PROOF_SYSTEMS, rows_with(status={"c-3": "ok"})),
               ("bad sha", [dict(PROOF_SYSTEMS[0], sha256="xyz")] + PROOF_SYSTEMS[1:], rows_with()),
               ("bad date", [dict(PROOF_SYSTEMS[0], date="30 Nov")] + PROOF_SYSTEMS[1:], rows_with()),
               ("duplicate id", PROOF_SYSTEMS + [PROOF_SYSTEMS[0]], rows_with()),
               ("bad id", [dict(PROOF_SYSTEMS[0], id="A 1")] + PROOF_SYSTEMS[1:], rows_with()),
               ("missing status", PROOF_SYSTEMS, {"dig": {"command": "x y", "status": {"a-1": "ok"}}}),
               ("name", PROOF_SYSTEMS, {"Dig!": PROOF_ROWS["dig"]})]
        for why, systems, rows in bad:
            with self.subTest(why=why), self.assertRaises(ValueError):
                P.render_proof(systems, rows)

    def test_parse_proof_rejects_a_malformed_file(self):
        good = P.render_proof(PROOF_SYSTEMS, PROOF_ROWS)
        for why, text in (("short row", good.replace("\tok\tfail\t?", "\tok\tfail")),
                          ("header", good.replace("name\tcommand\ta-1", "name\tcommand\tz-9")),
                          ("duplicate", good + "dig\tgetent hosts localhost\tok\tok\t?\n"),
                          ("status", good.replace("\tok\tfail\t?", "\tOK\tfail\t?")),
                          ("system fields", good.replace("#system\ta-1\t2026-11-30\t", "#system\ta-1\t")),
                          ("no header", "#system\ta-1\t2026-11-30\t" + SHA_A + "\n")):
            with self.subTest(why=why), self.assertRaises(ValueError):
                P.parse_proof(text)

    def test_committed_proof_matches_the_alternatives(self):
        """The generated file parses, lists exactly the alternatives (non-dash rows) with their substituted
        commands, and has one column per system in systems.json."""
        path = os.path.join(ROOT, "availability_alt_proof.tsv")
        systems, rows = P.parse_proof(Path(path).read_text(encoding="utf-8"))
        data, _ = differ_words(ROOT)
        with open(os.path.join(ROOT, ALT_FILE), encoding="utf-8") as f:
            alts = [r for r in P.parse_alt(f.read(), data["table"]) if r["alternative"] != "-"]
        self.assertEqual({n: r["command"] for n, r in rows.items()},
                         {r["name"]: P.substitute(r["alternative"], r["values"]) for r in alts})
        self.assertEqual([s["id"] for s in systems], [s["id"] for s in vmctl().load_systems()])


class ProofMerge(unittest.TestCase):
    OLD = {"dig": {"command": "getent hosts localhost", "status": {"a-1": "ok", "b-2": "fail", "c-3": "ok"}},
           "lsb_release": {"command": "cat /etc/os-release", "status": {"a-1": "ok", "b-2": "ok", "c-3": "ok"}}}

    def test_partial_run_keeps_a_column_only_where_the_command_is_unchanged(self):
        commands = {"dig": "getent hosts localhost", "lsb_release": "cat /etc/os-release /etc/lsb-release",
                    "findmnt": "cat /proc/mounts"}
        rows = P.assemble_proof(self.OLD, commands, {"a-1": {"dig": "fail", "lsb_release": "ok", "findmnt": "ok"}},
                                ["a-1", "b-2", "c-3"])
        self.assertEqual(rows["dig"]["status"], {"a-1": "fail", "b-2": "fail", "c-3": "ok"})      # kept
        self.assertEqual(rows["lsb_release"]["status"], {"a-1": "ok", "b-2": "?", "c-3": "?"})    # command changed
        self.assertEqual(rows["findmnt"]["status"], {"a-1": "ok", "b-2": "?", "c-3": "?"})        # new row
        self.assertEqual(rows["lsb_release"]["command"], "cat /etc/os-release /etc/lsb-release")

    def test_a_selected_system_that_failed_is_unknown_everywhere(self):
        rows = P.assemble_proof(self.OLD, {"dig": "getent hosts localhost"}, {"b-2": {}}, ["a-1", "b-2", "c-3"])
        self.assertEqual(rows, {"dig": {"command": "getent hosts localhost",
                                        "status": {"a-1": "ok", "b-2": "?", "c-3": "ok"}}})

    def test_dropped_rows_and_systems_disappear(self):
        rows = P.assemble_proof(self.OLD, {"dig": "getent hosts localhost"}, {}, ["a-1", "d-4"])
        self.assertEqual(rows, {"dig": {"command": "getent hosts localhost", "status": {"a-1": "ok", "d-4": "?"}}})


def guest_out(rows, n=None, facts=None):
    facts = facts if facts is not None else {"user": "probealt", "shell": "/bin/bash", "path": "/usr/bin:/bin",
                                             "id": "debian", "version_id": "12", "timeout": "timeout"}
    out = "".join(f"S\t{k}\t{v}\n" for k, v in facts.items()) + rows
    return out + (f"D\tdone\t{n}\n" if n is not None else "")


class GuestAnswers(unittest.TestCase):
    def test_ok_needs_exit_zero(self):
        facts, got = P.parse_alt_results(guest_out("A\t1\tok\t0\t\nA\t2\tfail\t3\tcat: x: No such file\n"
                                                   "A\t3\tfail\ttimeout\ttimeout after 10 s\n", 3), 3)
        self.assertEqual(got, {1: ("ok", "0", ""), 2: ("fail", "3", "cat: x: No such file"),
                               3: ("fail", "timeout", "timeout after 10 s")})
        self.assertEqual(facts["shell"], "/bin/bash")
        for bad in ("A\t1\tok\t1\t\n", "A\t1\tok\ttimeout\t\n", "A\t1\tmaybe\t0\t\n", "A\t1\tfail\tx\ty\n"):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                P.parse_alt_results(guest_out(bad, 1), 1)

    def test_every_command_needs_an_answer_and_the_done_line(self):
        for text in (guest_out("A\t1\tok\t0\t\n", None),            # no D line
                     guest_out("A\t1\tok\t0\t\n", 2),               # D says 2, one asked
                     guest_out("A\t1\tok\t0\t\nA\t1\tok\t0\t\n", 1),  # duplicate index
                     guest_out("A\t2\tok\t0\t\n", 1)):              # index out of range
            with self.subTest(text=text), self.assertRaises(ValueError):
                P.parse_alt_results(text, 1)

    def test_an_error_line_is_the_reason(self):
        with self.assertRaisesRegex(ValueError, "sudo -n true succeeds"):
            P.parse_alt_results(guest_out("E\tsudo -n true succeeds for probealt\x1b[2J\n"), 1)

    def test_guest_text_loses_control_characters(self):
        _, got = P.parse_alt_results(guest_out("A\t1\tfail\t1\tbad\x1b]0;x\x07 thing\u009b\r\n", 1), 1)
        self.assertEqual(got[1], ("fail", "1", "bad]0;x thing"))


ALT_GUEST = Path(ROOT) / "labs" / "vm" / "probe_alt_guest.sh"
# tools the guest script may use; a restricted PATH of links to them (and the stand-ins) leaves `timeout` out
GUEST_TOOLS = ("sh", "cat", "sed", "tr", "head", "cut", "date", "sleep", "mktemp", "rm", "touch")


def stand_in(d, name, body):
    path = Path(d) / name
    path.write_text("#!/bin/sh\n" + body)
    path.chmod(0o755)


class GuestScript(unittest.TestCase):
    """probe_alt_guest.sh, run here with stand-ins for getent, useradd, id, su, sudo and doas: the stand-in su
    runs the command with sh -c in a temporary home (never as another user). The commands are stand-ins too
    (echo, sleep, exit): no alternative and no handbook command runs here."""

    def run_guest(self, commands, with_timeout=True, sudo_rc=1, doas_rc=1, limit=2, login_noise="", noise_from=1,
                  args=None):
        """noise_from: the stand-in login prints `login_noise` only from its Nth session on (1: every session)."""
        d = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, d, True)
        home, bin_ = Path(d) / "home", Path(d) / "bin"
        home.mkdir(), bin_.mkdir()
        for tool in GUEST_TOOLS + (("timeout",) if with_timeout else ()):
            os.symlink(shutil.which(tool), bin_ / tool)
        stand_in(bin_, "getent", f'''case "$2" in
  deflt) echo "deflt:x:1000:1000::/home/deflt:/bin/zz9sh" ;;
  probealt) [ -f "{d}/created" ] && echo "probealt:x:4000001:4000001::{home}:/bin/zz9sh" || exit 2 ;;
  *) exit 2 ;;
esac
''')
        stand_in(bin_, "useradd", f'echo "$@" > "{d}/created"\n')
        stand_in(bin_, "id", '[ "$1" = -Gn ] && [ "$2" = probealt ] && { echo "probealt users"; exit 0; }\necho 0\n')
        stand_in(bin_, "sudo", f'exit {sudo_rc}\n')
        stand_in(bin_, "doas", f'exit {doas_rc}\n')
        stand_in(bin_, "su", f'''[ "$1" = -l ] && [ "$2" = -c ] && [ "$4" = probealt ] && [ $# -eq 4 ] || exit 99
cd "{home}" || exit 98
HOME="{home}"; export HOME
n=$(cat "{d}/sessions" 2>/dev/null || echo 0); n=$((n + 1)); echo "$n" > "{d}/sessions"
[ "$n" -ge {noise_from} ] && printf '%s' "{login_noise}"
exec sh -c "$3"
''')
        t0 = time.monotonic()
        p = subprocess.run(["sh", str(ALT_GUEST), *(args or ["deflt", str(limit)])], input="".join(c + "\n" for c in commands),
                           capture_output=True, text=True, env={"PATH": str(bin_), "HOME": d}, timeout=60)
        self.created = (Path(d) / "created").read_text() if (Path(d) / "created").exists() else None
        return p, time.monotonic() - t0

    def test_guest_script_is_posix_and_times_out(self):
        self.assertEqual(subprocess.run(["sh", "-n", str(ALT_GUEST)]).returncode, 0)
        src = ALT_GUEST.read_text()
        for bashism in ("[[", "local ", "function ", "<<<", "${!", "declare ", "pipefail"):
            self.assertNotIn(bashism, src)
        cmds = ["sleep 30", "true", "echo hi", "echo out; echo warning >&2", "echo boom >&2; exit 3",
                "printf '%s\\n' \"a b\" | cat", "test \"$(pwd)\" = \"$HOME\" && echo home",
                "echo out; exit 3", "echo hi; sleep 30"]
        for with_timeout in (True, False):
            with self.subTest(timeout=with_timeout):
                p, took = self.run_guest(cmds, with_timeout=with_timeout)
                self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
                facts, got = P.parse_alt_results(p.stdout, len(cmds))
                self.assertEqual(facts["timeout"], "timeout" if with_timeout else "fallback")
                self.assertLess(took, 20)                                  # the 30 s sleep never holds the pass
                self.assertEqual((got[1][0], got[1][1]), ("fail", "timeout"))
                self.assertIn("timeout", got[1][2])
                self.assertEqual(got[2], ("fail", "0", "no output on stdout"))    # exit 0, nothing printed
                self.assertEqual(got[3], ("ok", "0", ""))
                self.assertEqual(got[4], ("ok", "0", ""))                  # stderr text alone does not fail it
                self.assertEqual(got[5], ("fail", "3", "boom"))
                self.assertEqual(got[6], ("ok", "0", ""))
                self.assertEqual(got[7], ("ok", "0", ""))                  # runs in the user's home
                self.assertEqual(got[8], ("fail", "3", ""))                # output, but exit 3: not ok
                self.assertEqual((got[9][0], got[9][1]), ("fail", "timeout"))   # output, then past the limit
                self.assertEqual(facts["groups"], "probealt users")
                self.assertEqual(facts["user"], "probealt")
                self.assertEqual(facts["shell"], "/bin/zz9sh")
                self.assertEqual(self.created.split(), ["-m", "-s", "/bin/zz9sh", "probealt"])   # same login shell

    def test_a_user_that_can_sudo_or_doas_stops_the_system(self):
        for sudo_rc, doas_rc, tool in ((0, 1, "sudo"), (1, 0, "doas")):
            with self.subTest(tool=tool):
                p, _ = self.run_guest(["echo hi"], sudo_rc=sudo_rc, doas_rc=doas_rc)
                self.assertNotEqual(p.returncode, 0)
                self.assertNotIn("\nA\t", "\n" + p.stdout)                 # nothing ran
                with self.assertRaisesRegex(ValueError, f"{tool} -n true succeeds"):
                    P.parse_alt_results(p.stdout, 1)

    def test_a_login_environment_that_prints_is_refused(self):
        p, _ = self.run_guest(["true"], login_noise="Welcome!")
        self.assertNotEqual(p.returncode, 0)
        with self.assertRaisesRegex(ValueError, "login environment"):
            P.parse_alt_results(p.stdout, 1)

    def test_bad_arguments_are_refused(self):
        """Through the stand-ins (id gives 0), so only the argument checks can refuse them."""
        p, _ = self.run_guest(["echo hi"])                                 # the same stand-ins accept good ones
        self.assertEqual(p.returncode, 0, p.stdout)
        for args, why in ((["deflt", "ten"], "not a positive number"), (["deflt", "0"], "not a positive number"),
                          (["deflt", ""], "not a positive number"), (["de flt", "2"], "not a plain login name"),
                          (["", "2"], "not a plain login name"), (["De;x", "2"], "not a plain login name")):
            with self.subTest(args=args):
                p, _ = self.run_guest(["echo hi"], args=args)
                self.assertNotEqual(p.returncode, 0)
                self.assertTrue(p.stdout.startswith("E\t"), p.stdout)
                self.assertIn(why, p.stdout)

    def test_a_login_that_prints_later_is_caught_by_the_controls(self):
        """A banner that the first sessions do not print (so the pwd check passes): the control `true` before
        the commands, or the one after them, must print nothing, else the system is not proven."""
        # sessions: pwd 1, PATH 2, sudo 3, doas 4, control before 5, the command 6, control after 7
        for noise_from, ran in ((2, False), (7, True)):
            for with_timeout in (True, False):
                with self.subTest(noise_from=noise_from, timeout=with_timeout):
                    p, _ = self.run_guest(["echo hi"], login_noise="Welcome!", noise_from=noise_from,
                                          with_timeout=with_timeout)
                    self.assertNotEqual(p.returncode, 0)
                    self.assertEqual("\nA\t" in "\n" + p.stdout, ran, p.stdout)
                    self.assertNotIn("\nD\t", "\n" + p.stdout)
                    with self.assertRaisesRegex(ValueError, "control"):
                        P.parse_alt_results(p.stdout, 1)

    @unittest.skipUnless(shutil.which("busybox"), "busybox not installed here")
    def test_parses_under_busybox_ash(self):
        self.assertEqual(subprocess.run(["busybox", "ash", "-n", str(ALT_GUEST)]).returncode, 0)


class FakeAltVM:
    """Stands in for vmctl.VM in the alternatives pass: records how it was made and what it was asked."""
    made, answer, rc, boot_fails = [], "", 0, False
    Abort = Exception

    def __init__(self, run_dir, name, backing, restrict=True, seed=None, cache="unsafe", user="lab", vga="none"):
        self.kw = dict(run_dir=run_dir, name=name, backing=backing, restrict=restrict, seed=seed, user=user, vga=vga)
        self.calls, self.stopped = [], False
        FakeAltVM.made.append(self)

    def start(self):
        pass

    def wait_ssh(self, timeout=0):
        if FakeAltVM.boot_fails:
            raise FakeAltVM.Abort(f"{self.kw['name']}: no SSH after {timeout}s")

    def ssh(self, remote, input=None, timeout=300):
        self.calls.append((remote, input))
        if "probe_alt_guest.sh" in remote and not remote.startswith("cat >"):
            return subprocess.CompletedProcess(remote, FakeAltVM.rc, FakeAltVM.answer, "")
        return subprocess.CompletedProcess(remote, 0, "", "")

    def copy_logs(self, host_dir, results=True):
        pass

    def stop(self, delete=True):
        self.stopped = True


SYSTEMS = [{"id": "a-1", "label": "A 1", "user": "auser", "seed": "cloud-init", "image_name": "a.img",
            "os_release": {"ID": "debian", "VERSION_ID": "12"}},
           {"id": "b-2", "label": "B 2", "user": "buser", "seed": "tiny-cloud", "image_name": "b.img",
            "os_release": {"ID": "debian", "VERSION_ID": "12"}}]
COMMANDS = [("dig", "getent hosts localhost"), ("lsb_release", "cat /etc/os-release")]


class ProofPass(unittest.TestCase):
    def setUp(self):
        self.X = X = vmctl()
        X.log = lambda *a, **k: None
        self.cmds = []
        X.dx = lambda cmd, input=None, timeout=600, check=False: (self.cmds.append(cmd),
                                                                  subprocess.CompletedProcess(cmd, 0, "", ""))[1]
        X.ensure_key = lambda: "ssh-ed25519 AAAA test"
        X.fetch_image = lambda system, download: SHA_A
        FakeAltVM.made, FakeAltVM.Abort, FakeAltVM.rc, FakeAltVM.boot_fails = [], X.Abort, 0, False
        FakeAltVM.answer = guest_out("A\t1\tfail\t2\tgetent: no\x1b[1m\nA\t2\tok\t0\t\n", 2)
        X.VM = FakeAltVM
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def test_prove_system_boots_offline_and_never_interpolates_a_command(self):
        got = self.X.prove_system(SYSTEMS[0], COMMANDS, self.tmp / "a-1")
        self.assertEqual(got["status"], {"dig": "fail", "lsb_release": "ok"})
        self.assertEqual(got["fails"], {"dig": ("2", "getent: no[1m")})
        self.assertEqual(got["sha256"], SHA_A)
        (vm,) = FakeAltVM.made
        self.assertTrue(vm.kw["restrict"])                                   # offline: restrict=on
        self.assertEqual(vm.kw["user"], "auser")
        self.assertTrue(vm.stopped)
        sent = dict(vm.calls)
        self.assertEqual(sent["cat > /tmp/probe_alts"], "getent hosts localhost\ncat /etc/os-release\n")
        self.assertEqual(sent["cat > /tmp/probe_alt_guest.sh"], ALT_GUEST.read_text())
        for remote, _ in vm.calls:                                           # commands only travel as a file
            self.assertNotIn("getent hosts", remote)
            self.assertNotIn("/etc/os-release", remote)
        run = [r for r, _ in vm.calls if "sh /tmp/probe_alt_guest.sh" in r]
        self.assertEqual(len(run), 1)
        self.assertIn("sudo -n sh /tmp/probe_alt_guest.sh auser 10", run[0])
        self.assertIn("doas -n sh /tmp/probe_alt_guest.sh auser 10", run[0])
        self.assertIn("< /tmp/probe_alts", run[0])
        self.assertTrue((self.tmp / "a-1" / "alternatives.txt").exists())
        self.assertTrue(any(c.startswith("rm -rf /vm/runs/alts-a-1") for c in self.cmds[-2:]))
        self.assertEqual(self.X._state["runs"], [])

    def test_a_wrong_release_or_a_guest_error_proves_nothing(self):
        for answer, rc, want in ((guest_out("A\t1\tok\t0\t\nA\t2\tok\t0\t\n", 2,
                                            facts={"id": "fedora", "version_id": "45"}), 0, "os-release"),
                                 (guest_out("E\tdoas -n true succeeds for probealt\n"), 1, "doas -n true succeeds"),
                                 (guest_out("A\t1\tok\t0\t\n"), 0, "did not finish")):
            with self.subTest(want=want):
                FakeAltVM.answer, FakeAltVM.rc = answer, rc
                results, not_proven = self.X.run_probe(SYSTEMS[:1], COMMANDS, probe_one=self.X.prove_system)
                self.assertEqual(results, {})
                self.assertIn(want, not_proven["a-1"])
                self.assertTrue(FakeAltVM.made[-1].stopped)

    def write(self, results, not_proven, old=None, selected=None):
        proof = self.tmp / "availability_alt_proof.tsv"
        if old is not None:
            proof.write_text(old)
        report = self.X.write_alt_outputs(SYSTEMS, selected or SYSTEMS, results, not_proven, COMMANDS,
                                          "2026-11-30", 65.0, proof=proof, reports=self.tmp / "reports")
        return P.parse_proof(proof.read_text()), report.read_text()

    def test_offline_boot_failure_marks_column_unknown(self):
        def fake(system, commands, host_dir=None):
            if system["id"] == "b-2":
                raise self.X.Abort("b-2: no SSH after 420s; serial log tail:\nlogin\x1b[0m")
            return {"sha256": SHA_A, "facts": {"shell": "/bin/bash", "path": "/usr/bin:/bin"},
                    "status": {"dig": "ok", "lsb_release": "fail"}, "fails": {"lsb_release": ("1", "cat: denied")}}
        results, not_proven = self.X.run_probe(SYSTEMS, COMMANDS, probe_one=fake)
        self.assertEqual(sorted(results), ["a-1"])
        (systems, rows), report = self.write(results, not_proven)
        self.assertEqual({n: r["status"] for n, r in rows.items()},
                         {"dig": {"a-1": "ok", "b-2": "?"}, "lsb_release": {"a-1": "fail", "b-2": "?"}})
        self.assertEqual(systems, [{"id": "a-1", "date": "2026-11-30", "sha256": SHA_A},
                                   {"id": "b-2", "date": "?", "sha256": "?"}])
        self.assertIn("no SSH after 420s", report)
        self.assertNotRegex(report, r"[\x00-\x08\x0b-\x1f\x7f-\x9f]")
        self.assertIn("cat: denied", report)                                 # every fail, with its reason
        self.assertIn("`lsb_release`", report)

    def test_unprivileged_assertion_failing_marks_column_unknown(self):
        FakeAltVM.answer, FakeAltVM.rc = guest_out("E\tsudo -n true succeeds for probealt: not unprivileged\n"), 1
        results, not_proven = self.X.run_probe(SYSTEMS[:1], COMMANDS, probe_one=self.X.prove_system)
        (_, rows), report = self.write(results, not_proven, selected=SYSTEMS[:1])
        self.assertEqual({r["status"]["a-1"] for r in rows.values()}, {"?"})
        self.assertIn("sudo -n true succeeds", report)

    def test_report_totals_and_partial_run(self):
        old = P.render_proof([{"id": "a-1", "date": "2026-11-01", "sha256": SHA_B},
                              {"id": "b-2", "date": "2026-11-01", "sha256": SHA_B}],
                             {"dig": {"command": "getent hosts localhost", "status": {"a-1": "ok", "b-2": "ok"}},
                              "lsb_release": {"command": "cat /etc/lsb-release", "status": {"a-1": "ok", "b-2": "ok"}}})
        results = {"a-1": {"sha256": SHA_A, "facts": {"shell": "/bin/bash", "path": "/usr/bin:/bin"},
                           "status": {"dig": "fail", "lsb_release": "ok"}, "fails": {"dig": ("timeout", "timeout")}}}
        (systems, rows), report = self.write(results, {}, old=old, selected=SYSTEMS[:1])
        self.assertEqual(rows["dig"]["status"], {"a-1": "fail", "b-2": "ok"})          # b-2 kept: same command
        self.assertEqual(rows["lsb_release"]["status"], {"a-1": "ok", "b-2": "?"})     # command changed
        self.assertEqual(systems[1], {"id": "b-2", "date": "2026-11-01", "sha256": SHA_B})
        self.assertIn("| a-1 | 1 | 1 | 0 |", report)
        self.assertIn("| b-2 | 1 | 0 | 1 |", report)
        self.assertIn("timeout", report)

    def test_a_boot_failure_in_prove_system_cleans_up_and_marks_column_unknown(self):
        FakeAltVM.boot_fails = True
        logged = []
        self.X.log = logged.append
        results, not_proven = self.X.run_probe(SYSTEMS[:1], COMMANDS, probe_one=self.X.prove_system,
                                               verb="proven")
        self.assertEqual(results, {})
        self.assertIn("no SSH", not_proven["a-1"])
        (vm,) = FakeAltVM.made
        self.assertTrue(vm.stopped)
        self.assertIn("rm -rf /vm/runs/alts-a-1", self.cmds)
        self.assertEqual(self.X._state["runs"], [])
        self.assertTrue(any("a-1: NOT proven" in m for m in logged), logged)    # the pass's own word
        (_, rows), report = self.write(results, not_proven, selected=SYSTEMS[:1])
        self.assertEqual({r["status"]["a-1"] for r in rows.values()}, {"?"})
        self.assertIn("no SSH", report)

    def test_a_complete_answer_with_a_nonzero_ssh_exit_is_not_trusted(self):
        FakeAltVM.rc = 255                                                   # e.g. the connection dropped at the end
        results, not_proven = self.X.run_probe(SYSTEMS[:1], COMMANDS, probe_one=self.X.prove_system)
        self.assertEqual(results, {})
        self.assertIn("exited 255", not_proven["a-1"])

    def test_a_kept_fail_does_not_point_at_another_report(self):
        old = P.render_proof([{"id": "a-1", "date": "2026-11-01", "sha256": SHA_B},
                              {"id": "b-2", "date": "2026-11-01", "sha256": SHA_B}],
                             {"dig": {"command": "getent hosts localhost", "status": {"a-1": "ok", "b-2": "fail"}}})
        results = {"a-1": {"sha256": SHA_A, "facts": {}, "status": {"dig": "ok", "lsb_release": "ok"}, "fails": {}}}
        _, report = self.write(results, {}, old=old, selected=SYSTEMS[:1])
        self.assertIn("from an earlier run: run the pass for this system again to see the reason", report)
        self.assertNotIn("report", report.split("## Failures")[1].split("##")[0].replace("Failures", ""))

    def test_guest_text_is_safe_in_a_table_cell(self):
        results = {"a-1": {"sha256": SHA_A, "facts": {"user": "probealt", "groups": "probealt `x` <b>"},
                           "status": {"dig": "fail", "lsb_release": "ok"},
                           "fails": {"dig": ("1", "a`b <script> c\\|d | e & f")}}}
        _, report = self.write(results, {}, selected=SYSTEMS[:1])
        row = next(ln for ln in report.splitlines() if ln.startswith("| `dig` |"))
        self.assertIn("a\\`b &lt;script> c\\\\\\|d \\| e &amp; f", row)
        self.assertEqual(len(re.findall(r"(?<!\\)\|", row)), 6)             # five cells: six unescaped bars
        self.assertIn("probealt \\`x\\` &lt;b>", report)                       # the groups fact is shown, escaped

    def test_timeout_texts_follow_the_one_constant(self):
        self.assertIs(self.X.ALT_TIMEOUT, P.ALT_TIMEOUT)
        saved = P.ALT_TIMEOUT
        try:
            P.ALT_TIMEOUT = 7
            texts = [P.render_proof(PROOF_SYSTEMS, PROOF_ROWS),
                     P.render_alt_report("2026-11-30", PROOF_SYSTEMS, PROOF_ROWS, {}, {}, {}, [])]
        finally:
            P.ALT_TIMEOUT = saved
        for t in texts:
            self.assertIn("7 s", t)
            self.assertNotIn("10 s", t)

    def test_render_failure_writes_nothing(self):
        proof = self.tmp / "availability_alt_proof.tsv"
        with self.assertRaises(self.X.Abort):
            self.X.write_alt_outputs(SYSTEMS, SYSTEMS, {}, {}, [("dig", "getent\thosts")], "2026-11-30", 1.0,
                                     proof=proof, reports=self.tmp / "reports")
        self.assertFalse(proof.exists())
        self.assertFalse((self.tmp / "reports").exists())


if __name__ == "__main__":
    unittest.main()
