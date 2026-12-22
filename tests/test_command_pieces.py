"""Command pieces: the "Read the command" line of every decoder card, split in the browser (site_ui.py, PIECES_*)."""
import html
import json
import os
import re
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

import command_decoder  # noqa: E402
import site_ui  # noqa: E402
from page_slim import minify_css  # noqa: E402

BUDGET = 11000            # bytes of script and CSS, docs/superpowers/specs/2026-12-22-command-visuals-design.md part A
FLOOR_PIECES = 0.88       # share of all pieces with a table row or, for the card's own name, its "In one line" paragraph
FLOOR_OPTIONS = 0.99      # share of the options with a table row
FLOOR_MARKED = 0.95       # share of all pieces that are coloured and named: the ones above, and those whose kind is certain


def built_cards():
    with open(os.path.join(ROOT, "index.html"), encoding="utf-8") as f:
        page = f.read()
    out = []
    for m in re.finditer(r'<div class="cmd-card" id="(cmd-[^"]+)"[^>]*>(.*?)(?=<div class="cmd-card" id=|</section>)', page, re.S):
        read = m.group(2)[m.group(2).index("Read the command:</strong>"):]
        body = re.search(r"<tbody>(.*?)</tbody>", read, re.S).group(1)
        strip = lambda s: html.unescape(re.sub(r"<[^>]+>", "", s))
        name = strip(re.search(r"<h3[^>]*>(.*?)</h3>", m.group(2), re.S).group(1)).split(" \u2014 ")[0]
        out.append({"id": m.group(1), "name": name, "cmd": strip(re.search(r"<code>(.*?)</code>", read, re.S).group(1)),
                    "rows": [[strip(c) for c in re.findall(r"<code>(.*?)</code>", cell, re.S)]
                             for cell in re.findall(r"<tr><td>(.*?)</td>", body, re.S)]})
    return out


def split(cards):
    """cmdPieces, as the page ships it, over [{cmd, rows}]: a list of [text, kind, row] lists."""
    js = site_ui.PIECES_SCRIPT
    fn = js[js.index("function cmdPieces"):js.index('if(typeof IntersectionObserver')].rsplit("(function", 1)[0]
    run = (fn + "\nconst cards = JSON.parse(require('fs').readFileSync(0, 'utf8'));"
           "console.log(JSON.stringify(cards.map(c => cmdPieces(c.cmd, c.rows, c.name).map(p => [c.cmd.slice(p.s, p.e), p.k, p.r, p.s, p.e]))));")
    res = subprocess.run(["node", "-e", run], input=json.dumps(cards), capture_output=True, text=True, timeout=60)
    if res.returncode:
        raise AssertionError(res.stderr)
    return json.loads(res.stdout)


def matched(cmd, *rows):
    """{piece: row number} for the pieces that have a row."""
    return [(p[0], p[1], p[2]) for p in split([{"cmd": cmd, "rows": [list(r) if isinstance(r, tuple) else [r] for r in rows]}])[0]
            if explained(p) and p[2] != "i"]


def explained(p):
    return p[2] == "i" or p[2] >= 0


def marked(cmd, name, *rows):
    """The pieces the page colours: [text, kind, what explains it]."""
    return [(p[0], p[1], p[2]) for p in split([{"cmd": cmd, "name": name, "rows": [[r] for r in rows]}])[0] if p[2] != -1]


class Markup(unittest.TestCase):
    def test_budget(self):
        size = len(site_ui.PIECES_SCRIPT.encode()) + len(minify_css(site_ui.PIECES_CSS).encode())
        self.assertLessEqual(size, BUDGET)

    def test_page_carries_the_script_once(self):
        with open(os.path.join(ROOT, "index.html"), encoding="utf-8") as f:
            page = f.read()
        self.assertEqual(page.count("function cmdPieces("), 1)
        self.assertNotIn('class="cp"', page)                     # cards add no bytes: the browser makes the pieces

    def test_text_nodes_only(self):
        for bad in ("innerHTML", "outerHTML", "insertAdjacentHTML", "document.write", "eval("):
            self.assertNotIn(bad, site_ui.PIECES_SCRIPT)

    def test_no_motion(self):
        self.assertNotRegex(site_ui.PIECES_CSS, r"transition|animation")
        self.assertNotIn("scrollIntoView", site_ui.PIECES_SCRIPT)

    def test_each_kind_has_its_own_line_style(self):
        for kind in ("program", "action", "option", "value", "target"):
            self.assertIn(f"[data-k={kind}]", site_ui.PIECES_CSS)
        self.assertIn(".cp:focus-visible", site_ui.PIECES_CSS)

    def test_the_figure_is_linked_from_its_six_cards(self):
        _, cards = command_decoder.load_cards(ROOT)
        links = {c["id"]: m[1] for c in cards for m in [re.search(r'"figures/linux-server\.html#(\w+)"', c["body_md"])] if m}
        self.assertEqual(links, {"cmd-df": "df", "cmd-free": "free", "cmd-top-htop": "top", "cmd-ss": "ss",
                                 "cmd-systemctl-list-units-list-unit-files": "units", "cmd-journalctl": "log"})

    def test_every_card_is_read(self):
        _, cards = command_decoder.load_cards(ROOT)
        self.assertEqual({c["id"] for c in built_cards()}, {c["id"] for c in cards})


class Matching(unittest.TestCase):
    def test_option_with_its_value(self):
        self.assertEqual(matched("ping -c 100 10.0.1.20", "-c 100"), [("-c", "option", 0), ("100", "value", 0)])
        self.assertEqual(matched("journalctl --since '30 min ago'", "--since '30 min ago'")[1], ("'30 min ago'", "value", 0))
        self.assertEqual(matched("x -n 5 a", "-n N"), [("-n", "option", 0), ("5", "value", 0)])

    def test_key_value(self):
        self.assertEqual(matched("sudo sysctl -w vm.swappiness=10", "vm.swappiness=N"), [("vm.swappiness=10", "value", 0)])
        self.assertEqual(matched("tool --level=err x", "--level"), [("--level=err", "option", 0)])

    def test_joined_short_options(self):
        got = matched("mtr -rwbc 100 8.8.8.8", "-r", "-w", "-b", "-c 100", "-z")
        self.assertEqual(got, [("r", "option", 0), ("w", "option", 1), ("b", "option", 2), ("c", "option", 3), ("100", "value", 3)])
        self.assertEqual(matched("ss -ltnp", "-l", "-p"), [("l", "option", 0), ("p", "option", 1)])   # t, n stay plain

    def test_several_forms_and_a_stray_semicolon(self):
        self.assertEqual(matched("ss -a", ("-l", "-a")), [("-a", "option", 0)])
        self.assertEqual(matched("nstat -n; sleep 60", "-n;"), [("-n", "option", 0)])

    def test_another_value_is_not_explained(self):
        self.assertEqual(matched("top -n 2", "-n 5"), [])
        self.assertEqual(matched("openssl x509 -noout", "-n", "-o"), [])        # one long option, not five short ones
        self.assertEqual(matched("ls --no-pager", "--no"), [])
        self.assertEqual(matched("git revert e91b3c0", "revert HEAD"), [])      # HEAD is a real name, not a placeholder

    def test_pipes_and_sudo(self):
        got = matched("sudo ss -n | sort -n", "sudo", "-n", "sort -n")
        self.assertEqual(got, [("sudo", "program", 0), ("-n", "option", 1), ("sort", "program", 2), ("-n", "option", 2)])

    def test_kinds(self):
        got = matched("sudo kubectl -n shop get pods -l app=web", "sudo", "-n shop", "get pods", "-l app=web")
        self.assertEqual([k for _, k, _ in got], ["program", "option", "value", "action", "target", "option", "value"])
        self.assertEqual(matched("ipconfig /all", "/all"), [("/all", "option", 0)])
        self.assertEqual(matched("cat /etc", "/etc"), [("/etc", "target", 0)])

    def test_the_cards_own_name_points_at_its_first_paragraph(self):
        self.assertEqual(marked("mtr -c 100 8.8.8.8", "mtr", "-c 100"),
                         [("mtr", "program", "i"), ("-c", "option", 0), ("100", "value", 0), ("8.8.8.8", "target", -2)])
        self.assertEqual(marked("docker run x", "docker run")[:2], [("docker", "program", "i"), ("run", "action", "i")])
        self.assertEqual(marked("sudo top", "top / htop"), [("sudo", "program", -2), ("top", "program", "i")])

    def test_the_cards_tool_run_by_another_one(self):
        self.assertEqual(marked("docker exec db mongosh", "mongosh")[-1], ("mongosh", "program", "i"))
        self.assertEqual(marked("openssl s_client", "openssl s_client")[-1], ("s_client", "action", "i"))

    def test_a_target_is_named_only_when_it_is_certain(self):
        self.assertEqual(marked("tail -F /var/log/app.log", "tail"), [("tail", "program", "i")])      # may be the option's value
        self.assertEqual(marked("tc qdisc show dev eno1", "tc")[-1], ("show", "action", -2))          # "dev" is a keyword
        self.assertEqual(marked("echo hi > /tmp/x", "echo"), [("echo", "program", "i")])              # after a redirect

    def test_pieces_keep_the_text(self):
        cards = built_cards()
        for c, pieces in zip(cards, split(cards)):
            at = 0
            for text, kind, _, s, e in pieces:
                self.assertGreaterEqual(s, at, c["id"])
                self.assertEqual(c["cmd"][at:s].strip(), "", c["id"])           # only spaces between two pieces
                self.assertIn(kind, ("program", "action", "option", "value", "target", "part"))
                at = e
            self.assertEqual(c["cmd"][at:].strip(), "", c["id"])

    def test_share_matched(self):
        cards = built_cards()
        pieces = [p for ps in split(cards) for p in ps if p[1] != "part" or explained(p)]
        options = [p for p in pieces if p[1] == "option"]
        share, opts = (sum(map(explained, ps)) / len(ps) for ps in (pieces, options))
        seen = sum(p[2] != -1 for p in pieces) / len(pieces)
        print(f"\ncommand pieces: {len(cards)} cards, {len(pieces)} pieces, {share:.1%} explained, {seen:.1%} coloured; "
              f"{len(options)} options, {opts:.1%} matched")
        self.assertGreaterEqual(share, FLOOR_PIECES)
        self.assertGreaterEqual(opts, FLOOR_OPTIONS)
        self.assertGreaterEqual(seen, FLOOR_MARKED)


if __name__ == "__main__":
    unittest.main()
