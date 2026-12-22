"""The big figures under figures/: separate offline pages, built by hand with node and committed.

figures/linux-server.html is written by figures/linux-server/build.mjs. These tests build it again in a
copy and compare, run its own checks against the command cards, and check how the handbook links to it."""
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGE = ROOT / "figures" / "linux-server.html"
SOURCE = ROOT / "figures" / "linux-server"
LINK = re.compile(r'<a href="figures/linux-server\.html(?:#(\w+))?"([^>]*)>')


def node(*args, cwd=None):
    return subprocess.run(["node", *args], cwd=cwd, capture_output=True, text=True, timeout=300)


@unittest.skipUnless(shutil.which("node"), "node is not installed")
class Built(unittest.TestCase):
    def test_page_is_what_its_source_builds(self):
        with tempfile.TemporaryDirectory() as tmp:
            copy = Path(tmp) / "linux-server"
            shutil.copytree(SOURCE, copy)
            run = node("build.mjs", "--audit", cwd=copy)
            self.assertEqual(run.returncode, 0, run.stdout[-2000:] + run.stderr[-2000:])
            self.assertIn("audit passed", run.stdout)
            same = (Path(tmp) / "linux-server.html").read_bytes() == PAGE.read_bytes()
            self.assertTrue(same, "run: node figures/linux-server/build.mjs")

    def test_samples_match_the_cards(self):
        run = node(str(SOURCE / "check.mjs"))
        self.assertEqual(run.returncode, 0, run.stdout[-3000:] + run.stderr[-2000:])


class Linked(unittest.TestCase):
    def test_handbook_links_to_the_figure(self):
        links = LINK.findall((ROOT / "index.html").read_text(encoding="utf-8"))
        self.assertTrue(links, "no link to the figure in index.html")
        ids = set(re.findall(r'<button type="button" data-id="(\w+)"', PAGE.read_text(encoding="utf-8")))
        self.assertEqual(len(ids), 6)
        for start, attrs in links:
            with self.subTest(start=start):
                self.assertIn('target="_blank"', attrs)
                self.assertIn("noopener", attrs)
                self.assertTrue(not start or start in ids, "the figure has no such command")

    def test_back_link_lands_on_a_card(self):
        back = re.findall(r'href="\.\./index\.html#([\w-]+)"', PAGE.read_text(encoding="utf-8"))
        self.assertEqual(len(back), 1)
        self.assertIn(f'id="{back[0]}"', (ROOT / "index.html").read_text(encoding="utf-8"))

    def test_licence_is_recorded(self):
        notice = (SOURCE / "kit" / "LICENSE").read_text(encoding="utf-8").strip()
        self.assertIn(notice, (ROOT / "THIRD_PARTY.md").read_text(encoding="utf-8"))
        self.assertIn(notice, PAGE.read_text(encoding="utf-8"))

    def test_web_server_image_carries_the_page(self):
        if not (ROOT / "Dockerfile").exists():
            self.skipTest("the Dockerfile is not part of the build context")
        self.assertIn("figures/linux-server.html", (ROOT / "Dockerfile").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
