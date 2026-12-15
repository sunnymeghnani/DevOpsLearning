"""Visual layer: decoration must never change what the reader copies or reads (parses files only)."""
import html
import re
import unittest
from pathlib import Path

import markdown

from page_slim import minify_css
from site_ui import decorate_body, decorate_code, top_level_h2, wrap_submodules

ROOT = Path(__file__).resolve().parents[1]


def render(name):
    text = (ROOT / name).read_text(encoding="utf-8")
    return markdown.Markdown(extensions=["fenced_code", "tables", "toc", "md_in_html"]).convert(text)


def code_texts(body):
    return [html.unescape(re.sub(r"<[^>]+>", "", m)) for m in re.findall(r"<pre[^>]*><code[^>]*>(.*?)</code></pre>", body, re.S)]


class Decoration(unittest.TestCase):
    def test_code_text_is_unchanged(self):
        for name in ("02-network.md", "21-case-apache-443-dokploy.md", "17-windows.md", "33-learn-cicd-iac-sre.md"):
            body = render(name)
            self.assertEqual(code_texts(body), code_texts(decorate_code(body)), name)

    def test_comments_prompts_and_notes(self):
        body = ('<pre><code class="language-bash">ss -tlnp   # who listens\n# whole line\necho "#not" # yes\n</code></pre>'
                '<pre><code>$ mtr -rwc 50 example.com\n  3.|-- 198.51.100.9  80.0%   ← ignore!\n</code></pre>')
        out = decorate_code(body)
        self.assertIn('<pre data-lang="bash">', out)
        self.assertIn("ss -tlnp   <i># who listens</i>", out)
        self.assertIn("<i># whole line</i>", out)
        self.assertIn('echo "#not" <i># yes</i>', out)
        self.assertIn('<pre data-lang="terminal">', out)
        self.assertIn("<b><u>$ </u>mtr -rwc 50 example.com</b>", out)
        self.assertIn("<em>← ignore!</em>", out)

    def test_cards_wrap_each_top_level_section_and_stay_balanced(self):
        for name in ("02-network.md", "27-learn-linux.md", "55-paths-onprem-vs-cloud.md"):
            body = render(name)
            n = len(top_level_h2(body))
            wrapped = wrap_submodules(body)
            self.assertEqual(wrapped.count('<div class="subm">'), n, name)
            self.assertEqual(top_level_h2(wrapped), [], name)      # balanced, every h2 now inside a card
            self.assertEqual(re.sub(r'<div class="subm">|</div>\n?', "", wrapped).replace("\n", ""),
                             re.sub(r"</div>\n?", "", body).replace("\n", ""), name)

    def test_unbalanced_markup_is_left_alone(self):
        body = "<h2>a</h2><div><p>x</p><h2>b</h2>"
        self.assertEqual(wrap_submodules(body), body)

    def test_read_time_counts_only_visible_text(self):
        # QA 2026-11-07: the drills page said "≈ 63 min read" because its embedded JSON counted as words
        from site_ui import _read_time
        visible = "<p>" + "word " * 460 + "</p>"                       # 460 words = 2 min
        hidden = ('<script type="application/json" id="drill-data">' + '{"k":"v"},' * 20000 + "</script>"
                  '<div hidden><template data-drill="x"><p>' + "debrief " * 9000 + "</p></template></div>"
                  "<style>.a{color:red}</style>")
        self.assertEqual(_read_time(visible), "≈ 2 min read")
        self.assertEqual(_read_time(visible + hidden), "≈ 2 min read")

    def test_works_everywhere_line_becomes_alt_tip(self):
        from site_ui import UI_CSS, decorate_alt_tips
        line = ("<p><strong><code>iostat</code> not installed?</strong> On any system: "
                "<code>cat /proc/diskstats</code> (raw counters)</p>")
        out = decorate_body(line, cards=False)
        self.assertIn('<p class="alt-tip"><strong><code>iostat</code> not installed?', out)
        self.assertNotIn("no-index", out)
        text = lambda s: re.sub(r"<[^>]+>", "", s)
        self.assertEqual(text(line), text(out))
        for other in ("<blockquote>\n<p>Note: " + line[3:] + "\n</blockquote>",
                      "<p><strong><code>iostat</code> missing?</strong> Instead: <code>cat /proc/diskstats</code></p>",
                      "<p>On any system: <code>cat /proc/diskstats</code></p>"):
            self.assertEqual(decorate_alt_tips(other), other)
        self.assertIn(".alt-tip", UI_CSS)
        self.assertRegex(UI_CSS, r"prefers-reduced-motion: ?reduce\)[^@]*\.alt-tip")


class Symptoms(unittest.TestCase):
    def test_phrases(self):                        # Review Focus 5
        from site_ui import symptom_phrases
        s = ('Typical symptoms: "No space left on device", app can\'t write files, slow I/O,\n'
             'read-only filesystem, 4xx/5xx errors.')
        self.assertEqual(symptom_phrases(s), ["No space left on device", "app can't write files", "slow I/O",
                                              "read-only filesystem", "4xx/5xx errors"])
        self.assertEqual(symptom_phrases("Nothing here."), [])

    def test_keep_rule(self):
        from site_ui import symptom_chips
        own = "<p>Typical symptoms: alpha beta, gamma delta, rare thing, too common.</p>"
        mods = [{"file": "01-a.md", "body": own},                                   # keeps two of its four
                {"file": "02-b.md", "body": "<p>alpha beta again</p>" + "<p>gamma delta</p>" * 40 + "<p>too common</p>" * 41},
                {"file": "03-c.md", "body": "<p>Typical symptoms: lonely one, never seen.</p><p>lonely one here</p>"}]
        # "rare thing": only in its own sentence; "too common": 41 hits; 03 is left with one phrase, so no chips
        self.assertEqual(symptom_chips(mods), {"01-a.md": ["alpha beta", "gamma delta"]})

    def test_warns_when_the_sentence_is_not_one_search_text(self):   # fix round 1: it would count as its own hit
        from site_ui import symptom_chips
        heard = []
        hidden = {"file": "05-e.md", "body": '<div class="no-index"><p>Typical symptoms: alpha beta, gamma.</p></div>'}
        symptom_chips([hidden], heard.append)
        self.assertEqual(len(heard), 1)
        self.assertIn("05-e.md", heard[0])
        heard.clear()
        symptom_chips([{"file": "01-a.md", "body": "<p>Typical symptoms: alpha beta, gamma.</p>"}], heard.append)
        self.assertEqual(heard, [])


TEMPLATE_MOTION_BEFORE = 7    # transition/animation declarations in TEMPLATE's <style> before Task 8 (counted at 636c8b5)


def css_rules(css, reduce=False, pr=False):
    """(selector, body, inside_reduce, inside_print) for every rule of minified CSS. A nested at-rule (@media,
    @supports, @keyframes, the @page inside print) passes its flags down to the rules in it."""
    out, i = [], 0
    while True:
        j = css.find("{", i)
        if j < 0:
            return out
        head, k, depth = css[i:j].strip(), j + 1, 1
        while depth:
            depth += {"{": 1, "}": -1}.get(css[k], 0)
            k += 1
        inner = css[j + 1:k - 1]
        if head.startswith("@") and "{" in inner:
            out += css_rules(inner, reduce or ("prefers-reduced-motion" in head and "reduce" in head),
                             pr or head.startswith("@media print"))
        else:
            out.append((head, inner, reduce, pr))
        i = k


class Looks(unittest.TestCase):                    # Task 8: component looks (spec 8.2, 8.4 to 8.6)
    def test_sample_output_reads_apart_from_commands(self):
        from site_ui import UI_CSS, LABELS, decorate_code
        css = UI_CSS
        self.assertEqual(LABELS["text"], "output")                                  # the hook does not change
        # fix rounds 1-4: the label skips text fences that are not output (data-nolabel, site_ui.UNLABELLED_FENCES)
        self.assertIn('pre[data-lang="output"]:not([data-nolabel])::before{content:"Sample output"', css)
        rule = re.search(r'#main pre\[data-lang="output"\]:not\(\[data-nolabel\]\)\{([^}]*)\}', css).group(1)   # M2
        for tok in ("var(--out-bg)", "var(--out-fg)", "var(--out-line)", "var(--out-border)"):
            self.assertIn(tok, rule)
        self.assertNotIn("var(--tone", rule)                                        # code stays calm
        body = '<pre><code class="language-text">ok\n</code></pre>'
        self.assertIn('<pre data-lang="output"><code>ok\n</code></pre>', decorate_code(body))

    def test_callout_cards_and_end_card_use_their_tokens(self):
        from site_ui import UI_CSS
        import site_view
        alt = re.search(r"#main p\.alt-tip\{([^}]*)\}", UI_CSS).group(1)
        for tok in ("var(--alt-bg)", "var(--alt-fg)", "var(--alt-border)"):
            self.assertIn(tok, alt)
        self.assertIn("var(--card-shadow)", UI_CSS)
        for tok in ("var(--next-a)", "var(--next-b)", "var(--next-border)", "var(--next-label)", "var(--next-name)"):
            self.assertIn(tok, site_view.VIEW_CSS)
        self.assertNotRegex(site_view.VIEW_CSS, r"#[0-9a-fA-F]{3,8}\b")

    def test_only_output_gets_the_sample_output_label(self):      # Task 8 fix rounds 1-3: an explicit list
        from site_ui import UNLABELLED_FENCES, UI_CSS, decorate_code
        f, line, _ = next(e for e in UNLABELLED_FENCES if e[2] == "tree" and e[0].startswith("49-"))   # 49's repository tree
        fence = '<h3>x</h3>\n<pre><code class="language-text">' + html.escape(line, quote=False) + "\n├── a.yml\n</code></pre>"
        self.assertIn('<pre data-lang="output" data-nolabel><code>', decorate_code(fence, f))
        self.assertNotIn("data-nolabel", decorate_code(fence, "02-network.md"))     # the key is (module file, first line)
        self.assertNotIn("data-nolabel", decorate_code(fence))
        other = '<pre><code class="language-text">\n  sda\n├─sda1  1M part\n</code></pre>'   # box drawing alone does nothing
        self.assertIn('<pre data-lang="output"><code>', decorate_code(other, f))
        self.assertNotIn("data-nolabel", decorate_code(other, f))
        self.assertEqual(len(UNLABELLED_FENCES), 70)                               # pin: the fix-round-4 count
        self.assertEqual(len({(f, line) for f, line, _ in UNLABELLED_FENCES}), 70)
        self.assertLessEqual({k for *_, k in UNLABELLED_FENCES}, {"diagram", "tree", "config", "message", "card", "table"})
        self.assertIn('pre[data-lang="output"]:not([data-nolabel])::before{content:"Sample output"', UI_CSS)
        self.assertIn('#main pre[data-nolabel]::before{content:none}', UI_CSS)

    def test_unlabelled_fences_keep_the_code_style(self):          # M2, spec 8.5: no output look, screen or print
        from site_ui import UI_CSS
        look = re.compile(r"--out-|dashed|padding-top:30px|box-shadow:none|color:inherit")
        scoped = 0
        for sel, body, _, pr in css_rules(UI_CSS):
            for one in sel.split(","):
                if '[data-lang="output"]' in one and "copy-btn" not in one.replace(":not(", "") and look.search(body):
                    self.assertIn(':not([data-nolabel])', one, (one, body))
                    scoped += 1
                if '[data-lang="output"] .copy-btn' in one:
                    self.assertIn(':not([data-nolabel])', one, one)
        self.assertGreaterEqual(scoped, 3)                       # the block, its b/i/u/em, the print edge
        self.assertIn('#main pre:not([data-lang="output"]:not([data-nolabel])):hover{', UI_CSS)   # the code hover too

    def test_no_new_transition_in_the_template(self):             # Task 9's motion test reads UI_CSS and VIEW_CSS only
        import build_site
        css = re.search(r"<style>(.*?)</style>", build_site.TEMPLATE, re.S).group(1)
        self.assertEqual(len(re.findall(r"(?<![-\w])(?:transition|animation)\s*:", css)), TEMPLATE_MOTION_BEFORE)

    def test_commands_stay_calm_and_cards_take_the_card_shadow(self):
        from site_ui import UI_CSS
        hover = re.search(r'#main pre:not\(\[data-lang="output"\]:not\(\[data-nolabel\]\)\):hover\{([^}]*)\}', UI_CSS).group(1)
        self.assertNotIn("--tone", hover)                                           # no module colour on a command block
        self.assertNotRegex(UI_CSS, r"#main pre:hover\{")                           # sample output keeps its flat edge
        for sel in (".subm", ".lcard", "#main table"):
            self.assertRegex(UI_CSS, re.escape(sel) + r"\{[^}]*box-shadow:var\(--card-shadow\)", sel)
        # the Glow glow under a section card comes from the module colour at --tone-glow (0% in Bright)
        self.assertRegex(UI_CSS, r"\.subm::after\{[^}]*color-mix\(in srgb,var\(--tone\) var\(--tone-glow\),transparent\)")
        # the sidebar row's icon and the launchpad icon are drawn in the module / group colour
        self.assertRegex(UI_CSS, r"\.mod-btn \.mod-icon\{[^}]*color:var\(--tone\)")
        self.assertRegex(UI_CSS, r"\.lc-ico\{[^}]*color:var\(--tone\)")

    def test_lift_and_reduced_motion(self):                         # spec 8.6
        from site_ui import UI_CSS
        import site_view
        hover = re.search(r"@media \(hover:hover\)\{(.*?)\}\}", UI_CSS).group(1)
        for sel in (".lcard:hover", ".subm:hover"):
            self.assertIn(sel, hover)
        self.assertIn("translateY(-2px)", hover)
        for sel in (".lcard:focus-visible", ".subm:focus-within"):
            self.assertIn(sel, UI_CSS)
        self.assertRegex(site_view.VIEW_CSS, r"@media \(hover:hover\)\{\.vw-end:hover")
        self.assertIn(".vw-end:focus-within", site_view.VIEW_CSS)
        reduce = re.search(r"@media \(prefers-reduced-motion:reduce\)\{(.*?)\}\}", UI_CSS).group(1)
        for sel in ("body", ".subm::before", ".subm::after", "#main pre"):
            self.assertRegex(reduce, r"(^|[,}])" + re.escape(sel) + r"[,{]", sel)
        self.assertRegex(site_view.VIEW_CSS, r"@media \(prefers-reduced-motion:reduce\)\{[^@]*\.vw-end[^}]*transition:none")
        # the theme switch: page and card backgrounds and the text colour, 200 ms, written here and not in TEMPLATE
        self.assertRegex(UI_CSS, r"(^|\})body\{transition:background-color \.2s,color \.2s\}")

    def test_end_card_layout(self):
        import site_view
        css = site_view.VIEW_CSS
        phone = re.search(r"@media \(max-width:900px\)\{(.*?)\}\}", css).group(1)
        self.assertIn("min-height:44px", phone)                                     # touch targets, and they stack
        self.assertIn("flex-direction:column", phone)
        self.assertIn(".vw-end .vw-next{flex:none", phone)                          # stacked, its 260px basis would be a height
        self.assertRegex(css, r"\.vw-end button:focus-visible\{outline:2px solid var\(--next-label\)")
        self.assertRegex(css, r"\.vw-end \.vw-top\{[^}]*gap:")
        self.assertIn('"vw-l"', site_view.VIEW_SCRIPT)                              # the label span before the name
        self.assertIn(".vw-l{", css)                               # icon and text apart

    def test_copy_button_reads_at_rest_and_shows_on_focus(self):   # Task 8 carry: .55 put the label at 2.94 as drawn
        from site_ui import UI_CSS
        import site_theme
        rest = re.search(r"#main \.copy-btn\{([^}]*)\}", UI_CSS).group(1)
        self.assertIn(f"opacity:{site_theme.COPY_REST:g}".replace("0.", "."), rest)
        # the base .copy-btn:focus-visible lost to #main .copy-btn's opacity; this one wins and adds a ring
        self.assertIn("#main .copy-btn:focus-visible{opacity:1;outline:2px solid currentColor;outline-offset:1px}", UI_CSS)
        out = re.search(r'#main pre\[data-lang="output"\]:not\(\[data-nolabel\]\) \.copy-btn\{([^}]*)\}', UI_CSS).group(1)
        for tok in ("color:var(--out-fg)", "background:var(--out-bg)", "border-color:var(--out-label)"):
            self.assertIn(tok, out)

    def test_pressed_switch_shows_its_focus_ring(self):            # Task 8 carry: --accent ring on an --accent fill
        from site_ui import UI_CSS
        self.assertIn(".env-switch button:focus-visible{outline:2px solid var(--accent);outline-offset:-2px}", UI_CSS)
        self.assertIn('.env-switch button[aria-pressed="true"]:focus-visible{outline-color:var(--on-accent);outline-offset:-4px}',
                      UI_CSS)

    def test_control_edges_hold_three_to_one(self):                # Task 8 carry: --border measured 1.21 / 1.43
        import build_site
        edge = "border: 1px solid color-mix(in srgb, var(--fg-dim) 80%, var(--bg2))"
        for sel in (".tb-btn {", "#q {", ".env-switch {", ".env-switch button + button {"):
            rule = build_site.TEMPLATE.split("\n" + sel, 1)[1].split("}", 1)[0]
            self.assertIn(edge.split("border: ")[1], rule, sel)               # border, or the divider's border-left


class MotionPrintPhone(unittest.TestCase):         # Task 9: spec 8.6 and 8.7
    def test_all_ui_motion_is_off_under_reduced_motion(self):       # spec 11.2 #10
        from site_ui import UI_CSS
        import site_view
        rules = css_rules(UI_CSS + site_view.VIEW_CSS)
        off = " ".join(s for s, body, reduce, _ in rules if reduce and re.search(r"(transition|animation):none", body))
        for sel, body, reduce, pr in rules:
            if not reduce and not pr and re.search(r"(?<![-\w])(transition|animation):(?!none)", body):
                for one in sel.split(","):
                    self.assertIn(one, off, one)
        self.assertRegex(UI_CSS, r"prefers-reduced-motion: ?reduce\)\{[^@]*\.js-anim \.subm[^{]*\{opacity:1")

    def test_reduced_motion_is_one_block_per_file_and_covers_the_template(self):
        from site_ui import UI_CSS
        import build_site, site_view
        self.assertEqual(UI_CSS.count("prefers-reduced-motion"), 1)
        self.assertEqual(site_view.VIEW_CSS.count("prefers-reduced-motion"), 1)
        css = minify_css(re.sub(r"__[A-Z_]+__", "", re.search(r"<style>(.*?)</style>", build_site.TEMPLATE, re.S).group(1)))

        def stopped(rules):                               # (selector, property) set to none under reduced motion
            return {(one, p) for s, body, reduce, _ in rules if reduce for p in ("transition", "animation")
                    if re.search(r"(?<![-\w])" + p + ":none", body) for one in s.split(",")}
        # every transition and animation in the template stops: in UI_CSS's block, or in a template block of its own
        off = stopped(css_rules(UI_CSS)) | stopped(css_rules(css))
        moving = [(one, p) for s, body, reduce, _ in css_rules(css) if not reduce
                  for p in re.findall(r"(?<![-\w])(transition|animation):(?!none)", body) for one in s.split(",")]
        self.assertIn((".flash", "animation"), moving)                # the check sees animations, not only transitions
        for one, p in moving:
            self.assertIn((one, p), off, (one, p))
        self.assertIn(("#sidebar", "transition"), off)
        self.assertIn((".flash", "animation"), off)

    def test_print_shows_one_module_plainly(self):                  # spec 11.2 #11
        from site_ui import UI_CSS
        import site_view, focus_site
        hidden = ",".join(s for s, b, _, pr in css_rules(UI_CSS + site_view.VIEW_CSS) if pr and "display:none" in b)
        for sel in (".vw-end", ".sym", "#topbar", "#sidebar", "#totop", ".backnav", ".subm::before"):
            self.assertIn(sel, hidden, sel)
        for s, b, _, pr in css_rules(UI_CSS + site_view.VIEW_CSS + focus_site.FOCUS_CSS):
            if pr and "data-fx-off" in s:
                self.assertIn("display:none", b, s)                   # print never un-hides another module
        self.assertRegex(UI_CSS, r"@media print\{.*\.sym-src\{[^}]*position:static", re.S)   # the sentence prints as text

    def test_print_hides_the_chrome_whatever_its_state(self):        # #totop.show, the scrim, the copy buttons
        from site_ui import UI_CSS
        rule = [b for s, b, _, pr in css_rules(UI_CSS) if pr and "#totop" in s.split(",")]
        self.assertEqual(len(rule), 1)
        self.assertIn("display:none!important", rule[0])
        hidden = [s for s, b, _, pr in css_rules(UI_CSS) if pr and "#totop" in s.split(",")][0].split(",")
        for sel in ("#scrim", "#readbar", "body::before", ".copy-btn", ".card-print-btn", ".hero-tile", "#topbar",
                    "#sidebar", ".backnav", ".vw-end", ".sym", ".subm::before"):
            self.assertIn(sel, hidden, sel)
        self.assertNotIn(".sym-src", hidden)

    def test_print_puts_the_symptoms_sentence_back_in_the_flow(self):   # carry: clipped under sym-on on screen
        from site_ui import UI_CSS
        rules = css_rules(UI_CSS)
        screen = [b for s, b, _, pr in rules if not pr and s == ".sym-on .sym-src"]
        printed = [b for s, b, _, pr in rules if pr and s == ".sym-on .sym-src"]
        self.assertEqual((len(screen), len(printed)), (1, 1))
        self.assertIn("position:absolute", screen[0])
        for decl in ("position:static", "width:auto", "height:auto", "overflow:visible", "clip:auto", "white-space:normal",
                     "margin:1em 0"):
            self.assertIn(decl, printed[0], decl)                     # every part of the clip undone

    def test_print_is_black_on_white_and_the_glow_title_shows(self):    # carry: the title's fill is transparent in Glow
        from site_ui import UI_CSS
        rules = [(s, b) for s, b, _, pr in css_rules(UI_CSS) if pr]
        ink = [b for s, b in rules if "#main *" in s.split(",")]
        self.assertEqual(len(ink), 1)
        for decl in ("color:#000!important", "-webkit-text-fill-color:#000!important", "background:none!important",
                     "box-shadow:none!important", "text-shadow:none!important", "filter:none!important"):
            self.assertIn(decl, ink[0], decl)
        sel = [s for s, b in rules if "#main *" in s.split(",")][0].split(",")
        self.assertIn("#main ::before", sel)                          # labels, badges and glows drawn by pseudo-elements
        self.assertIn("#main ::after", sel)
        self.assertRegex(UI_CSS, r"@media print\{[^@]*html,body\{background:#fff!important;color:#000")
        self.assertRegex(UI_CSS, r"@media print\{[^@]*#main\{margin:0;padding:0")
        # the module colour is a thin rule under the title; the selected title keeps its own ink (not touched here)
        self.assertRegex(UI_CSS, r"@media print\{[^@]*\.mod-section \.mod-hero h1\{border-bottom:2px solid var\(--tone\)")
        self.assertIn(".mod-section .mod-hero h1::selection{-webkit-text-fill-color:var(--on-accent)}", UI_CSS)
        # commands and output keep a visible edge, dashed for output, and long lines wrap instead of being cut
        self.assertRegex(UI_CSS, r"@media print\{[^@]*#main pre\{[^}]*border:1px solid #555")
        self.assertRegex(UI_CSS, r'@media print\{[^@]*#main pre\[data-lang="output"\]:not\(\[data-nolabel\]\)\{border:1px dashed #555')
        self.assertRegex(UI_CSS, r"@media print\{[^@]*#main pre,#main pre code\{white-space:pre-wrap")
        # links keep an underline (on screen it is a background, which the reset removes); rules keep a line
        printed = dict((s, b) for s, b in rules)
        self.assertIn("text-decoration:underline", printed["#main a"])
        self.assertIn("border-top:1px solid #555", printed["#main hr"])
        self.assertRegex(UI_CSS, r"\.mod-section p a,[^{]*\{[^}]*background:linear-gradient")   # why: the screen underline
        # no window bar on paper: the 38px (30px for output) top padding goes, on every block, and the label that was
        # translated up into the bar is a plain line at the top of the block instead, so it stays inside the edge
        self.assertIn("padding:10px 14px", printed["#main pre,#main pre[data-lang]"])
        label = printed["#main pre[data-lang]::before"]
        for decl in ("transform:none!important", "height:auto", "width:auto"):
            self.assertIn(decl, label, decl)
        # !important: the "Sample output" label's own translate sits on a selector of higher specificity
        self.assertRegex(UI_CSS, r'pre\[data-lang="output"\]:not\(\[data-nolabel\]\)::before\{[^}]*transform:translate')
        # the PROTECT card's print rules are as they were
        self.assertIn("body.printing-card > *:not(#print-card){display:none !important}", UI_CSS)

    def test_print_borders_are_grey(self):                              # M10: as pre's, on white paper
        from site_ui import UI_CSS
        printed = [(s.split(","), b) for s, b, _, pr in css_rules(UI_CSS) if pr and "border-color:#555" in b]
        self.assertEqual(len(printed), 1)
        sels, body = printed[0]
        for one in ("#main table", "#main th", "#main td", "#main blockquote", "#main :not(pre) > code"):
            self.assertIn(one, sels, one)
        self.assertIn("border-color:#555!important", body)        # beats th + th, the callout's left edge, .alt-tip code

    def test_print_keeps_the_badge_numbers(self):                       # carry (Review Focus 4): lock + print
        """A card locked in learning mode is hidden ([data-fx-off], screen and print); its lock note counts for it on
        screen. focus_site.py hides the note in print, and a display:none box does not count, so every later badge
        would print one lower. In a numbered section the note stays in print as an empty, invisible box: it counts."""
        from site_ui import UI_CSS
        import focus_site, site_view
        printed = [(s, b) for s, b, _, pr in css_rules(UI_CSS + site_view.VIEW_CSS + focus_site.FOCUS_CSS) if pr]
        self.assertTrue(any(".fx-lock" in s.split(",") and "display:none" in b for s, b in printed))   # why
        lock = [b for s, b in printed if s == "[data-num] > .fx-lock"]
        self.assertEqual(len(lock), 1)                    # (0,2,0) beats focus_site's .fx-lock (0,1,0), both !important
        for decl in ("display:block!important", "visibility:hidden", "height:0", "overflow:hidden", "margin:0",
                     "padding:0", "border:0"):
            self.assertIn(decl, lock[0], decl)
        for s, b in printed:
            self.assertNotIn("counter-", b, s)            # print never counts differently
            if "display:none" in b:                       # ... and never hides a card, which would skip a number
                for one in s.split(","):
                    self.assertNotRegex(one.strip(), r"(^|[ >+~])\.subm(\.[\w-]+|\[[^\]]*\])*$", one)

    def test_keyboard_and_phone_rules(self):
        from site_ui import UI_CSS
        import site_view
        css = UI_CSS + site_view.VIEW_CSS
        for sel in (".sym-chip:focus-visible", ".vw-end button:focus-visible"):
            self.assertRegex(css, re.escape(sel) + r"\{[^}]*outline:2px")
        phone = re.search(r"@media \(max-width:900px\)\{(.*?\})\}", UI_CSS, re.S).group(1)
        self.assertIn(".mod-hero", phone)
        self.assertRegex(css, r"min-height:44px")
        self.assertRegex(phone, r"\.sym-chip\{[^}]*min-height:44px")    # spec 8.7: touch targets on phones

    def test_phone_top_bar_keeps_every_row_inside(self):           # I1: 360 to 900px, the sidebar button on screen
        import build_site
        css = minify_css(re.sub(r"__[A-Z_]+__", "", re.search(r"<style>(.*?)</style>", build_site.TEMPLATE, re.S).group(1)))
        blocks = re.findall(r"@media \(max-width:900px\)\{(.*?\})\}", css)
        self.assertEqual(len(blocks), 1)                          # the existing block only (DesktopOnlyPage)
        phone = {s: b for s, b, _, _ in css_rules(blocks[0])}
        base = {}
        for s, b, _, _ in css_rules(css):
            base.setdefault(s, b)                                 # the first rule of a selector: outside the phone block
        px = lambda body, prop: [float(v) for v in re.search(r"(?<![-\w])" + prop + r":([\d. px]+?)(?:;|$)", body).group(1).replace("px", "").split()]  # noqa: E731
        self.assertIn("height:auto", phone["#topbar"])           # the bar grows to its rows: none is cut off
        self.assertIn("min-height:var(--tb-total)", phone["#topbar"])
        self.assertIn("display:none", phone[".brand-text"])     # row 1: menu, icon, search, map and theme buttons
        self.assertIn("display:none", phone["#map-btn .lbl"])
        self.assertRegex(phone["#topbar #search"], r"flex-basis:0")   # takes what is left (beats the later #search rule)
        self.assertRegex(phone["#topbar::before"], r'content:"";order:1;flex-basis:100%')   # a line break ...
        self.assertIn("order:2", phone["#topbar .env-switch"])   # ... then the switch alone on row 2 (not the map's)
        sw = px(phone["#topbar .env-switch"], "height")[0]
        pad_y, pad_x = px(base["#topbar"], "padding")
        row_gap, col_gap = px(phone["#topbar"], "gap")
        btn = px(base[".tb-btn"], "height")[0]
        tb = px(phone[":root"], "--tb")[0]
        edge = float(re.search(r"border-bottom:(\d+)px", base["#topbar"]).group(1))   # "1px solid var(--border)"
        # two rows (38px buttons, the 30px switch) and the zero-height break between them, two row gaps, the padding and
        # the bottom edge (measured in Chromium at 360, 375, 768 and 874px: every row inside the bar, the bar 97px)
        self.assertEqual(tb, pad_y * 2 + btn + 2 * row_gap + sw + edge, (tb, pad_y, btn, row_gap, sw, edge))
        emoji, search_min, switch_w = 22, 120, 210               # the brand's 🧰 at 15px; a usable box; Both/On-prem/Cloud
        for width in (360, 375, 768, 874, 900):
            row1 = 2 * pad_x + 3 * btn + emoji + 4 * col_gap      # hamburger, map and theme buttons, brand, gaps
            self.assertGreaterEqual(width - row1, search_min, width)
            self.assertLessEqual(switch_w, width - 2 * pad_x, width)
        self.assertIn("display:inline-flex", phone["#hamburger"])

    def test_phone_header_stacks_rail_inside_and_names_wrap(self):  # spec 8.7 phone
        from site_ui import UI_CSS
        import site_view
        for css in (UI_CSS, site_view.VIEW_CSS):
            self.assertEqual(css.count("max-width:900px"), 1)        # one phone block per file
            self.assertNotRegex(css, r"@media \(max-width: ?(?!900)")
        phone = dict((s, b) for s, b, _, _ in css_rules(re.search(r"@media \(max-width:900px\)\{.*?\}\}", UI_CSS).group(0)))
        self.assertIn("flex-direction:column", phone[".mod-hero"])  # the tile above the title
        self.assertRegex(phone[".subm::before"], r"left:[1-9]")       # inside the card's 1px edge
        wrap = [s for s, b in phone.items() if "overflow-wrap:anywhere" in b][0].split(",")
        for sel in (".crumb", ".mod-section .mod-hero h1", ".vw-end button"):
            self.assertIn(sel, wrap, sel)


class BuiltPage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = (ROOT / "index.html").read_text(encoding="utf-8")
        cls.art = (ROOT / "artifact.html").read_text(encoding="utf-8")

    def test_every_module_has_the_shared_header(self):            # spec 11.2 #12
        for name, t in (("index.html", self.html), ("artifact.html", self.art)):
            sections = re.findall(r'<section class="mod-section" id="([^"]+)"([^>]*)>', t)
            self.assertEqual(len(sections), 66, name)
            for needle in ('<div class="crumb">', '<header class="mod-hero">', '<div class="hero-kicker">',
                           '<div class="hero-stats">', '<div class="fig-slot"></div>', "<h1>"):
                self.assertEqual(t.count(needle), 66, (name, needle))
            self.assertRegex(t, r'<div class="crumb">Command reference › Storage &(amp;)? Disk</div>', name)
            self.assertIn('<div id="readbar" aria-hidden="true"></div>', t, name)

    def test_badges_only_in_the_four_groups(self):                # spec 11.2 #12
        import build_site
        from site_ui import BADGE_GROUPS
        want = {build_site.section_id(f) for f, _, _, g in build_site.MODULES if g in BADGE_GROUPS}
        self.assertEqual(len(want), 52)
        for name, t in (("index.html", self.html), ("artifact.html", self.art)):      # both pages
            got = {i for i, attrs in re.findall(r'<section class="mod-section" id="([^"]+)"([^>]*)>', t)
                   if re.search(r"\sdata-num(\s|$)", attrs)}
            self.assertEqual(got, want, name)
            for off in ("m-readme", "m-command-decoder", "m-labs", "m-drills", "m-interview-guide"):
                self.assertNotIn(off, got, name)
            self.assertNotRegex(t, r'style="--h-d:\d+px" data-num', name)            # data-num sits before style

    def test_badge_and_rail_css(self):
        from site_ui import UI_CSS
        self.assertIn("counter(sec,decimal-leading-zero)", UI_CSS.replace(" ", ""))
        self.assertRegex(UI_CSS, r"\[data-num\] ?> ?\.fx-lock\{counter-increment:sec")   # Review Focus 4: a locked card keeps its number
        # the card counts, not its h2: checked in Chrome 156, a count on the h2 drops the lock's count under the
        # section's content-visibility (a card after a locked one read 02, not 03)
        self.assertIn("[data-num] > .subm,[data-num] > .fx-lock{counter-increment:sec}", UI_CSS)
        self.assertNotRegex(UI_CSS, r"\.subm ?> ?h2[^{]*\{counter-increment")
        self.assertIn(".subm.is-reading", UI_CSS)
        self.assertIn(".fig-slot:empty{display:none}", UI_CSS)
        self.assertRegex(UI_CSS, r"@media \(forced-colors:active\)\{[^@]*\.mod-hero h1")
        self.assertNotIn("tile-float", UI_CSS)
        # the badge reuses h2::before, today a diamond that is rotated 45 degrees and spins in: all three states are reset
        self.assertRegex(UI_CSS, r"\[data-num\] \.subm ?> ?h2::before,\.js-anim \[data-num\] \.subm ?> ?h2::before,"
                                 r"\.js-anim \[data-num\] \.subm\.in ?> ?h2::before\{transform:none;transition:none\}")

    def test_a_module_without_cards_still_gets_the_header(self):  # Review Focus 4; no built section lacks a card, so this is a made-up module
        from site_icons import UI_ICONS, icon
        from site_ui import BADGE_GROUPS, module_hero
        mod = {"file": "99-new.md", "sec": "m99", "title": "New & odd", "icon": "file-text", "group": "More",
               "toc": [], "body": "<p>One line.</p>"}
        out = module_hero(mod, 0)
        self.assertIn('<div class="crumb">More › New &amp; odd</div>', out)
        self.assertIn('<header class="mod-hero">', out)
        self.assertIn("<h1>New &amp; odd</h1>", out)
        self.assertIn("≈ 1 min read", out)
        self.assertNotIn("submodule", out)                        # no section chip when there is no section
        self.assertNotIn("decoded", out)
        # an unlisted numbered file (group "More", load_modules' fallback icon): its icon is in the tile, and no badges
        self.assertEqual(UI_ICONS["fallback"], "file-text")
        self.assertIn(f'<div class="hero-tile">{icon("file-text")}</div>', out)
        self.assertNotIn("More", BADGE_GROUPS)

    def test_scrollspy_moves_the_reading_class(self):
        for name, t in (("index.html", self.html), ("artifact.html", self.art)):
            self.assertIn("const card = hi >= 0 ? hc.els[hi].closest(\".subm\") : null;", t, name)
            self.assertIn('if (curCard) curCard.classList.remove("is-reading");', t, name)
            self.assertIn('if (card) card.classList.add("is-reading");', t, name)

    def test_section_reading_hides_the_number(self):
        # review fix 1: reading one section (focus_site.py root class fx-sec) hides the other cards with
        # data-fx-off="f" and no lock note, so the card shown would read 01 whatever its place
        rule = ".fx-sec [data-num] .subm > h2::before{display:none}"
        for name, t in (("index.html", self.html), ("artifact.html", self.art)):
            self.assertEqual(t.count(rule), 1, name)
            self.assertIn('R.classList.toggle("fx-sec", !whole);', t, name)   # section reading only, not learning mode

    def test_selected_title_keeps_the_selection_ink(self):
        # review fix 3: the title's fill is transparent in Glow; selected, it is --on-accent on --accent (measured)
        rule = ".mod-section .mod-hero h1::selection{-webkit-text-fill-color:var(--on-accent)}"
        for name, t in (("index.html", self.html), ("artifact.html", self.art)):
            self.assertEqual(t.count(rule), 1, name)
            self.assertIn("::selection{background:var(--accent);color:var(--on-accent)}", t, name)

    def test_sidebar_modules_can_collapse(self):
        # regression (user report, 2026-10-04): an expanded module could never be collapsed again
        buttons = re.findall(r'<button class="mod-btn" data-target="#[^"]+"( aria-expanded="false")?>', self.html)
        with_sub = self.html.count('<ul class="subnav">')
        self.assertEqual(sum(1 for b in buttons if b), with_sub)
        self.assertIn("if (hasSub && (open || e.target.closest(\".chev\")))", self.html)
        self.assertIn("if (!userCollapsed.has(li)) setExpanded(li, true);", self.html)
        self.assertIn("if (id && id === S.selected) deselect();", self.html)      # map: second click closes a topic

    def test_jumps_settle_and_page_has_an_icon(self):
        # regression (QA pass, 2026-10-04): module jumps landed in the previous module because
        # neighbours rendered at their real height after the single re-align
        self.assertIn("function settleOn(el, opt)", self.html)
        self.assertIn("settleOn(el, opt);", self.html)                       # every jumpTo
        self.assertIn('addEventListener("hashchange", () => {', self.html)  # native #mNN links too
        self.assertIn('<link rel="icon" href="data:image/svg+xml', self.html[:3000])   # no favicon.ico 404
        self.assertNotIn('<link rel="icon"', self.art[:3000])               # the artifact host sets its own

    def test_artifact_contract_still_holds(self):
        self.assertTrue(self.art.startswith("<title>"))
        self.assertTrue(self.art.startswith("<title>DevOps Field Handbook</title>\n"), self.art[:80])   # the host's first line
        for tag in ("<!DOCTYPE", "<html", "<head", "<body"):
            self.assertNotIn(tag, self.art[:5000])
        self.assertNotRegex(self.art, r'<(?:script|link)[^>]+(?:src|href)="https?://')
        self.assertIn("prefers-reduced-motion", self.art)

    def test_both_pages_declare_utf8_early(self):                 # C1 (owner): artifact.html read as Windows-1252
        for name, t in (("index.html", self.html), ("artifact.html", self.art)):
            head = t.encode("utf-8")[:1024]
            self.assertTrue(b'<meta charset="utf-8">' in head, name)  # browsers look in the first 1024 bytes

    def test_symptom_chips_in_the_page(self):          # spec 11.2 #9
        from site_ui import search_texts, UI_CSS
        for name, page in (("index.html", self.html), ("artifact.html", self.art)):          # both pages
            texts = search_texts(page[page.index('<main id="main"'):page.index("</main>")])
            with_line = with_chips = 0
            for sec in page.split('<section class="mod-section"')[1:]:
                if re.match(r' id="m(08|10)"', sec):
                    self.assertNotIn("sym-src", sec, name)                   # fewer than 2 chips: the sentence stays
                row = re.search(r'<div class="sym no-index".*?</div>', sec, re.S)
                own = re.search(r"<p[^>]*>(Typical symptoms:.*?)</p>", sec, re.S)
                with_line += bool(own)
                if not row:
                    continue
                with_chips += 1
                self.assertIsNotNone(own, name)                              # chips only where the line exists
                self.assertIn('<p class="sym-src">Typical symptoms:', sec)
                self.assertLess(sec.index("</header>"), row.start(), name)   # spec 8.1 order: header, chips, figure slot
                self.assertLess(row.start(), sec.index('<div class="fig-slot">'), name)
                chips = [html.unescape(c) for c in re.findall(r'<button type="button" class="sym-chip">(.*?)</button>', row.group(0))]
                self.assertGreaterEqual(len(chips), 2)
                sentence = " ".join(html.unescape(re.sub(r"<[^>]+>", "", own.group(1))).lower().split())
                for c in chips:
                    hits = sum(1 for x in texts if c.lower() in x and x != sentence)
                    self.assertTrue(1 <= hits <= 40, (name, c, hits))
                    self.assertIn(c.lower(), sentence)                       # Review Focus 5: the phrase as the page has it
            self.assertEqual(with_line, 11, name)                            # the sentence is still in all 11 modules
            self.assertEqual(with_chips, 9, name)                            # 14 December: all 11 but m08 and m10
            self.assertEqual(page.count('<div class="sym no-index"'), 9, name)
            self.assertIn('e.target.closest(".sym-chip")', page, name)
            # fix round 1: the chip's own click must not close the results it opens
            self.assertIn('if (!e.target.closest("#search, .sym-chip")) hideResults();', page, name)
            # fix round 1: a hit on the clipped sentence lands on and flashes the chip row
            self.assertIn('const row = d.el.classList.contains("sym-src") && root.classList.contains("sym-on") && '
                          'd.el.closest(".mod-section").querySelector(".sym");\nif (row) d = { el: row };\n'
                          'if (envHidden(d.el))', page, name)
            self.assertIn('classList.add("sym-on")', page, name)             # set by script: without JavaScript the sentence shows
        self.assertRegex(UI_CSS, r"\.sym-on \.sym-src\{")
        self.assertNotRegex(UI_CSS, r"(?<!\.sym-on )\.sym-src\{[^}]*(clip|position:absolute)")

    def test_each_unlabelled_key_matches_one_fence(self):        # Task 8 fix rounds 2-3: guard against content edits
        """Each UNLABELLED_FENCES key (module file, first non-empty line) must match exactly one text fence of its
        module in the built page: 0 means an edit moved or reworded the fence, more than 1 means a second fence now
        starts the same way. Either way a fence would be silently relabelled."""
        import build_site
        from site_ui import UNLABELLED_FENCES, first_line
        for name, t in (("index.html", self.html), ("artifact.html", self.art)):
            blocks = {}
            for f, line, _ in UNLABELLED_FENCES:
                if f not in blocks:
                    sec = re.search(rf'<section class="mod-section" id="{build_site.section_id(f)}".*?(?=<section class="mod-section"|</main>)',
                                    t, re.S).group(0)
                    blocks[f] = re.findall(r'<pre( data-lang="output"[^>]*)><code>(.*?)</code></pre>', sec, re.S)
                hits = [a for a, code in blocks[f] if first_line(code) == line]
                self.assertEqual(hits, [' data-lang="output" data-nolabel'], (name, f, line))

    def test_only_output_carries_the_sample_output_label(self):  # Task 8 fix rounds 1-3
        """The UNLABELLED_FENCES carry data-nolabel (no label, CSS :not([data-nolabel])) and nothing else does; real
        output, with box drawing (an lsblk tree, Terraform's boxed errors, a pveum table, a providers tree) or next
        to unlabelled fences in module 52 (a ticket tally, vmstat), keeps it."""
        from site_ui import UNLABELLED_FENCES, first_line
        outputs = ("├─sda1                      1M part", "│ Error: Error acquiring the state lock",
                   "│ tokenid │ comment │ expire │ privsep │", "Providers required by configuration:",
                   "access-request        38 tickets  19.0 h", "procs -----------memory---------- ---swap--")
        for name, t in (("index.html", self.html), ("artifact.html", self.art)):
            pres = re.findall(r"<pre([^>]*)><code>(.*?)</code></pre>", t, re.S)
            tagged = sorted(first_line(code) for attrs, code in pres if "data-nolabel" in attrs)
            self.assertEqual(tagged, sorted(line for _, line, _ in UNLABELLED_FENCES), name)
            self.assertTrue(all(attrs == ' data-lang="output" data-nolabel' for attrs, code in pres if "data-nolabel" in attrs), name)
            for needle in outputs:
                hits = [attrs for attrs, code in pres if needle in html.unescape(code)]
                self.assertIn(' data-lang="output"', hits, (name, needle))     # labelled sample output where it is one
                self.assertFalse(any("data-nolabel" in a for a in hits), (name, needle))

    def test_refresh_page_cap(self):
        self.assertLessEqual(len(self.html.encode("utf-8")), 15_680_000)

    def test_reading_progress_skips_hidden_modules(self):
        from site_ui import UI_SCRIPT
        self.assertIn("data-fx-off", UI_SCRIPT)

    def test_every_motion_in_the_page_stops(self):                # M1: the whole page's CSS, every file's block
        for name, t in (("index.html", self.html), ("artifact.html", self.art)):
            css = "".join(re.findall(r"<style>(.*?)</style>", t, re.S))
            rules = css_rules(css)
            # the page's own modules' CSS is not minified (backnav_site, labs_site ...): "animation: none" too
            off = {(one.strip(), p) for s, b, reduce, _ in rules if reduce for p in ("transition", "animation")
                   if re.search(r"(?<![-\w])" + p + r":\s*none", b) for one in s.split(",")}
            moving = {(one.strip(), p) for s, b, reduce, pr in rules if not reduce and not pr
                      for p in re.findall(r"(?<![-\w])(transition|animation):(?!\s*none)", b) for one in s.split(",")}
            for m in ((".lab-meter i", "transition"), (".cmd-sec .cmd-chips a code", "transition")):
                self.assertIn(m, moving, m)                          # the sweep sees the two the review found
            self.assertEqual(sorted(moving - off), [], name)
            # smooth scrolling is chosen only when the reader has not asked for less motion
            smooth = re.findall(r'.{0,40}"smooth"', t)
            self.assertGreaterEqual(len(smooth), 5, name)             # sidebar, back to top, two in labs, drills
            for m in smooth:
                self.assertRegex(m, r'\? ?"auto" ?: ?"smooth"', (name, m))


if __name__ == "__main__":
    unittest.main()
