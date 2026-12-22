"""The moving scenes of 16 command cards (scenes/): packed by hand with node and committed, so build_site.py runs without node.

These tests pack the source again and compare, and hold each scene to its card: the sample lines it shows and marks,
the sentence it quotes, and the table the player reads must still be there."""
import json
import re
import shutil
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import scenes  # noqa: E402
import site_ui  # noqa: E402
from scenes import build  # noqa: E402

BUDGET = 31_000           # bytes in index.html: scenes, player, style, the button and the call in site_ui.py
CALL = "if(tab&&window.cvAdd)cvAdd(card,tab);"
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


if __name__ == "__main__":
    unittest.main()
