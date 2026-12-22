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
sys.path.insert(0, os.path.join(ROOT, "tests"))

import command_decoder  # noqa: E402
import site_ui  # noqa: E402
from option_values import TAKES  # noqa: E402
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
        """The one-line calls to the scenes and to the explained output count in the budgets of those two."""
        script = site_ui.PIECES_SCRIPT
        for call in ("if(tab&&window.cvAdd)cvAdd(card,tab,cmdPieces);", "if(window.cvExplain)cvExplain(card);"):
            self.assertEqual(script.count(call), 1)
            script = script.replace(call, "")
        size = len(script.encode()) + len(minify_css(site_ui.PIECES_CSS).encode())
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

    def test_joined_options_stay_on_one_line(self):
        self.assertRegex(site_ui.PIECES_CSS, r"\.cp-w \{ white-space: nowrap; \}")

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
        self.assertEqual([k for _, k, _ in got], ["program", "option", "value", "action", "", "option", "value"])
        self.assertEqual(matched("ipconfig /all", "/all"), [("/all", "option", 0)])
        self.assertEqual(matched("cat /etc", "/etc"), [("/etc", "target", 0)])

    def test_no_kind_where_it_is_not_certain(self):
        """Review of 22 December 2026: a wrong word is worse than none. One case per cause."""
        def kinds(cmd, *rows):
            return {p[0]: p[1] for p in split([{"cmd": cmd, "rows": [[r] for r in rows]}])[0]}
        for cmd, want in (
                ("vault kv get secret/app", {"kv": "action", "get": ""}),                    # a second or third action
                ("sudo kubeadm token create", {"create": ""}),
                ("netsh int ipv4 show excludedportrange", {"ipv4": "", "show": "", "excludedportrange": ""}),
                ("chronyc -n sources", {"sources": ""}),                                     # an action after an option
                ("redis-cli INFO memory", {"INFO": "", "memory": ""}),                       # an action in capitals
                ("aws --region eu-west-1 s3api list-objects", {"s3api": ""}),
                ("ps aux", {"aux": ""}),                                                     # options without a dash
                ("docker exec web wget -q http://a.example/", {"web": "", "wget": "", "http://a.example/": "target"}),
                ("nltest /sc_verify:corp.local", {"/sc_verify:corp.local": "option"}),       # options with a slash
                ("bcdedit /enum", {"/enum": "option"}),
                ("setsid ./long.sh &>/var/tmp/long.log", {"&>": "part", "/var/tmp/long.log": "target"}),
                ("sudo nft add rule ip nat x tcp dport { 80, 443 }", {"{": "", "80,": "", "443": "", "}": ""}),
                ("Get-ChildItem C:\\ -Directory", {"C:\\": "target", "-Directory": "option"}),
                ("systemctl restart nginx", {"restart": "action", "nginx": "target"})):
            got = kinds(cmd)
            for piece, kind in want.items():
                with self.subTest(cmd=cmd, piece=piece):
                    self.assertEqual(got[piece], kind)
        for cmd, row, piece, kind in (
                ("lvextend -l +100%FREE /dev/vg/lv", "-l +100%FREE", "+100%FREE", "value"),  # a value that starts with +
                ("find / -size +1G", "-size +1G", "+1G", "value"),
                ("pvs -o +pv_used", "-o +pv_used", "+pv_used", "value"),
                ("docker exec -it MONGO mongosh", "docker exec -it MONGO", "MONGO", ""),     # an option that takes no value
                ("route -n get default", "route -n get default", "get", ""),
                ("terraform show -json tfplan", "show -json tfplan", "tfplan", ""),
                ("ping -c2 10.10.2.20", "ping -c2 10.10.2.20", "10.10.2.20", "target")):
            with self.subTest(cmd=cmd):
                self.assertEqual(kinds(cmd, row)[piece], kind)

    def test_a_value_only_after_an_option_that_takes_one(self):
        """The word after any other option is what the command works on. option_values.py is the list, with its official pages."""
        cards, seen = built_cards(), set()
        for card, pieces in zip(cards, split(cards)):
            prog = act = ""
            for i, (text, kind, row, s, _) in enumerate(pieces):
                if kind == "program":
                    prog, act = text, ""
                elif kind == "action":
                    act = text
                elif kind == "value" and i and pieces[i - 1][1] == "option" and row != -1 and s > pieces[i - 1][4]:
                    where, option = f"{prog} {act}".strip(), pieces[i - 1][0]
                    seen.add((where, option))
                    with self.subTest(card=card["id"], option=option, value=text):
                        self.assertIn(option, TAKES.get(where, "").split(), f"{where}: does {option} take a value? See option_values.py")
        self.assertEqual(seen, {(where, o) for where, os_ in TAKES.items() for o in os_.split()}, "option_values.py lists only what the cards use")

    def test_the_operand_is_not_a_value(self):
        """Second review of 22 December 2026, findings 5 and 8: the cards it named, as they are built."""
        cards = {c["id"]: c for c in built_cards()}
        for card, piece, kind in (
                ("cmd-traceroute-tracepath", "203.0.113.10", "target"), ("cmd-pstree", "1343", ""), ("cmd-mdadm", "/dev/md0", "target"),
                ("cmd-fdisk-parted-sgdisk", "/dev/sda", "target"), ("cmd-passwd-s-chage-l-faillock", "deploy", ""),
                ("cmd-semanage-restorecon", "/srv/www", "target"), ("cmd-gpg", "/etc/apt/keyrings/example.gpg", "target"),
                ("cmd-sops-age", "secrets/prod.yaml", "target"), ("cmd-vault-kv", "shop/harbor", "target"), ("cmd-wc", "state", ""),
                ("cmd-declare-mapfile-getopts-shopt", "failed", ""), ("cmd-docker-compose", "svc", ""),
                ("cmd-for-while-read-case", "done", ""), ("cmd-sleep-seq", "done", ""), ("cmd-java-jcmd-keytool", "GC.heap_info", ""),
                ("cmd-kubectl-label-annotate", "pod-security.kubernetes.io/enforce=restricted", ""),
                ("cmd-tmux-screen-setsid-disown", "./long.sh", ""), ("cmd-flock-lslocks", "/usr/local/bin/backup.sh", ""), ("cmd-systemd-run", "/usr/sbin/ufw", "")):
            with self.subTest(card=card, piece=piece):
                self.assertEqual([p[1] for p in split([cards[card]])[0] if p[0] == piece][:1], [kind])
        self.assertEqual(marked("kill -9 4242", "kill", "-9")[-1][:2], ("-9", "option"))                 # 4242 is no value of -9

    def test_a_row_for_the_bare_command_is_not_shown_for_a_longer_one(self):
        """The six cards whose name lit a row that is untrue of the command shown ("no argument: ...")."""
        cards = {c["id"]: c for c in built_cards()}
        for card, words in (("cmd-ip-netns", ("ip",)), ("cmd-umask", ("umask",)), ("cmd-ssh-add", ("ssh-add",)), ("cmd-id-whoami", ("id",)),
                            ("cmd-systemd-analyze", ("systemd-analyze",)), ("cmd-etcdctl", ("etcdctl",))):
            pieces = split([cards[card]])[0]
            for word in words:
                with self.subTest(card=card, word=word):
                    self.assertEqual([(p[1], p[2]) for p in pieces if p[0] == word][:1], [("program", "i")])
        netns = [p for p in split([cards["cmd-ip-netns"]])[0] if p[0] == "netns"][0]
        self.assertNotIn("ip netns", cards["cmd-ip-netns"]["rows"][netns[2]] if netns[2] != "i" else [])
        self.assertEqual(marked("umask", "umask", "umask"), [("umask", "program", 0)])                # the bare command has its row

    def test_a_row_of_its_own_wins_over_the_general_one(self):
        got = matched("systemctl show x -p NRestarts -p Id", "-p NAME", "NRestarts")
        self.assertEqual(got, [("-p", "option", 0), ("NRestarts", "value", 1), ("-p", "option", 0), ("Id", "value", 0)])

    def test_a_part_of_a_target_stays_a_target(self):
        got = matched("docker pull harbor.example.com/shop/api:1.4.2", "harbor.example.com", "shop/api", ":1.4.2")
        self.assertEqual([k for _, k, _ in got], ["target"] * 3)
        self.assertEqual(matched("x --format='{{.Name}}'", ".Name")[0][1], "value")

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

    def test_the_page_dresses_and_answers(self):
        """The page's own script on a stand-in document (pieces_dom.js): lazy, text kept, rows, hover, keys."""
        cards = [{"name": "mtr", "cmd": "mtr -rwc 100 8.8.8.8", "rows": [[["-r"], "report"], [["-w"], "wide"], [["-c 100"], "cycles"], [["-u"], "udp"]]},
                 {"name": "redis-cli", "cmd": "sudo redis-cli  INFO memory | tee /tmp/x", "rows": [[["INFO memory"], "one part"], [["| tee /tmp/x"], "keep it"]]},
                 {"name": "mtr", "cmd": "mtr 8.8.8.8 -u and a plain end", "rows": [[["-u"], "UTC"]]}]                       # no piece at the end: the text must still be there
        res = subprocess.run(["node", os.path.join(ROOT, "tests", "pieces_dom.js")], input=json.dumps({"script": site_ui.PIECES_SCRIPT, "cards": cards}),
                             capture_output=True, text=True, timeout=60)
        self.assertEqual(res.returncode, 0, res.stderr)
        got = json.loads(res.stdout)
        self.assertEqual((got["atLoad"], got["pageNear"], got["first"]), (0, 0, [True, True]))          # only a card near the screen
        for card, seen in zip(cards, got["cards"]):
            pieces, n = seen["pieces"], len(seen["pieces"])
            with self.subTest(card=card["name"]):
                self.assertEqual(seen["text"], card["cmd"])
                self.assertEqual((seen["stops"], seen["stopsAfter"]), (1, 1))                           # one tab stop
                want = [p for p in split([{"cmd": card["cmd"], "name": card["name"], "rows": [r[0] for r in card["rows"]]}])[0] if p[2] != -1]
                self.assertEqual([(p["t"], p["k"], p["r"]) for p in pieces], [(p[0], p[1], None if p[2] == -2 else str(p[2])) for p in want])
                for p, lit in zip(pieces, seen["hover"]):
                    row = [int(p["r"])] if (p["r"] or "").isdigit() else []
                    self.assertEqual((lit["rows"], lit["line"]), (row, p["r"] == "i"), p["t"])
                    self.assertEqual(p["role"], "button" if p["r"] else "note")
                    if row:
                        self.assertTrue(p["label"].endswith(": " + card["rows"][row[0]][1]), p["label"])
                for i, lit in enumerate(seen["fromRow"]):
                    self.assertEqual(lit, [p["t"] for p in pieces if p["r"] == str(i)])
                self.assertEqual(seen["off"], {"rows": [], "line": False, "pieces": []})
                self.assertTrue(seen["focusLit"]["pieces"])
                self.assertEqual(seen["leftLit"], seen["off"])                                          # the light goes with the focus
                self.assertEqual(seen["keys"], [[1, 1], [2, 1], [1, 1], [n - 1, 1], [n - 1, 1], [0, 1], [0, 1]])
        mtr, redis, _ = got["cards"]
        self.assertEqual(mtr["words"], ["-rwc"])                                                        # the dash never stands alone
        self.assertEqual((mtr["key"], redis["key"]), (["program", "option", "value", "target"], ["program", "shell sign", "target"]))
        info = [p for p in redis["pieces"] if p["t"] == "INFO"][0]
        self.assertEqual((info["label"], info["title"]), ("INFO: one part", ""))                        # no kind, so no word for it

    def test_pieces_keep_the_text(self):
        cards = built_cards()
        for c, pieces in zip(cards, split(cards)):
            at = 0
            for text, kind, _, s, e in pieces:
                self.assertGreaterEqual(s, at, c["id"])
                self.assertEqual(c["cmd"][at:s].strip(), "", c["id"])           # only spaces between two pieces
                self.assertIn(kind, ("program", "action", "option", "value", "target", "part", ""))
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
