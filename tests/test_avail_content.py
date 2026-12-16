"""Works-everywhere lines in the module text (part 4): the finder, the exceptions file and the guard
(avail_content.py). Pure tests: no network, no Docker, no VM, nothing from the handbook is executed.

Run: python3 -m unittest tests.test_avail_content -v
Design: docs/superpowers/specs/2026-12-01-availability-content-pass-design.md (sections 3 to 5).
"""
import os
import sys
import unittest
from pathlib import Path

ROOT = str(Path(__file__).resolve().parents[1])
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "labs", "vm"))
import avail_content as C  # noqa: E402
import command_decoder as cd  # noqa: E402
import probelib as P  # noqa: E402

M = "01-test.md"
F = "```"

# made-up rows in the shape probelib.parse_alt returns, never the real notes
DIG = {"name": "dig", "alternative": "getent hosts HOST", "values": {"HOST": "localhost"}, "note": "addresses only"}
RESOLVECTL = {"name": "resolvectl", "alternative": "getent hosts HOST", "values": {"HOST": "localhost"},
              "note": "like a query"}
LSBLK = {"name": "lsblk", "alternative": "cat /proc/partitions", "values": {}, "note": "sizes only"}
VMSTAT = {"name": "vmstat", "alternative": "top -bn1 | head -n 5", "values": {}, "note": "one snapshot"}
IOSTAT = {"name": "iostat", "alternative": "cat /proc/diskstats", "values": {}, "note": "raw counters"}
BASH = {"name": "bash", "alternative": "sh -n FILE", "values": {"FILE": "/etc/profile"}, "note": "syntax check"}
SUDO = {"name": "sudo", "alternative": "-", "values": {}, "note": "no stand-in"}
ROWS = [DIG, RESOLVECTL, LSBLK, VMSTAT, IOSTAT, BASH, SUDO]
WORDS = C.scope_rows(ROWS)

DIG_LINE = C.render_line(DIG)
RES_LINE = C.render_line(RESOLVECTL)
LSBLK_LINE = C.render_line(LSBLK)


def text(*lines):
    return "\n".join(lines) + "\n"


def exc(heading, word, kind="not-applicable", reason="the section needs what the note says is missing", module=M):
    return {"module": module, "heading": heading, "word": word, "kind": kind, "reason": reason}


def read(name):
    with open(os.path.join(ROOT, name), encoding="utf-8") as fh:
        return fh.read()


class Finder(unittest.TestCase):
    def test_a_place_per_word_and_section(self):
        md = text(
            "# Module",                 # 1
            "",                         # 2
            "## One",                   # 3
            "",                         # 4
            F + "bash",                 # 5
            "dig example.com",          # 6
            F,                          # 7
            "",                         # 8
            "Prose about it.",          # 9
            "",                         # 10
            "Again.",                   # 11
            F + "bash",                 # 12
            "dig +short example.com",   # 13
            F,                          # 14
            "",                         # 15
            "### Deeper",               # 16
            "",                         # 17
            "More prose.",              # 18
            "",                         # 19
            F + "sh",                   # 20
            "dig example.org",          # 21
            F,                          # 22
            "",                         # 23
            "## Two",                   # 24
            "",                         # 25
            F + "bash",                 # 26
            "df -h",                    # 27
            F,                          # 28
            "",                         # 29
            "Then list the devices.",   # 30
            F + "bash",                 # 31
            "lsblk",                    # 32
            F,                          # 33
            "",                         # 34
            "Done.")                    # 35
        self.assertEqual(C.places([(M, md)], WORDS),
                         [C.Place(M, "one", "dig", (5, 12, 20), 9), C.Place(M, "two", "lsblk", (31,), 35)])

    def test_words_inside_wrappers_and_nested_commands_count(self):
        for line, word in (("sudo lsblk", "lsblk"), ("docker exec web dig x", "dig"),
                           ('ip=$(dig +short x)', "dig")):
            with self.subTest(line=line):
                md = text("## S", "", F + "bash", line, F)
                self.assertEqual([(p.word, p.blocks) for p in C.places([(M, md)], WORDS)], [(word, (3,))])

    def test_out_of_scope(self):
        md = text("## Shell", "", F + "bash", "bash deploy.sh", F)
        self.assertEqual(C.places([(M, md)], WORDS), [])               # bash is never a place
        self.assertNotIn("bash", WORDS)
        self.assertNotIn("sudo", WORDS)                                # no alternative
        md = text("## Mac", "", F + "bash", "# macOS (Terminal)", "lsof -i :80", "vmstat 1", F,
                  "", F + "bash", "lsblk", F)
        self.assertEqual([(p.word, p.blocks) for p in C.places([(M, md)], WORDS)], [("lsblk", (9,))])
        md = text("## Win", "", F + "powershell", "dig example.com", F, "", F + "bash", "vmstat 1", F)
        self.assertEqual([(p.word, p.blocks) for p in C.places([(M, md)], WORDS)], [("vmstat", (7,))])
        md = text("## Only", "", F + "bash", "dig example.com", F)
        for module in ("17-windows.md", "20-macos.md"):
            self.assertEqual(C.places([(module, md)], WORDS), [])
        md = text("## Only mac", "", F + "bash", "# macOS (Terminal), not Linux", "vmstat 1", F)
        self.assertEqual(C.places([(M, md)], WORDS), [])               # its only block is skipped

    def test_insert_after_skips_sample_output(self):
        cmd = [F + "bash", "dig example.com", F]                        # closing fence on line 3
        plain_out = ["", F, "93.184.216.34", F]                         # 4..7
        self.assertEqual(C.insert_after(cmd + plain_out + ["", "## Next"], 3), 7)
        rows = cmd + plain_out + ["", F + "text", "more output", F, "", "## Next"]
        self.assertEqual(C.insert_after(rows, 3), 11)
        rows = cmd + ["", "Example:", "", F, "output", F, ""]           # label 5, fence 7..9
        self.assertEqual(C.insert_after(rows, 3), 9)
        # a "$ cmd" transcript of the block's own commands is sample output, labelled or not, in any output fence
        transcript = [F, "$ dig example.com", "93.184.216.34", F]       # 5..8 after the blank line 4
        self.assertEqual(C.insert_after(cmd + [""] + transcript + ["", "### Next"], 3), 8)
        self.assertEqual(C.insert_after(cmd + ["", "Example:"] + transcript, 3), 9)
        self.assertEqual(C.insert_after(cmd + ["", F + "console", "$ dig example.com", "1.2.3.4", F], 3), 8)
        two = [F + "bash", "df -h", "dig example.com", F]               # closing fence on line 4
        self.assertEqual(C.insert_after(two + ["", F, "$ df -h", "/dev/sda1 50G", F, "", F + "bash", "id", F], 4), 9)
        self.assertEqual(C.insert_after(cmd + plain_out + [""] + transcript, 3), 12)   # two output fences
        # compared by command word: the block's command with other values, or piped on, is still its transcript
        for shown in ("$ dig app.example.com", "$ sudo dig +short x | head -n 1"):
            self.assertEqual(C.insert_after(cmd + ["", F, shown, "10.0.0.5", F], 3), 8, shown)
        for nxt in ([F + "yaml", "a: 1", F],                            # config: not output
                    [F + "bash", "df -h", F],                           # another command block
                    [F, "$ df -h", F],                                  # a command the block does not run
                    [F, "$ dig example.com", "$ df -h", F],             # one command the block does not run
                    [F + "yaml", "$ dig example.com", F],               # the block's command, not an output fence
                    ["## Next section"], ["### Sub"],
                    ["Run this next:", F + "bash", "id", F]):           # a label stays with its fence
            with self.subTest(nxt=nxt):
                self.assertEqual(C.insert_after(cmd + [""] + nxt, 3), 3)
        self.assertEqual(C.insert_after(cmd, 3), 3)                     # end of file

    def test_insert_after_goes_past_the_explanation(self):
        cmd = [F + "bash", "dig example.com", F]                        # closing fence on line 3
        out = ["", F, "93.184.216.34", F]                               # 4..7
        cases = (
            (["", "Some prose."], 5),                                   # to the end of the file
            (["", "Some prose.", "", "## Next"], 5),                    # prose followed by a heading
            (["", "Some prose.", "", "### Sub"], 5),
            (["", "Para one", "continued.", "", "- a", "- b", "", "| x | y |", "> quote", "", F + "bash", "id", F],
             6),                                                        # the first paragraph only
            (["", "Para.", "", "Run this next:", F + "bash", "id", F], 5),   # before the label of the next fence
            (["", "Para.", "Run this next:", "", F + "yaml", "a: 1", F], 3),   # a 2-line label paragraph
            (["", "Para one.", "", "Para two.", "", "Para three."], 5),            # several paragraphs: the first
            (["", "What it means.", "", "**Hands-on lab**", "", "Do this."], 5),   # a bold pseudo-heading after
            (["", "Key columns:", "", "- a", "- b", "", "Later prose."], 8),       # a lead plus its list
            (["", "**What it means:**", "- a", "", "Later."], 6),
            (["", "Some prose.", "", F, "plain output", F, "", "More."], 11),        # output after prose: crossed
            (["", "**What it means:**", "", "- a", "- b", "", "Later."], 8),        # a bold lead, then a blank line
            (["", "**Hands-on lab (test VM only)**", "", "Do this."], 3),          # a bold pseudo-heading
            (["", "**Fix:**", "", "Do this.", "", "**Next step**"], 7),
            (["", "This long paragraph runs", "over two lines and ends:", F + "bash", "id", F], 3),
            (["", "Lead:", "", "This paragraph runs", "on and ends:", "", F + "bash", "id", F], 5),
            (["", "Example:", "No fence follows."], 6),                 # a label with no fence is prose
            (["", "The answer section to read:", F, ";; ANSWER", F, "", "So it resolves.", "", "## N"],
             10),                                                       # output after its introduction
            (["", "- item:", F, "out", F], 8),
        )
        for nxt, want in cases:
            with self.subTest(nxt=nxt):
                self.assertEqual(C.insert_after(cmd + nxt, 3), want)
        self.assertEqual(C.insert_after(cmd + out + ["", "What it means.", "", "## Next"], 3), 9)
        self.assertEqual(C.insert_after(cmd + out + ["", "Run:", F + "bash", "id", F], 3), 7)

    def test_a_lead_inside_the_explanation_keeps_its_table(self):
        cmd = [F + "bash", "dig example.com", F]                        # closing fence on line 3
        table = ["| x | y |", "|---|---|", "| 1 | 2 |"]
        nested = ["", "**What it means:**", "", "- a", "- Other causes:", ""] + table + ["", "Later."]
        self.assertEqual(C.insert_after(cmd + nested, 3), 12)          # after the table (10..12), not the lead

    def test_a_bracketed_note_under_the_output_belongs_to_it(self):
        cmd = [F + "bash", "dig example.com", F]                        # closing fence on line 3
        out = ["", F, "93.184.216.34", F]                               # 4..7
        explained = ["", "**What it means:**", "", "- a", "- b", "", "Later."]
        self.assertEqual(C.insert_after(cmd + out + ["", "(Columns removed for width.)"] + explained, 3), 14)
        self.assertEqual(C.insert_after(cmd + out + ["", "(Trimmed by hand", "for width.)"] + explained, 3), 15)
        self.assertEqual(C.insert_after(cmd + ["", "(Run it as root.)", "", "Later."], 3), 5)   # no output: prose
        # not a note: the explanation itself, line 9 (the line goes after it, not after "- b" on 14)
        for para in ("(Columns removed for width; see below.", "The name resolves (one A record)"):
            with self.subTest(para=para):
                self.assertEqual(C.insert_after(cmd + out + ["", para] + explained, 3), 9)
        # only one note, right under the output fence: a second bracketed paragraph (11) is the explanation
        self.assertEqual(C.insert_after(cmd + out + ["", "(Note one.)", "", "(Note two.)"] + explained, 3), 11)

    def test_a_run_of_arrow_paragraphs_is_one_explanation(self):
        cmd = [F + "bash", "dig example.com", F]                        # closing fence on line 3
        out = ["", F, "93.184.216.34", F]                               # 4..7
        arrows = ["", "**What it means:**", "", "→ One.", "", "→ Two", "goes on.", "", "→ It points to:", "",
                  "| x | y |", "|---|---|", "| 1 | 2 |", "", "Where else:", "", "| p |", "", "**Why:** x"]
        self.assertEqual(C.insert_after(cmd + out + arrows, 3), 20)    # the last arrow and its table (18..20)
        self.assertEqual(C.insert_after(cmd + ["", "→ One.", "", "→ Two.", "", "Later."], 3), 7)
        self.assertEqual(C.insert_after(cmd + ["", "Prose.", "", "→ Not under a lead.", ""], 3), 5)
        # the run starts at any "→" block taken, a lead's too, and goes on past a table an arrow introduced
        self.assertEqual(C.insert_after(cmd + out + ["", "Lead:", "", "→ a", "", "→ b", "", "Later."], 3), 13)
        self.assertEqual(C.insert_after(cmd + out + ["", "Lead:", "", "→ a:", "", "| x |", "", "→ b", "", "Later."],
                                        3), 15)

    def test_two_words_in_one_block_keep_first_appearance_order(self):
        block = text(F + "bash", "vmstat 1 5; iostat -xz 1 3", "iostat -d", F)
        self.assertEqual(C.block_words(block, WORDS), ["vmstat", "iostat"])
        found = C.places([(M, "## S\n\n" + block)], WORDS)
        self.assertEqual([p.word for p in found], ["vmstat", "iostat"])
        self.assertEqual({p.after for p in found}, {6})


class Lines(unittest.TestCase):
    def test_render_and_recognise(self):
        self.assertEqual(DIG_LINE, "**`dig` not installed?** On any system: `getent hosts HOST` (addresses only)")
        self.assertEqual(C.render_line(DIG, "getent hosts app.example.com"),
                         "**`dig` not installed?** On any system: `getent hosts app.example.com` (addresses only)")
        md = text("intro", "## Names", "", F + "bash", "dig x", F, "", DIG_LINE, "",
                  F, DIG_LINE, F, "", "**`dig` not installed?** On any system: `getent hosts x` (unclosed",
                  "**Not installed here?** On any system: `getent hosts HOST` (addresses only)",
                  "  " + RES_LINE, "A **`dig` not installed?** mention mid-sentence is prose.")
        self.assertEqual(C.added_lines(md), [(8, "names", "dig", "getent hosts HOST", "addresses only"),
                                             (14, "names", "", "", ""), (15, "names", "", "", ""),
                                             (16, "names", "resolvectl", "getent hosts HOST", "like a query"),
                                             (17, "names", "", "", "")])        # any mention is a candidate

    def test_command_matches(self):
        for cmd in ("getent hosts HOST", "getent hosts app.example.com", "getent hosts 10.0.0.1"):
            self.assertTrue(C.command_matches(DIG, cmd), cmd)
        for cmd in ("getent ahosts HOST", "getent hosts a b", "getent hosts $(id)", "getent hosts HOST | head",
                    "getent hosts ", "getent  hosts HOST"):
            self.assertFalse(C.command_matches(DIG, cmd), cmd)
        namei = {"alternative": "ls -ld / /DIR /DIR/FILE", "values": {"DIR": "etc", "FILE": "passwd"}, "note": "x"}
        self.assertTrue(C.command_matches(namei, "ls -ld / /etc /etc/passwd"))
        self.assertTrue(C.command_matches(namei, "ls -ld / /DIR /DIR/FILE"))
        self.assertFalse(C.command_matches(namei, "ls -ld / /etc /var/passwd"))
        literal = {"alternative": "grep PRETTY_NAME /etc/os-release", "values": {"PRETTY_NAME": "PRETTY_NAME"},
                   "note": "x"}
        self.assertTrue(C.command_matches(literal, "grep PRETTY_NAME /etc/os-release"))
        self.assertFalse(C.command_matches(literal, "grep NAME /etc/os-release"))
        ethtool = {"alternative": "grep . /sys/class/net/IFACE/operstate", "values": {"IFACE": "lo"},
                   "note": "speed is in /sys/class/net/IFACE/speed"}
        self.assertTrue(C.command_matches(ethtool, "grep . /sys/class/net/IFACE/operstate"))
        self.assertFalse(C.command_matches(ethtool, "grep . /sys/class/net/eth0/operstate"))


class Guard(unittest.TestCase):
    def assertFindings(self, md, n, exceptions=(), rows=ROWS, contains=""):
        found = C.check([(M, md)], rows, list(exceptions))
        self.assertEqual(len(found), n, "\n".join(found))
        if contains:
            self.assertIn(contains, found[0])
        return found

    names = (F + "bash", "dig example.com", F)
    disks = (F + "bash", "lsblk", F)

    def test_clean_module(self):
        md = text("## Names", "", *self.names, "", DIG_LINE, "", "## Disks", "", *self.disks)
        self.assertFindings(md, 0, [exc("disks", "lsblk")])

    def test_missing_line_is_a_finding(self):
        md = text("## Names", "", *self.names)
        self.assertFindings(md, 1, contains=f"{M}: names: dig: ")

    def test_line_and_exception_together(self):
        md = text("## Names", "", *self.names, "", DIG_LINE)
        self.assertFindings(md, 1, [exc("names", "dig", "covered")], contains=f"{M}: names: dig: ")

    def test_stray_and_duplicate_lines(self):
        md = text("## Names", "", *self.names, "", DIG_LINE, "", "## Other", "", "Prose.", "", DIG_LINE)
        self.assertFindings(md, 1, contains=f"{M}: other: dig: ")
        md = text("## Names", "", *self.names, "", DIG_LINE, "", DIG_LINE)
        self.assertFindings(md, 1, contains="second")

    def test_dig_and_resolvectl_lines_count_for_their_own_word(self):
        block = (F + "bash", "resolvectl query example.com", "dig example.com", F)
        self.assertFindings(text("## Names", "", *block, "", RES_LINE, "", DIG_LINE), 0)
        self.assertFindings(text("## Names", "", *block, "", RES_LINE), 1, contains=f"{M}: names: dig: ")
        self.assertFindings(text("## Names", "", *block, "", DIG_LINE), 1, contains=f"{M}: names: resolvectl: ")
        self.assertFindings(text("## Names", "", *block, "", DIG_LINE, "", DIG_LINE), 2)   # second dig, no resolvectl

    def test_the_word_comes_from_the_lead_in(self):
        md = text("## Names", "", *self.names, "", "**`dig` not installed?** On any system: `getent hosts HOST` "
                  "(like a query)")                                     # resolvectl's note under dig's lead-in
        self.assertFindings(md, 1, contains=f"{M}: names: dig: line 7: the note is not the current note of dig")
        old = "**Not installed here?** On any system: `getent hosts HOST` (addresses only)"
        self.assertFindings(text("## Names", "", *self.names, "", DIG_LINE, "", old), 1, contains="old lead-in")
        self.assertFindings(text("## Names", "", *self.names, "", DIG_LINE, "", "- " + old), 1, contains="old lead-in")
        self.assertFindings(text("## Names", "", *self.names, "", DIG_LINE, "", "> " + DIG_LINE), 1, contains="line 9")
        for word, row in (("sudo", SUDO), ("bash", BASH), ("nosuch", dict(DIG, name="nosuch"))):
            with self.subTest(word=word):
                md = text("## Names", "", *self.names, "", DIG_LINE, "", C.render_line(row, "sh -n x"))
                self.assertFindings(md, 1, contains=f"{M}: names: {word}: line 9: {word} has no works-everywhere")

    def test_changed_note_is_a_finding(self):
        md = text("## Names", "", *self.names, "", DIG_LINE)
        rows = [dict(DIG, note="addresses only, now worded differently")] + ROWS[1:]
        self.assertFindings(md, 1, rows=rows, contains="not the current note")

    def test_changed_command_is_a_finding(self):
        md = text("## Names", "", *self.names, "", C.render_line(DIG, "getent ahosts HOST"))
        self.assertFindings(md, 1, contains="does not match")

    def test_malformed_line(self):
        lead = C.LEAD.format(word="dig")
        for bad in (lead + "`getent hosts HOST` (addresses only", lead + "`getent hosts HOST` (addresses\nonly)",
                    "**`dig` not installed?** `getent hosts HOST` (addresses only)"):
            with self.subTest(bad=bad):
                self.assertFindings(text("## Names", "", "Prose.", "", bad), 1, contains="line 5")
        # indented by four spaces or a tab, the page shows the line as code: a finding, and the place has no line
        for indent in ("    ", "      ", "\t", "  \t"):
            with self.subTest(indent=indent):
                found = self.assertFindings(text("## Names", "", *self.names, "", indent + DIG_LINE), 2,
                                            contains=f"{M}: names: dig: line 7: indented")
                self.assertIn("no line and no exception", found[1])
        self.assertFindings(text("## Names", "", *self.names, "", "   " + DIG_LINE), 0)     # three spaces: prose

    def test_position(self):
        out = (F, "93.184.216.34", F)
        md = text("## Names", "", *self.names, "", DIG_LINE, "", *out)
        self.assertFindings(md, 1, contains="the line goes after line 11")
        md = text("## Names", "", *self.names, "", "Example:", *out, "", DIG_LINE, "", "## Next")
        self.assertFindings(md, 0)                                      # after the output and its label
        md = text("## Names", "", *self.names, "", F + "bash", "df -h", F, "", DIG_LINE)
        self.assertFindings(md, 1, contains="not after a block")
        md = text("## Names", "", F + "bash", "dig @1.1.1.1 example.com", F, "", "Prose.", "", *self.names,
                  "", DIG_LINE)
        self.assertFindings(md, 0)
        # a "$ cmd" transcript of the block is sample output: the line goes after it, never between
        shown = (F, "$ dig example.com", "93.184.216.34", F)
        md = text("## Names", "", *self.names, "", DIG_LINE, "", *shown)
        self.assertFindings(md, 1, contains="the line goes after line 12")
        self.assertFindings(text("## Names", "", *self.names, "", *shown, "", DIG_LINE), 0)
        self.assertFindings(text("## Names", "", *self.names, "", "Example:", *shown, "", DIG_LINE), 0)
        # the transcript shows another command of the same block: still its sample output
        two = (F + "bash", "df -h", "dig example.com", F)
        df_shown = (F, "$ df -h", "/dev/sda1 50G", F)
        md = text("## Names", "", *two, "", DIG_LINE, "", *df_shown)
        self.assertFindings(md, 1, contains="goes after line")
        self.assertFindings(text("## Names", "", *two, "", *df_shown, "", DIG_LINE), 0)
        # a fence holding a command the block does not run is not its output: the line goes before it
        other = (F, "$ df -h", "/dev/sda1 50G", F)
        self.assertFindings(text("## Names", "", *self.names, "", DIG_LINE, "", *other), 0)
        self.assertFindings(text("## Names", "", *self.names, "", *other, "", DIG_LINE), 1,
                            contains="not after a block")

    def test_position_after_the_explanation(self):
        out = (F, "93.184.216.34", F)
        explained = ("", "Para one", "goes on.", "")
        # after the first paragraph that follows the block (and its output): clean
        self.assertFindings(text("## Names", "", *self.names, *explained, DIG_LINE, "", "- a", "", "Later."), 0)
        self.assertFindings(text("## Names", "", *self.names, "", *out, *explained, DIG_LINE), 0)
        md = text("## Names", "", *self.names, *explained, "- a", "", DIG_LINE)     # past the explanation
        self.assertFindings(md, 1, contains="not after a block")
        self.assertFindings(text("## Names", "", *self.names, "", "Key columns:", "", "- a", "", DIG_LINE), 0)
        self.assertFindings(text("## Names", "", *self.names, "", "**What it means:**", "", DIG_LINE, "", "- a"),
                            1, contains="the line goes after line 11")
        self.assertFindings(text("## Names", "", *self.names, "", DIG_LINE, "", "**Hands-on lab**", "", "Do."), 0)
        md = text("## Names", "", *self.names, "", "Runs on", "and ends:", "", DIG_LINE, "", F + "bash", "id", F)
        self.assertFindings(md, 1, contains="the line goes after line 5")       # before the label paragraph
        self.assertFindings(text("## Names", "", *self.names, "", DIG_LINE, "", "Runs on", "and ends:", "",
                                 F + "bash", "id", F), 0)
        self.assertFindings(text("## Names", "", *self.names, "", "Prose.", "", DIG_LINE), 0)
        self.assertFindings(text("## Names", "", *self.names, "", "Prose.", "", DIG_LINE, "", "### Sub"), 0)
        # between the output and its explanation, or in the middle of the explanation: a finding
        md = text("## Names", "", *self.names, "", *out, "", DIG_LINE, *explained, "## Next")
        self.assertFindings(md, 1, contains="the line goes after line 14")
        md = text("## Names", "", *self.names, "", "Key columns:", "", DIG_LINE, "", "- a", "", "## Next")
        self.assertFindings(md, 1, contains="the line goes after line 11")
        # a label stays with its (not output) fence: the line goes before the label, never between them
        nxt = (F + "bash", "df -h", F)
        self.assertFindings(text("## Names", "", *self.names, "", "Para.", "", DIG_LINE, "", "Run this next:",
                                 *nxt), 0)
        md = text("## Names", "", *self.names, "", "Para.", "", "Run this next:", "", DIG_LINE, "", *nxt)
        self.assertFindings(md, 1, contains="dig: line 11")
        md = text("## Names", "", *self.names, "", "Run this next:", DIG_LINE, *nxt)
        found = self.assertFindings(md, 2, contains="the line goes after line 5")
        self.assertIn("dig: line 8: not its own paragraph", found[1])           # glued to the label and the fence
        # two words of one block: their lines follow each other after the explanation
        block = (F + "bash", "resolvectl query example.com", "dig example.com", F)
        md = text("## Names", "", *block, "", "Para.", "", RES_LINE, "", DIG_LINE, "", "## Next")
        self.assertFindings(md, 0)

    def test_a_line_is_its_own_paragraph(self):
        # a blank line missing before or after the line: the page joins it to that paragraph (final review, G)
        para = ("", "Prose.", "", DIG_LINE, "", "Later.")
        self.assertFindings(text("## Names", "", *self.names, *para), 0)
        md = text("## Names", "", *self.names, "", "Prose.", DIG_LINE, "", "Later.")
        self.assertFindings(md, 1, contains=f"{M}: names: dig: line 8: not its own paragraph")
        md = text("## Names", "", *self.names, "", "Prose.", "", DIG_LINE, "Later.")
        self.assertFindings(md, 1, contains=f"{M}: names: dig: line 9: not its own paragraph")
        md = text("## Names", "", *self.names, "", "Prose.", DIG_LINE, "Later.")            # both blank lines gone
        self.assertFindings(md, 1, contains=f"{M}: names: dig: line 8: not its own paragraph")
        md = text("## Names", "", *self.names, "", "Prose.", "  ", DIG_LINE, " ", "Later.")  # blank: spaces only
        self.assertFindings(md, 0)
        self.assertFindings("\n".join(("## Names", "", *self.names, "", "Prose.", "", DIG_LINE)), 0)  # end of file
        # two lines after one block: a blank line between them keeps both clean; glued, both are found
        block = (F + "bash", "resolvectl query example.com", "dig example.com", F)
        self.assertFindings(text("## Names", "", *block, "", "Para.", "", RES_LINE, "", DIG_LINE, "", "## Next"), 0)
        found = self.assertFindings(text("## Names", "", *block, "", "Para.", "", RES_LINE, DIG_LINE, "", "## Next"),
                                    2, contains="resolvectl: line 10: not its own paragraph")
        self.assertIn("dig: line 11: not its own paragraph", found[1])

    def test_stale_and_bad_exceptions(self):
        md = text("## Names", "", *self.names, "", DIG_LINE, "", "## Disks", "", *self.disks)
        ok = exc("disks", "lsblk")
        self.assertFindings(md, 1, [ok, exc("names", "lsblk")], contains="matches no place")
        self.assertFindings(md, 1, [exc("disks", "lsblk", kind="skip")], contains="kind")
        self.assertFindings(md, 1, [exc("disks", "lsblk", reason="x" * 111)], contains="110")
        self.assertFindings(md, 0, [exc("disks", "lsblk", reason="x" * 110)])
        self.assertFindings(md, 1, [exc("disks", "lsblk", reason=" ")], contains="empty")
        self.assertFindings(md, 1, [ok, ok], contains="twice")
        md = text("## Names", "", *self.names, "", "## Disks", "", *self.disks)
        self.assertFindings(md, 0, [exc("disks", "lsblk"), exc("names", "dig")])
        self.assertFindings(md, 1, [exc("names", "dig"), exc("disks", "lsblk")], contains="order")

    def test_exceptions_parse(self):
        head = "# a comment\n\n"
        self.assertEqual(C.parse_exceptions(head + f"{M}\tdisks\tlsblk\tcovered\tsee the block below\n"),
                         [exc("disks", "lsblk", "covered", "see the block below")])
        with self.assertRaisesRegex(ValueError, "line 3"):
            C.parse_exceptions(head + f"{M}\tdisks\tlsblk\tcovered\n")

    def test_duplicate_headings(self):
        md = text("## Names", "", *self.names, "", DIG_LINE, "", "## Names", "", "Prose.")
        self.assertFindings(md, 1, contains="heading")
        self.assertFindings(text("## Notes", "", "a", "## Notes", "", "b"), 0)

    def test_same_code(self):
        old = text("## Names", "", *self.names, "", "Prose.")
        self.assertTrue(C.same_code(old, text("## Names", "", *self.names, "", DIG_LINE, "", "Prose.")))
        self.assertFalse(C.same_code(old, text("## Names", "", F + "bash", "dig example.org", F, "", "Prose.")))
        self.assertFalse(C.same_code(old, text("## Names", "", F + "sh", "dig example.com", F, "", "Prose.")))


class Committed(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.texts = list(cd.handbook_texts(ROOT))
        cls.alt_rows = P.parse_alt(read("availability_alt.tsv"), P.parse_tsv(read("availability.tsv"))[1])
        cls.words = C.scope_rows(cls.alt_rows)

    def test_sections_agree_with_the_decoder(self):
        for name, md in self.texts:
            with self.subTest(module=name):
                self.assertEqual([(h, body) for h, _, body in C.sections(md)], cd.h2_sections(md))
                rows = md.split("\n")
                for h, line, _ in C.sections(md):
                    self.assertTrue(rows[line - 1].startswith("## "), (h, line))

    def test_blocks_see_the_decoder_words(self):
        for name, md in self.texts:
            for h, line, body in C.sections(md):
                seen = []
                for b in C._blocks(line + 1, body):
                    seen += [w for w in C.block_words(b.text, self.words) if w not in seen]
                want = []
                for cmd in cd.command_lines(body):
                    for seg in cd.segments(cmd):
                        w = cd.normalize_head(seg[0])
                        if w in self.words and w not in want:
                            want.append(w)
                with self.subTest(module=name, heading=h):
                    self.assertEqual(seen, want)

    def test_exceptions_file_parses(self):
        found = C.parse_exceptions(read(C.EXC_FILE))
        self.assertIsInstance(found, list)
        self.assertTrue(read(C.EXC_FILE).startswith("#"))

    def test_every_place_is_handled(self):
        found = C.check(self.texts, self.alt_rows, C.parse_exceptions(read(C.EXC_FILE)))
        self.assertEqual(found, [], "\n".join(found))


if __name__ == "__main__":
    unittest.main()
