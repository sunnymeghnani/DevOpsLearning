"""Theme tokens of the handbook page: one table, two looks, a colour per module.

Bright is the light theme and Glow the dark one (spec §8.4). TOKENS holds every theme token
once, as (Bright value, Glow value); None means "not defined in that theme", and a component
reads such a token with a fallback to the module colour, e.g. var(--hero-a, var(--tone-a)).
tokens_css() writes the light block on :root and the dark block twice, for a dark system
(unless the reader picked light) and for a reader who picked dark. The toggle only sets
data-theme on the root element; nothing here changes how it works.

PALETTE is spec §8.3: nine colours, each with Glow ink, a Glow gradient, a Bright band and a
Bright ink. Per colour the page gets --t-NAME (ink), --ta-NAME and --tb-NAME (gradient or band
ends), and [data-tone="NAME"] points --tone, --tone-a and --tone-b at them.

PAIRS lists, in both looks, the text pairs of this table (spec §8.2, §8.3 and the components
that read the new tokens) and, through SWEPT, every rule in the builder sources that draws text
on a module colour or a tint of one. RINGS lists the focus ring (--accent, which the page's
focus outlines use) on the page and the card. GRAPHICS lists the one icon drawn on a shaded surface:
the header tile's icon, at 3:1 (WCAG 1.4.11, not text), where the tile's inset shade and rim
(TILE_SHADE) change the tile most. tests/test_theme.py measures each with contrast().

Borders are not in RINGS: they are decorative, and so are the glows (--tone-glow) and the
cards' progress rail, which repeats what the sidebar's current link says. The card, code-block,
output and terminal borders (--border, --card-border, --term-border, --out-border) edge surfaces that their own
background already tells apart, so WCAG 1.4.11 asks no 3:1 of them (it asks it only of a
boundary needed to identify a control or its state). The spec's values measure below 3:1
(Bright --border on --bg2 1.21, Glow 1.43; Glow --term-border on --term-bg 1.35; Glow
--out-border on --out-bg 1.75) and stay, as the owner approved them. Boundaries that identify
a control are measured where those controls are styled (Task 8 of the refresh plan).

CHANGED (values that differ from the page before this table)
  By the spec: the seven base tokens (§8.2); the --t-* tone inks (§8.3, one ink per theme
  instead of the old seven); --term-bg, --term-fg and --term-border (§8.2, --term-fg is now
  per theme); --card and --card-border are the spec's card (--bg2) and border (--border), solid,
  instead of a translucent tint.
  Builder's values the plan left open: Bright --term-border #26314f; Glow --alt-bg is ALT_GLOW
  flattened onto the Glow card by over(); Bright --tile-a/--tile-b #ffffff/#eef1f8 and --chip-bg
  #f4f6fb (near-white solids); Glow --chip-bg CHIP_GLOW (white at 8%).
  For contrast: no token value. Every pair in PAIRS and RINGS measures at least 4.5:1 (3:1 for
  RINGS) with the spec's values and today's values of the tokens the spec does not list.
  Rules changed instead (review fixes 1 and 2). Each figure is the lowest ratio of the old rule
  with this table's tokens, and names the look it was measured in; the SWEPT pairs below measure
  the new rule in both looks.
  - .map-banner-btn (site_ui.py): white on --t-blue -> --t-violet was Glow 2.13 at the blue end
    and Glow 2.09 at the violet end (the lighter Glow inks; Bright was 6.70); now --on-tone on
    --ta-blue -> --ta-violet, the palette's own ink pair.
  - .env-switch [aria-pressed=true] (site_ui.py): --accent on a --t-blue tint was Bright 3.88
    (Glow 4.97); now --on-accent on --accent.
  - .lab-task-n (labs_site.py): --t-teal on its 18% tint was Bright 4.35 (Glow 6.33); now
    --on-tone on --ta-teal.
  - .drill-tag (drills_site.py): the verdict colour on its own tint, inside a picked choice's tint,
    was Bright 4.21 (Glow 5.05); now --on-accent on the solid verdict colour, as .drill-best is.
  - .lcard::after (site_ui.py): the hover wash under the card text was the module colour at 22%,
    which put Bright --fg-dim at 4.02 (Glow 5.07); it is now 14% (no colour value changed).
  - ::selection (site_ui.py): a 32% --t-blue tint under every text colour, which kept its own
    colour; e.g. --out-label on --out-bg Bright 3.18, --term-dim on --term-bg Glow 3.20, and all
    nine tone inks on --bg2 in Bright; now --on-accent on --accent (Bright 6.15, Glow 8.67).
  Colour literals pointed at tokens (Task 4; LITERAL_ALLOW lists the ones that stay, with reasons).
  - Retinted from the spec's --accent: --accent-soft, --banner-a and --glow-a were tints of the old
    accent (rgba(11,107,203) Bright, rgba(77,163,255) Glow); they are now ACCENT at the same
    strengths (.10/.13, .10/.14, .13/.13). Lowest text ratio on them, old tint -> new tint (SWEPT):
    page text on --glow-a over --bg, --fg-dim Bright 4.64 -> 4.57 (Glow 7.61 -> 7.41); .fx-end --fg
    on --accent-soft over --glow-a over --bg Bright 10.97 -> 10.71 (Glow 11.29 -> 10.61);
    .drill-c:hover --fg on --accent-soft over --card Bright 13.79 -> 13.69 (Glow 12.65 -> 12.28).
    --banner-b, --glow-b and --glow-c are not accent tints (old accent2, violet and teal) and keep
    today's values; the text on --glow-b/--glow-c is measured with --glow-a's.
  - New tokens holding today's literals, the same in both looks (no colour on screen changed):
    --term-btn #9fb2c6 and --term-btn-hi #ffffff (the code block's copy button and its hover),
    --term-glass and --term-glass-hi (white at 6% and 12%: the copy button, the lab panel's code),
    --term-well (black at 25%: the lab's command box).
  - command_decoder.py read var(--t-violet, #8b5cf6); the fallback never applied (the token is set
    on :root in both pages) and is gone.
  Module header, badges and rail (Task 6). No colour value changed.
  - New tokens, not colours: --hero-wash (Bright 0%, Glow 22%), how much of the module ink the Glow header's
    top-left wash holds; --tone-glow (Bright 0%, Glow 45%), the strength of the Glow-only edge and glows of
    the header, tile, badge and rail. 0% leaves Bright without them, so no rule names a theme.
  - The header's text is measured as drawn: --hero-fg (title, chips' row), the kicker and the title's
    gradient end (var(--hero-fg, var(--tone))) on both header ends and on the wash at its strongest, and the
    Glow chips over the wash. Lowest: Glow kicker in the blue ink on the wash 5.13 (26% would give 4.69).
    The breadcrumb is --fg-dim on the page, the "page text on the ambient light" pairs of SWEPT.
  - The tile's icon at the inset shade (black at .16 over the tile's dark end, the darkest point; carried
    from the Task 5 review): all 36 GRAPHICS pass 3:1, lowest Glow blue and rose 3.80 (the tile alone 5.14,
    5.15), Bright rose 3.84 and pink 3.86, so the shade and the colours stay.
  - The old header's rules went with it (its grid, its orb, the tilt, tile-float), and with them the SWEPT
    entries ".mod-hero kicker and title" and ".hero-stats span" and the allow-list's grid mask and icon
    drop shadow.
  Not measured, by decision: the decorative borders named above.
"""

BRIGHT, GLOW = 0, 1
THEMES = ("Bright", "Glow")

PALETTE = {   # spec §8.3: name -> Glow ink, Glow gradient a -> b (dark ink), Bright band a -> b (white text), Bright ink
    name: dict(zip(("glow_ink", "glow_a", "glow_b", "band_a", "band_b", "ink"), vals.split()))
    for name, vals in (
        ("amber", "#ffb45e #ffb347 #ff7a18 #c2410c #9a3412 #9a3412"),
        ("blue", "#7db4ff #6fb1ff #3b82f6 #1d5fd1 #1e40af #1d4ed8"),
        ("violet", "#c0a5ff #d0b8ff #9d74fb #6d3fd6 #5b21b6 #6d28d9"),
        ("teal", "#4fd8c4 #5eead4 #14b8a6 #0f766e #115e59 #0f6b63"),
        ("rose", "#ff8fa3 #ff9fb0 #f43f5e #be123c #9f1239 #be123c"),
        ("green", "#7ddf8f #86efac #22c55e #15803d #166534 #166534"),
        ("cyan", "#67d4f8 #7dd3fc #0ea5e9 #0369a1 #075985 #075985"),
        ("pink", "#f59be0 #f5a8e6 #d946ef #a21caf #86198f #a21caf"),
        ("slate", "#b4c0dc #cbd5e1 #94a3b8 #475569 #334155 #475569"),
    )
}


def _rgb(c):
    c = c.lstrip("#")
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def _luminance(c):
    def lin(v):
        v /= 255
        return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (lin(v) for v in _rgb(c))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(fg, bg):
    """WCAG 2 contrast ratio of two #rrggbb colours (1.0 to 21.0; order does not matter)."""
    hi, lo = sorted((_luminance(fg), _luminance(bg)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def over(top, alpha, bottom):
    """The solid #rrggbb a translucent `top` at `alpha` shows over a solid `bottom`."""
    return "#" + "".join(f"{int(alpha * t + (1 - alpha) * b + 0.5):02x}" for t, b in zip(_rgb(top), _rgb(bottom)))


def _rgba(c, alpha):
    return "rgba({},{},{},{})".format(*_rgb(c), f"{alpha:g}".lstrip("0"))


GLOW_CARD = "#0e1428"
ACCENT = ("#0b5fc0", "#7db4ff")          # spec §8.2 --accent (Bright, Glow); its tints below are made from it
CHIP_GLOW = ("#ffffff", 0.08)            # Glow chips: translucent white on the header
ALT_GLOW = ("#2dd4bf", 0.12)             # Glow works-everywhere callout: a teal tint on the card

TOKENS = {
    # base (spec §8.2)
    "--bg": ("#f6f7fb", "#070b18"), "--bg2": ("#ffffff", GLOW_CARD), "--bg3": ("#eef1f8", "#151d38"),
    "--fg": ("#1b2233", "#e6ecff"), "--fg-dim": ("#5b6478", "#9fb0d8"), "--border": ("#e6e9f2", "#23305a"),
    "--accent": ACCENT,
    # base, not in the spec: today's values
    "--accent2": ("#157347", "#7ee0a3"), "--code-bg": ("#f0f3f7", "#10171f"), "--mark": ("#ffe58f", "#6b5300"),
    "--danger": ("#b42318", "#ff7b72"), "--on-accent": ("#ffffff", "#0f141a"),
    # tints of the accent at today's strengths, made from the spec's --accent (they were made from the old one)
    "--accent-soft": (_rgba(ACCENT[0], .10), _rgba(ACCENT[1], .13)),
    "--banner-a": (_rgba(ACCENT[0], .10), _rgba(ACCENT[1], .14)),
    "--banner-b": ("rgba(21,115,71,.08)", "rgba(126,224,163,.10)"),
    "--shadow": ("rgba(16,32,52,.16)", "rgba(0,0,0,.45)"), "--shadow-strong": ("rgba(16,32,52,.28)", "rgba(0,0,0,.55)"),
    "--scrim": ("rgba(16,26,38,.38)", "rgba(0,0,0,.5)"),
    "--node-hi": ("#ffffff", "#ffffff"), "--check-ink": ("#0b1a10", "#0b1a10"),
    # cards
    "--card": ("#ffffff", GLOW_CARD), "--card-border": ("#e6e9f2", "#23305a"),
    "--card-hi": ("rgba(255,255,255,.9)", "rgba(255,255,255,.045)"),
    "--card-shadow": ("0 8px 24px -16px rgba(30,40,80,.35)", "none"),
    "--glow-a": (_rgba(ACCENT[0], .13), _rgba(ACCENT[1], .13)),
    "--glow-b": ("rgba(124,58,237,.10)", "rgba(167,139,250,.10)"),
    "--glow-c": ("rgba(15,118,110,.09)", "rgba(45,212,191,.08)"),
    # command blocks (dark in both looks); the other --term-* keep today's values
    "--term-bg": ("#10172a", "#050814"), "--term-fg": ("#e6ecff", "#d8e1ff"), "--term-border": ("#26314f", "#1c2647"),
    "--term-bar": ("#172231", "#121b26"), "--term-dim": ("#7d8fa3", "#7d8fa3"), "--term-cmd": ("#f1f6fb", "#f1f6fb"),
    "--term-note": ("#fbbf24", "#fbbf24"), "--term-prompt": ("#4ade80", "#4ade80"),
    # the frame's copy button and the lab terminal (today's literals, now tokens): button text, glass, a darker well
    "--term-btn": ("#9fb2c6", "#9fb2c6"), "--term-btn-hi": ("#ffffff", "#ffffff"),
    "--term-glass": ("rgba(255,255,255,.06)", "rgba(255,255,255,.06)"),
    "--term-glass-hi": ("rgba(255,255,255,.12)", "rgba(255,255,255,.12)"),
    "--term-well": ("rgba(0,0,0,.25)", "rgba(0,0,0,.25)"),
    # sample output blocks
    "--out-bg": ("#eef1f8", "#050814"), "--out-fg": ("#334155", "#9fb0d8"), "--out-border": ("#e6e9f2", "#2a3766"),
    "--out-line": ("solid", "dashed"), "--out-label": ("#5b6478", "#8b9bc8"),
    # works-everywhere callout
    "--alt-bg": ("#e6fffa", over(*ALT_GLOW, GLOW_CARD)), "--alt-fg": ("#134e4a", "#c4f5ec"),
    "--alt-border": ("#0d9488", "rgba(45,212,191,.45)"),
    # Next-module card
    "--next-a": ("#1b2233", "#13204a"), "--next-b": ("#1b2233", "#1c1440"), "--next-border": ("#1b2233", "#3b4fa0"),
    "--next-label": ("#ffd08a", "#8fb4ff"), "--next-name": ("#ffffff", "#e6ecff"),
    # module header, icon tile, chips, section badge; None takes the module colour (FALLBACKS)
    "--on-tone": ("#ffffff", "#0b1022"),
    "--hero-a": (None, "#141a33"), "--hero-b": (None, "#0b1022"), "--hero-fg": ("#ffffff", None),
    "--hero-wash": ("0%", "22%"), "--tone-glow": ("0%", "45%"),    # Glow only: the header's wash, the edge and glows
    "--tile-a": ("#ffffff", None), "--tile-b": ("#eef1f8", None), "--tile-fg": (None, "#0b1022"),
    "--chip-bg": ("#f4f6fb", _rgba(*CHIP_GLOW)), "--chip-fg": (None, "#c9d4f5"),
    "--badge-a": ("#1b2233", None), "--badge-b": ("#1b2233", None), "--badge-fg": ("#ffffff", None),
}
for _name, _row in PALETTE.items():
    TOKENS["--t-" + _name] = (_row["ink"], _row["glow_ink"])
    TOKENS["--ta-" + _name] = (_row["band_a"], _row["glow_a"])
    TOKENS["--tb-" + _name] = (_row["band_b"], _row["glow_b"])
TOKENS["--t-sky"] = ("var(--t-cyan)", "var(--t-cyan)")       # old tone name, kept as an alias
TOKENS["--tone"] = ("var(--t-blue)", "var(--t-blue)")        # outside any [data-tone]
TOKENS["--tone-a"] = ("var(--ta-blue)", "var(--ta-blue)")
TOKENS["--tone-b"] = ("var(--tb-blue)", "var(--tb-blue)")

# what a component falls back to where a token is None: var(--hero-a, var(--tone-a)) and so on
FALLBACKS = {"--hero-a": "--tone-a", "--hero-b": "--tone-b", "--hero-fg": "--fg",
             "--tile-a": "--tone-a", "--tile-b": "--tone-b", "--tile-fg": "--tone",
             "--chip-fg": "--tone", "--badge-a": "--tone-a", "--badge-b": "--tone-b", "--badge-fg": "--on-tone"}


def tokens_css():
    """The light block, the dark block for both dark selectors, and the nine [data-tone] rules (minified).
    A token whose Glow value equals its Bright value is written once, on :root; a token that is None in
    Glow is reset to `initial` in the dark blocks, so var(--x, fallback) takes the fallback there."""
    light = ";".join(f"{k}:{b}" for k, (b, g) in TOKENS.items() if b is not None)
    dark = ";".join(f"{k}:{'initial' if g is None else g}" for k, (b, g) in TOKENS.items() if g != b)
    tones = "".join(f'[data-tone="{n}"]{{--tone:var(--t-{n});--tone-a:var(--ta-{n});--tone-b:var(--tb-{n})}}'
                    for n in PALETTE)
    return (f":root{{color-scheme:light;{light}}}"
            f'@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{color-scheme:dark;{dark}}}}}'
            f':root[data-theme="dark"]{{color-scheme:dark;{dark}}}' + tones)


# --------------------------------------------------------------------------- contrast pairs
def _value(tok, theme, tone):
    """A token's colour as a component draws it in `theme` inside a section of colour `tone`."""
    row = PALETTE[tone]
    own = {"--tone": (row["ink"], row["glow_ink"]), "--tone-a": (row["band_a"], row["glow_a"]),
           "--tone-b": (row["band_b"], row["glow_b"])}
    v = own[tok][theme] if tok in own else TOKENS[tok][theme]
    return _value(FALLBACKS[tok], theme, tone) if v is None else v


def _wash(theme, tone):
    """The Glow header's top-left wash at its strongest: the module ink at --hero-wash over --hero-a."""
    pct = float(TOKENS["--hero-wash"][theme].rstrip("%")) / 100
    return over(_value("--tone", theme, tone), pct, _value("--hero-a", theme, tone))


# --------------------------------------------------------------------------- swept rules
# Every CSS rule in the builder sources that draws text on a module colour or a tint of one.
# A colour is a token, a #rrggbb, or _mix(a, p, b) = color-mix(in srgb, a p%, b). A mix with
# "transparent" is written as a mix onto the surface under it. _on(tok, b) is a token whose value is
# rgba(...) laid over b. "--tone" stands for each colour the rule is drawn in: one of TONE_INKS (the
# nine --t-NAME) or of VERDICTS (drills_site.py --v).
def _mix(a, pct, b):
    return ("mix", a, pct, b)


def _on(tok, b):
    return ("on", tok, b)


TONE_INKS = tuple("--t-" + n for n in PALETTE)
VERDICTS = ("--accent2", "--t-teal", "--t-amber", "--danger")
_SIDEBAR = _mix("--bg2", 84, "--bg")                    # #sidebar: --bg2 at 84% over the page
_TONE = "--tone"
SWEPT = [   # (rule (file), text colours, background colours (every gradient stop), colours drawn in)
    (".map-banner-btn (site_ui)", ("--on-tone",), ("--ta-blue", "--ta-violet"), None),
    (".lab-card.is-running .lab-badge (labs_site)", ("--on-accent",), ("--t-teal",), None),
    (".lab-badge, .drill-best, .mp-done.is-done, .lab-task.is-passed .lab-task-n, .mbtn.is-hot (labs, drills, build)",
     ("--on-accent",), ("--accent2",), None),
    (".drill-big.is-over (drills_site)", ("--on-accent",), ("--danger",), None),
    (".lab-task-n (labs_site)", ("--on-tone",), ("--ta-teal",), None),
    (".drill-sit, .lab-brief (drills, labs)", ("--fg", "--fg-dim"), (_mix("--t-amber", 10, "--bg2"),), None),
    (".drill-c.is-picked .drill-n (drills_site)", ("--bg",), (_TONE,), VERDICTS),
    (".drill-c.is-picked (drills_site)", ("--fg",), (_mix(_TONE, 12, "--card"),), VERDICTS),
    (".drill-tag (drills_site)", ("--on-accent",), (_TONE,), VERDICTS),
    (".drill-res (drills_site)", ("--fg", "--fg-dim"), (_mix(_TONE, 11, "--bg2"),), VERDICTS),
    (".lab-status (labs_site)", ("--fg", "--fg-dim"), (_mix(_TONE, 12, "--bg2"),), TONE_INKS),
    (".mp-job.is-open (build_site)", ("--fg", "--fg-dim", "--accent"), (_mix(_TONE, 9, "--bg2"),), TONE_INKS),
    (".cmd-chips code (command_decoder)", ("--fg",), (_mix(_TONE, 12, "--bg"),), TONE_INKS),
    (".cmd-card h4 (command_decoder)", (_mix(_TONE, 72, "--fg"),), (_mix("--bg", 70, "--bg2"),), TONE_INKS),
    (".mod-section h3 (site_ui)", (_mix(_TONE, 72, "--fg"),), ("--card",), TONE_INKS),
    ("::selection (site_ui)", ("--on-accent",), ("--accent",), None),
    (".env-switch [aria-pressed=true] (site_ui)", ("--on-accent",), ("--accent",), None),
    (".module.active > .mod-btn (site_ui)", ("--fg",), (_mix(_TONE, 20, _SIDEBAR),), TONE_INKS),
    (".subnav a.current (site_ui)", (_TONE,), (_mix(_TONE, 12, _SIDEBAR),), TONE_INKS),
    (".subm > h2 (site_ui)", ("--fg",), (_mix(_TONE, 15, "--card"),), TONE_INKS),
    (":not(pre) > code (site_ui)", ("--fg",), (_mix(_TONE, 9, "--code-bg"),), TONE_INKS),
    ("#main th (site_ui)", ("--fg",), (_mix(_TONE, 16, "--bg3"), _mix(_TONE, 7, "--bg3")), TONE_INKS),
    ("#main tbody tr:hover td (site_ui)", ("--fg", "--accent"), (_mix(_TONE, 8, "--bg2"),), TONE_INKS),
    ("#main blockquote (site_ui)", ("--fg", "--accent"), (_mix(_TONE, 12, "--bg2"),), TONE_INKS),
    ("#main p.alt-tip (site_ui)", ("--fg-dim", "--t-teal"), (_mix("--t-teal", 10, "--bg2"),), None),
    ("#main p.alt-tip > code (site_ui)", ("--fg",), (_mix("--t-teal", 8, "--code-bg"),), None),
    (".map-banner (site_ui)", ("--fg", "--fg-dim"),
     (_mix("--t-blue", 16, "--bg2"), _mix("--t-violet", 12, "--bg2"), _mix("--t-teal", 10, "--bg2")), None),
    (".lcard:hover, .ps-grid .lcard small (site_ui, prove_site)", ("--fg", "--fg-dim", _TONE),
     (_mix(_TONE, 14, "--card"),), TONE_INKS),
    # Task 4: text on the accent tints (retinted from --accent) and on the terminal tokens that replaced literals.
    # build_site.py's .subnav a.current (--accent-soft) and .map-banner (--banner-a/b) are not here: site_ui.py's
    # rules of the same names set their colour and background, so those two backgrounds are never drawn.
    (".fx-end (focus_site)", ("--fg",), (_on("--accent-soft", "--bg"), _on("--accent-soft", _on("--glow-a", "--bg"))), None),
    (".drill-c:hover (drills_site)", ("--fg",), (_on("--accent-soft", "--card"),), None),
    ("page text on the ambient light (site_ui body::before)", ("--fg", "--fg-dim", "--accent"),
     (_on("--glow-a", "--bg"), _on("--glow-b", "--bg"), _on("--glow-c", "--bg")), None),
    ("#main .copy-btn (site_ui)", ("--term-btn",), (_on("--term-glass", "--term-bar"), _on("--term-glass", "--term-bg")), None),
    ("#main .copy-btn:hover (site_ui)", ("--term-btn-hi",),
     (_on("--term-glass-hi", "--term-bar"), _on("--term-glass-hi", "--term-bg")), None),
    (".lab-panel code (labs_site)", ("--term-cmd",), (_on("--term-glass", "--term-bg"),), None),
    (".lab-cmd code (labs_site)", ("--term-cmd",), (_on("--term-well", "--term-bg"),), None),
    # Task 7: the "Jump in by symptom" chips; --chip-fg is the module ink in Bright (FALLBACKS), #c9d4f5 in Glow
    (".sym-chip (site_ui)", ("--chip-fg",), (_mix(_TONE, 12, "--bg2"),), TONE_INKS),
    (".sym-chip:hover (site_ui)", ("--chip-fg",), (_mix(_TONE, 16, "--bg2"),), TONE_INKS),
]


def _eval(c, theme, tone):
    if isinstance(c, tuple) and c[0] == "on":
        *rgb, alpha = TOKENS[c[1]][theme][len("rgba("):-1].split(",")
        return over("#" + "".join(f"{int(v):02x}" for v in rgb), float(alpha), _eval(c[2], theme, tone))
    if isinstance(c, tuple):
        _, a, pct, b = c
        return over(_eval(a, theme, tone), pct / 100, _eval(b, theme, tone))
    if c.startswith("#"):
        return c
    if c == _TONE:
        return _eval(tone, theme, None)
    v = TOKENS[c][theme]
    return _eval(FALLBACKS[c], theme, tone) if v is None else v      # var(--x, var(--fallback)) as drawn


def _label(c):
    if isinstance(c, tuple) and c[0] == "on":
        return f"{c[1]} over {_label(c[2])}"
    return f"mix({_label(c[1])} {c[2]}%, {_label(c[3])})" if isinstance(c, tuple) else c


def _pairs():
    pairs = []
    for th, look in enumerate(THEMES):
        v = {k: vals[th] for k, vals in TOKENS.items()}
        theme_pairs = [(fg, bg) for fg in ("--fg", "--fg-dim", "--accent", "--accent2", "--danger")
                       for bg in ("--bg2", "--bg3")]
        theme_pairs += [(fg, "--term-bg") for fg in ("--term-fg", "--term-dim", "--term-cmd", "--term-note", "--term-prompt")]
        theme_pairs += [("--term-dim", "--term-bar"),                 # the block's language label
                        ("--out-fg", "--out-bg"), ("--out-label", "--out-bg"), ("--alt-fg", "--alt-bg"),
                        ("--on-accent", "--accent")]
        theme_pairs += [(fg, bg) for fg in ("--next-label", "--next-name") for bg in ("--next-a", "--next-b")]
        pairs += [(f"{look} {fg} on {bg}", v[fg], v[bg]) for fg, bg in theme_pairs]
    for name, row in PALETTE.items():
        pairs += [(f"{name}: Glow ink on --bg2", row["glow_ink"], TOKENS["--bg2"][GLOW]),
                  (f"{name}: Glow {TOKENS['--on-tone'][GLOW]} on glow_a", TOKENS["--on-tone"][GLOW], row["glow_a"]),
                  (f"{name}: Glow {TOKENS['--on-tone'][GLOW]} on glow_b", TOKENS["--on-tone"][GLOW], row["glow_b"]),
                  (f"{name}: Bright {TOKENS['--on-tone'][BRIGHT]} on band_a", TOKENS["--on-tone"][BRIGHT], row["band_a"]),
                  (f"{name}: Bright {TOKENS['--on-tone'][BRIGHT]} on band_b", TOKENS["--on-tone"][BRIGHT], row["band_b"]),
                  (f"{name}: Bright ink on #ffffff", row["ink"], "#ffffff"),
                  (f"{name}: Bright ink on --bg3", row["ink"], TOKENS["--bg3"][BRIGHT]),
                  (f"{name}: Bright ink on --chip-bg", row["ink"], TOKENS["--chip-bg"][BRIGHT])]
        # header text, icon tile and badge as drawn, fallbacks resolved (both ends of each gradient)
        for th, look in enumerate(THEMES):
            for fg, bg in (("--hero-fg", "--hero-a"), ("--hero-fg", "--hero-b"), ("--tile-fg", "--tile-a"),
                           ("--tile-fg", "--tile-b"), ("--badge-fg", "--badge-a"), ("--badge-fg", "--badge-b")):
                pairs.append((f"{name}: {look} {fg} on {bg}", _value(fg, th, name), _value(bg, th, name)))
            # site_ui.py .mod-hero: the kicker and the h1's gradient end read var(--hero-fg, var(--tone)); the
            # top-left wash is the module ink at --hero-wash over --hero-a, measured at its strongest
            wash = _wash(th, name)
            kicker = TOKENS["--hero-fg"][th] or _value("--tone", th, name)
            for label, bg in (("--hero-a", _value("--hero-a", th, name)), ("--hero-b", _value("--hero-b", th, name)),
                              ("the wash", wash)):
                pairs.append((f"{name}: {look} kicker and title end on {label}", kicker, bg))
            pairs.append((f"{name}: {look} --hero-fg on the wash", _value("--hero-fg", th, name), wash))
        pairs.append((f"{name}: Glow --chip-fg on --chip-bg over the wash", TOKENS["--chip-fg"][GLOW],
                      over(*CHIP_GLOW, _wash(GLOW, name))))
    glow_hero = (TOKENS["--hero-a"][GLOW], TOKENS["--hero-b"][GLOW])
    pairs += [(f"Glow --chip-fg on --chip-bg over {h}", TOKENS["--chip-fg"][GLOW], over(*CHIP_GLOW, bg))
              for h, bg in zip(("--hero-a", "--hero-b"), glow_hero)]
    for rule, fgs, bgs, tones in SWEPT:
        for th, look in enumerate(THEMES):
            for tone in tones or (None,):
                for fg in fgs:
                    for end, bg in enumerate(bgs):
                        pairs.append((f"{rule}: {look} {_label(fg)} on {_label(bg)}" + (f" #{end + 1}" if len(bgs) > 1 else "")
                                      + (f" [{tone}]" if tone else ""), _eval(fg, th, tone), _eval(bg, th, tone)))
    return pairs


PAIRS = _pairs()
RINGS = [(f"{look} --accent on {bg}", TOKENS["--accent"][th], TOKENS[bg][th])
         for th, look in enumerate(THEMES) for bg in ("--bg", "--bg2")]

# site_ui.py .hero-tile: "inset 0 -8px 14px rgba(0, 0, 0, .16)" shades the bottom edge (over the tile's dark end,
# --tile-b) and "inset 0 1px 0 rgba(255, 255, 255, .3)" lights the top rim (over --tile-a); (colour, strength)
TILE_SHADE = (("#000000", 0.16), ("#ffffff", 0.3))
GRAPHICS = [(f"{name}: {look} --tile-fg on the {part} over {end}", _value("--tile-fg", th, name),
             over(*layer, _value(end, th, name)))
            for name in PALETTE for th, look in enumerate(THEMES)
            for part, layer, end in (("shade", TILE_SHADE[0], "--tile-b"), ("rim", TILE_SHADE[1], "--tile-a"))]


# --------------------------------------------------------------------------- colour literals that stay
# tests/test_theme.py finds every #hex and rgb()/rgba() in the builder sources it lists; each must be on a
# line named here (file, a substring of the line, the reason). A literal stays only where it is not a theme
# colour and no text is drawn in it: window dots, mask stencils, light and shade that are the same in both
# looks, the map's data colours, and print. Every colour text is drawn in or on is a token in TOKENS.
_DOTS = ("The terminal frame's three window dots (close, minimise, zoom): the fixed macOS palette, the same "
         "in both looks, drawn on the dark --term-bar with no text on them")
_SHADE = ("light and shade that model a raised surface, white rim and black shadow at a fixed strength, the same "
          "in both looks; no text is drawn in a shadow, so no pair to measure")
LITERAL_ALLOW = [(f, dot, _DOTS) for f in ("site_ui.py", "drills_site.py", "labs_site.py")
                 for dot in ("#ff5f57", "#febc2e", "#28c840")] + [
    ("build_site.py", "linear-gradient(90deg, #000 calc(100% - 64px), transparent)",
     "Mask stencil of the map legend's right-edge fade: only the alpha of #000 is read, so it is not a colour on screen"),
    ("build_site.py", 'return "rgb(" + a.map(',
     "Map canvas: mixes a track's own colour, which is course data, toward --node-hi read from the page; "
     "the rgb() is the computed result, not a theme colour"),
    ("site_ui.py", "inset 0 1px 0 rgba(255, 255, 255, .3), inset 0 -8px 14px rgba(0, 0, 0, .16)",
     "Module header icon tile's top rim and bottom shade: light and shade that model a raised surface, the same in "
     "both looks; the icon drawn on them is measured at their full strength in GRAPHICS (TILE_SHADE, 3:1)"),
    ("site_ui.py", "color-mix(in srgb, var(--tone) 60%, #000), inset 0 1px 0 rgba(255, 255, 255, .05)",
     "Terminal frame on hover, the module colour darkened with black and a top-edge highlight: " + _SHADE),
    ("site_ui.py", "0 16px 34px -24px rgba(0, 0, 0, .7), inset 0 1px 0 rgba(255, 255, 255, .04)",
     "Terminal frame's drop shadow and top-edge highlight: " + _SHADE),
    ("site_ui.py", "body.printing-card #print-card { display: block; color: #000; background: #fff; }",
     "Printed command card: black on white paper whatever look is on screen (21:1), so not a theme colour"),
    ("site_ui.py", "#print-card pre, #print-card code { background: #fff !important; color: #000 !important;",
     "Printed command card's code: black on white paper whatever look is on screen (21:1), so not a theme colour"),
    ("site_icons.py", 'FAVICON_STROKE = "#',
     "The favicon's stroke: the browser draws the icon on its own tab strip, outside the page, so it cannot read a "
     "theme token; one mid blue that holds 3:1 on a white strip (4.08) and on a dark one, #202124 (3.94)"),
]
