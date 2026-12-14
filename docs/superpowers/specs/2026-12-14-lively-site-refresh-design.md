# Lively site refresh: design

Date: 14 December 2026. Status: approved by the owner on 14 December 2026 ("Approve the design"), after the decisions listed below. Nothing is built yet.

This is the "whole-site visual refresh" named in `PROGRESS-CHECKPOINT.md` (11 December). It is checked against `docs/constitution.md`. Words in quotes are the owner's. Each item is marked as the **owner's decision**, **proposed by Claude** (seen by the owner, not objected to), or **builder's call** (a point this document settles or hands to the builder).

## Decisions after review (14 December)

**Owner's answers (14 December)**
1. **Icons:** adapted from Lucide (ISC licence). The licence is recorded in the repo: a third-party note naming Lucide, its ISC licence text and which icons were used. This satisfies constitution rule 15. (§8.5, §11.2)
2. **Print:** only the open module prints. (§7.3 rule 12, §8.7)

**Controller's calls on the designer's open questions**
3. With no stored choice, the theme follows the operating system, as today. (§9)
4. The 20-module colour assignment stands; the owner sees it in §8.3.
5. "‹ Previous: NAME" stays on the end card. (§7.3 rule 5)
6. The 90,000-byte cap stands. (§6)
7. Constitution rules 11, 15, 16 and 18 stay; the owner approves them with this document.

**Controller's calls after a builder check of this document**
8. **Symptom chips are filtered at build time**, because the search is an exact-phrase match: 26 of the 57 phrases match nothing but their own sentence, and some ("timeouts") match hundreds. (§8.1)
9. **Sample output uses the labels `site_ui.py` already gives blocks**; there is no new classifier. (§8.5)
10. **Which sections get what:** header, rail and end card on all 66 module sections; numbered badges only in four groups. (§8.1)
11. **`artifact.html`:** everything applies to both built pages; the module view degrades safely where history or hash calls fail; the page cap applies to `index.html`. (§6, §7.3 rules 11 and 13, §11.2)

## 1. Intent and why

The owner asked for a site that will "feel lively"; after the 11 December restyle of one callout it still looks "like before". Two things cause that:

- **Reading runs on.** Opening a module from the sidebar, the search or a link shows the whole book as one long page. The owner: "if i click on handbook and i scrolldown it shows me another topic which the user does not have to show". A reader in the middle of an outage should see the module they opened and nothing else.
- **Every page looks the same.** All 20 command-reference modules share one colour (`sky`), icons are emoji that look different on every operating system, and the dark and light themes are two tints of one calm look.

The upcoming work (Troubleshooting paths, the visual walkthrough pilot) is to be built in the new look, so this refresh comes first.

## 2. Goals

1. **Owner's decision: "One module per view".** Opening a module from the sidebar, the search or a link shows only that module. It ends with a "Next module: NAME ›" card and "Back to top". The reader never scrolls into the next module.
2. **Owner's decision: two looks, one per theme.** "A: Glow" for the dark theme and Bright for the light theme ("a and b as if the user changes the theme from the light to dark"). The existing theme toggle flips between them. The picked mockup is `.superpowers/brainstorm/2487408-1797230994/content/lively-direction.html`, options A and B.
3. **Proposed by Claude:** each command-reference module has its own colour from a palette of 8; other sidebar groups keep one colour each.
4. **Proposed by Claude; source is the owner's decision (14 December):** one built-in line-icon set, adapted from Lucide (ISC licence), replaces emoji in the sidebar, module headers and home cards.
5. **Proposed by Claude:** a richer module header (breadcrumb, count chips, "Jump in by symptom" chips), numbered section badges, a progress rail, and sample output styled apart from commands.
6. **Owner's decision (use Anatomy and Spec Kit):** the module layout has a "How it works" figure slot, empty unless a figure exists; the project gets a constitution (`docs/constitution.md`); the build ends with a converge check (§11.4).

## 3. Non-goals

- No change to any module's Markdown, heading ids, anchors, search index text or what "copy" puts on the clipboard.
- No new layouts for the 3D map, labs, drills or interview pages. They pick up the new colours and icons only (proposed by Claude).
- No Anatomy figure, no Spec Kit or Anatomy teaching pages, no Troubleshooting paths, no walkthrough. These are follow-on projects (§12).
- No change to focus mode's rules (which sections a topic shows, what locks, what the end card offers), beyond the two joins in §7.3.
- No rewrite of the ~13 `*_site.py` files, and no new build tool.

## 4. Anti-goals

The refresh has failed, even if it works, when any of these is true:

- **Harder to read during an outage.** Body text, commands or sample output lose contrast or size; colour or glow sits behind text; a reader has to wait for an animation before reading.
- **A broken deep link.** Any `#m01`, `#mNN-section`, `#read.TOPIC.ANCHOR`, `#map…`, `#drill.…`, `#lab.…` or legacy `#modN` link that works today lands somewhere else, on a hidden element, or on nothing.
- **A second module visible** in a module view, or two end cards at once.
- **A lock in reference reading.** Sidebar, search and cross-reference reading is never locked (existing rule in `focus_site.py`).
- **Over the size limit:** `index.html` at or over 15,950,000 bytes, or over this refresh's own cap (§6).
- **Motion that cannot be turned off**, or content that stays invisible when motion is off or JavaScript fails.
- **Anything fetched from the network:** fonts, images, scripts, icon files.
- **Icons that differ by operating system** in the places this refresh covers.
- **Text below 4.5:1** against its background in either theme.
- **The Back button** no longer returning to where the reader was.

## 5. What the code does today (checked 14 December)

- **Page structure.** `build_site.py` `build_content` writes 66 `<section class="mod-section" id="mNN" data-title data-tone>` elements as direct children of `#main`, in `MODULES` order (which is also the sidebar order). Each starts with `module_hero` from `site_ui.py`.
- **Hiding.** `focus_site.py` hides elements with `data-fx-off="f"` (focus) or `"l"` (lock) and the rule `[data-fx-off] { display: none !important; }`. The scrollspy (`measure` and `headsOf` in `build_site.py`) and `backnav_site.py` `here()` already skip anything carrying `data-fx-off`. Learning mode already hides every other module this way.
- **Jumps.** Every scripted jump goes through `window.__handbookJump` (`jumpTo` in `build_site.py`): the sidebar module buttons, the search (`go`, through `__backnav.jump`), the map, focus mode, and legacy ids. Native `#anchor` links (sidebar sub-links, typed hashes) are handled by `hashchange` listeners. Links inside `#main` are intercepted by `backnav_site.py`, which pushes a history entry and shows the "← Back" pill.
- **Sidebar module buttons push no history entry and set no hash today**, so a reload after clicking a module returns to the old place.
- **Theme tokens.** Base tokens (`--bg`, `--bg2`, `--bg3`, `--fg`, `--fg-dim`, `--accent`, `--border`, `--code-bg`, …) are in `TEMPLATE` in `build_site.py`; tone, card, glow and terminal tokens (`--t-blue` …, `--card`, `--term-bg` …) are in `UI_CSS` in `site_ui.py`. Each set is written three times: light on `:root`, dark under `prefers-color-scheme: dark` for `:root:not([data-theme="light"])`, and dark again for `:root[data-theme="dark"]`.
- **The toggle** (`toggleTheme` in `build_site.py`) only sets `data-theme` on the root element and stores `theme` in `localStorage`; a one-line script in the head applies the stored value before the page paints. With nothing stored, the theme follows the operating system. The 3D map watches `data-theme` to repaint its canvas.
- **Hard-coded colours.** Only five files carry colour literals outside tokens: `build_site.py` (44 hex, 19 rgba; includes the token blocks and the map canvas), `site_ui.py` (51 hex, 24 rgba; includes its token blocks), `command_decoder.py` (2), `drills_site.py` (3), `labs_site.py` (3 hex, 2 rgba). The other files use `var(--…)` only.
- **Tones.** `GROUP_TONES` in `site_ui.py` maps a sidebar group to one of seven tone names; `[data-tone="…"]` sets `--tone`, and the hero, sidebar and section styles already read `--tone`.
- **Icons.** Module icons are the third field of each `MODULES` row in `build_site.py`: 66 rows, 66 different emoji. `HOME_LINKS` repeats nine of them; `MAP_NAV`, the hero chips (`📑 🔍 ⏱`) and the favicon (`🧰` in an SVG `<text>`) add more. About 100 distinct emoji appear across ten Python files; most are outside this refresh (map toolbar, focus bar, labs, drills).
- **Symptoms.** 11 modules (01, 02, 03, 04, 07, 08, 09, 10, 11, 14, 18) have a third line starting `Typical symptoms:`.
- **Print.** One `@media print` block in `site_ui.py` (hides the read bar, flattens callouts, prints the PROTECT card alone) and one in `focus_site.py`. `[data-fx-off]` applies in print too, so hidden content does not print.
- **Tests.** `tests/test_site_ui.py` (10 tests), `test_focus.py` (11), `test_backnav.py` (8) and `test_page_slim.py` (10) check the Python helpers and the built page as text; scripts are checked with `node --check`. No test drives a browser. Several files assert `index.html` under 15,950,000 bytes; focus and backnav have their own byte budgets (22,000 and 6,500).

## 6. Constraints

- One offline `index.html`. Today 15,590,115 bytes; hard limit 15,950,000; room 359,885 bytes.
- **This refresh's cap (proposed by Claude; stands, controller's call): at most 90,000 bytes added**, so `index.html` stays at or under 15,680,000 bytes and at least 270,000 bytes remain for content batches 2 to 8 and the follow-on projects. Estimate:

  | Part | Estimate |
  |---|---|
  | New and changed CSS, minified (both looks, components, motion, print) | 16 to 20 KB |
  | Icon sprite: about 75 symbols at about 350 bytes | 24 to 28 KB |
  | Icon references in the sidebar, headers and home cards (about 150), less the emoji removed | 7 to 9 KB |
  | Module-view script | 4 to 5 KB |
  | Symptom chips for 11 modules, breadcrumbs, per-module tone attributes | 4 to 6 KB |
  | **Total** | **55 to 68 KB** |

  Section numbers use CSS counters, so they add no HTML.
- **Both built pages (controller's call).** Everything in this design applies to `index.html` and to `artifact.html` (the copy published as a claude.ai artifact, which runs inside a host frame and has no `<head>`). The 15,680,000-byte cap is for `index.html`; the size of `artifact.html` is reported and held only to its existing rules.
- Build and full tests run only in Docker. The host must not need anything beyond Docker, KVM and Python 3.
- No downloaded fonts or images. System font stacks only, as today.
- Effects that need WebGL cannot be relied on. Everything in this design is CSS and inline SVG.
- Works in current Firefox, Chrome, Edge and Safari on Linux, Windows, macOS, Android and iOS. The site already uses `color-mix()` and `content-visibility`; nothing newer is required.
- Order (proposed by Claude): this refresh first, then content batches 2 to 8 of the availability content pass, which edit module Markdown only and so do not collide with it.

## 7. Approaches

### 7.1 How the looks are built

| | Approach | For | Against |
|---|---|---|---|
| A | **Shared theme tokens:** re-value the existing tokens for Glow and Bright, add the few new ones, and point the remaining literals at tokens | Small; the toggle keeps working unchanged; most files already use tokens, so they change little or not at all | Every page changes colour at once, so every page type needs a look-over |
| B | A separate override stylesheet layered after the existing CSS | No edits to existing rules | Fights existing rules with specificity and `!important`; two sources of truth; larger |
| C | Rewrite the styles of all 13 files | Cleanest result | Highest risk of breaking working pages; largest diff; hardest to review |

**Pick: A (Claude's call; the owner handed over the how).** The check in §5 makes it cheaper than expected: only five files hold colour literals, and `--tone` already carries per-module colour. As part of A, each dark value is written once, not twice (builder's call on the mechanism, §10).

### 7.2 How one module per view is built

| | Approach | For | Against |
|---|---|---|---|
| A | **Hide the other modules with `data-fx-off`**, as learning mode does | All 66 modules stay in the page, so the search index, the Decoder's "Used in" lines and every anchor keep working; the scrollspy and back navigation already skip hidden modules | Needs clear rules for sharing the attribute with focus mode (§7.3) |
| B | Keep each module in a `<template>` and insert it when opened | Fastest first paint | Breaks the search index and every script that reads the whole page; a large change |
| C | Leave the page long and only add a "Next module" card | Trivial | Does not meet the owner's decision: the next module is still below |

**Pick: A.** Hidden modules cost no layout, so jumps settle faster than today.

### 7.3 The module view: rules

The module view is the default state of the page. It uses a new value, `data-fx-off="m"`, on every `#main > .mod-section` except the one shown.

**Which module is shown**

| The URL or action | Module shown | Scroll |
|---|---|---|
| No hash, or an unknown hash | Home (`m-readme`) | top |
| `#mNN` | that module | its top |
| `#mNN-section`, or any id inside `#main` | the module that contains it | that element |
| Legacy `#modN` | mapped to the stable id first, as today | as above |
| `#read.TOPIC.ANCHOR…` | focus mode owns the page (below) | as today |
| `#map…`, `#drill.…`, `#lab.…` | the overlay opens; the module underneath does not change | unchanged |

**Rules**

1. **One switch point.** The module is chosen inside the jump path (`__handbookJump`) and in the `hashchange` and `popstate` handling, so the sidebar, search results, cross-references, Decoder chips, map links and debrief links all switch the view without each needing its own code. A target inside a hidden module shows that module first, then scrolls.
2. **Sidebar.** Clicking a module shows it from the top and **pushes a history entry with the hash `#mNN`** (a change from today), so Back returns to the previous module and a reload stays put. Sub-links work as native anchors, as today. The sidebar still lists every module; the open module is the active one.
3. **Search.** The index still covers the whole book. Choosing a result switches to its module and scrolls to the hit, with the Back pill as today. When the hit has no id of its own, the pushed URL names the nearest heading id above it in that module, so a reload lands in the right module (builder's call on the exact lookup).
4. **Cross-references to another module** switch the view to that module at the target. Back returns to the module and scroll position the reader left (`backnav_site.py` already stores the nearest heading and offset). On `popstate` the view must switch before the scroll is restored.
5. **Next module** is the next `.mod-section` in page order, which is `MODULES` order (handbook order), generated modules included. The card reads "Next module: NAME ›" with a "Back to top" control. Opening it pushes a history entry, shows the next module from its top and moves keyboard focus to its `h1`. The last module (Cheat Sheet) shows "End of the handbook" and a link to Home instead. A small "‹ Previous: NAME" link on the same card stays (proposed by Claude; controller's call).
6. **Focus mode and learning mode take precedence.** While `#read.…` is active, the module view removes its own hiding and its end card, and `focus_site.py` behaves exactly as today (section-only view, locks in learning mode, its own end card and bar). When focus ends ("Leave learning mode", a sidebar click, a search result, a cross-reference out), the page returns to the module view of the module the reader ends up in, not to the whole book. The two never hide the same element under different owners: each removes only what it set.
7. **Locks** exist only in learning mode. The module view never locks anything.
8. **Scrollspy and Back pill** need no new rule: both already skip `[data-fx-off]`. The spy's "current module" is the shown module.
9. **Overlays** (map, drill room, lab room) are unchanged. Closing one returns to the module that was shown.
10. **Without JavaScript** the page shows the whole book, as today. Nothing is hidden by CSS alone.
11. **First paint (builder's call on the mechanism):** on load the reader should not see the whole book flash before the view applies; for example a head script sets a root class that hides all modules until the view script marks one. `artifact.html` has no `<head>`, so how (and whether) this is done there is the builder's call.
12. **Print (owner's decision, 14 December):** only the open module prints (§8.7).
13. **Safe without history (controller's call).** Where `history.pushState`, `replaceState` or setting the hash fails or is unavailable (inside the claude.ai frame, or on `file://`), the view still switches and nothing throws: every such call is guarded, as the existing scripts do. Back and reload may then not restore the module; that is accepted.

Where the script lives (a new small `*_site.py` in the style of `backnav_site.py`, or inside `focus_site.py`) is the builder's call; it exposes a test hook (for example `window.__view`) like the other scripts.

## 8. The design

### 8.1 Module page layout, top to bottom

1. **Breadcrumb:** "Command reference › Storage & Disk". The group name is text, not a link (a group has no page). Proposed by Claude.
2. **Header:** icon tile, group name as a kicker, the module title (`h1`), and count chips (sections, commands decoded, read time: the same facts `module_hero` shows today, with icons from the sprite).
3. **"Jump in by symptom"** (up to 11 modules): phrases from the module's `Typical symptoms:` line become a row of chips. Clicking a chip puts its text in the handbook search box and runs the search, with focus in the box. Proposed by Claude. The search is an exact-phrase substring match, so the build filters the chips (controller's call):
   - a chip is kept only if its phrase appears somewhere in the book besides the module's own `Typical symptoms` sentence, and has at most 40 hits; the rest are dropped;
   - if fewer than 2 chips survive for a module, the module shows the symptoms sentence as plain text and no chips;
   - the original sentence stays in the page text for search and print; the Markdown and the search index text are not changed. How the line is split into phrases is the builder's call.
4. **"How it works" figure slot:** an empty, zero-height placeholder after the header, filled only when a figure exists for the module. No figure ships in this refresh. Owner's decision (Anatomy, use part).
5. **Sections:** each top-level `##` section is a card (as today, `div.subm`) with a coloured rail on its left edge and, in the groups listed below, a numbered badge (01, 02, …) before its title.
6. **Existing strips** (source notice, map banner, "Prove it") keep their places.
7. **End card:** "Next module: NAME ›", "‹ Previous: NAME" and "Back to top".

**Which sections get what (controller's call).** A rule the build can test:

| Part | Applies to |
|---|---|
| Shared header (breadcrumb, icon tile, chips), progress rail, end card | all 66 module sections |
| Numbered section badges | modules in the groups Command reference, Real incidents & playbooks, Real-world problems & OSS toolbox, and Learn: fresher → senior |
| No badges (opt-out) | Home, the Command Decoder and every other "Start here" module, the interview pages, labs and drills; their interiors stay as today (§3) |

The opt-in is by sidebar group, stored as data next to `GROUP_TONES`, and reaches the page as one attribute or class on the section; a module in the fallback group "More" gets no badges.

### 8.2 Colour: base tokens

All values below meet 4.5:1 for the pairs they are used in (ratios in brackets were computed for this document; the build re-checks them, §11.2).

| Token | Glow (dark) | Bright (light) |
|---|---|---|
| Page `--bg` | `#070b18` | `#f6f7fb` |
| Card `--bg2` | `#0e1428` | `#ffffff` |
| Raised / hover `--bg3` | `#151d38` | `#eef1f8` |
| Text `--fg` | `#e6ecff` (15.5 on card) | `#1b2233` (15.9 on card) |
| Dim text `--fg-dim` | `#9fb0d8` (8.4 on card) | `#5b6478` (5.9 on card, 5.3 on raised) |
| Border `--border` | `#23305a` | `#e6e9f2` |
| Link / accent `--accent` | `#7db4ff` (8.6 on card) | `#0b5fc0` (6.2 on card) |
| Command block | background `#050814`, text `#d8e1ff`, border `#1c2647` | background `#10172a`, text `#e6ecff` |
| Sample output block | background `#050814`, text `#9fb0d8` (9.2), **dashed** border `#2a3766` | background `#eef1f8`, text `#334155` (9.2), solid border `#e6e9f2` |
| Small label ("Sample output") | `#8b9bc8` (6.6) | `#5b6478` (5.9) |
| Works-everywhere callout | teal tint, text `#c4f5ec`, border `rgba(45,212,191,.45)` | background `#e6fffa`, text `#134e4a` (9.1), left border `#0d9488` |
| Card shadow | none; glow comes from the module colour | `0 8px 24px -16px rgba(30,40,80,.35)` |
| Next-module card | gradient `#13204a` → `#1c1440`, border `#3b4fa0`, label `#8fb4ff` (7.6), name `#e6ecff` | background `#1b2233`, label `#ffd08a` (11.1), name `#ffffff` |

Code stays calm in both looks: no module colour inside command or output blocks. The existing terminal colours for comments, prompts and notes (`--term-*`) are kept and re-checked against the new backgrounds.

### 8.3 Colour: the module palette

Eight colours plus a neutral. Each has four values:

| Name | Glow ink (text on dark) | Glow gradient (tile, badge; ink `#0b1022`) | Bright band (white text) | Bright ink (text on white) |
|---|---|---|---|---|
| amber | `#ffb45e` | `#ffb347` → `#ff7a18` | `#c2410c` → `#9a3412` | `#9a3412` |
| blue | `#7db4ff` | `#6fb1ff` → `#3b82f6` | `#1d5fd1` → `#1e40af` | `#1d4ed8` |
| violet | `#c0a5ff` | `#d0b8ff` → `#9d74fb` | `#6d3fd6` → `#5b21b6` | `#6d28d9` |
| teal | `#4fd8c4` | `#5eead4` → `#14b8a6` | `#0f766e` → `#115e59` | `#0f6b63` |
| rose | `#ff8fa3` | `#ff9fb0` → `#f43f5e` | `#be123c` → `#9f1239` | `#be123c` |
| green | `#7ddf8f` | `#86efac` → `#22c55e` | `#15803d` → `#166534` | `#166534` |
| cyan | `#67d4f8` | `#7dd3fc` → `#0ea5e9` | `#0369a1` → `#075985` | `#075985` |
| pink | `#f59be0` | `#f5a8e6` → `#d946ef` | `#a21caf` → `#86198f` | `#a21caf` |
| slate (neutral) | `#b4c0dc` | `#cbd5e1` → `#94a3b8` | `#475569` → `#334155` | `#475569` |

Lowest ratios: Glow ink on the card 8.4 (rose); dark ink on a gradient's darker end 5.1 (blue, rose); white on a band's lighter end 5.0 (green); Bright ink on the raised background 5.6 (rose, pink).

**Assignment (proposed by Claude; stands, controller's call; the owner sees it here).** Storage amber, Network blue and DNS violet are the owner's examples; the rest follow the rule that neighbours in the sidebar never share a colour.

| Module | Colour | Module | Colour |
|---|---|---|---|
| 01 Storage & Disk | amber | 11 Packages | amber |
| 02 Network | blue | 12 Time & NTP | cyan |
| 03 CPU & Performance | rose | 13 Kernel & Hardware | pink |
| 04 Memory | pink | 14 Docker & Containers | blue |
| 05 Processes | green | 15 Kubernetes | violet |
| 06 Logs & Journal | cyan | 16 AWS | amber |
| 07 Services & systemd | teal | 17 Windows | cyan |
| 08 DNS | violet | 20 macOS | pink |
| 09 SSH & Remote Access | green | 18 Web, HTTP & TLS | teal |
| 10 Users & Permissions | rose | 19 Cheat Sheet | green |

Other groups keep one colour each, as `GROUP_TONES` has them today: Start here blue, Interview practice violet, Labs teal, Real incidents & playbooks amber, Real-world problems & OSS toolbox rose, Learn teal, Command reference (the group label itself) cyan, "More" slate. The existing tone names `sky` and `slate` map to cyan and slate.

The module colour is data on the module (a fifth field in `MODULES`, or a small table next to `GROUP_TONES`: builder's call) and reaches the page through the existing `data-tone` attribute on the section and its sidebar row.

### 8.4 The two looks

**Glow (dark theme). Owner's decision.**
- Deep navy page; cards one step lighter.
- Header: a dark gradient card (`#141a33` → `#0b1022`) with a soft radial wash of the module colour from its top-left corner, a border in the module colour at about 45% opacity, and a coloured glow below it (a blurred shadow, not an animation).
- Icon tile: the module's gradient with dark ink and a soft glow.
- Title: white fading to the module's Glow ink. The fallback colour, when gradient text is unsupported, is `--fg`.
- Chips: translucent white on the header, text `#c9d4f5`. Symptom chips: module-colour tint, border and light text.
- Section badge: the module gradient with dark ink. Rail: the module gradient with a glow.

**Bright (light theme). Owner's decision.**
- Light grey page; white cards with a soft shadow.
- Header: a bold gradient band in the module colour (the "Bright band" pair) with white text.
- Icon tile: near-white with the icon in the module's Bright ink.
- Chips on the band: near-white background with the module's Bright ink. This differs from the mockup, whose translucent white chips with white text fall below 4.5:1 (builder's call, settled here).
- Symptom chips: on the page below the band, tinted background with the module's Bright ink and a matching border.
- Section badge: dark (`#1b2233`) with white numerals. Rail: the module's band gradient.
- Code blocks stay dark; sample output is a light block; the Next-module card is dark.

The mockup's amber band (`#d9480f` → `#c2255c` → `#862e9c`) gives white text only about 3.9:1 at its light end, so the band pairs in §8.3 are darker. The builder may add a third stop to a band provided every stop keeps white text at 4.5:1 or better.

### 8.5 Components

- **Icons (proposed by Claude; adapted from Lucide, owner's decision 14 December).** The drawings are adapted from Lucide (ISC licence). The repo records this in a third-party note (for example `THIRD_PARTY.md`: the file name is the builder's call) naming Lucide, its ISC licence text and the list of icons used. Nothing is fetched at build or read time: the paths are copied into the build's own source. One hidden inline SVG sprite at the top of `<body>`: one `<symbol>` per icon, `viewBox="0 0 24 24"`, no fill, `stroke="currentColor"`, stroke width 2, round caps and joins. Used as `<svg class="ic" aria-hidden="true"><use href="#i-NAME"/></svg>`. The sprite holds one icon per module (66 today; modules of one kind may share an icon if the builder needs the bytes) and about 10 interface icons (sections, commands, time, next, top, search, map, lock, external link, home). Every icon sits next to a text label or carries an accessible name.
  - In scope: the sidebar module rows and the map entry, module headers and their chips, the home launchpad cards, the Next-module card, the favicon (drawn as paths, not an emoji in `<text>`), and wherever the labs, drills, interview pages and the map show a *module's* icon.
  - Out of scope: emoji inside module Markdown, the callout markers (`⚠️ ✅ 💡`: the build recognises callouts by them), and the interface emoji inside the map toolbar, focus bar, labs and drills. Replacing those later is cheap once the sprite exists.
- **Section badge.** Only in the four groups listed in §8.1. A CSS counter on `.mod-section` numbers each `.subm > h2` as two digits. The number is decoration: it is not part of the heading text, the id, the sidebar label or the search index. Sections hidden by the on-premise/cloud switch keep their numbers, so numbering does not shift when the switch changes (builder's call if that proves confusing in review).
- **Progress rail.** Each section card has a thin rail on its left edge. The rail of the section being read (the scrollspy's current heading) shows in the module colour; the others are dim. One class moves when the current section changes.
- **Sample output apart from commands (controller's call).** No new classifier: the styles follow the labels `site_ui.py` already puts on blocks (`data-lang`).
  - Blocks it labels as output (`data-lang` "output", which is what a `text` fence gets) take the sample-output style from §8.2, and the visible label reads "Sample output" where it reads "output" today.
  - Blocks it labels as terminal transcripts keep the transcript treatment (prompt lines marked), in the command-block colours.
  - Blocks with no such label (decision trees, diagrams, step lists in unlabelled fences) keep today's plain code style.
  - The copy button and the copied text do not change.
- **End card.** One element after the shown module, built by the view script: label, module name, "Back to top". It is a `nav` with an accessible name; both controls are real buttons or links.
- **Home page.** Home is a module and follows the same rules. Its launchpad cards use sprite icons and the tone of the group each links to; the card lift from §8.6 applies.
- **Sidebar.** Layout unchanged. Group labels and module rows take the new tokens; each command-reference row shows its own module colour.

### 8.6 Motion

Proposed by Claude. All of it is decoration.

- Cards (launchpad, section cards, Next-module card) lift 2px with a slightly stronger shadow or glow on hover and on keyboard focus. Duration about 150 ms.
- Sections fade and rise in once, the first time they scroll into view (the page already does this with `.js-anim .subm`). A section is never invisible when motion is off, when JavaScript fails, or in print.
- The rail colour and the theme switch transition in about 200 ms.
- Nothing new loops, pulses or moves by itself. The glow is static. **Owner's decision (14 December):** the three loops the site already has stay (the slow background drift, the top-bar beam and the map banner's spinning tower); they are the only loops allowed, and all three stop under `prefers-reduced-motion: reduce`.
- Under `prefers-reduced-motion: reduce` every transition and animation above is off and content appears in its final state. This extends the existing reduced-motion block in `site_ui.py`.

### 8.7 Accessibility, print, phone

**Accessibility**
- Every text and background pair at 4.5:1 or better in both themes, including text on gradients (checked at both ends), chips, badges, the end card and the code tokens. Interface boundaries and focus rings at 3:1 or better.
- Colour never carries meaning alone: sections have numbers and titles, modules have names and icons.
- Keyboard: every new control (symptom chips, Next module, Back to top) is reachable with Tab, has a visible 2px focus ring, and works with Enter (and Space for buttons). After a module switch, focus goes to the new module's `h1`, so screen readers announce it and Tab continues from the top.
- The `h1` gradient text must stay readable in forced-colours (Windows high contrast) mode: fall back to plain text colour there.
- Touch targets at least 44px high on phones.

**Print**
- **Owner's decision (14 December):** only the open module prints, on white, black text, no glow, bands or shadows; module colour reduced to a thin rule under the title. The sidebar, top bar, end card, symptom chips and rail do not print; the symptom sentence prints as text. Commands and output print with a visible border and the dashed border for output, so they still read apart.
- The PROTECT card's own print button keeps working as today.

**Phone (the existing 900px drawer breakpoint)**
- The header stacks: tile above the title on narrow screens; chips wrap.
- The rail moves inside the card edge so nothing overflows; no horizontal page scroll at 360px wide.
- Hover effects do not apply; nothing depends on hover.
- The end card's two controls stack and span the width.

### 8.8 Other pages

Proposed by Claude: the 3D map, labs, drills, interview pages and the Command Decoder keep their layouts. They change only through the shared tokens (new backgrounds, text, borders, accent) and the sprite icons where they show a module's icon. The five files with colour literals (§5) have those literals pointed at tokens where they are theme colours; literals that are data (map track colours drawn on the canvas, the terminal palette) may stay, provided each is checked in both looks.

## 9. Theme mechanics

- The toggle, the `localStorage` key `theme` and the `data-theme` attribute do not change. Dark shows Glow; light shows Bright.
- With no stored choice the page follows the operating system, as today (controller's call).
- Token names stay as they are, so the files that already use `var(--…)` need no edit. New tokens are added only where no existing token fits (for example the four per-module values, the output block, the end card).

## 10. Left to the builder

- Where the module-view script lives, its hook name, and the first-paint mechanism (§7.3).
- How to write each dark value once (for example a build-time helper that emits both dark selectors from one table).
- Where the per-module colour is stored (§8.3).
- Which Lucide icon each module and interface control uses, how far each is adapted, which modules share an icon if bytes are short, and the name of the third-party note.
- How a `Typical symptoms:` line is split into phrases (the keep-or-drop rule itself is fixed in §8.1).
- First-paint handling in `artifact.html`, which has no `<head>`.
- The nearest-heading lookup for a search hit without an id.
- Exact spacing, radii, shadow and glow strengths, provided §4 and §8.7 hold.
- Updating existing tests that pin current markup (for example `test_every_module_has_a_hero_and_a_tone`, the hero read-time check in `test_drills.py`, the `nav-group` tone in `test_labs_platform.py`).

Not left to the builder: anything in §2, §4 and §7.3, the tables and rules in §8.1, the token values in §8.2 and §8.3 (a value may change only to fix a measured contrast failure, and the change is recorded), and the size cap.

## 11. Verification

### 11.1 The existing gate

`docker build --target handbook-build .` passes: 66 modules, no warnings, every existing test green (531 at the last gate), `index.html` under 15,950,000 bytes.

### 11.2 New build checks (pure tests, in the style of the existing ones)

The checks run on `index.html` and on `artifact.html`, with two exceptions (controller's call): the 15,680,000-byte page cap is for `index.html` only (the size of `artifact.html` is reported), and any check of a head or first-paint script is for `index.html` only.

1. **Size:** `index.html` at or under 15,680,000 bytes; the refresh's CSS, sprite and view script each within a stated byte budget, like the focus and backnav budgets.
2. **Contrast:** a test computes the WCAG ratio for every pair listed in §8.2 and §8.3 from the token tables the build uses (both ends of every gradient) and fails below 4.5.
3. **One token source:** each theme token is defined once per theme; no colour literal outside the token tables in the files this refresh touches, except an allow-list with a reason for each entry.
4. **Icons:** every module's icon name exists in the sprite; every `<use href>` in the page resolves; no emoji remains in the sidebar rows, module headers or launchpad cards; the page makes no network request for an icon (no `http` in the sprite); the third-party note exists, carries the ISC licence text and lists every Lucide icon the sprite uses.
5. **Module view, static:** the page carries the view CSS and script once; the script passes `node --check`; `[data-fx-off]` still hides; the script names the three owners `f`, `l`, `m`; every history and hash call in it is guarded, so a failing call cannot stop the view from switching.
6. **Module view, behaviour:** a `node` test of the view's pure logic (which module an id belongs to, what comes next; the map core is already unit-tested with `node` this way) or, if the builder adds one inside the Docker gate, a headless browser, checks for every module: opening it leaves exactly one `.mod-section` without `data-fx-off`; "Next module" follows `MODULES` order; the last module offers Home.
7. **Deep links:** for a sample of ids from each module (its `#mNN` and one section anchor) the view resolves the containing module; legacy `#modN` still maps; `#read.…`, `#map`, `#drill.`, `#lab.` hashes are left to their owners.
8. **Anchors unchanged:** the set of ids inside `#main` is identical before and after the refresh (compared against the last committed `index.html`).
9. **Symptom chips:** only modules with a `Typical symptoms:` line can have chips; every chip's phrase is found in the book outside its own symptoms sentence and has at most 40 hits, counted the way the search matches; no module shows fewer than 2 chips; the original sentence is still in the page text of all 11 modules.
10. **Motion:** every `transition` and `animation` the refresh adds is switched off inside a `prefers-reduced-motion: reduce` block.
11. **Print:** the print block hides the end card, chips and rail, and does not un-hide `[data-fx-off]`.
12. **Badges:** the badge marker is on every module section of the four groups in §8.1 and on no other section; every one of the 66 sections has the shared header.

### 11.3 By hand, in a browser, both themes

Fable 5.2 reviews the built page, at desktop width and at 360px:
- Home, module 01 (symptom chips, callout), module 08, a playbook, a Learn module, the Command Decoder, an interview page, labs, drills, the 3D map.
- Sidebar click, search result, cross-reference to another module, Decoder chip, Next module, Back after each, reload after each.
- A map topic's study link (focus mode), "Show whole module" (locks), "Leave learning mode" (lands in the module view), Back to the map.
- Keyboard only: Tab through a module header, chips, a section, the end card.
- `artifact.html` opened inside a frame (or the published artifact, when the owner asks for a publish): module switching works where history calls are refused, and nothing is logged as an error.
- Reduced motion on; print preview of one module; forced colours on Windows if a machine is available, otherwise recorded as not checked.

### 11.4 Converge check (adopted from Spec Kit)

Before the work is called done, the reviewer walks this document section by section against the built site and writes a short table: each goal (§2), each anti-goal (§4), each rule in §7.3 and each component in §8, with "met", "gap" or "changed, with reason". Gaps are fixed or put to the owner as questions with a recommended option. The table is kept with the plan's records. The refresh is done when the table has no open gap.

## 12. Follow-on projects (not designed here)

1. **Pilot "How it works" figure with Anatomy** (`github.com/wheresryan22/anatomy`, an agent skill that makes interactive isometric SVG figures): one figure, a DNS lookup travelling resolver → root → TLD → authoritative, placed in module 08's figure slot. Its bytes are measured before any more are made. Installing Anatomy is third-party code and needs the owner's OK first. Any effect that needs WebGL cannot be relied on offline, so the figure must work as plain SVG.
2. **Handbook pages that teach Spec Kit and Anatomy to readers** (`github.com/github/spec-kit`: constitution, specify, plan, tasks, implement, converge). Owner's decision: the handbook teaches both, as well as using them.
3. **Content batches 2 to 8** of the availability content pass (already designed and planned).
4. **Troubleshooting paths**, then the **visual walkthrough pilot** for playbook 25, both built in this look.
5. Replacing the remaining interface emoji (map toolbar, focus bar, labs, drills) with sprite icons.
