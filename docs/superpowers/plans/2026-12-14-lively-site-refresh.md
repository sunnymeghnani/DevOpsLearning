# Lively Site Refresh Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Opening a module shows only that module, in two new looks (Glow for dark, Bright for light), with one colour per command-reference module, one built-in line-icon set, a richer module header and a "Next module" card, all inside a 90,000-byte cap.

**Architecture:**
- **Module view:** a new `site_view.py` (in the style of `backnav_site.py`) hides every other module with `data-fx-off="m"`. It joins the page at one point in the jump path (`jumpTo` in `build_site.py`) and at two points in `focus_site.py` (focus on, focus off). Its decisions are a DOM-free core that `node` tests.
- **Looks:** a new `site_theme.py` is the one table of theme tokens and the module palette; it emits the light block once and the dark block for both dark selectors. Components in `site_ui.py` read tokens only.
- **Icons:** a new `site_icons.py` holds Lucide path data copied into the repo, builds one hidden SVG sprite and the favicon; `THIRD_PARTY.md` carries the licence.

**Tech Stack:** Python 3 standard library and `unittest`; `markdown==3.5.2` and `node` inside Docker only; CSS and inline SVG; no new build tool.

**Spec:** `docs/superpowers/specs/2026-12-14-lively-site-refresh-design.md` (approved by the owner on 14 December 2026). Checked against `docs/constitution.md`. Executors read both. The picked mockup is `.superpowers/brainstorm/2487408-1797230994/content/lively-direction.html`, options A and B.

## Global Constraints

- **Who does what (constitution 12):** Opus 5.5 implements each task. A separate Fable 5.2 agent reviews each task. Task 10 holds the whole-branch review and the converge check (spec §11.4).
- **Git:** work on local `main`; commit after each task; **never push**. A commit message ends with the `Co-Authored-By` line of the model that made the commit.
- **Gate (run after every task):** `docker build --progress=plain --target handbook-build .` must pass: 66 modules, no warnings, every test green. The host has no Python `markdown` library, so tests that read the built page or import `build_site` run only in Docker. Pure tests may run on the host by name; each task lists them.
- **Export:** `docker build --target export --output type=local,dest=. .` refreshes `index.html` and `artifact.html`. Run it only in Tasks 2 and 10.
- **Docker hygiene:** never prune, never touch other containers or images; remove only an image this build made.
- **Size:** `index.html` is 15,590,115 bytes today. After every task it is **at or under 15,680,000 bytes** (this refresh's cap, 90,000 bytes) and under 15,950,000. Budgets: view CSS + scripts 9,000 bytes; icon sprite 30,000 bytes; `UI_CSS` + theme token CSS 40,000 bytes. `artifact.html` size is reported, not capped here.
- **Both pages:** every change applies to `index.html` and `artifact.html`. Tests loop over both, except the page cap and the head-script checks (`index.html` only).
- **Not changed:** any module's Markdown, any heading id or anchor, the search index text, what "copy" puts on the clipboard, focus mode's rules (beyond the two joins in Task 1), the layouts of the map, labs, drills and interview pages. **No new `id` inside `#main`.**
- **Offline:** nothing is fetched at build or read time. No fonts, images, scripts or icon files from the network. No `http` in the sprite.
- **Third-party (constitution 15):** Lucide `1.91.0` (tag `1.91.0` of `github.com/lucide-icons/lucide`), ISC licence. The implementer may fetch Lucide files only from that repository at that tag, only in Task 5, and only to copy path data and the `LICENSE` text into the repo.
- **Colour values:** the tables in spec §8.2 and §8.3 are fixed. A value may change only to fix a measured contrast failure, and the change is recorded in `site_theme.py` and in the task report.
- **Contrast and motion (constitution 7):** text at 4.5:1 or better in both themes; focus rings and boundaries at 3:1; every transition and animation off under `prefers-reduced-motion: reduce`; nothing invisible when JavaScript fails.
- **Phone rules go only inside the existing `@media (max-width: 900px)` breakpoint.** `tests/test_page_slim.py::DesktopOnlyPage` forbids narrower media queries and `hover:none`; it is not edited.
- **Theme mechanics:** the toggle, the `localStorage` key `theme` and `data-theme` do not change. Existing token names stay.
- **Repo hygiene (constitution 8):** no personal names, home paths or host names in any committed file; licence notices of approved third-party code are kept verbatim (controller's ruling, 14 December).
- **Ledger:** the controller keeps `.superpowers/sdd/2026-12-14-lively-site-refresh/` (git-ignored): `progress.md`, gate logs, task reports and the converge table.

## Decisions the design left to the plan (§10)

| Question | Decision | Reason |
|---|---|---|
| Where the view script lives; hook name | New `site_view.py`; hook `window.__view` | `focus_site.py` is at 19,619 of its 22,000 bytes. The view has its own budget and tests. |
| First paint | A script right after the theme script adds root class `vw-boot` (only Home shows) and, for a deep link, `vw-deep` (no module shows) until the view script runs; a `load` listener removes both as a failsafe | Set by script, so without JavaScript nothing is hidden. |
| First paint in `artifact.html` | The same script: the theme script sits in the shared template, before the content, in both pages | No second mechanism. |
| Writing dark values once | `site_theme.TOKENS` holds `(bright, glow)` per token; `tokens_css()` emits the three blocks | One table, three selectors. |
| Where the module colour is stored | `MODULE_TONES` (file → colour) in `site_ui.py`, next to `GROUP_TONES` | `tests/test_drills.py` and `tests/test_hints.py` unpack `MODULES` rows as four fields. |
| Where the icon name is stored | The third field of each `MODULES` row becomes a Lucide name | It already is "the module's icon"; two tests that pin a row are updated. |
| Third-party note | `THIRD_PARTY.md` at the repository root | Inside the Docker build context, so a test reads it. |
| Splitting a symptoms line | Split on commas outside double quotes; strip the quotes, the final full stop and extra spaces | All 11 lines are comma lists; quoted error texts contain no comma. |
| Counting a chip's hits | `site_ui.search_texts()` lists the page's indexed texts the way `buildIndex` does; a hit is one indexed text containing the phrase | "Counted the way the search matches." |
| Search hit without an id | `__view.anchorFor(el)`: the nearest `h2[id]`/`h3[id]` before it in its module, else the module id | Spec §7.3 rule 3. |
| Sidebar click and "Next module" history | The view pushes its own guarded entry (`#mNN`) and hides the Back pill; no saved scroll spot | Rule 2 asks for the module on Back, not the scroll position. Cross-references keep `backnav_site.py`'s exact restore. |
| A hash that is in no module, after load | The shown module does not change | `#main` (the skip link) must not send the reader Home. On load it shows Home, as the spec's table says. |
| "Sample output" label | CSS only: `pre[data-lang="output"]::before { content: "Sample output" }` | No HTML bytes on 446 blocks; `data-lang` stays the hook. |
| Symptoms sentence when chips show | The sentence stays in the page and prints as text. It is visually clipped (not `display: none`) only under the root class `sym-on`, which the chip script sets | A search hit on it must still have somewhere to land; without JavaScript the chips do nothing, so the sentence must show. |
| Unused interface icons | The sprite holds only icons the page uses; "lock" is module 18's icon; no "external link" symbol | About 0.7 KB saved; recorded in the converge table. |
| Existing loops (`ambient`, `beam`, `mt-spin`) | Kept; `tile-float` and the hero tilt go with the old header | Met: owner's decision (14 December), spec §8.6. They are the only loops allowed and are already off under reduced motion. |

## Measured on 14 December (read-only)

- `index.html` at `HEAD` (`355e066`): 66 `.mod-section`, 835 `div.subm` cards, 5,356 distinct ids inside `#main`.
- Code blocks: 446 `data-lang="output"`, 331 `data-lang="terminal"`, 2,373 unlabelled.
- Bytes: focus CSS + script 19,619 (budget 22,000); backnav 6,317 (budget 6,500, so `backnav_site.py` is not edited); `UI_CSS` 19,418; `UI_SCRIPT` 5,544.
- `UI_SCRIPT`'s reading-progress bar measures every module, hidden or not. It must skip `[data-fx-off]` (Task 1).
- `index.html` is tracked in git but is not in the Docker build context (`.dockerignore`), so "compared against the last committed `index.html`" needs a checked-in fixture (Task 1).
- Only `nav_module` (`build_site.py`) and `module_hero` (`site_ui.py`) read a module's icon; `HOME_LINKS` repeats nine. The labs, drills, interview pages and the map do not draw one.
- All 75 Lucide names used below answer at tag `1.91.0`. Its `LICENSE` holds the ISC text and an MIT notice for the parts that come from Feather; the note copies the whole file.

## Review Focus

1. **A hash that names nothing in a module, after load** (`#main` from the skip link, a stale id, `#read.` with an unknown topic): the shown module stays; the page is never blank and never the whole book. Tested in Task 1 (`test_pick`).
2. **A Back pill or history entry that points into a module no longer shown** (sidebar click or "Next module" after a cross-reference): the view hides the pill when it pushes; Back shows the module that entry names before any scroll is restored. Tested in Tasks 1 and 2.
3. **New markup leaking into the search or the clipboard** (breadcrumb, chips, labels, badges): the indexed text of the page and the text of every code block are the same as before. Tested in Task 1 (`test_search_text_unchanged`), which every later task must keep green.
4. **A module the layout does not expect:** one with no `##` cards, a numbered file not in `MODULES` (group "More": icon, colour, no badge), and a section locked in learning mode (later numbers must not shift). Tested in Tasks 5 and 6.
5. **A symptom phrase with quotes, a slash or an apostrophe** (`"No space left on device"`, `4xx/5xx errors`, `app can't write files`): the chip shows the phrase as the page text has it and searching for it finds a hit. Tested in Task 7.

---

### Task 1: Module view: one module shown

**Implements:** Opus 5.5. **Reviews:** Fable 5.2.

**Files:**
- Create: `site_view.py`, `tests/test_view.py`, `tests/fixtures/main_ids_baseline.txt`, `tests/fixtures/search_text_baseline.txt`
- Modify: `build_site.py` (import; `__VIEW_BOOT__` in the theme script block of `TEMPLATE`; `VIEW_CSS` and `VIEW_SCRIPT` in `render_page`; first line of `jumpTo`; `window.__handbookLegacy`), `focus_site.py` (`apply`, `exit`), `site_ui.py` (new `search_texts`; reading-progress in `UI_SCRIPT`), `tests/test_site_ui.py`

**Interfaces:**
- Produces, Python: `site_view.VIEW_CORE_JS`, `VIEW_BOOT_JS`, `VIEW_CSS`, `VIEW_SCRIPT` (strings, compacted like `backnav_site.py`); `site_ui.search_texts(html: str) -> list[str]`.
- Produces, core (`window.__viewCore`, and `module.exports` under node):
  - `parse(hash: string, legacy: object) -> {kind: "home"|"id"|"read"|"overlay", id: string}`. Empty or undecodable hash: `home`. `#read.…`: `read`. `#map`, `#map.x`, `#map/x`, `#drill.x`, `#lab.x`: `overlay`. `#modN` with `legacy[N]`: `id` with the stable id. Anything else: `id`.
  - `pick(p, owner: string|null, initial: boolean, current: string|null, home: string) -> string|null`: the module to show, or `null` for "leave the page as it is". `home` → `home`. `id` → `owner`, else `home` when `initial`, else `null`. `read` and `overlay` → `home` when `initial`, else `null`.
  - `hidden(order: string[], shown: string) -> string[]`; `next(order, id) -> string|null`; `prev(order, id) -> string|null`.
  - `push(h: History, url: string) -> boolean`: `h.pushState({}, "", url)` inside `try`; `false` when it throws or `h` has no `pushState`.
- Produces, page (`window.__view`): `reveal(el: Element | null): void` (shows the module that contains `el`; no scroll, no history; no-op while suspended; returns at once when `el` is missing or outside `#main`, because `jumpTo` calls it before its own `if (!el) return;`), `suspend(): void`, `resume(fallbackId?: string): void`, `shown(): string|null`, `core`.
- Consumes: `window.__handbookJump`, `history.state.bnA` / `bnY` (set by `backnav_site.py`), the `handbook-layout` event.

- [ ] **Step 1: Write the two baselines from the committed page (host)**

```bash
git show HEAD:index.html > /tmp/base-index.html
python3 - <<'PY'
import re
t = open("/tmp/base-index.html", encoding="utf-8").read()
m = t[t.index('<main id="main"'):t.index("</main>")]
open("tests/fixtures/main_ids_baseline.txt", "w", encoding="utf-8").write(
    "\n".join(sorted(set(re.findall(r'\sid="([^"]+)"', m)))) + "\n")
PY
wc -l tests/fixtures/main_ids_baseline.txt
```

Expected: `5356`. The search-text baseline is written in Step 4, once `search_texts` exists, from the same `/tmp/base-index.html`.

- [ ] **Step 2: Write the failing core tests** in `tests/test_view.py`, class `Core` (the file imports `site_view` at the top and nothing that needs `markdown`: `build_site`, `focus_site` and `backnav_site` are imported inside `BuiltPage.setUpClass`, so the host can run `Core`; runs the core in `node` from a temp dir the way `tests/test_avail.py` runs `avail.js`; `skipUnless(shutil.which("node"))`)

```python
def test_parse(self):
    legacy = {"3": "m03"}
    self.assertEqual(self.run_core("parse", "", legacy), {"kind": "home", "id": ""})
    self.assertEqual(self.run_core("parse", "#%E0%A4%A", legacy)["kind"], "home")
    self.assertEqual(self.run_core("parse", "#m08-dig", legacy), {"kind": "id", "id": "m08-dig"})
    self.assertEqual(self.run_core("parse", "#mod3", legacy), {"kind": "id", "id": "m03"})
    self.assertEqual(self.run_core("parse", "#read.dns.m08-dig", legacy)["kind"], "read")
    for h in ("#map", "#map.dns", "#map/dns", "#drill.x", "#lab.x"):
        self.assertEqual(self.run_core("parse", h, legacy)["kind"], "overlay", h)

def test_pick(self):                      # Review Focus 1
    P = lambda kind, id="": {"kind": kind, "id": id}
    pick = lambda *a: self.run_core("pick", *a)
    self.assertEqual(pick(P("id", "m08-dig"), "m08", False, "m01", "m-readme"), "m08")
    self.assertEqual(pick(P("id", "main"), None, False, "m01", "m-readme"), None)      # skip link: stay
    self.assertEqual(pick(P("id", "gone"), None, True, None, "m-readme"), "m-readme")  # on load: Home
    self.assertEqual(pick(P("home"), None, False, "m01", "m-readme"), "m-readme")
    for kind in ("read", "overlay"):
        self.assertEqual(pick(P(kind), None, False, "m01", "m-readme"), None)
        self.assertEqual(pick(P(kind), None, True, None, "m-readme"), "m-readme")

def test_hidden_next_prev(self):
    order = ["a", "b", "c"]
    self.assertEqual(self.run_core("hidden", order, "b"), ["a", "c"])
    self.assertEqual([self.run_core("next", order, x) for x in order], ["b", "c", None])
    self.assertEqual([self.run_core("prev", order, x) for x in order], [None, "a", "b"])

def test_push_never_throws(self):
    # run.js builds the two history objects itself; functions cannot cross the JSON boundary
    self.assertEqual(self.run_core("pushWith", "throws"), False)
    self.assertEqual(self.run_core("pushWith", "missing"), False)
    self.assertEqual(self.run_core("pushWith", "ok"), True)

def test_boot_and_parse_agree_on_overlays(self):
    # VIEW_BOOT_JS repeats parse's overlay rule (it runs in the head, before the core exists): the two must not drift
    rx = re.search(r"!/(\^#\(.*\))/\.test\(h\)", site_view.VIEW_BOOT_JS).group(1)
    for h in ("#m08-dig", "#mod3", "#read.dns.m08-dig", "#map", "#map.dns", "#map/dns", "#mapping", "#drill.x", "#lab.x", "#labs"):
        self.assertEqual(bool(re.search(rx, h)), self.run_core("parse", h, {"3": "m03"})["kind"] == "overlay", h)
```

- [ ] **Step 3: Run on the host:** `python3 -m unittest tests.test_view.Core -v`. Expected: ERROR, `No module named 'site_view'`.

- [ ] **Step 4: Add `search_texts(html: str) -> list[str]` to `site_ui.py` and write the search-text baseline**

It mirrors `buildIndex`/`textOf` in `build_site.py`: with `html.parser`, walk the fragment; for each `h2, h3, summary, p, li, pre, td, th` that is not inside an element whose class list has `no-index`, take its text (`li`: own text without child `p, ul, ol, pre, table, blockquote, div`), collapse whitespace, strip, lower-case; skip empty texts. Then:

```bash
python3 - <<'PY'
import hashlib, sys
sys.path.insert(0, ".")
from site_ui import search_texts
t = open("/tmp/base-index.html", encoding="utf-8").read()
texts = search_texts(t[t.index('<main id="main"'):t.index("</main>")])
open("tests/fixtures/search_text_baseline.txt", "w").write(
    f"{len(texts)} {hashlib.sha256(chr(10).join(texts).encode()).hexdigest()}\n")
PY
```

- [ ] **Step 5: Write the built-page tests** in `tests/test_view.py`, class `BuiltPage` (reads `index.html` and `artifact.html`; Docker)

```python
def test_carried_once_and_in_order(self):
    for name, t in self.pages.items():
        self.assertEqual(t.count(site_view.VIEW_SCRIPT), 1, name)
        self.assertIn(site_view.VIEW_CSS, t, name)
        self.assertIn("[data-fx-off]{display:none !important}", t, name)
        self.assertLess(t.index(site_view.VIEW_SCRIPT), t.index(focus_site.FOCUS_SCRIPT), name)
        self.assertLess(t.index(site_view.VIEW_SCRIPT), t.index(backnav_site.BACKNAV_SCRIPT), name)
        self.assertIn("if (window.__view) window.__view.reveal(el);", t, name)

def test_three_owners(self):
    self.assertIn('"m"', site_view.VIEW_SCRIPT)
    self.assertNotRegex(site_view.VIEW_SCRIPT, r'OFF, "[fl]"\)')
    for owner in ('"f"', '"l"'):
        self.assertIn(owner, focus_site.FOCUS_SCRIPT)
    self.assertIn("W.__view.suspend()", focus_site.FOCUS_SCRIPT)
    self.assertIn("W.__view.resume(a)", focus_site.FOCUS_SCRIPT)

def test_history_and_hash_calls_are_guarded(self):
    js = site_view.VIEW_SCRIPT
    for line in js.splitlines():
        if "pushState(" in line or "replaceState(" in line:
            self.assertRegex(line, r"try \{[^\n]*(push|replace)State\(", line)
    self.assertNotRegex(js, r"location\.hash\s*=[^=]")

def test_first_paint_is_script_set(self):
    idx = self.pages["index.html"]
    head = idx[:idx.index("</head>")]
    self.assertIn(site_view.VIEW_BOOT_JS, head)
    self.assertIn('addEventListener("load"', site_view.VIEW_BOOT_JS)        # failsafe: content never stays hidden
    self.assertNotRegex(idx, r"<html[^>]*class=")                           # no CSS-only hiding

def test_every_module_alone_and_in_handbook_order(self):                  # spec 11.2 #6
    for name, t in self.pages.items():                                     # both pages
        order = re.findall(r'<section class="mod-section" id="([^"]+)"', t)
        self.assertEqual(order, [build_site.section_id(f) for f, *_ in build_site.MODULES], name)
        for i, mid in enumerate(order):
            self.assertEqual(len(self.run_core("hidden", order, mid)), len(order) - 1)
            self.assertEqual(self.run_core("next", order, mid), order[i + 1] if i + 1 < len(order) else None)

def test_deep_links(self):                                                 # spec 11.2 #7
    for name, t in self.pages.items():                                     # both pages
        owner, legacy = owner_map(t), legacy_map(t)   # every id inside #main -> the id of its section; the page's LEGACY table
        for mid in dict.fromkeys(owner.values()):
            first = next((i for i, m in owner.items() if m == mid and i != mid), mid)
            for target in (mid, first):
                p = self.run_core("parse", "#" + target, legacy)
                self.assertEqual(self.run_core("pick", p, owner.get(p["id"]), False, "m-readme", "m-readme"), mid, name)
        self.assertEqual(self.run_core("parse", "#mod1", legacy)["id"], "m01", name)

def test_anchor_ids_unchanged(self):                                       # spec 11.2 #8
    base = set((FIX / "main_ids_baseline.txt").read_text(encoding="utf-8").split("\n")) - {""}
    for name, t in self.pages.items():
        self.assertEqual(main_ids(t), base, name)

def test_search_text_unchanged(self):                                      # Review Focus 3
    for name, t in self.pages.items():                                     # both pages
        texts = search_texts(main_html(t))
        got = f"{len(texts)} {hashlib.sha256(chr(10).join(texts).encode()).hexdigest()}"
        self.assertEqual(got, (FIX / "search_text_baseline.txt").read_text().strip(), name)

def test_budget_and_syntax(self):
    size = len((site_view.VIEW_CSS + site_view.VIEW_SCRIPT + site_view.VIEW_BOOT_JS).encode("utf-8"))
    self.assertLessEqual(size, 9_000)
    self.assertLessEqual(len((focus_site.FOCUS_CSS + focus_site.FOCUS_SCRIPT).encode("utf-8")), 22_000)
    # node --check on VIEW_SCRIPT's body, as tests/test_backnav.py does
```

Add to `tests/test_site_ui.py::BuiltPage`:

```python
def test_refresh_page_cap(self):
    self.assertLessEqual(len(self.html.encode("utf-8")), 15_680_000)

def test_reading_progress_skips_hidden_modules(self):
    from site_ui import UI_SCRIPT
    self.assertIn("data-fx-off", UI_SCRIPT)
```

- [ ] **Step 6: Write `site_view.py`**

`VIEW_BOOT_JS` is exactly:

```js
(function () { var c = document.documentElement.classList, h = location.hash; c.add("vw-boot"); if (h.length > 1 && !/^#(map([./]|$)|drill\.|lab\.)/.test(h)) c.add("vw-deep"); addEventListener("load", function () { c.remove("vw-boot", "vw-deep"); }); })();
```

`VIEW_CSS`: `.vw-boot #main > .mod-section ~ .mod-section, .vw-deep #main > .mod-section { display: none; }` (the hiding itself is `FOCUS_CSS`'s `[data-fx-off]` rule).

`VIEW_SCRIPT` = the core, then the page part:
- `order` = ids of `#main > .mod-section`; `home` = `order[0]`; `OFF = "data-fx-off"`.
- `show(id)`: set `OFF="m"` on every other section that has no `OFF` attribute, remove it from sections where it equals `"m"` and that are now shown, dispatch `handbook-layout`. It only ever removes the value `"m"`.
- `sync(initial)`: return when suspended. `p = core.parse(location.hash, LEGACY)`; target id = `history.state.bnA` when the state has `bnY` and `bnA` is not empty, else `p.id`; `owner` = the section containing that element, if it is inside `#main`. `id = core.pick(p, owner, initial, shown, home)`; when not `null` and different from the shown module, `show(id)`, and if `history.state` has no `bnY` and the target element exists, call `__handbookJump(target)`. Listeners: `hashchange` and `popstate`, both calling `sync(false)`.
- Start: `sync(true)`, then remove `vw-boot` and `vw-deep`; when the hash names an element inside `#main`, jump to it in the next frame.
- `LEGACY` is read from the page: `build_site.py` already has `const LEGACY = __LEGACY_JSON__;`; add `window.__handbookLegacy = LEGACY;` next to it.
- `suspend()` removes every `"m"` mark and sets the flag; `resume(fallbackId)` clears the flag and shows `pick` of the current hash, else the module containing `fallbackId`, else `home`.

- [ ] **Step 7: Join the page**
  - `build_site.py` `jumpTo`: first statement `if (window.__view) window.__view.reveal(el);`. It sits before `jumpTo`'s own `if (!el) return;`, and `jumpTo` is called with `null` (legacy and sidebar lookups), so `reveal` itself returns at once for a missing element.
  - `build_site.py` `TEMPLATE`: a line `__VIEW_BOOT__` inside the script block that applies the saved theme; `render_page` replaces it with `VIEW_BOOT_JS`, adds `VIEW_CSS` to `__SOURCE_CSS__`, and puts `VIEW_SCRIPT` in `__SOURCE_SCRIPT__` directly before `FOCUS_SCRIPT`.
  - `focus_site.py` `apply`: after `if (!x) return false;` add `if (W.__view) W.__view.suspend();`. `exit`: before its final `layout();` add `if (W.__view) W.__view.resume(a);`.
  - `site_ui.py` `UI_SCRIPT`: the reading-progress `measure`/`update` use only sections without `data-fx-off`.

- [ ] **Step 8: Run on the host:** `python3 -m unittest tests.test_view.Core -v`. Expected: PASS (the tests skip where `node` is not installed; the gate has it).

- [ ] **Step 9: Run the gate:** `docker build --progress=plain --target handbook-build .` Expected: build succeeds, `built 66 modules … no warnings`, all tests `OK`.

- [ ] **Step 10: Commit**

```bash
git add site_view.py build_site.py focus_site.py site_ui.py tests/test_view.py tests/test_site_ui.py tests/fixtures/main_ids_baseline.txt tests/fixtures/search_text_baseline.txt
git commit -m "Show one module per view: the view script, its joins and its tests"
```

---

### Task 2: Module view: history, search links and the end card

**Implements:** Opus 5.5. **Reviews:** Fable 5.2 (includes a browser pass on the exported page).

**Files:**
- Modify: `site_view.py`, `build_site.py` (sidebar click in the `navlist` handler; `go` in the search), `tests/test_view.py`
- Refresh: `index.html`

**Interfaces:**
- Consumes: Task 1's `__view`, `core.next`, `core.prev`, `core.push`; `window.__backnav.hide`.
- Produces: `__view.open(id: string): void` (show the module, hide the Back pill, push `#id` with `core.push` unless the hash already is `#id`, jump to the module's top, focus its `h1` with `tabindex="-1"` and `preventScroll`); `__view.anchorFor(el: Element): string` (`el.id`, else the nearest `h2[id]`/`h3[id]` before it in its module, else the module id).
- Produces, markup built by the script, one at a time, directly after the shown section: `<nav class="vw-end no-index" aria-label="Module navigation">` holding `button.vw-next` ("Next module: NAME ›"), `button.vw-prev` ("‹ Previous: NAME", absent on the first module) and `button.vw-top` ("Back to top"). On the last module: `p.vw-last` "End of the handbook" and `button.vw-next` "Home ›". Names come from each section's `data-title`, set with `textContent`.

- [ ] **Step 1: Write the failing tests** in `tests/test_view.py`

```python
def test_end_card_strings_and_single_card(self):
    js = site_view.VIEW_SCRIPT
    for needle in ('"Next module: "', '"‹ Previous: "', '"Back to top"', '"End of the handbook"', '"Home ›"',
                   '"aria-label", "Module navigation"', "vw-end no-index", "textContent"):
        self.assertIn(needle, js, needle)
    self.assertNotIn("innerHTML", js)
    self.assertEqual(js.count('"vw-end no-index"'), 1)            # one place builds the card
    self.assertIn(".remove()", js)                                # the old card goes before a new one is added
    for name, t in self.pages.items():
        self.assertNotIn('class="vw-end', t.replace(site_view.VIEW_SCRIPT, ""), name)   # built by script only

def test_sidebar_and_next_push_history(self):                    # Review Focus 2
    js = site_view.VIEW_SCRIPT
    open_body = js.split("function open(")[1].split("\nfunction ")[0]
    self.assertIn(".hide()", open_body)                           # the stale Back pill goes
    self.assertIn('core.push(history, "#" + id)', open_body)
    for name, t in self.pages.items():
        self.assertIn("window.__view.open(", t, name)             # the sidebar module button
        self.assertIn("V.anchorFor(d.el)", t, name)               # a search hit without an id

def test_back_onto_a_saved_spot_shows_its_module_first(self):    # Review Focus 2; spec 7.3 rule 4
    js = site_view.VIEW_SCRIPT
    self.assertIn("bnA", js)
    self.assertNotIn("bnA", js.split("function open(")[1].split("\nfunction ")[0])   # open() saves no spot
```

- [ ] **Step 2: Run the gate.** Expected: FAIL in the three new tests.

- [ ] **Step 3: Extend `site_view.py`:** `open`, `anchorFor`, the end card (drawn in `show`, removed in `suspend`), a click handler on the card (`vw-next`/`vw-prev` call `open` with the id in `data-go`; `vw-top` scrolls to the top and focuses the `h1`). `suspend()` removes the card, so the view's card and focus mode's `.fx-end` are never on the page together.

- [ ] **Step 4: Join `build_site.py`**
  - `navlist` click handler: where it calls `jumpTo(document.getElementById(btn.dataset.target.slice(1)))`, call `window.__view.open(btn.dataset.target.slice(1))` when `window.__view` has `open`, else the old call.
  - `go(d)`: `const V = window.__view;` and pass `"#" + (V ? V.anchorFor(d.el) : d.el.id)` to `B.jump` (an empty string as today when there is neither).

- [ ] **Step 5: Run the gate.** Expected: PASS, including Task 1's size tests.

- [ ] **Step 6: Export and check in a browser (reviewer, both themes not needed yet)**

Run: `docker build --target export --output type=local,dest=. .` then open `index.html` from disk. Check, and record each line in the ledger as pass or fail:
- Home shows alone; no other module below it; one end card.
- Sidebar click on a module, then Back, then reload: Back shows the previous module; reload stays in the module.
- Search for a phrase in a paragraph, open the hit: its module shows at the hit; reload lands in the same module; Back returns to the spot.
- A cross-reference to another module, then Back: the first module at the same scroll position.
- "Next module" through three modules, "‹ Previous", "Back to top"; the last module (Cheat Sheet) offers Home.
- A Command Decoder "Used in" link; a map topic's study link (focus mode), "Show whole module", "Leave learning mode" (lands in the module view, one end card), Back to the map.
- `#m08`, `#m08-` plus a section id, `#mod8`, `#map`, an unknown hash, typed into the address bar.
- The skip link (`#main`) does not change the module.
- `artifact.html` inside an `<iframe sandbox="allow-scripts">` on a scratch page: modules switch, the console shows no error.

- [ ] **Step 7: Commit**

```bash
git add site_view.py build_site.py tests/test_view.py index.html
git commit -m "Give the module view its history entries, search anchors and the Next module card"
```

---

### Task 3: Theme tokens: one table, Glow and Bright, module colours

**Implements:** Opus 5.5. **Reviews:** Fable 5.2.

**Files:**
- Create: `site_theme.py`, `tests/test_theme.py`
- Modify: `build_site.py` (the three token blocks in `TEMPLATE` become one line `__THEME_TOKENS__`; `render_page`; `nav_module`, `build_nav`, `build_content` pass the file to `tone_of`), `site_ui.py` (token blocks and `[data-tone]` rules leave `UI_CSS`; `GROUP_TONES`, `MODULE_TONES`, `tone_of`), `prove_site.py` (line 211: the "Outside practice" card's `data-tone="sky"` becomes `data-tone="cyan"`; it is on 166 cards in today's page), `tests/test_labs_platform.py` only if a pinned tone changes (the Labs group stays `teal`)

**Interfaces:**
- Produces: `site_theme.TOKENS: dict[str, tuple[str | None, str | None]]` (token → Bright value, Glow value; `None` = not defined in that theme; `--card` and `--card-border` are in it, see Step 3); `site_theme.PALETTE: dict[str, dict[str, str]]` with the nine names of §8.3 and keys `glow_ink`, `glow_a`, `glow_b`, `band_a`, `band_b`, `ink`; `tokens_css() -> str` (minified; each of the three blocks also carries its `color-scheme` declaration, `light` or `dark`, which sits in today's token blocks and is not a token; both dark blocks write `--x:initial` for every token that is `None` in Glow); `contrast(fg: str, bg: str) -> float` (WCAG ratio of two `#rrggbb`); `over(top: str, alpha: float, bottom: str) -> str` (a translucent colour flattened onto a solid one); `PAIRS: list[tuple[str, str, str]]` (label, text colour, background) and `RINGS` (same shape, checked at 3.0).
- Produces: `site_ui.MODULE_TONES: dict[str, str]`; `site_ui.tone_of(group: str, fname: str | None = None) -> str` (`MODULE_TONES[fname]`, else the group's tone, else `"slate"`).
- Produces, CSS names later tasks use. Per tone: `--t-NAME` (ink: `glow_ink` / `ink`), `--ta-NAME` and `--tb-NAME` (`glow_a`,`glow_b` / `band_a`,`band_b`); `[data-tone="NAME"]` sets `--tone`, `--tone-a`, `--tone-b`. `--t-sky` stays as an alias of `--t-cyan`. New theme tokens:

  | Token | Bright | Glow |
  |---|---|---|
  | `--term-bg`, `--term-fg`, `--term-border` | `#10172a`, `#e6ecff`, builder | `#050814`, `#d8e1ff`, `#1c2647` |
  | `--out-bg`, `--out-fg`, `--out-border`, `--out-line`, `--out-label` | `#eef1f8`, `#334155`, `#e6e9f2`, `solid`, `#5b6478` | `#050814`, `#9fb0d8`, `#2a3766`, `dashed`, `#8b9bc8` |
  | `--alt-bg`, `--alt-fg`, `--alt-border` | `#e6fffa`, `#134e4a`, `#0d9488` | a teal tint flattened to a solid, `#c4f5ec`, `rgba(45,212,191,.45)` |
  | `--card-shadow` | `0 8px 24px -16px rgba(30,40,80,.35)` | `none` |
  | `--next-a`, `--next-b`, `--next-border`, `--next-label`, `--next-name` | `#1b2233`, `#1b2233`, `#1b2233`, `#ffd08a`, `#ffffff` | `#13204a`, `#1c1440`, `#3b4fa0`, `#8fb4ff`, `#e6ecff` |
  | `--on-tone` (text on `--tone-a/b`) | `#ffffff` | `#0b1022` |
  | `--hero-a`, `--hero-b` | `None` | `#141a33`, `#0b1022` |
  | `--hero-fg` | `#ffffff` | `None` (falls back to `--fg`) |
  | `--tile-a`, `--tile-b` | two near-white solids (builder) | `None` |
  | `--tile-fg` | `None` (falls back to `--tone`) | `#0b1022` |
  | `--chip-bg`, `--chip-fg` | a near-white solid (builder), `None` | a translucent white (builder), `#c9d4f5` |
  | `--badge-a`, `--badge-b`, `--badge-fg` | `#1b2233`, `#1b2233`, `#ffffff` | `None` (fall back to `--tone-a`, `--tone-b`, `--on-tone`) |

  A token that is `None` in a theme takes the module colour there; components read it with a fallback, for example `var(--hero-a, var(--tone-a))`, `var(--chip-fg, var(--tone))`, `var(--badge-fg, var(--on-tone))`. (A token defined on `:root` cannot itself point at `--tone-a`, which is set lower down on the section.) The Bright block is `:root{…}`, which also applies in the dark theme, so leaving a Glow-`None` token out of the dark blocks is not enough: `--hero-fg`, `--tile-a`, `--tile-b`, `--badge-a`, `--badge-b` and `--badge-fg` would keep their Bright values in Glow. Both dark blocks therefore write `--x:initial` for each of them, which makes `var(--x, fallback)` take the fallback. A Bright-`None` token is simply absent from `:root`.

- [ ] **Step 1: Write the failing tests** in `tests/test_theme.py`, class `Tokens` (the file imports `site_theme` and `site_ui` at the top and nothing that needs `markdown`; `build_site` is imported inside `BuiltPage.setUpClass` in Step 5: host-runnable)

```python
BASE = {"--bg": ("#f6f7fb", "#070b18"), "--bg2": ("#ffffff", "#0e1428"), "--bg3": ("#eef1f8", "#151d38"),
        "--fg": ("#1b2233", "#e6ecff"), "--fg-dim": ("#5b6478", "#9fb0d8"), "--border": ("#e6e9f2", "#23305a"),
        "--accent": ("#0b5fc0", "#7db4ff")}

def test_spec_values(self):
    for tok, pair in BASE.items():
        self.assertEqual(T.TOKENS[tok], pair, tok)
    # SPEC_TOKENS and SPEC_PALETTE are written out in this test file by hand, not built from site_theme:
    # every fixed value of the table in this task's Interfaces block (cells marked "builder" are left out),
    # and all nine rows of spec §8.3 with their six values each
    for tok, pair in SPEC_TOKENS.items():
        self.assertEqual(T.TOKENS[tok], pair, tok)
    self.assertEqual(len(SPEC_PALETTE), 9)
    for name, row in SPEC_PALETTE.items():
        self.assertEqual(T.PALETTE[name], row, name)
    self.assertEqual(SPEC_PALETTE["amber"], {"glow_ink": "#ffb45e", "glow_a": "#ffb347", "glow_b": "#ff7a18",
                                             "band_a": "#c2410c", "band_b": "#9a3412", "ink": "#9a3412"})
    self.assertEqual(list(T.PALETTE), ["amber", "blue", "violet", "teal", "rose", "green", "cyan", "pink", "slate"])
    self.assertEqual(T.TOKENS["--card"], T.TOKENS["--bg2"])              # the card the reader sees is the card the pairs measure
    self.assertEqual(T.TOKENS["--card-border"], T.TOKENS["--border"])

def test_contrast_of_every_pair(self):                       # spec 11.2 #2
    self.assertAlmostEqual(T.contrast("#000000", "#ffffff"), 21.0, places=1)
    self.assertGreater(len(T.PAIRS), 90)
    for label, fg, bg in T.PAIRS:
        self.assertGreaterEqual(T.contrast(fg, bg), 4.5, label)
    for label, fg, bg in T.RINGS:
        self.assertGreaterEqual(T.contrast(fg, bg), 3.0, label)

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
    self.assertEqual(css.count("color-scheme:light"), 1)      # not a token, but it lives in the blocks this replaces
    self.assertEqual(css.count("color-scheme:dark"), 2)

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
```

`PAIRS` must cover, for both themes: `--fg`, `--fg-dim` and `--accent` on `--bg2` and on `--bg3`; `--term-fg`, `--term-dim`, `--term-cmd`, `--term-note`, `--term-prompt` on `--term-bg`; `--out-fg` and `--out-label` on `--out-bg`; `--alt-fg` on `--alt-bg`; `--next-label` and `--next-name` on `--next-a` and `--next-b`; and for each of the nine colours: `glow_ink` on Glow `--bg2`; `#0b1022` on `glow_a` and `glow_b`; `#ffffff` on `band_a` and `band_b`; `ink` on `#ffffff`, on Bright `--bg3` and on `--chip-bg`; Glow `--chip-fg` on `--hero-a` and `--hero-b`, each with the Glow `--chip-bg` flattened onto it by `over()`; `--badge-fg` on `--badge-a`. `RINGS`: `--accent` on `--bg` and `--bg2` in both themes.

- [ ] **Step 2: Run on the host:** `python3 -m unittest tests.test_theme -v`. Expected: ERROR, `No module named 'site_theme'`.

- [ ] **Step 3: Write `site_theme.py`.** Move every theme token from `TEMPLATE` and `UI_CSS` into `TOKENS` with its two values. `--card` takes the spec's card values (`--bg2`: `#ffffff` / `#0e1428`) and `--card-border` the spec's border values (`--border`: `#e6e9f2` / `#23305a`): section cards paint `var(--card)`, today a translucent tint, and spec §8.2 and `PAIRS` both treat `--bg2` as the card. Tokens the spec does not list (`--accent2`, `--code-bg`, `--mark`, `--danger`, `--on-accent`, the soft and shadow tokens, `--card-hi`, `--glow-*`, the other `--term-*`) keep today's value unless a `PAIRS` entry or the new backgrounds make it fail; record each change in a `CHANGED` comment block at the top of the file.

- [ ] **Step 4: Point the build at it.** `TEMPLATE`: the three token blocks become the line `__THEME_TOKENS__` (the layout-token line `:root { --tb: … }` stays); `render_page` replaces it with `tokens_css()`, which carries `color-scheme: light` / `dark` in its three blocks as today's blocks do. `UI_CSS`: its three token blocks and the seven `[data-tone]` rules go. `prove_site.py` line 211: `data-tone="sky"` becomes `data-tone="cyan"` (there is no `sky` rule any more; `--t-sky` stays only as an alias). `GROUP_TONES["Command reference"] = "cyan"`; add `MODULE_TONES`; `nav_module` and the section in `build_content` call `tone_of(mod["group"], mod["file"])`; group labels and launchpad cards keep `tone_of(group)`.

- [ ] **Step 5: Add the built-page checks** to `tests/test_theme.py`, class `BuiltPage` (Docker)

```python
def test_one_token_source_in_the_page(self):
    for name, t in self.pages.items():
        self.assertEqual(t.count(site_theme.tokens_css()), 1, name)
    self.assertNotRegex(build_site.TEMPLATE, r"--bg2?:")
    self.assertNotRegex(site_ui.UI_CSS, r"--t-blue:")
    self.assertLessEqual(len((site_ui.UI_CSS + site_theme.tokens_css()).encode("utf-8")), 40_000)

def test_module_colours_reach_the_page(self):
    for name, t in self.pages.items():                        # both pages
        self.assertRegex(t, r'<section class="mod-section" id="m08"[^>]*data-tone="violet"', name)
        self.assertRegex(t, r'<li class="module" data-mod="m01" data-tone="amber"', name)
        self.assertNotIn('data-tone="sky"', t, name)          # prove_site.py's cards included
        self.assertIn('<a class="lcard" data-tone="cyan" href="http', t, name)
```

- [ ] **Step 6: Run on the host** (`python3 -m unittest tests.test_theme.Tokens -v`, PASS), **then the gate.** Expected: PASS; `tests/test_labs_platform.py` still finds `data-tone="teal">Labs`.

- [ ] **Step 7: Commit**

```bash
git add site_theme.py site_ui.py build_site.py prove_site.py tests/test_theme.py
git commit -m "Put the theme tokens in one table with the Glow and Bright values and a colour per module"
```

---

### Task 4: Colour literals point at tokens

**Implements:** Opus 5.5. **Reviews:** Fable 5.2.

**Files:**
- Modify: `build_site.py`, `site_ui.py`, `command_decoder.py`, `drills_site.py`, `labs_site.py`, `site_theme.py` (`LITERAL_ALLOW`), `tests/test_theme.py`

**Interfaces:**
- Consumes: Task 3's tokens.
- Produces: `site_theme.LITERAL_ALLOW: list[tuple[str, str, str]]` (file, a substring of the allowed line, the reason).

- [ ] **Step 1: Write the failing test** in `tests/test_theme.py` (reads source files as text: host-runnable)

```python
FILES = ("build_site.py", "site_ui.py", "command_decoder.py", "drills_site.py", "labs_site.py",
         "site_view.py", "focus_site.py", "backnav_site.py")
LITERAL = re.compile(r"(?<![&\w])#(?:[0-9a-fA-F]{3,4}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})\b|rgba?\(")

def test_no_colour_literal_outside_the_token_table(self):      # spec 11.2 #3
    for name in FILES:
        for n, line in enumerate((ROOT / name).read_text(encoding="utf-8").splitlines(), 1):
            if LITERAL.search(line):
                ok = [r for f, needle, r in T.LITERAL_ALLOW if f == name and needle in line]
                self.assertTrue(ok, f"{name}:{n}: {line.strip()[:120]}")
    for f, needle, reason in T.LITERAL_ALLOW:
        self.assertGreater(len(reason), 15, needle)
        self.assertIn(needle, (ROOT / f).read_text(encoding="utf-8"), f"stale allow-list entry: {needle}")
```

- [ ] **Step 2: Run on the host:** `python3 -m unittest tests.test_theme -k literal -v`. Expected: FAIL, listing the lines.

- [ ] **Step 3: Replace theme-colour literals with tokens** in the five files (add a token to `TOKENS`, with both values, only where none fits; then add its text pairs to `PAIRS`). Allow, with a reason each: the three window-dot colours of the terminal frame (`#ff5f57`, `#febc2e`, `#28c840`) in `site_ui.py`, `drills_site.py` and `labs_site.py`; mask colours `#000` in gradients and data-URI icons; map track and canvas colours that are data; anchors and ids that only look like hex (`href="#add…"`). `rgba(255,255,255,…)` highlights on the dark terminal frame become a token or an allowed line.

- [ ] **Step 4: Run on the host** (PASS), **then the gate** (PASS).

- [ ] **Step 5: Commit**

```bash
git add build_site.py site_ui.py command_decoder.py drills_site.py labs_site.py site_theme.py tests/test_theme.py
git commit -m "Point the remaining colour literals at theme tokens and list the ones that stay"
```

---

### Task 5: Icons: the Lucide sprite, the licence note, no emoji in the covered places

**Implements:** Opus 5.5. **Reviews:** Fable 5.2.

**Files:**
- Create: `site_icons.py`, `THIRD_PARTY.md`, `tests/test_icons.py`
- Modify: `build_site.py` (`MODULES` third field, the `"📄"` fallback in `load_modules`, `nav_module`, `MAP_NAV`, `HOME_LINKS`, `build_content`, the favicon in `VARIANTS`, `__ICON_SPRITE__` after `__BODY_OPEN__`), `site_ui.py` (`module_hero`, `launchpad`, `.ic` CSS), `site_view.py` (icons on the end card), `site_theme.py` (one `LITERAL_ALLOW` entry), `tests/test_theme.py` (`FILES`), `tests/test_drills.py` (line 526), `tests/test_labs_platform.py` (line 611)

**Interfaces:**
- Produces: `site_icons.LUCIDE_VERSION = "1.91.0"`; `ICONS: dict[str, str]` (Lucide name → the inner elements of its SVG, unchanged); `icon(name: str) -> str`, exactly `<svg class="ic" aria-hidden="true"><use href="#i-NAME"/></svg>`, `KeyError` for an unknown name; `sprite(names: Iterable[str]) -> str` (one `<svg style="display:none">` with one `<symbol id="i-NAME" viewBox="0 0 24 24">` per name, sorted, no duplicates); `favicon_href() -> str` (a `data:image/svg+xml,` URI drawing `wrench` as paths); `UI_ICONS = {"sections": "list", "commands": "square-terminal", "time": "timer", "next": "arrow-right", "prev": "arrow-left", "top": "arrow-up", "search": "search", "map": "compass", "fallback": "file-text"}`.
- Changes: `module_hero(mod, n_cmds, extra_chip: tuple[str, str] | None = None, unit=("submodule", "submodules")) -> str` (`extra_chip` is an icon name and the chip text); `launchpad(links)` takes `(href, icon_name, title, subtitle, tone)`; `HOME_LINKS` rows become `(file, title, subtitle)` and the card uses the linked module's icon.
- Icon per module (the third field of `MODULES`, in `MODULES` order):

  ```text
  Start here: house, scan-search, map, graduation-cap, scale, gamepad-2, library
  Labs: flask-conical, target
  Interview practice: mic, sprout, leaf, tree-deciduous, list-checks
  Real incidents & playbooks: life-buoy, puzzle, plug, turtle, signal, siren, fire-extinguisher, rocket
  Real-world problems & OSS toolbox: coffee, construction, traffic-cone, factory, scan-eye, telescope,
    database-backup, server-cog, anchor, sailboat, wrench, waypoints, hammer
  Learn: terminal, satellite, shuffle, ship, ferris-wheel, trending-up, repeat, cloud-sun, lock-keyhole,
    database, landmark
  Command reference: hard-drive, globe, zap, memory-stick, refresh-cw, scroll-text, settings, radio-tower,
    key-round, shield, package, clock, cpu, container, ship-wheel, cloud, app-window, apple, lock, clipboard-list
  ```

  Extra chips: Command Decoder `("puzzle", "N command cards")`, labs `("flask-conical", "N rooms")`, drills `("target", "N drills")`.

- [ ] **Step 1: Write the failing tests** in `tests/test_icons.py` (the file imports `site_icons` at the top and nothing that needs `markdown`; `build_site` is imported inside `BuiltPage.setUpClass`, so the host can run `Data`)

```python
EMOJI = re.compile("[\U0001F000-\U0001FAFF☀-➿⬀-⯿️]")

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

class BuiltPage(unittest.TestCase):                 # Docker
    def test_every_use_resolves(self):
        for name, t in self.pages.items():
            symbols = set(re.findall(r'<symbol id="(i-[a-z0-9-]+)"', t))
            uses = set(re.findall(r'<use href="#(i-[a-z0-9-]+)"', t))
            self.assertTrue(uses and uses <= symbols, (name, sorted(uses - symbols)))
            self.assertEqual(symbols, uses | {"i-" + n for n in VIEW_ICONS}, name)   # no unused symbol; the end card's are drawn by script
            self.assertEqual(t.count('<svg style="display:none">'), 1, name)

    def test_module_icons_and_fallback(self):                             # Review Focus 4
        for f, _, icon, _ in build_site.MODULES:
            self.assertIn(icon, site_icons.ICONS, f)
        self.assertIn(site_icons.UI_ICONS["fallback"], site_icons.ICONS)
        self.assertNotIn("📄", (ROOT / "build_site.py").read_text(encoding="utf-8"))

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
```

`VIEW_ICONS` in the test is `("arrow-right", "arrow-left", "arrow-up")`.

Also add `"site_icons.py"` to `FILES` in `tests/test_theme.py` (Task 4's literal test): spec §11.2 #3 covers every file this refresh touches, and this task creates one.

- [ ] **Step 2: Run on the host:** `python3 -m unittest tests.test_icons.Data -v`. Expected: ERROR, `No module named 'site_icons'`.

- [ ] **Step 3: Bring the icon data into the repo (host, once).** For each of the 75 names (66 module icons and the nine in `UI_ICONS`), fetch `https://raw.githubusercontent.com/lucide-icons/lucide/1.91.0/icons/NAME.svg` into the scratch directory, and `https://raw.githubusercontent.com/lucide-icons/lucide/1.91.0/LICENSE`. Read each file; copy only the child elements of its `<svg>` (`path`, `circle`, `rect`, `line`, `polyline`, `ellipse`) into `ICONS`, one line per icon, attributes unchanged. Nothing else from the network, and no fetched file is committed or executed.

- [ ] **Step 4: Write `THIRD_PARTY.md`:** a heading, one paragraph (what Lucide is, the repository URL, version `1.91.0`, that the path data of the listed icons is copied unchanged into `site_icons.py` and drawn through one inline sprite), the list of the 75 names in backticks, then the fetched `LICENSE` text in full, copyright lines included. The file holds an MIT notice for the Feather-derived icons that names its copyright holder; the ISC and MIT licences both require that notice to be kept, and it is a third party's public notice, not the owner's personal data, so it is outside the "no personal names" constraint (controller's ruling, 14 December; see Global Constraints). `research/prepublish_scan.py` reads the built page for the owner's own details and does not flag it today; if a run of it does, allow-list only that notice block there, nothing wider.

- [ ] **Step 5: Write `site_icons.py`** and the `.ic` rule in `UI_CSS`: `width: 1em; height: 1em; fill: none; stroke: currentColor; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; vertical-align: -.125em; flex: none`.

- [ ] **Step 6: Use the icons.** `MODULES` third field and the unlisted-file fallback (`UI_ICONS["fallback"]`); `nav_module` (`<span class="mod-icon">` holds `icon(...)`); `MAP_NAV` (`compass`); `module_hero` (tile, and the chips with `list`, `square-terminal`, `timer`; the text "≈ N min read" stays, `tests/test_drills.py` reads it); `launchpad` and `HOME_LINKS`; the favicon in `VARIANTS["index"]`; `__ICON_SPRITE__` directly after `__BODY_OPEN__`, replaced with `sprite(...)` of every name the page uses plus the three the end card draws; the end card in `site_view.py` draws `arrow-right`, `arrow-left` and `arrow-up` with `createElementNS`. The favicon cannot read a theme token, so its stroke colour is a literal in `site_icons.py`: add one `LITERAL_ALLOW` entry for that line in `site_theme.py`, with its reason. Update the two pinned `MODULES` rows in `tests/test_drills.py` and `tests/test_labs_platform.py` to the new third field.

- [ ] **Step 7: Run on the host** (`tests.test_icons.Data` and `python3 -m unittest tests.test_theme -k literal`, PASS), **then the gate.** Expected: PASS and the page cap holds. If the sprite is over 30,000 bytes, let modules of one kind share an icon (the three interview stages first), and record which in the task report.

- [ ] **Step 8: Commit**

```bash
git add site_icons.py THIRD_PARTY.md build_site.py site_ui.py site_view.py site_theme.py tests/test_icons.py tests/test_theme.py tests/test_drills.py tests/test_labs_platform.py
git commit -m "Replace emoji with a built-in Lucide sprite in the sidebar, headers and home cards, with the licence note"
```

---

### Task 6: Module header, figure slot, section badges and the progress rail

**Implements:** Opus 5.5. **Reviews:** Fable 5.2.

**Files:**
- Modify: `site_ui.py` (`BADGE_GROUPS`, `FIGURES`, `module_hero`, `figure_slot`, header/badge/rail CSS), `build_site.py` (`build_content`: `data-num`, the slot; `spy()`: the `is-reading` class), `site_theme.py` (`PAIRS`), `tests/test_site_ui.py`, `tests/test_theme.py` (only if a pair needs a new check)

**Interfaces:**
- Consumes: Task 3's tokens and fallback rule; Task 5's `icon()`.
- Produces: `site_ui.BADGE_GROUPS = {"Command reference", "Real incidents & playbooks", "Real-world problems & OSS toolbox", "Learn: fresher → senior"}`; `site_ui.FIGURES: dict[str, str] = {}` (file → figure HTML; empty in this refresh); `figure_slot(fname: str) -> str` returning `<div class="fig-slot">…</div>`.
- Produces, markup per section, in this order: `<div class="crumb">GROUP › TITLE</div>`, `<header class="mod-hero">` (tile, `div.hero-kicker`, `h1`, `div.hero-stats`), `<div class="fig-slot"></div>`, then the banner and body as today. The section tag gains the bare attribute `data-num` when its group is in `BADGE_GROUPS`, written before `style` (`… data-tone="NAME" data-num style="--h-d:…px">`): `tests/test_page_slim.py::DesktopOnlyPage`, which is not edited, requires the tag of `m27` (a badge module) to end with `style="--h-d:…px">`. The class `tilt` and the `tile-float` animation leave the header.
- Produces, class moved by the scrollspy: `is-reading` on the `div.subm` that holds the current heading (one element at a time).

- [ ] **Step 1: Write the failing tests** in `tests/test_site_ui.py::BuiltPage` (replace `test_every_module_has_a_hero_and_a_tone`)

```python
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
    self.assertIn(".subm.is-reading", UI_CSS)
    self.assertIn(".fig-slot:empty{display:none}", UI_CSS)
    self.assertRegex(UI_CSS, r"@media \(forced-colors:active\)\{[^@]*\.mod-hero h1")
    self.assertNotIn("tile-float", UI_CSS)
    # the badge reuses h2::before, today a diamond that is rotated 45 degrees and spins in: all three states are reset
    self.assertRegex(UI_CSS, r"\[data-num\] \.subm ?> ?h2::before,\.js-anim \[data-num\] \.subm ?> ?h2::before,"
                             r"\.js-anim \[data-num\] \.subm\.in ?> ?h2::before\{transform:none;transition:none\}")

def test_a_module_without_cards_still_gets_the_header(self):  # Review Focus 4; no built section lacks a card, so this is a made-up module
    from site_ui import module_hero
    mod = {"file": "99-new.md", "sec": "m99", "title": "New & odd", "icon": "file-text", "group": "More",
           "toc": [], "body": "<p>One line.</p>"}
    out = module_hero(mod, 0)
    self.assertIn('<div class="crumb">More › New &amp; odd</div>', out)
    self.assertIn('<header class="mod-hero">', out)
    self.assertIn("<h1>New &amp; odd</h1>", out)
    self.assertIn("≈ 1 min read", out)
    self.assertNotIn("submodule", out)                        # no section chip when there is no section
    self.assertNotIn("decoded", out)

def test_scrollspy_moves_the_reading_class(self):
    for name, t in (("index.html", self.html), ("artifact.html", self.art)):
        self.assertIn("is-reading", t, name)
```

- [ ] **Step 2: Run the gate.** Expected: FAIL in the five tests.

- [ ] **Step 3: Build the markup:** `module_hero` returns the crumb and the header; `figure_slot`; `build_content` adds `data-num` (before `style`, see Interfaces) and the slot.

- [ ] **Step 4: Write the CSS for both looks (spec §8.1, §8.4, §8.5), tokens only.**
  - Header: background `linear-gradient(var(--hero-a, var(--tone-a)), var(--hero-b, var(--tone-b)))`; Glow adds the radial wash, the 45% border and the static glow from `--tone`; text `var(--hero-fg, var(--fg))`.
  - Tile: `var(--tile-a, var(--tone-a))` → `var(--tile-b, var(--tone-b))`, ink `var(--tile-fg, var(--tone))`.
  - `h1`: plain `color` first; gradient text (white to `--tone`) only inside `@supports (background-clip: text)` and only in Glow; plain text under `forced-colors: active`.
  - Chips: `var(--chip-bg, …)` and `var(--chip-fg, var(--tone))`.
  - Badge: `.mod-section[data-num] { counter-reset: sec }`, `[data-num] .subm > h2 { counter-increment: sec }`, the number in `::before` with `content: counter(sec, decimal-leading-zero)`; `[data-num] > .fx-lock { counter-increment: sec }`. `.subm > h2::before` is today's diamond: it has `transform: rotate(45deg)`, starts at `rotate(-135deg) scale(.2)` under `.js-anim` and turns to `rotate(45deg)` under `.js-anim .subm.in`, with a transition. A number there would be drawn rotated, so write one rule, `[data-num] .subm > h2::before, .js-anim [data-num] .subm > h2::before, .js-anim [data-num] .subm.in > h2::before { transform: none; transition: none; }`, with exactly this selector list and these two declarations (it also outranks the `rotate(45deg)` in the reduced-motion block), and give the badge its own size and shape in a separate rule. Modules without `data-num` keep the diamond.
  - Rail: `.subm::before`, a thin bar on the left edge of every card, dim; `.subm.is-reading::before` shows `--tone-a` → `--tone-b` (with a glow in Glow).
  - Any added pair of text and background goes into `PAIRS`.

- [ ] **Step 5: Move the class in `spy()`** (`build_site.py`): when the current heading changes, remove `is-reading` from the last card and add it to `hc.els[hi].closest(".subm")`.

- [ ] **Step 6: Run the gate.** Expected: PASS (`tests/test_drills.py`'s read-time check still finds `<header class="mod-hero`), `test_search_text_unchanged` and the page cap hold.

- [ ] **Step 7: Commit**

```bash
git add site_ui.py site_theme.py build_site.py tests/test_site_ui.py tests/test_theme.py   # the last one only if it changed
git commit -m "Rebuild the module header with a breadcrumb, a figure slot, section numbers and a progress rail"
```

---

### Task 7: "Jump in by symptom" chips

**Implements:** Opus 5.5. **Reviews:** Fable 5.2.

**Files:**
- Modify: `site_ui.py` (`symptom_phrases`, `symptom_chips`, `symptom_row`, chip CSS), `build_site.py` (`build_content`; the chip click in the search script), `site_theme.py` (`PAIRS`), `tests/test_site_ui.py`, `tests/test_theme.py` (only if a pair needs a new check)

**Interfaces:**
- Consumes: `search_texts` (Task 1), `icon("search")` (Task 5).
- Produces: `symptom_phrases(sentence: str) -> list[str]`; `symptom_chips(mods: list[dict]) -> dict[str, list[str]]` (module file → kept phrases; a module is present only with 2 or more; it reads only `file` and `body` of each dict, and `build_content` passes the assembled section as `body`, see Step 4); `symptom_row(phrases: list[str]) -> str`, the markup `<div class="sym no-index" role="group" aria-label="Jump in by symptom"><span class="sym-h">ICON Jump in by symptom</span><button type="button" class="sym-chip">PHRASE</button>…</div>`. The row sits between the header and the figure slot, as spec §8.1 orders them (crumb, header, chips, slot). With chips, the module's own `<p>Typical symptoms: …</p>` gains `class="sym-src"`. The chip script adds the class `sym-on` to the root element; the sentence is clipped only under that class.

- [ ] **Step 1: Write the failing tests** in `tests/test_site_ui.py`

```python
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
```

Then, in `BuiltPage`:

```python
def test_symptom_chips_in_the_page(self):          # spec 11.2 #9
    from site_ui import search_texts, UI_CSS
    for name, page in (("index.html", self.html), ("artifact.html", self.art)):          # both pages
        texts = search_texts(page[page.index('<main id="main"'):page.index("</main>")])
        with_line = 0
        for sec in page.split('<section class="mod-section"')[1:]:
            row = re.search(r'<div class="sym no-index".*?</div>', sec, re.S)
            own = re.search(r"<p[^>]*>(Typical symptoms:.*?)</p>", sec, re.S)
            with_line += bool(own)
            if not row:
                continue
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
        self.assertIn('e.target.closest(".sym-chip")', page, name)
        self.assertIn('classList.add("sym-on")', page, name)             # set by script: without JavaScript the sentence shows
    self.assertRegex(UI_CSS, r"\.sym-on \.sym-src\{")
    self.assertNotRegex(UI_CSS, r"(?<!\.sym-on )\.sym-src\{[^}]*(clip|position:absolute)")
```

- [ ] **Step 2: Run the gate** (`tests/test_site_ui.py` imports `markdown`, so it does not run on the host). Expected: FAIL, `cannot import name 'symptom_phrases'`.

- [ ] **Step 3: Write the three functions.** `symptom_chips` builds `search_texts` of every `body` it is given once, finds each module's own sentence (the first `<p>` that starts with `Typical symptoms:` before the first `<h2`), and keeps a phrase when 1 to 40 indexed texts other than that sentence contain it (lower-case, whitespace collapsed).

- [ ] **Step 4: Join `build_content`:** assemble every section's inner HTML first (crumb and header, figure slot, banner, body, "Prove it" strip), then call `symptom_chips` once with `[{"file": m["file"], "body": that HTML}, …]`, so the build counts hits over the same text the page test and the search read (source notices and strips included; a count over the bare module bodies can be one short of the page's). For a module in the result, put `symptom_row(...)` between the header and the figure slot (spec §8.1) and add `class="sym-src"` to its sentence. No Markdown file changes.

- [ ] **Step 5: Chip click** (the search part of the main script in `build_site.py`): one delegated listener on `#main`: `const b = e.target.closest(".sym-chip"); if (b) { input.value = b.textContent; input.focus(); buildIndex(); search(); }`. Next to it, `document.documentElement.classList.add("sym-on");` (exactly this text), so the sentence is clipped only when the chips can work.

- [ ] **Step 6: CSS:** chips per §8.4 (Glow: module-colour tint, border and light text; Bright: tinted background, `--tone` ink, matching border), a 2px focus ring, pairs added to `PAIRS`; `.sym-on .sym-src` clipped like `.sr-only` on screen. A bare `.sym-src` rule never clips or hides: without JavaScript nothing sets `sym-on`, the chips do nothing, and the sentence shows as plain text (Global Constraints: nothing invisible when JavaScript fails).

- [ ] **Step 7: Run the gate.** Expected: PASS; `test_search_text_unchanged` holds (the row is `no-index`, the sentence keeps its text). Record in the task report which modules show chips and which fell back to the sentence.

- [ ] **Step 8: Commit**

```bash
git add site_ui.py site_theme.py build_site.py tests/test_site_ui.py tests/test_theme.py   # the last one only if it changed
git commit -m "Add Jump in by symptom chips, filtered at build time by what the search can find"
```

---

### Task 8: Component looks: code and sample output, callout, cards, sidebar, home, end card

**Implements:** Opus 5.5. **Reviews:** Fable 5.2.

**Files:**
- Modify: `site_ui.py` (`UI_CSS`), `site_view.py` (`VIEW_CSS` for the end card), `build_site.py` (base CSS in `TEMPLATE` only where a rule fights the new look), `site_theme.py` (`PAIRS`), `tests/test_site_ui.py`

**Interfaces:**
- Consumes: Task 3's tokens (`--term-*`, `--out-*`, `--alt-*`, `--card-shadow`, `--next-*`), Task 2's end-card classes.
- Produces: no new names.

- [ ] **Step 1: Write the failing tests** in `tests/test_site_ui.py`

```python
def test_sample_output_reads_apart_from_commands(self):
    from site_ui import UI_CSS, LABELS, decorate_code
    css = UI_CSS
    self.assertEqual(LABELS["text"], "output")                                  # the hook does not change
    self.assertIn('pre[data-lang="output"]::before{content:"Sample output"', css)
    rule = re.search(r'#main pre\[data-lang="output"\]\{([^}]*)\}', css).group(1)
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

def test_no_new_transition_in_the_template(self):             # Task 9's motion test reads UI_CSS and VIEW_CSS only
    import build_site
    css = re.search(r"<style>(.*?)</style>", build_site.TEMPLATE, re.S).group(1)
    self.assertEqual(len(re.findall(r"(?<![-\w])(?:transition|animation)\s*:", css)), TEMPLATE_MOTION_BEFORE)
```

`TEMPLATE_MOTION_BEFORE` is a number in the test file: count it with the same pattern on `TEMPLATE` before this task's first edit and write it down.

- [ ] **Step 2: Run the gate.** Expected: FAIL in the first two tests (the third passes now and must keep passing).

- [ ] **Step 3: Write the CSS, tokens only (spec §8.2, §8.4, §8.5, §8.6).** Every transition or animation this task adds is written in `UI_CSS` or `VIEW_CSS`, never in `TEMPLATE`, whatever element it styles (the page background is `body`, whose base rule is in `TEMPLATE`; its transition still goes in `UI_CSS`).
  - Command and transcript blocks: `--term-bg`, `--term-fg`, `--term-border`; no module colour inside the block (the `pre:hover` border and shadow stop using `--tone`).
  - `#main pre[data-lang="output"]` (one rule with exactly this selector; `content` is the first declaration of its `::before`): flat block, no window bar or dots, `border: 1px var(--out-line) var(--out-border)`, label "Sample output" in `--out-label`. Unlabelled blocks keep today's style. The copy button is untouched.
  - `p.alt-tip`: the three `--alt-*` tokens; the Bright look has the left border only.
  - Cards (`.subm`, `.lcard`, tables): `box-shadow: var(--card-shadow)`; in Glow the glow comes from `--tone`.
  - Sidebar rows: the new tokens; each command-reference row shows its own `--tone` (it already carries `data-tone`).
  - Home launchpad: sprite icons (Task 5) in the group tone.
  - End card: gradient `--next-a` → `--next-b`, border, label and name tokens; controls at least 44px high inside the 900px breakpoint, where they stack.
  - The rail colour and the theme switch (page and card backgrounds, text colour) transition in 200 ms; both rules are in `UI_CSS`.
  - Lift (launchpad cards, section cards, the Next card): `translateY(-2px)` and a stronger shadow or glow on `:hover` inside `@media (hover: hover)` and on `:focus-visible` / `:focus-within`, 150 ms.

- [ ] **Step 4: Run the gate.** Expected: PASS, with `tests.test_theme` (contrast, literals) and the three byte budgets.

- [ ] **Step 5: Commit**

```bash
git add site_ui.py site_view.py site_theme.py build_site.py tests/test_site_ui.py
git commit -m "Style commands, sample output, the callout, cards and the Next module card in both looks"
```

---

### Task 9: Motion off, print, phone and keyboard

**Implements:** Opus 5.5. **Reviews:** Fable 5.2.

**Files:**
- Modify: `site_ui.py` (`UI_CSS`: reduced-motion block, print block, the 900px rules, focus rings), `site_view.py` (`VIEW_CSS`), `tests/test_site_ui.py`

**Interfaces:**
- Consumes: every class named in Tasks 2, 6, 7 and 8.
- Produces: no new names.

- [ ] **Step 1: Write the failing tests** in `tests/test_site_ui.py`

```python
def css_rules(css):
    """(selector, body, inside_reduce, inside_print) for every rule of minified CSS, one level of @media deep."""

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

def test_print_shows_one_module_plainly(self):                  # spec 11.2 #11
    from site_ui import UI_CSS
    import site_view, focus_site
    printed = "".join(b for s, b, _, pr in css_rules(UI_CSS + site_view.VIEW_CSS + focus_site.FOCUS_CSS) if pr)
    hidden = ",".join(s for s, b, _, pr in css_rules(UI_CSS + site_view.VIEW_CSS) if pr and "display:none" in b)
    for sel in (".vw-end", ".sym", "#topbar", "#sidebar", "#totop", ".backnav", ".subm::before"):
        self.assertIn(sel, hidden, sel)
    for s, b, _, pr in css_rules(UI_CSS + site_view.VIEW_CSS + focus_site.FOCUS_CSS):
        if pr and "data-fx-off" in s:
            self.assertIn("display:none", b, s)                   # print never un-hides another module
    self.assertRegex(UI_CSS, r"@media print\{.*\.sym-src\{[^}]*position:static", re.S)   # the sentence prints as text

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
```

- [ ] **Step 2: Run the gate.** Expected: FAIL in the three tests (existing transitions such as `#map-btn`, `#main pre` and `.lcard` have no reduced-motion rule today).

- [ ] **Step 3: Write the rules.**
  - Reduced motion: every selector in `UI_CSS` and `VIEW_CSS` that sets a transition or an animation gets `transition: none` or `animation: none` in the one `prefers-reduced-motion: reduce` block; `.js-anim .subm` stays at `opacity: 1`.
  - Print (spec §8.7): hide the top bar, sidebar, scrim, back-to-top, Back pill, end card, chips and rail; `#main { margin: 0 }`; white page, black text, no glow, bands or shadows; a thin rule in `--tone` under the title; `.sym-src` back in the flow; commands and output keep a visible border, dashed for output; no rule in a print block shows `[data-fx-off]`; the PROTECT card rules stay as they are.
  - Phone, inside `@media (max-width: 900px)` only: the header stacks (tile above the title), chips wrap, the rail sits inside the card edge, end-card controls stack at full width and 44px high, the symptom chips are at least 44px high (`.sym-chip { min-height: 44px }`, in `UI_CSS`), long names wrap (`overflow-wrap: anywhere` on the crumb, `h1` and the card's name).
  - Keyboard: a visible 2px focus ring on the chips and the card's controls.

- [ ] **Step 4: Run the gate.** Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add site_ui.py site_view.py tests/test_site_ui.py
git commit -m "Turn all motion off on request, print one module plainly, and fit the header and card on a phone"
```

---

### Task 10: Export, whole-branch review, by-hand check and the converge table

**Implements:** Opus 5.5 (steps 1 to 3, 7). **Reviews:** Fable 5.2 (steps 4 to 6), a separate agent from every task reviewer above.

**Files:**
- Modify: `tests/test_view.py` (the two baselines), `PROGRESS-CHECKPOINT.md`, `recent_updated.md`
- Delete: `tests/fixtures/search_text_baseline.txt`
- Refresh: `index.html`
- Record (ledger, not committed): `.superpowers/sdd/2026-12-14-lively-site-refresh/converge.md`, `byhand.md`

- [ ] **Step 1: Final gate with both baselines still strict:** `docker build --progress=plain --target handbook-build . 2>&1 | tee .superpowers/sdd/2026-12-14-lively-site-refresh/gate-final.log`. Expected: PASS. Note the test count and the sizes of both pages from the log.

- [ ] **Step 2: Check what must not have changed**

```bash
git diff --name-only 355e066..HEAD -- '[0-9]*.md' README.md commands interview labs drills hints
```

Expected: no output.

- [ ] **Step 3: Hand the baselines to later work.** The refresh is proven against them in Step 1; content batches 2 to 8 will add text. In `tests/test_view.py`: delete `test_search_text_unchanged` and its fixture; change `test_anchor_ids_unchanged` to `test_old_anchor_ids_still_exist` with `assertLessEqual(base, main_ids(t))` (constitution rule 6). Run the gate again: PASS. Then export: `docker build --target export --output type=local,dest=. .` and confirm `wc -c index.html` is at or under 15,680,000.

- [ ] **Step 4: Whole-branch review (Fable 5.2):** read `git diff 355e066..HEAD` without `index.html`, against the spec and this plan's Global Constraints and Review Focus. Findings go to the controller; fixes are new commits by Opus 5.5, each followed by the gate.

- [ ] **Step 5: By hand, in a browser, both themes (spec §11.3),** at desktop width and at 360px; write each line to `byhand.md` as pass, fail or "not checked, because":
  - Home, module 01 (chips, callout), module 08, a playbook, a Learn module, the Command Decoder, an interview page, labs, drills, the 3D map.
  - Sidebar click, search result, cross-reference, Decoder chip, Next module; Back after each; reload after each.
  - A map topic's study link, "Show whole module" (locks, numbers do not shift), "Leave learning mode", Back to the map.
  - Keyboard only: Tab through a header, the chips, a section, the end card.
  - `artifact.html` inside a frame: modules switch where history calls are refused; no console error.
  - Reduced motion on; print preview of one module; forced colours if a Windows machine is available.
  - Each allowed colour literal that is data (map tracks, window dots) in both looks.

- [ ] **Step 6: Converge table (spec §11.4):** in `converge.md`, one row for each goal in §2, each anti-goal in §4, each rule in §7.3 and each component in §8, marked "met", "gap" or "changed, with reason". Rows already known as "changed, with reason": interface icons trimmed to those in use; `--chip-bg` and any value changed for contrast (from `site_theme.py`'s `CHANGED` block); an unknown hash after load keeps the shown module, where the table in §7.3 says Home (reason: the skip link `#main` must not send the reader Home; on load an unknown hash still shows Home). Row already known as "met": the existing loops `ambient`, `beam` and `mt-spin` (§8.6): met, owner's decision (14 December), spec §8.6; check only that no fourth loop exists in the parts this refresh covers and that all three stop under reduced motion. No question about the loops is put to the owner. Gaps are fixed (new commit, gate) or put to the owner. The refresh is done when no gap is open.

- [ ] **Step 7: Leave the trail and commit (constitution 18)**

`PROGRESS-CHECKPOINT.md`: what is done, what is next (content batches 2 to 8), what is not pushed. `recent_updated.md`: one entry for the refresh.

```bash
git add tests/test_view.py PROGRESS-CHECKPOINT.md recent_updated.md index.html
git rm tests/fixtures/search_text_baseline.txt
git commit -m "Refresh index.html in the lively look and close the refresh with its converge check"
```

Nothing is pushed.
