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

PAIRS lists every text colour and the background it sits on, as the page draws them, in both
looks; RINGS lists focus rings and boundaries. tests/test_theme.py measures each with contrast().

CHANGED (values that differ from the page before this table)
  By the spec: the seven base tokens (§8.2); the --t-* tone inks (§8.3, one ink per theme
  instead of the old seven); --term-bg, --term-fg and --term-border (§8.2, --term-fg is now
  per theme); --card and --card-border are the spec's card (--bg2) and border (--border), solid,
  instead of a translucent tint.
  Builder's values the plan left open: Bright --term-border #26314f; Glow --alt-bg is ALT_GLOW
  flattened onto the Glow card by over(); Bright --tile-a/--tile-b #ffffff/#eef1f8 and --chip-bg
  #f4f6fb (near-white solids); Glow --chip-bg CHIP_GLOW (white at 8%).
  For contrast: none. Every pair in PAIRS and RINGS measures at least 4.5:1 (3:1 for RINGS)
  with the spec's values and today's values of the tokens the spec does not list.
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
CHIP_GLOW = ("#ffffff", 0.08)            # Glow chips: translucent white on the header
ALT_GLOW = ("#2dd4bf", 0.12)             # Glow works-everywhere callout: a teal tint on the card

TOKENS = {
    # base (spec §8.2)
    "--bg": ("#f6f7fb", "#070b18"), "--bg2": ("#ffffff", GLOW_CARD), "--bg3": ("#eef1f8", "#151d38"),
    "--fg": ("#1b2233", "#e6ecff"), "--fg-dim": ("#5b6478", "#9fb0d8"), "--border": ("#e6e9f2", "#23305a"),
    "--accent": ("#0b5fc0", "#7db4ff"),
    # base, not in the spec: today's values
    "--accent2": ("#157347", "#7ee0a3"), "--code-bg": ("#f0f3f7", "#10171f"), "--mark": ("#ffe58f", "#6b5300"),
    "--danger": ("#b42318", "#ff7b72"), "--on-accent": ("#ffffff", "#0f141a"),
    "--accent-soft": ("rgba(11,107,203,.10)", "rgba(77,163,255,.13)"),
    "--banner-a": ("rgba(11,107,203,.10)", "rgba(77,163,255,.14)"),
    "--banner-b": ("rgba(21,115,71,.08)", "rgba(126,224,163,.10)"),
    "--shadow": ("rgba(16,32,52,.16)", "rgba(0,0,0,.45)"), "--shadow-strong": ("rgba(16,32,52,.28)", "rgba(0,0,0,.55)"),
    "--scrim": ("rgba(16,26,38,.38)", "rgba(0,0,0,.5)"),
    "--node-hi": ("#ffffff", "#ffffff"), "--check-ink": ("#0b1a10", "#0b1a10"),
    # cards
    "--card": ("#ffffff", GLOW_CARD), "--card-border": ("#e6e9f2", "#23305a"),
    "--card-hi": ("rgba(255,255,255,.9)", "rgba(255,255,255,.045)"),
    "--card-shadow": ("0 8px 24px -16px rgba(30,40,80,.35)", "none"),
    "--glow-a": ("rgba(11,107,203,.13)", "rgba(77,163,255,.13)"),
    "--glow-b": ("rgba(124,58,237,.10)", "rgba(167,139,250,.10)"),
    "--glow-c": ("rgba(15,118,110,.09)", "rgba(45,212,191,.08)"),
    # command blocks (dark in both looks); the other --term-* keep today's values
    "--term-bg": ("#10172a", "#050814"), "--term-fg": ("#e6ecff", "#d8e1ff"), "--term-border": ("#26314f", "#1c2647"),
    "--term-bar": ("#172231", "#121b26"), "--term-dim": ("#7d8fa3", "#7d8fa3"), "--term-cmd": ("#f1f6fb", "#f1f6fb"),
    "--term-note": ("#fbbf24", "#fbbf24"), "--term-prompt": ("#4ade80", "#4ade80"),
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
    glow_hero = (TOKENS["--hero-a"][GLOW], TOKENS["--hero-b"][GLOW])
    pairs += [(f"Glow --chip-fg on --chip-bg over {h}", TOKENS["--chip-fg"][GLOW], over(*CHIP_GLOW, bg))
              for h, bg in zip(("--hero-a", "--hero-b"), glow_hero)]
    return pairs


PAIRS = _pairs()
RINGS = [(f"{look} --accent on {bg}", TOKENS["--accent"][th], TOKENS[bg][th])
         for th, look in enumerate(THEMES) for bg in ("--bg", "--bg2")]
