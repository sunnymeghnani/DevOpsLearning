"""Icons (site_icons.py): one inline Lucide sprite, the licence note, no emoji in the covered places.
Data runs on the host. BuiltPage reads the built index.html and artifact.html; it imports build_site,
which needs the markdown library, so it runs in the Docker gate.
"""
import re
import sys
import unittest
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
PAGES = ("index.html", "artifact.html")
sys.path.insert(0, str(ROOT))

import site_icons  # noqa: E402

build_site = None   # imported in BuiltPage.setUpClass (build_site needs markdown)

EMOJI = re.compile("[\U0001F000-\U0001FAFF☀-➿⬀-⯿️]")
VIEW_ICONS = ("arrow-up",)   # the end card's, drawn by the view script: only "Back to top"; the others' text carries ‹ or ›


class Data(unittest.TestCase):                      # host-runnable
    def test_sprite_shape(self):
        s = site_icons.sprite(["house", "house", "list"])
        self.assertEqual(s.count("<symbol "), 2)
        self.assertIn('<symbol id="i-house" viewBox="0 0 24 24">', s)
        self.assertNotIn("http", s)                                      # nothing to fetch
        self.assertNotRegex(s, r"<script|on\w+=|<image|xlink")
        self.assertEqual(site_icons.icon("house"), '<svg class="ic" aria-hidden="true"><use href="#i-house"/></svg>')
        with self.assertRaises(KeyError):
            site_icons.icon("no-such-icon")

    def test_third_party_note(self):
        note = (ROOT / "THIRD_PARTY.md").read_text(encoding="utf-8")
        for needle in ("Lucide", "1.91.0", "github.com/lucide-icons/lucide", "ISC License",
                       "Permission to use, copy, modify, and/or distribute this software"):
            self.assertIn(needle, note)
        for name in site_icons.ICONS:
            self.assertIn(f"`{name}`", note, name)
        # M7: the count is what the repo carries, and the note says which of them the pages draw
        self.assertIn(f"Icons used ({len(site_icons.ICONS)})", note)
        self.assertIn("The built pages draw 72 of them", note)
        for gone in ("arrow-left", "arrow-right"):
            self.assertNotIn(f"`{gone}`", note, gone)

    def test_licence_notice_is_the_third_party_text(self):          # I7: carried in the pages verbatim
        note = (ROOT / "THIRD_PARTY.md").read_text(encoding="utf-8")
        text = re.search(r"```text\n(.*?)```", note, re.S).group(1)
        c = site_icons.licence_comment()
        self.assertEqual(c, "<!--\n" + text + "-->")
        self.assertIn("ISC License", c)
        self.assertIn("The MIT License (MIT)", c)                      # the Feather notice too
        self.assertNotIn("-->", c[:-3])                                # the comment cannot end early

    def test_names_version_and_favicon(self):
        self.assertEqual(site_icons.LUCIDE_VERSION, "1.91.0")
        self.assertEqual(len(site_icons.ICONS), 73)                        # M7: arrow-left and arrow-right dropped
        self.assertNotIn("next", site_icons.UI_ICONS)
        self.assertNotIn("prev", site_icons.UI_ICONS)
        self.assertLessEqual(set(site_icons.UI_ICONS.values()), set(site_icons.ICONS))
        fav = site_icons.favicon_href()
        self.assertTrue(fav.startswith("data:image/svg+xml,"), fav[:40])
        svg = unquote(fav.split(",", 1)[1])
        self.assertIn(site_icons.ICONS["wrench"].split('"')[1], svg)       # the wrench, drawn as a path
        self.assertNotIn("<text", svg)
        self.assertNotIn("#", fav)                                         # a raw # would end the URI
        import site_theme                                                 # 3:1 on a light and a dark tab strip
        for strip in ("#ffffff", "#202124"):
            self.assertGreaterEqual(site_theme.contrast(site_icons.FAVICON_STROKE, strip), 3, strip)

    def test_end_card_draws_its_icons_without_markup(self):
        import site_view
        js = site_view.VIEW_SCRIPT
        self.assertTrue("createElementNS" in js, "the end card's icons are built as SVG elements")
        self.assertEqual(tuple(site_view.VIEW_ICONS), VIEW_ICONS)
        for name in VIEW_ICONS:
            self.assertTrue(f'"{name}"' in js, name)
        # Task 8 ruling: a button whose text already carries ‹ or › gets no arrow icon (no doubled cue)
        for name in ("arrow-right", "arrow-left"):
            self.assertFalse(f'"{name}"' in js, name)
        self.assertFalse("innerHTML" in js)


class BuiltPage(unittest.TestCase):                 # Docker
    @classmethod
    def setUpClass(cls):
        global build_site
        import build_site  # noqa: F811
        cls.pages = {n: (ROOT / n).read_text(encoding="utf-8") for n in PAGES}

    def test_every_use_resolves(self):
        for name, t in self.pages.items():
            symbols = set(re.findall(r'<symbol id="(i-[a-z0-9-]+)"', t))
            uses = set(re.findall(r'<use href="#(i-[a-z0-9-]+)"', t))
            self.assertTrue(uses and uses <= symbols, (name, sorted(uses - symbols)))
            self.assertEqual(symbols, uses | {"i-" + n for n in VIEW_ICONS}, name)   # no unused symbol; the end card's are drawn by script
            self.assertEqual(t.count('<svg style="display:none">'), 1, name)
            self.assertEqual(len(symbols), 72, name)                                  # M7: what THIRD_PARTY.md says
            self.assertEqual(set(site_icons.ICONS) - {s[2:] for s in symbols}, {"file-text"}, name)   # the fallback

    def test_licence_notice_sits_next_to_the_sprite(self):                # I7 (owner: add it to the pages)
        for name, t in self.pages.items():
            c = site_icons.licence_comment()
            self.assertEqual(t.count(c), 1, name)
            self.assertTrue(c + '<svg style="display:none">' in t, name)

    def test_module_icons_and_fallback(self):                             # Review Focus 4
        for f, _, icon, _ in build_site.MODULES:
            self.assertIn(icon, site_icons.ICONS, f)
        self.assertIn(site_icons.UI_ICONS["fallback"], site_icons.ICONS)
        # the fallback is a sprite icon, not the old emoji (the 3D map's study-link emoji are out of scope and stay)
        import inspect
        self.assertNotIn("📄", inspect.getsource(build_site.load_modules))
        self.assertIn('UI_ICONS["fallback"]', inspect.getsource(build_site.load_modules))

    def test_no_emoji_in_the_covered_places(self):
        for name, t in self.pages.items():
            parts = (re.findall(r'<li class="module".*?</button>', t, re.S)
                     + re.findall(r'<li class="nav-extra">.*?</li>', t, re.S)
                     + re.findall(r'<header class="mod-hero.*?</header>', t, re.S)
                     + re.findall(r'<nav class="launch.*?</nav>', t, re.S))
            self.assertGreater(len(parts), 130, name)
            for p in parts:
                self.assertIsNone(EMOJI.search(p), (name, p[:90]))

    def test_favicon_is_drawn_and_sprite_fits(self):
        idx = self.pages["index.html"]
        self.assertIn('<link rel="icon" href="data:image/svg+xml', idx[:4000])
        self.assertNotIn("%3Ctext", idx[:4000])
        sprite = re.search(r'<svg style="display:none">.*?</svg>', idx, re.S).group(0)
        self.assertLessEqual(len(sprite.encode("utf-8")), 30_000)


if __name__ == "__main__":
    unittest.main()
