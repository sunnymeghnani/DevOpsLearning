"""Explained output (explained_output.py): the marked line of seven cards' own samples, and the sentence under it."""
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
import site_ui  # noqa: E402
from explained_output import OUTPUT, OUTPUT_CSS, OUTPUT_JS  # noqa: E402
from page_slim import minify_css  # noqa: E402

BUDGET = 3_200            # bytes in index.html: script, sentences, style and the call in site_ui.py
CALL = "if(window.cvExplain)cvExplain(card);"


def samples(title):
    """The code blocks of one card, in order."""
    for f in sorted((ROOT / "commands").glob("*.md")):
        m = re.search(rf"^### {re.escape(title)} — .*?(?=^### |\Z)", f.read_text(encoding="utf-8"), re.S | re.M)
        if m:
            return re.findall(r"^```\w*\n(.*?)^```", m[0], re.S | re.M)
    raise AssertionError(f"no card {title!r}")


class ExplainedOutput(unittest.TestCase):
    def test_every_marked_line_and_word_still_stands_in_its_card(self):
        self.assertEqual(len(OUTPUT), 7)
        for card, (line, words, say) in OUTPUT.items():
            with self.subTest(card=card):
                found = [b.split("\n").count(line) for b in samples(card)]
                self.assertEqual(sum(found), 1, "the sample changed: choose the line again and read its sentence")
                at = 0
                for word in words:                                  # in this order: the script looks from left to right
                    self.assertIn(word, line[at:])
                    at = line.index(word, at) + len(word)
                self.assertLessEqual(len(say), 160)

    def test_budget(self):
        self.assertIn(CALL, site_ui.PIECES_SCRIPT)
        size = len((site_ui.OUTPUT_SCRIPT + minify_css(OUTPUT_CSS) + CALL).encode("utf-8"))
        self.assertLessEqual(size, BUDGET, size)

    def test_page_carries_it_once_and_cards_stay_unmarked(self):
        page = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertEqual(page.count(site_ui.OUTPUT_SCRIPT), 1)
        self.assertNotIn('class="ol"', page)                        # the browser makes the marks
        for bad in ("innerHTML", "outerHTML", "insertAdjacentHTML", "eval("):
            self.assertNotIn(bad, OUTPUT_JS)
        self.assertNotRegex(OUTPUT_CSS, r"transition|animation")

    @unittest.skipUnless(shutil.which("node"), "node is not installed")
    def test_script_keeps_the_sentences(self):
        run = subprocess.run(["node", "-e", "global.window=global;" + site_ui.OUTPUT_SCRIPT.replace("var OUTPUT_DATA=", "var OUTPUT_DATA=global.got=")
                              + "console.log(JSON.stringify(got),typeof cvExplain)"], capture_output=True, text=True, timeout=60)
        self.assertEqual(run.returncode, 0, run.stderr)
        data, kind = run.stdout.rsplit(" ", 1)
        self.assertEqual((json.loads(data), kind.strip()), ({k: list(v) for k, v in OUTPUT.items()}, "function"))

    @unittest.skipUnless(shutil.which("node"), "node is not installed")
    def test_the_line_is_marked_and_the_sample_stays_whole(self):
        """The page's script on the seven built cards (card_dom.js): the text of every block, the marked line, the sentence, the scrolling."""
        cards = cards_tree.page_cards(OUTPUT)
        self.assertEqual(set(cards), set(OUTPUT))
        script = "\n".join(s.strip().removeprefix("<script>").removesuffix("</script>") for s in (site_ui.OUTPUT_SCRIPT, site_ui.PIECES_SCRIPT))
        wide = list(cards).index("df")
        got = cards_tree.run(script=script, cards=list(cards.values()), wide={"card": wide}, moduleBox=True)

        def blocks(node):
            return [] if isinstance(node, str) else [cards_tree.text(node)] if node[0] == "pre" else [b for k in node[2:] for b in blocks(k)]
        for (name, card), seen in zip(cards.items(), got["output"]):
            line, words, say = OUTPUT[name]
            with self.subTest(card=name):
                self.assertEqual(seen["pre"], blocks(card))
                self.assertEqual((seen["lines"], seen["words"]), ([line], words))
                self.assertEqual((seen["notes"], seen["under"]), (["The marked line: " + say], ["pre"]))
        self.assertEqual(got["scrolled"], [316, 1, 1])                 # 300 + 16 to the last telling word; a second look marks nothing twice
        self.assertEqual(got["moduleBox"], [False, True])              # a card in a module box waits until the box is opened


if __name__ == "__main__":
    unittest.main()
