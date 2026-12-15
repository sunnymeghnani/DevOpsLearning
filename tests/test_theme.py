"""The theme tokens (site_theme.py): one table, two looks (Bright light, Glow dark), a colour per module.

Tokens checks the table against the spec (§8.2, §8.3 and the plan's token table), measures every
text pair with the WCAG formula and reads the emitted CSS; it imports nothing that needs markdown,
so it runs on the host. BuiltPage reads the built index.html and artifact.html; it imports
build_site, which needs the markdown library, so it runs in the Docker gate.
"""
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGES = ("index.html", "artifact.html")
FILES = ("build_site.py", "site_ui.py", "command_decoder.py", "drills_site.py", "labs_site.py",
         "site_view.py", "focus_site.py", "backnav_site.py", "site_icons.py")
LITERAL = re.compile(r"(?<![&\w])#(?:[0-9a-fA-F]{3,4}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})\b|rgba?\(")
sys.path.insert(0, str(ROOT))

import site_theme  # noqa: E402
import site_theme as T  # noqa: E402
import site_ui  # noqa: E402
from site_ui import GROUP_TONES, MODULE_TONES, tone_of  # noqa: E402

build_site = None   # imported in BuiltPage.setUpClass (build_site needs markdown)

BASE = {"--bg": ("#f6f7fb", "#070b18"), "--bg2": ("#ffffff", "#0e1428"), "--bg3": ("#eef1f8", "#151d38"),
        "--fg": ("#1b2233", "#e6ecff"), "--fg-dim": ("#5b6478", "#9fb0d8"), "--border": ("#e6e9f2", "#23305a"),
        "--accent": ("#0b5fc0", "#7db4ff")}

# Written out by hand from the plan's token table (Bright, Glow); None = not defined in that theme.
# A cell the plan leaves to the builder is BUILDER and is not compared.
BUILDER = object()
SPEC_TOKENS = {
    "--term-bg": ("#10172a", "#050814"), "--term-fg": ("#e6ecff", "#d8e1ff"), "--term-border": (BUILDER, "#1c2647"),
    "--out-bg": ("#eef1f8", "#050814"), "--out-fg": ("#334155", "#9fb0d8"), "--out-border": ("#e6e9f2", "#2a3766"),
    "--out-line": ("solid", "dashed"), "--out-label": ("#5b6478", "#8b9bc8"),
    "--alt-bg": ("#e6fffa", BUILDER), "--alt-fg": ("#134e4a", "#c4f5ec"), "--alt-border": ("#0d9488", "rgba(45,212,191,.45)"),
    "--card-shadow": ("0 8px 24px -16px rgba(30,40,80,.35)", "none"),
    "--next-a": ("#1b2233", "#13204a"), "--next-b": ("#1b2233", "#1c1440"), "--next-border": ("#1b2233", "#3b4fa0"),
    "--next-label": ("#ffd08a", "#8fb4ff"), "--next-name": ("#ffffff", "#e6ecff"),
    "--on-tone": ("#ffffff", "#0b1022"),
    "--hero-a": (None, "#141a33"), "--hero-b": (None, "#0b1022"), "--hero-fg": ("#ffffff", None),
    "--tile-a": (BUILDER, None), "--tile-b": (BUILDER, None), "--tile-fg": (None, "#0b1022"),
    "--chip-bg": (BUILDER, BUILDER), "--chip-fg": (None, "#c9d4f5"),
    "--badge-a": ("#1b2233", None), "--badge-b": ("#1b2233", None), "--badge-fg": ("#ffffff", None),
}

# spec §8.3, all nine rows: Glow ink, Glow gradient (a → b), Bright band (a → b), Bright ink
_P = """amber  #ffb45e #ffb347 #ff7a18 #c2410c #9a3412 #9a3412
        blue   #7db4ff #6fb1ff #3b82f6 #1d5fd1 #1e40af #1d4ed8
        violet #c0a5ff #d0b8ff #9d74fb #6d3fd6 #5b21b6 #6d28d9
        teal   #4fd8c4 #5eead4 #14b8a6 #0f766e #115e59 #0f6b63
        rose   #ff8fa3 #ff9fb0 #f43f5e #be123c #9f1239 #be123c
        green  #7ddf8f #86efac #22c55e #15803d #166534 #166534
        cyan   #67d4f8 #7dd3fc #0ea5e9 #0369a1 #075985 #075985
        pink   #f59be0 #f5a8e6 #d946ef #a21caf #86198f #a21caf
        slate  #b4c0dc #cbd5e1 #94a3b8 #475569 #334155 #475569"""
SPEC_PALETTE = {row.split()[0]: dict(zip(("glow_ink", "glow_a", "glow_b", "band_a", "band_b", "ink"), row.split()[1:]))
                for row in _P.splitlines()}


class Tokens(unittest.TestCase):
    def test_spec_values(self):
        for tok, pair in BASE.items():
            self.assertEqual(T.TOKENS[tok], pair, tok)
        for tok, pair in SPEC_TOKENS.items():
            self.assertIn(tok, T.TOKENS)
            for theme, want in zip(("Bright", "Glow"), pair):
                if want is not BUILDER:
                    self.assertEqual(T.TOKENS[tok][("Bright", "Glow").index(theme)], want, f"{theme} {tok}")
        self.assertEqual(len(SPEC_PALETTE), 9)
        for name, row in SPEC_PALETTE.items():
            self.assertEqual(T.PALETTE[name], row, name)
        self.assertEqual(SPEC_PALETTE["amber"], {"glow_ink": "#ffb45e", "glow_a": "#ffb347", "glow_b": "#ff7a18",
                                                 "band_a": "#c2410c", "band_b": "#9a3412", "ink": "#9a3412"})
        self.assertEqual(list(T.PALETTE), ["amber", "blue", "violet", "teal", "rose", "green", "cyan", "pink", "slate"])
        self.assertEqual(T.TOKENS["--card"], T.TOKENS["--bg2"])              # the card the reader sees is the card the pairs measure
        self.assertEqual(T.TOKENS["--card-border"], T.TOKENS["--border"])

    def test_tone_tokens(self):
        for name, row in T.PALETTE.items():
            self.assertEqual(T.TOKENS["--t-" + name], (row["ink"], row["glow_ink"]), name)
            self.assertEqual(T.TOKENS["--ta-" + name], (row["band_a"], row["glow_a"]), name)
            self.assertEqual(T.TOKENS["--tb-" + name], (row["band_b"], row["glow_b"]), name)
        css = T.tokens_css()
        for name in T.PALETTE:
            self.assertIn(f'[data-tone="{name}"]{{--tone:var(--t-{name});--tone-a:var(--ta-{name});--tone-b:var(--tb-{name})}}', css)
        self.assertNotIn('[data-tone="sky"]', css)
        self.assertIn("--t-sky:var(--t-cyan)", css)                    # kept only as an alias

    def test_helpers(self):
        self.assertAlmostEqual(T.contrast("#000000", "#ffffff"), 21.0, places=1)
        self.assertAlmostEqual(T.contrast("#ffffff", "#000000"), 21.0, places=1)   # order does not matter
        self.assertAlmostEqual(T.contrast("#777777", "#ffffff"), 4.48, places=2)
        self.assertEqual(T.over("#ffffff", 0.0, "#123456"), "#123456")
        self.assertEqual(T.over("#ffffff", 1.0, "#123456"), "#ffffff")
        self.assertEqual(T.over("#ffffff", 0.5, "#000000"), "#808080")

    def test_contrast_of_every_pair(self):                       # spec 11.2 #2
        self.assertAlmostEqual(T.contrast("#000000", "#ffffff"), 21.0, places=1)
        self.assertGreater(len(T.PAIRS), 90)
        for label, fg, bg in T.PAIRS:
            self.assertGreaterEqual(T.contrast(fg, bg), 4.5, label)
        for label, fg, bg in T.RINGS:
            self.assertGreaterEqual(T.contrast(fg, bg), 3.0, label)
        rings = [r[0] for r in T.RINGS]
        self.assertEqual(len(rings), len(set(rings)))
        for want in ("Bright --accent on --bg", "Glow --accent on --bg2",
                     # Task 8: the pressed switch (an --accent fill) shows an --on-accent ring inside its edge
                     ".env-switch [aria-pressed=true]:focus-visible (site_ui): Bright --on-accent on --accent",
                     ".env-switch [aria-pressed=true]:focus-visible (site_ui): Glow --on-accent on --accent",
                     ".env-switch button:focus-visible (site_ui): Bright --accent on --bg3 #2",
                     # the copy button's ring is its own label colour (currentColor), on the bar it sits on
                     "#main .copy-btn:focus-visible (site_ui): Bright --term-btn on --term-bar #1",
                     "#main .copy-btn:focus-visible (site_ui): Glow --term-btn-hi on --term-bg #2",
                     "#main pre[data-lang=output] .copy-btn:focus-visible (site_ui): Bright --out-fg on --out-bg",
                     ".vw-end button:focus-visible (site_view): Bright --next-label on --next-a #1",
                     ".vw-end button:focus-visible (site_view): Glow --next-label on --next-b #2"):
            self.assertIn(want, rings)
        labels = [p[0] for p in T.PAIRS]
        self.assertEqual(len(labels), len(set(labels)))
        for want in ("Bright --fg-dim on --bg3", "Glow --term-prompt on --term-bg", "Glow --out-label on --out-bg",
                     "Bright --next-label on --next-a", "Glow --alt-fg on --alt-bg", "rose: Bright ink on --bg3",
                     "blue: Glow #0b1022 on glow_b", "green: Bright #ffffff on band_a", "pink: Bright ink on --chip-bg",
                     "Glow --chip-fg on --chip-bg over --hero-b", "slate: Bright --badge-fg on --badge-a",
                     "violet: Glow --badge-fg on --badge-b",
                     # review fix 1: rules elsewhere that draw text on a module colour (site_theme.SWEPT)
                     ".map-banner-btn (site_ui): Glow --on-tone on --ta-blue #1",
                     ".map-banner-btn (site_ui): Glow --on-tone on --ta-violet #2",
                     ".lab-card.is-running .lab-badge (labs_site): Glow --on-accent on --t-teal",
                     ".drill-tag (drills_site): Bright --on-accent on --tone [--t-amber]",
                     "#main blockquote (site_ui): Bright --fg on mix(--tone 12%, --bg2) [--t-rose]",
                     "::selection (site_ui): Bright --on-accent on --accent", "::selection (site_ui): Glow --on-accent on --accent",
                     # Task 4: text on the retinted accent tints and on the terminal frame's new tokens
                     ".fx-end (focus_site): Bright --fg on --accent-soft over --glow-a over --bg #2",
                     ".drill-c:hover (drills_site): Glow --fg on --accent-soft over --card",
                     "page text on the ambient light (site_ui body::before): Bright --fg-dim on --glow-a over --bg #1",
                     "#main .copy-btn (site_ui): Bright --term-btn on --term-glass over --term-bar #1",
                     "#main .copy-btn:hover (site_ui): Glow --term-btn-hi on --term-glass-hi over --term-bg #2",
                     ".lab-panel code (labs_site): Glow --term-cmd on --term-glass over --term-bg",
                     ".lab-cmd code (labs_site): Bright --term-cmd on --term-well over --term-bg",
                     # Task 6: the header's kicker and title end (--tone in Glow) and its text and chips on the Glow wash
                     "blue: Glow kicker and title end on the wash", "rose: Bright kicker and title end on --hero-b",
                     "pink: Glow --hero-fg on the wash", "green: Glow --chip-fg on --chip-bg over the wash",
                     # Task 7: the symptom chips, at rest and on hover (Bright: the module ink; Glow: --chip-fg)
                     ".sym-chip (site_ui): Bright --chip-fg on mix(--tone 12%, --bg2) [--t-rose]",
                     ".sym-chip (site_ui): Glow --chip-fg on mix(--tone 12%, --bg2) [--t-amber]",
                     ".sym-chip:hover (site_ui): Bright --chip-fg on mix(--tone 16%, --bg2) [--t-pink]",
                     ".sym-chip:hover (site_ui): Glow --chip-fg on mix(--tone 16%, --bg2) [--t-slate]",
                     # Task 8: the copy button's label at rest, measured as drawn (the whole button at COPY_REST)
                     "#main .copy-btn at rest (site_ui): Bright mix(--term-btn 85%, --term-bar) on "
                     "mix(--term-glass over --term-bar 85%, --term-bar)",
                     "#main .copy-btn at rest (site_ui): Glow mix(--term-btn 85%, --term-bg) on "
                     "mix(--term-glass over --term-bg 85%, --term-bg)",
                     "#main pre[data-lang=output] .copy-btn at rest (site_ui): Bright mix(--out-fg 85%, --out-bg) on --out-bg",
                     "#main p.alt-tip (site_ui): Bright --alt-fg on --alt-bg", "#main p.alt-tip (site_ui): Glow --t-teal on --alt-bg",
                     ".vw-end button:hover (site_view): Bright --next-label on mix(--next-label 10%, --next-a) #1",
                     ".vw-end button:hover (site_view): Glow --next-name on mix(--next-label 10%, --next-b) #2",
                     # final fix wave: the section badge (the heading's own number), the plain-text symptoms, the credit
                     "amber: Bright section badge .subm > h2 > b: --badge-fg on --badge-a",
                     "violet: Glow section badge .subm > h2 > b: --badge-fg on --badge-b",
                     ".sym-t (site_ui): Bright --fg-dim on --glow-a over --bg #1",
                     ".sym-t (site_ui): Glow --fg-dim on --bg #4",
                     ".credit (site_ui): Bright --fg-dim on --glow-c over --bg #3",
                     ".credit (site_ui): Glow --fg-dim on --bg #4"):
            self.assertIn(want, labels)
        self.assertEqual(T.COPY_REST, 0.85)

    def test_icon_on_the_tile_at_its_shade(self):                # Task 6, carried: the tile's inset shade under the icon
        """The icon is not text (WCAG 1.4.11, 3:1). It is measured where the tile's inset shade (black at its
        full strength over the tile's dark end) and its white rim (over the light end) change the tile most."""
        self.assertEqual(T.TILE_SHADE, (("#000000", 0.16), ("#ffffff", 0.3)))
        css = (ROOT / "site_ui.py").read_text(encoding="utf-8")
        self.assertIn("inset 0 1px 0 rgba(255, 255, 255, .3), inset 0 -8px 14px rgba(0, 0, 0, .16)", css)
        self.assertEqual(len([g for g in T.GRAPHICS if "--tile-fg" in g[0]]), len(T.PALETTE) * 2 * 2)
        for label, fg, bg in T.GRAPHICS:
            self.assertGreaterEqual(T.contrast(fg, bg), 3.0, label)
        labels = [g[0] for g in T.GRAPHICS]
        self.assertIn("rose: Bright --tile-fg on the shade over --tile-b", labels)
        self.assertIn("blue: Glow --tile-fg on the rim over --tile-a", labels)

    def test_icons_in_their_module_colour(self):                   # Task 8: sidebar rows and launchpad cards, 3:1
        for label, fg, bg in T.GRAPHICS:
            self.assertGreaterEqual(T.contrast(fg, bg), 3.0, label)
        labels = [g[0] for g in T.GRAPHICS]
        for want in (".mod-btn .mod-icon (site_ui): Bright --tone on mix(--tone 13%, mix(--bg2 84%, --bg)) #1 [--t-amber]",
                     ".mod-btn .mod-icon (site_ui): Glow --tone on mix(--tone 20%, mix(--tone 20%, mix(--bg2 84%, --bg))) #3 [--t-rose]",
                     ".lc-ico (site_ui): Bright --tone on mix(--tone 34%, --bg2) #1 [--t-pink]",
                     ".lc-ico (site_ui): Glow --tone on mix(--tone 10%, --bg2) #2 [--t-slate]"):
            self.assertIn(want, labels)

    def test_control_boundaries(self):                             # Task 8 carry: WCAG 1.4.11, both looks
        """The edge that identifies a control, at 3:1 against what is on each side of it: the search box, the top
        bar's buttons (the theme switch among them), the on-premise/cloud switch, the symptom chips, the end card's
        buttons and the copy button. The cards' and code blocks' borders stay decorative (see site_theme)."""
        self.assertGreater(len(T.CONTROLS), 100)
        for label, fg, bg in T.CONTROLS:
            self.assertGreaterEqual(T.contrast(fg, bg), 3.0, label)
        labels = [c[0] for c in T.CONTROLS]
        self.assertEqual(len(labels), len(set(labels)))
        self.assertEqual(T.EDGE, T._mix("--fg-dim", 80, "--bg2"))
        for want in ("#q, .tb-btn, .env-switch edge (build_site): Bright mix(--fg-dim 80%, --bg2) on --bg3 #4",
                     "#q, .tb-btn, .env-switch edge (build_site): Glow mix(--fg-dim 80%, --bg2) on mix(--bg2 76%, --bg) #1",
                     ".env-switch [aria-pressed=true] fill (site_ui): Bright --accent on mix(--bg 60%, mix(--bg2 76%, --bg)) #1",
                     ".env-switch button + button divider (build_site): Bright mix(--fg-dim 80%, --bg2) on --bg3 #3",
                     ".env-switch button + button divider (build_site): Glow mix(--fg-dim 80%, --bg2) on mix(--bg 60%, --bg2) #2",
                     ".sym-chip edge (site_ui): Bright mix(--tone 70%, mix(--tone 12%, --bg2)) on --bg #1 [--t-cyan]",
                     ".sym-chip edge (site_ui): Glow mix(--tone 70%, mix(--tone 12%, --bg2)) on mix(--tone 12%, --bg2) #2 [--t-slate]",
                     ".vw-end button edge (site_view): Glow mix(--next-label 60%, --next-b) on --next-b",
                     "#main .copy-btn edge at rest (site_ui): Bright mix(--term-dim 85%, --term-bar) on --term-bar",
                     "#main pre[data-lang=output] .copy-btn edge at rest (site_ui): Bright mix(--out-label 85%, --out-bg) on --out-bg"):
            self.assertIn(want, labels)

    def test_no_colour_literal_outside_the_token_table(self):      # spec 11.2 #3
        for name in FILES:
            for n, line in enumerate((ROOT / name).read_text(encoding="utf-8").splitlines(), 1):
                if LITERAL.search(line):
                    ok = [r for f, needle, r in T.LITERAL_ALLOW if f == name and needle in line]
                    self.assertTrue(ok, f"{name}:{n}: {line.strip()[:120]}")
        for f, needle, reason in T.LITERAL_ALLOW:
            self.assertGreater(len(reason), 15, needle)
            self.assertIn(needle, (ROOT / f).read_text(encoding="utf-8"), f"stale allow-list entry: {needle}")

    def test_accent_tints_are_made_from_the_accent(self):
        """The ledger's carried pointer: the tints that were made from the old accent are made from --accent."""
        for tok in ("--accent-soft", "--banner-a", "--glow-a"):
            for th, look in enumerate(T.THEMES):
                m = re.fullmatch(r"rgba\((\d+),(\d+),(\d+),(\.\d+)\)", T.TOKENS[tok][th])
                self.assertTrue(m, f"{look} {tok}")
                self.assertEqual(tuple(map(int, m.groups()[:3])), T._rgb(T.TOKENS["--accent"][th]), f"{look} {tok}")

    def test_dark_is_written_once_and_selected_three_ways(self):  # spec 11.2 #3; a stored "light" on a dark system stays light
        css = T.tokens_css()
        self.assertEqual(css.count(":root{"), 1)
        self.assertEqual(css.count('@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){'), 1)
        self.assertEqual(css.count(':root[data-theme="dark"]{'), 1)
        self.assertEqual(css.count("--bg:"), 3)
        self.assertEqual(css.count("--hero-a:"), 2)               # undefined in Bright
        for tok in ("--hero-fg", "--tile-a", "--tile-b", "--badge-a", "--badge-b", "--badge-fg"):   # undefined in Glow
            self.assertEqual(css.count(tok + ":"), 3, tok)        # :root also applies in dark, so both dark blocks reset it
            self.assertEqual(css.count(tok + ":initial"), 2, tok)
        # not a token, but it lives in the blocks this replaces; the ";" keeps "(prefers-color-scheme:dark)" out of the count
        self.assertEqual(css.count("color-scheme:light;"), 1)
        self.assertEqual(css.count("color-scheme:dark;"), 2)
        self.assertEqual(css.count("color-scheme:"), 4)
        dark = css[css.index("@media"):]
        light = css[:css.index("@media")]
        for tok, (bright, glow) in T.TOKENS.items():
            if bright is not None:
                self.assertIn(f"{tok}:{bright}", light, tok)
            if glow is not None and glow != bright:
                self.assertEqual(dark.count(f"{tok}:{glow}"), 2, tok)

    def test_module_tones(self):
        want = dict(zip("01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 17 20 18 19".split(),
                        "amber blue rose pink green cyan teal violet green rose amber cyan pink blue violet amber cyan pink teal green".split()))
        got = {f[:2]: tone for f, tone in MODULE_TONES.items()}
        self.assertEqual(got, want)
        seq = list(want.values())                                 # sidebar order
        self.assertTrue(all(a != b for a, b in zip(seq, seq[1:])))
        self.assertEqual(GROUP_TONES["Command reference"], "cyan")
        self.assertEqual(tone_of("Command reference", "08-dns.md"), "violet")
        self.assertEqual(tone_of("Labs"), "teal")
        self.assertEqual(tone_of("More", "99-new.md"), "slate")
        for tone in list(GROUP_TONES.values()) + list(MODULE_TONES.values()):
            self.assertIn(tone, T.PALETTE)                         # every tone the page writes has a rule


class BuiltPage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        global build_site
        import build_site  # noqa: F811
        cls.pages = {n: (ROOT / n).read_text(encoding="utf-8") for n in PAGES}

    def test_one_token_source_in_the_page(self):
        for name, t in self.pages.items():
            self.assertEqual(t.count(site_theme.tokens_css()), 1, name)
        self.assertNotRegex(build_site.TEMPLATE, r"--bg2?:")
        self.assertNotRegex(site_ui.UI_CSS, r"--t-blue:")
        self.assertLessEqual(len((site_ui.UI_CSS + site_theme.tokens_css()).encode("utf-8")), 40_000)

    def test_swept_rules_in_the_page(self):
        """Review fixes 1 and 2: the rules that drew text on a module colour below 4.5:1 now use an ink pair
        (or, for the hover wash, a lighter tint); site_theme.SWEPT measures them as written here."""
        from page_slim import minify_css
        for rule in (".map-banner-btn { background: linear-gradient(120deg, var(--ta-blue), var(--ta-violet)); color: var(--on-tone);",
                     '.env-switch button[aria-pressed="true"] { background: var(--accent); color: var(--on-accent); }',
                     "background: var(--ta-teal); color: var(--on-tone); }",
                     "color: var(--on-accent); border: 1px solid var(--v); background: var(--v); white-space: nowrap; }",
                     "color-mix(in srgb, var(--tone) 14%, transparent), transparent 65%); }",
                     "::selection { background: var(--accent); color: var(--on-accent); }",            # review fix 2
                     # Task 4: the literals these rules held are now terminal tokens, measured in SWEPT
                     "#main .copy-btn { top: 4px; right: 8px; color: var(--term-btn); background: var(--term-glass); border-color: var(--term-dim);",
                     "#main .copy-btn:hover { color: var(--term-btn-hi); background: var(--term-glass-hi); }",
                     ".lab-panel code { background: var(--term-glass);",
                     "border-radius: 10px; background: var(--term-well);",
                     # Task 7: the symptom chips
                     "color: var(--chip-fg, var(--tone)); background: color-mix(in srgb, var(--tone) 12%, var(--bg2));",
                     ".sym-chip:hover { background: color-mix(in srgb, var(--tone) 16%, var(--bg2));",
                     # Task 8: what CONTROLS, RINGS, GRAPHICS and the new SWEPT rows measure
                     "border: 1px solid color-mix(in srgb, var(--tone) 70%, transparent); }",
                     ".sym-chip:hover { background: color-mix(in srgb, var(--tone) 16%, var(--bg2)); border-color: var(--tone); }",
                     "opacity: .85; }", "#main .copy-btn:focus-visible { opacity: 1; outline: 2px solid currentColor; outline-offset: 1px; }",
                     '#main pre[data-lang="output"]:not([data-nolabel]) .copy-btn { color: var(--out-fg); background: var(--out-bg); border-color: var(--out-label); }',
                     ".env-switch button:focus-visible { outline: 2px solid var(--accent); outline-offset: -2px; }",
                     "border: 1px solid color-mix(in srgb, var(--fg-dim) 80%, var(--bg2));",
                     "color: var(--alt-fg); background: var(--alt-bg);",
                     ".mod-btn .mod-icon { width: 28px; height: 28px; display: grid; place-items: center; border-radius: 8px; font-size: 15px; color: var(--tone);",
                     "color: var(--tone); background: linear-gradient(145deg, color-mix(in srgb, var(--tone) 34%, var(--bg2)), color-mix(in srgb, var(--tone) 10%, var(--bg2)));"):
            for name, t in self.pages.items():
                self.assertIn(minify_css(rule), t, name)

    def test_module_colours_reach_the_page(self):
        for name, t in self.pages.items():                        # both pages
            self.assertRegex(t, r'<section class="mod-section" id="m08"[^>]*data-tone="violet"', name)
            self.assertRegex(t, r'<li class="module" data-mod="m01" data-tone="amber"', name)
            self.assertNotIn('data-tone="sky"', t, name)          # prove_site.py's cards included
            self.assertIn('<a class="lcard" data-tone="cyan" href="http', t, name)


if __name__ == "__main__":
    unittest.main()
