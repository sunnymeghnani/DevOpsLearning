"""The moving scenes of 16 command cards (scenes/): packed by hand with node and committed, so build_site.py runs without node.

These tests pack the source again and compare, hold each scene to its card (the sample lines it shows and marks, the sentence it
quotes, the table the player reads), and run the player on the real cards in a stand-in document (card_dom.js): what a typed line
plays, how it is read, and the clock, keys and buttons. The drawing itself is looked at in Chrome by scenes/check.cjs."""
import hashlib
import json
import re
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tests"))

import cards_tree  # noqa: E402
import scenes  # noqa: E402
import site_ui  # noqa: E402
from scenes import build  # noqa: E402

BUDGET = 35_000           # bytes in index.html: scenes, player, style, the button and the call in site_ui.py
CALL = "if(tab&&window.cvAdd)cvAdd(card,tab,cmdPieces);"
SHOWN = json.loads((ROOT / "scenes" / "shown.json").read_text(encoding="utf-8"))
PAGE = (ROOT / "index.html").read_text(encoding="utf-8") if (ROOT / "index.html").exists() else ""


def card_source(title):
    for f in sorted((ROOT / "commands").glob("*.md")):
        m = re.search(rf"^### {re.escape(title)} — .*?(?=^### |\Z)", f.read_text(encoding="utf-8"), re.S | re.M)
        if m:
            return m[0]
    raise AssertionError(f"no card {title!r}")


class Packed(unittest.TestCase):
    @unittest.skipUnless(shutil.which("node"), "node is not installed")
    def test_packed_files_are_what_the_source_packs(self):
        for name, text in build.pack().items():
            with self.subTest(name=name):
                same = (ROOT / "scenes" / name).read_bytes() == text.encode("utf-8")
                self.assertTrue(same, "look at the scenes, then run: python3 scenes/build.py")

    def test_budget(self):
        self.assertIn(CALL, site_ui.UI_SCRIPT)
        self.assertLessEqual(len((scenes.SCENES_CSS + scenes.SCENES_SCRIPT + CALL).encode("utf-8")), BUDGET)

    def test_page_carries_them_once(self):
        self.assertEqual(PAGE.count(scenes.SCENES_SCRIPT), 1)
        self.assertEqual(PAGE.count(scenes.SCENES_CSS.strip()), 1)

    def test_typed_text_stays_text(self):
        js = (ROOT / "scenes" / "player.js").read_text(encoding="utf-8")
        for bad in ("innerHTML", "insertAdjacentHTML", "outerHTML", "document.write", "eval(", "fetch(", "localStorage"):
            self.assertNotIn(bad, js)
        self.assertNotRegex(js, r'h\("h[1-6]"')               # a scene adds no heading to the page outline

    def test_style_keeps_the_focus_ring_and_stays_off_paper(self):
        self.assertRegex(scenes.SCENES_CSS, r"\.cv-go:focus-visible,\.vz :focus-visible\{outline:3px solid var\(--accent\)")
        self.assertIn("@media print{.cv-go,.cv-host{display:none}}", scenes.SCENES_CSS)
        self.assertIn(".vz button[aria-disabled=true]{", scenes.SCENES_CSS)

    def test_a_card_copied_into_a_module_brings_no_scene_along(self):
        """command_decoder.py copies the card: without the button, the scene and the rows the scene has lit."""
        js = (ROOT / "command_decoder.py").read_text(encoding="utf-8")
        self.assertIn("copy.querySelectorAll('.cmd-used, .cv-go, .cv-host').forEach(function (n) { n.remove(); });", js)
        self.assertIn("copy.querySelectorAll('.cv-hit').forEach(function (n) { n.classList.remove('cv-hit'); });", js)

    def test_colours_come_from_the_theme(self):
        for name in ("player.css", "player.js"):
            text = (ROOT / "scenes" / name).read_text(encoding="utf-8")
            self.assertEqual(re.findall(r"#[0-9a-fA-F]{3,8}\b|rgba?\(", text), [], name)
        self.assertNotRegex((ROOT / "scenes" / "player.css").read_text(encoding="utf-8"), r"transition|animation")


class Cards(unittest.TestCase):
    def test_sixteen_scenes(self):
        self.assertEqual(list(SHOWN), list(build.CARDS))
        self.assertEqual(len(SHOWN), 16)

    def test_shown_and_marked_lines_still_stand_in_the_card(self):
        for key, play in SHOWN.items():
            lines = build.sample(play["card"]).split("\n")
            for n, step in enumerate(play["steps"], 1):
                with self.subTest(scene=key, step=n):
                    if "quoted" in step:
                        self.assertIn(step["quoted"], card_source(play["card"]))
                    elif step:
                        at = step["from"]
                        self.assertEqual(lines[at:at + len(step["lines"])], step["lines"], "the sample changed: check this scene")
                        for mark in ("good", "bad"):
                            self.assertIn(step[mark], [None, *lines])

    def test_each_card_has_what_the_player_reads(self):
        for key, play in SHOWN.items():
            with self.subTest(scene=key):
                text = card_source(play["card"])
                self.assertRegex(text, r"(?m)^\*\*Read the command:?\*\*")
                self.assertRegex(text, r"(?m)^\| Part \| Meaning \|$")

    def test_the_words_and_moves_are_the_reviewed_ones(self):
        """Every step was read against its card and its sources on 22 December 2026. A changed word, fact or move needs that reading
        again: then write the new mark, which the message shows, into SEALS."""
        plays = packed_plays()
        for key, play in zip(build.CARDS, plays):
            for n, step in enumerate(play["steps"], 1):
                what = [play["nodes"], play["links"], {k: v for k, v in step.items() if k in "htkdfmxl" or k == "dim"}]
                mark = hashlib.sha256(json.dumps(what, ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()[:6]
                with self.subTest(scene=key, step=n, mark=mark):
                    self.assertEqual(SEALS[key].split()[n - 1], mark)


def packed_plays():
    run = subprocess.run(["node", "-e", "global.window=global;" + (ROOT / "scenes" / "packed.js").read_text(encoding="utf-8").split("\n")[-2]
                          + "console.log(JSON.stringify(cvPlays()))"], capture_output=True, text=True, timeout=60)
    if run.returncode:
        raise AssertionError(run.stderr)
    return json.loads(run.stdout)


SEALS = {
    "mtr": "f17ba2 f84925 530197 6a8e61 a504d5", "tracepath": "ea828d 8cff92 2b05e6", "ping": "0f389a 0b6899",
    "ss": "e22af1 4c3c57", "nc": "544def b11ade 8d90c1", "tcpdump": "f8e843 e39241 02c054",
    "dig": "35be51 5ff2b9 0701ae", "resolvectl": "18556d 06dc2f", "ufw": "228d38 a0d35e dff876",
    "nft": "208463 5807eb", "openssl": "0f9715 ebb237 c3166c", "curl": "cda4dc ad6f54 dbeaad 4b572e",
    "ssh": "6bb1f6 c95a04", "kubectl": "62f967 6d9563 9cc982", "kill": "bab560 448c90 4b1fa0",
    "systemctl": "5ba9a5 dd05f6"}

# What a typed line plays: the number of the step that is true for the whole line, or None for "not your command".
# First the lines the card itself prints: "Start with", "Read the command" and every "$" line of its sample output, in this order.
OWN = {"mtr": [1, 5], "tracepath": [1], "ping": [1, 1], "ss": [2, 1, 1, None], "nc": [None, 1, 2, 3], "tcpdump": [None, 1], "dig": [1, 3],
       "resolvectl": [1], "ufw": [None, 1, None], "nft": [None, 1, None, 2], "openssl": [1, None], "curl": [None, 1], "ssh": [None, None],
       "kubectl": [1, 2, 2, None], "kill": [None, 1], "systemctl": [None, None]}
# Then the table of the review of 22 December 2026 (every one of these once played another command's result), and lines near them.
TYPED = {
    "kubectl": [("kubectl delete deploy/api", None), ("kubectl get pods", None), ("kubectl rollout status deploy/api", 1),
                ("kubectl rollout restart deploy/web", None), ("kubectl rollout undo deploy/web --to-revision=3", None), ("kubectl -n shop rollout undo deploy/web", 3)],
    "nft": [("sudo nft flush ruleset", None), ("nft delete table inet x", None), ("sudo nft list table inet y", None)],
    "kill": [("kill -0 4242", None), ("kill -STOP 4242", None), ("kill -3 4242", None), ("kill -s KILL 4242", None), ("killall -v java", None), ("kill 4242", 1),
             ("kill -9 4242", 2), ("kill -KILL 4242", 2), ("sudo kill -HUP 4242", 3), ("kill -9 0", None), ("kill 4242 4243", None)],
    "ufw": [("sudo ufw deny from 192.0.2.7", None), ("sudo ufw deny from 192.0.2.7 to any port 443 proto tcp", 3), ("sudo ufw allow 443/tcp", None),
            ("ufw delete 2", None), ("sudo ufw insert 1 deny from 192.0.2.7 to any port 443 proto tcp", 1), ("sudo ufw insert 1 deny from 192.0.2.7 to any port 80 proto tcp", None),
            ("sudo ufw allow from 192.0.2.7", None)],
    "systemctl": [("sudo systemctl start nginx", None), ("systemctl status nginx", None), ("sudo systemctl stop redis", 1), ("sudo systemctl stop nginx", None),
                  ("sudo systemctl stop docker.socket docker", None)],
    "resolvectl": [("resolvectl flush-caches", None), ("resolvectl query example.org", 1)],
    "ssh": [("ssh -v -o BatchMode=yes deploy@192.0.2.20 true", None), ("ssh -J bastion deploy@192.0.2.20", None), ("ssh -N -L 9000:db.internal:3306 me@host", 1),
            ("ssh -N -R 9000:localhost:3000 me@host", 2), ("ssh -N -R 9000:db.internal:3000 me@host", None), ("ssh -N -L 9000:db.internal:3306 me@host uptime", None)],
    "nc": [("nc -zvu HOST 53", None), ("nc -l 9000", None), ("nc -zv -w 3 192.0.2.7 443", None)],
    "openssl": [("openssl x509 -in cert.pem", None), ("openssl s_client -connect example.org:443 -servername example.org", 1), ("openssl s_client -connect mail.example.org:25", None),
                ("openssl s_client -connect a.example.org:443 -servername b.example.org", None)],
    "curl": [("curl http://example.org/", None), ("curl -v https://example.org/", 1), ("curl -v https://x.test:8443/", None), ("curl -vk https://example.org/", None), ("curl -v https://example.org/a", None)],
    "ss": [("sudo ss -ltnp 'sport = :22'", None), ("sudo ss -tlnp", 2), ("sudo ss -tulpn", None), ("ss -ltnp", None)],
    "dig": [("dig @1.1.1.1 example.org", None), ("dig example.org", 1), ("dig example.org MX", None), ("dig MX", None), ("dig -x 192.0.2.10", None)],
    "mtr": [("mtr 1.1.1.1", 1), ("mtr -r 1.1.1.1", None), ("mtr -c 10 1.1.1.1", None), ("mtr -bwr -c100 1.1.1.1", 5), ("mtr --frob 1.1.1.1", None), ("mtr 1.1.1.1 && rm -rf /", None),
            ("mtr 1.1.1.1; reboot", None), ("mtr 1.1.1.1 1.0.0.1", None), ("mtr", None)],
    "ping": [("ping -c 4 192.0.2.7", 1), ("ping -M do -s 1472 192.0.2.7", None), ("ping 192.0.2.7 | tee x", None)],
    "tracepath": [("tracepath -n 192.0.2.7", 1), ("tracepath 192.0.2.7", None), ("traceroute -n 192.0.2.7", None)],
    "tcpdump": [("sudo tcpdump -ni eth0", None), ("sudo tcpdump -t -n -i any -c 6 host 192.0.2.7 and tcp port 443", 1), ("sudo tcpdump -t -n -i any -c 6 host 192.0.2.7 and udp port 443", None)],
}
# How a typed line is read: [(card, line, what the list under the box says, what it must not say)].
READ = [
    ("systemctl", "sudo systemctl stop app", ["app the target"], ["stops every container"]),                       # 2: the row of another command
    ("ufw", "sudo ufw insert 1 deny from 192.0.2.7 to any port 443 proto tcp", ["insert 1 position 1"], ["open TCP 443 to everyone"]),
    ("openssl", "openssl s_client -connect a.example.org:443 -servername a.example.org", [], ["hand the leaf certificate"]),
    ("ping", "ping -c 4 192.0.2.7", ["-c 4 on this card -c 100: send 100 probes", "192.0.2.7 the target"], ["-c 4 send"]),    # 3: the card's own value
    ("mtr", "mtr -c 10 192.0.2.7", ["-c 10 on this card -c 100: 100 cycles"], ["-c 10 100"]),
    ("tcpdump", "sudo tcpdump -ni eth0", ["-i eth0 on this card -i any: every interface"], ["-i eth0 every"]),
    ("ping", "ping -c 100 192.0.2.7", ["-c 100 send 100 probes"], ["on this card"]),
    ("dig", "dig @1.1.1.1 example.org", ["@1.1.1.1 on this card @ns1.example.net: ask this server", "example.org the target"], ["@1.1.1.1 the target", "does not explain"]),    # 4
    ("systemctl", "systemctl restart nginx", ["nginx short for", "restart stop then start"], ["does not explain"]),
    ("kill", "kill -s KILL 4242", ["does not explain -s", "does not explain KILL", "4242 the target"], ["KILL the target"]),
    ("kill", "kill -9 4242", ["-9 the kernel ends it", "4242 the target"], ["does not explain"]),
    ("killall", "killall -v java", ["killall -v java every process named"], ["PID", "does not explain"]),
    ("ufw", "sudo ufw allow from 192.0.2.7", ["from 192.0.2.7 on this card from 198.51.100.23 to any"], ["does not explain", "443 to everyone"]),
    ("nc", "nc -zv web01 443", ["web01 443 on this card 192.0.2.10 443: host and port"], ["does not explain"]),
    ("ss", "sudo ss -ltnpZ", ["does not explain -Z", "-l listening sockets"], ["does not explain -l"]),
    ("mtr", "mtr 192.0.2.7 && rm -rf /", ["192.0.2.7 the target", "does not explain && rm -rf / in"], ["-r report mode"]),   # 12
    ("kubectl", "kubectl delete deploy/api", ["does not explain delete", "deploy/api the target"], ["rolled out"]),
]


@unittest.skipUnless(shutil.which("node"), "node is not installed")
class Player(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cards, cls.keys = cards_tree.page_cards(build.CARDS.values()), list(build.CARDS)
        cls.own = {key: cls.card_lines(cls.cards[title], title) for key, title in build.CARDS.items()}
        cls.lines = {key: cls.own[key] + [line for line, _ in TYPED[key]] for key in cls.keys}
        cls.want = {key: OWN[key] + [step for _, step in TYPED[key]] for key in cls.keys}
        cls.more = {key: [line + tail for line in cls.own[key] for tail in (" extra", " -Z", " && reboot", " | tee x")] for key in cls.keys}
        cls.read = {key: [r[1] for r in READ if r[0] == key or r[0] == "killall" and key == "kill"] for key in cls.keys}
        odd = {"mtr": ["ping 192.0.2.7", "", "mtr <img src=x onerror=alert(1)>", "mtr " + "x" * 3000 + "'"]}
        typed = {i: cls.lines[k] + cls.more[k] + cls.read[k] + odd.get(k, []) for i, k in enumerate(cls.keys)}
        script = "\n".join(s.strip().removeprefix("<script>").removesuffix("</script>") for s in (scenes.SCENES_SCRIPT, site_ui.PIECES_SCRIPT))
        cls.got = cards_tree.run(script=script, cards=[cls.cards[t] for t in build.CARDS.values()], typed=typed, handle=0)
        cls.scene = dict(zip(cls.keys, cls.got["scenes"]))

    @staticmethod
    def card_lines(card, title):
        paras = [k for k in card[2:] if not isinstance(k, str) and re.match("Start with|Read the command", cards_tree.text(k))]
        first = [next(cards_tree.text(x) for x in p[2:] if x[0] == "code") for p in paras]
        return first + [line[2:] for line in build.sample(title).split("\n") if line.startswith("$ ")]

    def typed(self, key, group):
        start = {"lines": 0, "more": len(self.lines[key]), "read": len(self.lines[key]) + len(self.more[key])}[group]
        lines = getattr(self, group)[key]
        return list(zip(lines, self.scene[key]["typed"][start:start + len(lines)]))

    def assert_not_yours(self, key, line, seen):
        """No movement, no output, the card's own command above the picture, and the line that says so."""
        shows = self.scene[key]["open"]
        self.assertEqual((seen["moves"], seen["labels"], seen["pre"], seen["moved"]), ([], [], "", False), line)
        self.assertEqual((seen["cmd"], seen["names"], seen["step"][:7]), (shows["cmd"], shows["names"], "Step 1 "), line)
        self.assertRegex(seen["not"], r"^This scene shows .+, not your command\.$")

    def test_a_typed_line_plays_only_the_step_that_is_true_for_it(self):
        self.assertEqual({k: len(v) for k, v in self.own.items()}, {k: len(v) for k, v in OWN.items()})
        for key in self.keys:
            for (line, seen), want in zip(self.typed(key, "lines"), self.want[key]):
                with self.subTest(scene=key, line=line):
                    if want is None:
                        self.assert_not_yours(key, line, seen)
                    else:
                        self.assertEqual((seen["step"].split()[1], seen["not"]), (str(want), ""))
                        self.assertTrue(seen["moves"] and seen["moved"])
                        chips = [c.lstrip("-") for c in seen["cmd"]]                             # the typed line stands above the picture
                        self.assertTrue(all(c in line for c in chips) and "unknown" not in [k for _, k in seen["kinds"]], seen["kinds"])

    def test_one_word_more_and_the_line_is_another_command(self):
        for key in self.keys:
            for line, seen in self.typed(key, "more"):
                with self.subTest(scene=key, line=line):
                    self.assert_not_yours(key, line, seen)

    def test_the_picture_takes_the_typed_values(self):
        def seen(key, line):
            return dict(self.typed(key, "lines"))[line]
        one = seen("mtr", "mtr 1.1.1.1")
        self.assertIn("1.1.1.1", one["names"][4])
        self.assertIn("4.|-- 1.1.1.1 ", one["pre"])
        self.assertNotIn("203.0.113.50", one["pre"])
        tunnel = seen("ssh", "ssh -N -L 9000:db.internal:3306 me@host")
        self.assertEqual([n[1:] for n in tunnel["names"][1:]], ["youport 9000 opens", "ssh serverhost", "port 3306db.internal there"])
        self.assertNotRegex(" ".join(tunnel["names"] + tunnel["moves"]) + tunnel["body"].split("Key idea")[0], "15432|5432")
        self.assertIn("port 9000 on the server comes back to port 3000", seen("ssh", "ssh -N -R 9000:localhost:3000 me@host")["body"])
        self.assertIn('deployment "api" successfully rolled out', seen("kubectl", "kubectl rollout status deploy/api")["pre"])
        self.assertIn("PID 4242", seen("kill", "kill -9 4242")["names"][2] + seen("kill", "kill 4242")["names"][2])
        self.assertNotIn("$", seen("ss", "sudo ss -tlnp")["pre"])                          # rows of two samples, without the other command

    def test_a_typed_line_is_read_with_the_words_of_the_card(self):
        for key in self.keys:
            for line, seen in self.typed(key, "read"):
                want, never = next((r[2], r[3]) for r in READ if r[1] == line)
                said = "\n".join(seen["list"])
                with self.subTest(line=line):
                    for words in want:
                        self.assertIn(words, said)
                    for words in never:
                        self.assertNotIn(words, said)

    def test_a_line_of_another_program(self):
        ping, empty, tag, long = self.scene["mtr"]["typed"][-4:]
        self.assert_not_yours("mtr", "ping", ping)                                         # nothing is left of the line before
        self.assertEqual(ping["said"], "This card does not explain ping. It explains mtr.")
        self.assertEqual((empty["said"], empty["not"], empty["moves"], empty["cmd"]), ("Type a command first.", "", [], ["mtr", "8.8.8.8"]))
        self.assert_not_yours("mtr", "tag", tag)
        self.assertIn("onerror=alert(1)", tag["said"])                                                 # it stays text
        self.assertIn("x" * 3000, long["said"])                                            # nothing is cut off

    def test_the_same_word_has_the_same_kind_in_the_card_and_in_the_scene(self):
        import test_command_pieces as pieces
        built = {c["name"]: c for c in pieces.built_cards()}
        for key, title in build.CARDS.items():
            line = built[title]["cmd"]
            seen = dict(self.typed(key, "lines"))[line]
            if seen["not"]:
                continue
            card = [(p[0], p[1]) for p in pieces.split([built[title]])[0] if p[0] != "-"]
            with self.subTest(card=title):
                self.assertEqual([(t if len(t) > 2 else t.lstrip("-"), k) for t, k in seen["kinds"]], [(t if len(t) > 2 else t.lstrip("-"), k) for t, k in card])

    def test_opening_and_closing(self):
        self.assertEqual(self.got["ready"], [False] * 16)                                  # the button comes when the card nears the screen
        for key, seen in self.scene.items():
            with self.subTest(scene=key):
                self.assertEqual((seen["go"], seen["goOpen"], seen["closed"]), ("Show it move", "Hide the scene", [0, "Show it move", []]))
                self.assertEqual(seen["label"], ["Type the command (simulation, example numbers: nothing is run or sent)", True])
                self.assertEqual(seen["live"], [["status", "group"], "polite"])
                self.assertEqual((seen["open"]["not"], seen["open"]["off"]), ("", 0))
                self.assertNotIn("unknown", [k for _, k in seen["open"]["kinds"]])
                for step, shown in zip(seen["steps"], SHOWN[key]["steps"]):
                    self.assertNotRegex(step["body"] + step["pre"] + "".join(step["names"]), r"undefined|\{\w\}")
                    self.assertEqual(bool(step["pre"]), bool(shown))
                    self.assertEqual(len(step["marked"]), 1 if "quoted" in shown else len({shown.get("good"), shown.get("bad")} - {None}))

    def test_clock_keys_and_buttons(self):
        h = self.got["handle"]
        self.assertTrue(h["moves"], "the dots move")
        self.assertEqual((h["paused"], h["goesOn"]), ([True, "Play"], True))
        self.assertEqual(h["ended"], [0, "Pause/true", False])                             # aria-disabled keeps the keyboard focus, disabled loses it
        self.assertEqual((h["pauseAtEnd"], h["replayed"]), (0, True))
        self.assertEqual(h["backAtOne"], ["Step 1 of 5", "true", False])
        self.assertEqual((h["next"], h["back"]), ("Step 2 of 5", "Step 1 of 5"))
        self.assertEqual(h["keys"], ["Step 2 of 5", "Step 3 of 5", "Step 2 of 5"])
        self.assertEqual((h["space"], h["r"], h["inBox"]), ("Play", "Pause", "Step 2 of 5"))
        self.assertLessEqual(h["framesAfterClosing"], 1)                                   # the clock stops with the scene
        frames, labels, pause = h["still"]                                                 # reduced motion: the end state at once
        self.assertEqual((frames, pause), (0, "Pause/true"))
        self.assertIn("hop 3, target", labels)


if __name__ == "__main__":
    unittest.main()
