# Command Availability on the Site (Part 2): Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Show each command's availability on the five probed Linux systems on the Command Decoder cards, in the "Decode the commands used here" boxes, and next to roadmap key commands.

**Architecture:** A new build module, `avail_site.py`, reads `availability.tsv`, plus `labs/vm/systems.json` (for enable commands) and `availability_overrides.tsv` (for `clash:` reasons). All wording and classification is done there, in pure Python, so it can be tested. It ships one compact JSON object to the page. A small page script, `AVAIL_SCRIPT`, fills an empty slot on each card. The script also adds the decode-box suffix and draws the "all systems" table. The map's `cmdRow` gets one extra `cmdx` field for the key-command badge.

**Tech Stack:** Python 3 stdlib (build), plain JavaScript and CSS inside the single offline `index.html`, and `unittest`.

**Spec:** `docs/superpowers/specs/2026-11-27-availability-site-design.md`, which refines §7 of `docs/superpowers/specs/2026-11-20-command-availability-design.md`. Read both. Where they differ, the 27 November document wins.

## Global Constraints

- `index.html` must stay ≤ 15,950,000 bytes. Part 2 adds at most 80 KB (81,920 bytes) to `index.html`; it was 15,504,762 bytes at commit 1d4f36c.
- Nothing in `avail_site.py` names a system. The systems, their order, labels and install commands come from the `availability.tsv` header (G4).
- Build inputs are exactly `availability.tsv`, `labs/vm/systems.json` (only `extra_repo.enable`) and `availability_overrides.tsv` (only the `clash:` rows' reasons). All three are committed.
- Every drawn availability element carries the class `no-index`.
- Text from the override file is HTML-escaped and stripped of control characters before it reaches the page.
- Cards in `commands/windows-and-macos.md` get no availability line (main spec §5).
- Light and dark themes: use theme tokens only (`var(--fg)`, `var(--fg-dim)`, `var(--border)`, `var(--accent)`, `var(--accent2)`, `var(--danger)`, `var(--mark)`, `var(--bg2)`, `var(--bg3)`).
- NEVER run handbook troubleshooting commands on the host.
- No personal names, home paths or emails in any committed file.
- Work on `main`. Commit locally after each task, and **never push**. Commit messages end with `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.
- Tests are pure: `python3 -m unittest discover -s tests`, no network, no Docker.

## Review Focus

1. **A card mixing fine and exception names** (for example `systemd-detect-virt`, `dmidecode`, `lspci`, `sensors`, `ipmitool`). Only the exception names get lines. Identical rows merge into one line. The card never also says "On every system checked". Tested in Task 1.
2. **Override reasons with `<`, `&`, quotes or control characters.** They must render as text, never as HTML. Tested in Task 1 (escaping in Python) and Task 2 (the script uses `textContent`).
3. **A name whose cells are all `?`, or a card with no probed names.** It gets nothing: no line, no "On every system checked", no badge. Tested in Task 1.
4. **Search.** Typing `Debian`, `BusyBox` or `not packaged` into the site search must not return availability text. Tested in Task 2.
5. **Focus mode and Back.** A key-command badge on focus mode's end card opens the card, and browser Back returns to the focused section. A wrapper popover closes on Escape and on an outside click. Checked by the Task 3 browser verification.

---

### Task 1: `avail_site.py`, the data, wording and classification (Python only)

**Files:**
- Create: `avail_site.py`
- Test: `tests/test_avail.py`

**Interfaces:**
- Consumes:
  - `labs/vm/probelib.py`: `parse_tsv(text) -> (systems: list[dict], table: dict[name, dict[sys_id, status]])` (each system dict has `id`, `label`, `install`); `parse_overrides(text, extra_repos)`; `wrappers_used(line) -> list[str]`; `PLAIN_NAME`.
  - `command_decoder`: `load_cards(here) -> (families, cards)`, where each card has `id`, `keys`, `family`/`file`, and `command_words(words)`, `segments(line)`.
- Produces:
  - `load(here) -> dict`: `{"systems": [{"id", "short", "label", "install", "enable"}], "table": {...}, "clash": {(name, sys_id): reason}}`.
  - `kind(row: dict[str, str]) -> str`: one of `"fine"`, `"install"` (install first), `"differ"` (not on every system), `"note"` (exceptions, but none actionable: only `root`/`bb`/`bash`/`other`), `"none"` (all `?` or no row).
  - `card_names(card) -> list[str]`: the first word of each `Match:` key, unique, in key order.
  - `line(names: list[str], data) -> str`: the exceptions-only sentence for one group of names with identical rows. Plain text, not HTML.
  - `card_lines(card, data) -> list[str]`: the merged lines for one card, or `["On every system checked ✓"]`, or `[]`.
  - `card_kind(card, data) -> str`: `"differ"` if any name is `differ`, else `"install"` if any is `install`, else `""`.
  - `command_badge(cmd: str, index, sub_tools, data) -> tuple[str, str]`: `(kind, wrapper)`. `kind` is `"i"`, `"n"` or `""`. `wrapper` is the wrapper name when a wrapper decided the badge, otherwise `""`.
  - `payload(here) -> dict`: the object shipped to the page (Task 2).
  - `AVAIL_JSON_MAX = 81_920`.

- [ ] **Step 1: Write the failing tests** in `tests/test_avail.py`. Use a small synthetic TSV and override text built inside the test (`tempfile`), plus one test against the committed data.

```python
SYS = ["a-1", "b-2", "c-3"]   # synthetic ids; labels "Alpha Linux 1", "Beta 2", "Gamma 3"

def test_kind_rules(self):
    self.assertEqual(A.kind({"a-1": "y", "b-2": "sh", "c-3": "y"}), "fine")
    self.assertEqual(A.kind({"a-1": "pkg:x", "b-2": "vendor", "c-3": "-"}), "install")
    self.assertEqual(A.kind({"a-1": "y", "b-2": "pkg:x", "c-3": "y"}), "differ")
    self.assertEqual(A.kind({"a-1": "y", "b-2": "clash:vendor", "c-3": "y"}), "differ")
    self.assertEqual(A.kind({"a-1": "root", "b-2": "bb", "c-3": "other"}), "note")
    self.assertEqual(A.kind({"a-1": "?", "b-2": "?", "c-3": "?"}), "none")
    self.assertEqual(A.kind({"a-1": "other", "b-2": "pkg:x", "c-3": "other"}), "install")

def test_wording_per_status(self):        # one assertion per status, with the exact spec wording
    # "As root only on Alpha (not on a normal user's PATH)", "Beta: BusyBox version (fewer options)",
    # "Gamma: bash builtin, this system's shell is not bash", "Not installed on Alpha, Beta (install x)",
    # "Not installed on Gamma (install x from contrib)", "Alpha: from its vendor's repository",
    # "Beta: another family's tool", "Gamma (not packaged)"

def test_clash_is_its_own_sentence_with_the_reason_verbatim(self):
    # row a-1: "clash:vendor", reason 'cracklib <owns> /usr/sbin/packer & "more"'
    # line contains 'a different program answers to "packer".' and the reason with < & " intact (plain text)
    # and never merges with another name's group

def test_identical_rows_merge_and_fine_names_are_silent(self):
    # card with names p, q (identical pkg rows) and r (fine): one line starting "p, q:"; no line for r;
    # "On every system checked ✓" absent

def test_all_fine_card_and_unprobed_card(self):
    # all fine -> ["On every system checked ✓"]; all names "?" or missing from the table -> []

def test_short_labels_fall_back_on_clash(self):
    # labels "Rocky Linux 9.9", "Fedora Linux 45" -> "Rocky", "Fedora"; two labels starting "Ubuntu" -> full labels

def test_windows_macos_cards_get_nothing(self):   # committed data: every card in windows-and-macos.md -> []

def test_command_badge_and_wrapper(self):
    # "sudo ss -ltnp" with ss fine and sudo "differ" -> ("n", "sudo"); "nmap -sV x" with nmap install -> ("i", "")
    # a word that is "differ" beats a wrapper that is "install"

def test_no_system_name_in_source(self):
    src = open(os.path.join(ROOT, "avail_site.py")).read().lower()
    for word in ("ubuntu", "debian", "rocky", "fedora", "alpine", "epel", "contrib"):
        self.assertNotIn(word, src)

def test_payload_fits_the_budget(self):           # committed data
    blob = json.dumps(A.payload(ROOT), separators=(",", ":"), ensure_ascii=False).encode()
    self.assertLessEqual(len(blob), A.AVAIL_JSON_MAX)
```

- [ ] **Step 2: Run** `python3 -m unittest tests.test_avail -v`. Expected: FAIL (`No module named 'avail_site'`).
- [ ] **Step 3: Implement `avail_site.py`** with the interfaces above.
  - The `line()` wording comes from spec §5.1's table. Group systems with identical wording, in TSV order.
  - `payload(here)` returns `{"s": [[short, label, install, enable], ...], "n": {name: [code per system]}, "l": {card_id_without_cmd: [lines]}, "k": {card_id_without_cmd: "i"|"n"}, "c": {name: {sys_index: reason}}}`. Here `code` is the status string exactly as in the TSV. Include only names that appear on some card or key command. Keep `l` only for cards that have lines.
  - Escaping happens in the page via `textContent`. Python strips control characters from reasons, reusing `probelib`'s cleaning if one is exposed; otherwise use the same `[\x00-\x1f\x7f-\x9f]` rule.
- [ ] **Step 4: Run** `python3 -m unittest tests.test_avail -v`. Expected: PASS.
- [ ] **Step 5: Run the full suite** (`python3 -m unittest discover -s tests`), then commit: `git add avail_site.py tests/test_avail.py && git commit -m "Add avail_site: availability wording and classification for the site"` (with the trailer).

### Task 2: Cards and decode boxes on the page

**Files:**
- Modify: `avail_site.py` (add `AVAIL_CSS`, `AVAIL_SCRIPT` and `data_script(here) -> str`)
- Modify: `command_decoder.py`, in `decoder_markdown()`: add an empty slot per card, right after the `cmd-meta` paragraph (or after the heading when there is no meta): `<p class="cmd-avail no-index" data-card="{c['id']}"></p>`.
- Modify: `build_site.py`, in `render_page`: append `AVAIL_CSS` to `__SOURCE_CSS__`, and `data_script(HERE) + AVAIL_SCRIPT` to `__SOURCE_SCRIPT__`, after `DECODER_SCRIPT`.
- Test: `tests/test_avail.py`

**Interfaces:**
- Consumes: Task 1's `payload(here)`.
- Produces:
  - `window.__avail = {data, draw(slot), popover(name, anchorEl)}`. `popover` is used by Task 3.
  - The slot class `cmd-avail`.
  - The data element: `<script type="application/json" id="avail-data">…</script>`. It is parsed once and is never search-indexed.

- [ ] **Step 1: Write the failing tests:**

```python
def test_every_linux_card_has_one_slot_and_mac_cards_none(self):
    md = cd.decoder_markdown(ROOT)
    # one '<p class="cmd-avail no-index" data-card="cmd-…">' per non-windows-and-macos card; none for those cards

def test_page_carries_the_data_and_script_once(self):
    page = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()   # after a build
    self.assertEqual(page.count('id="avail-data"'), 1)
    self.assertIn("window.__avail", page)

def test_availability_text_is_not_in_the_page_source(self):
    # the drawn sentences (e.g. "Not installed on") do not appear outside the avail-data JSON
    # and the script, so the search index (built from the live DOM, skipping .no-index) cannot see them

def test_size_budget(self):
    self.assertLessEqual(os.path.getsize(os.path.join(ROOT, "index.html")), 15_950_000)
    # and index.html grows by at most 81_920 bytes over the 15,504,762-byte baseline
```

- [ ] **Step 2: Run** the new tests after `python3 build_site.py`. Expected: FAIL.
- [ ] **Step 3: Implement.**
  - **`AVAIL_SCRIPT`:**
    - On idle, fill every `.cmd-avail[data-card]` from `data.l`.
    - After the lines, add a `<details class="av-all no-index">` with a summary of `Show all N systems ›`, where N is the length of `data.s`. It opens to a table:
      - one row per system, using its full label;
      - cells with `y`, `root`, `bb` or `sh` read `yes`, `yes, as root only`, `BusyBox version` or `shell builtin`;
      - `pkg:X` shows `<install> X` as `<code>`;
      - `extra:R:X` shows the enable command labelled "on the fresh cloud image", then `<install> X`;
      - `clash:` shows the reason, then the HOW wording;
      - `vendor`, `other` and `-` are written in words;
      - `?` leaves the row out.
    - Also fill copies inside decode boxes when a box is opened (`DECODER_SCRIPT` clones cards). Either fill before cloning, or fill the clone's slot.
    - Add the box suffix to each `details.cmd-sec` summary, counting its cards by `data.k`: `· N install first · M not on every system`. Show only the parts above 0. A card counts once, as "not on every system" when both apply.
    - Use `textContent` for all data text.
  - **`AVAIL_CSS`:** small, dim lines like `.cmd-used`; a compact table. Use theme tokens only.
- [ ] **Step 4: Run** `python3 build_site.py` (it must end with "no warnings"), then `python3 -m unittest tests.test_avail -v`. Expected: PASS.
- [ ] **Step 5: Verify in a browser.**
  - Serve the repo with `python3 -m http.server 8199 --bind 127.0.0.1` and stop it afterwards. Don't touch Docker.
  - Check the cards `lsb_release`, `packer`, `zfs`, `smem` and `ss`, and one decode box.
  - Search `Debian` and `not packaged`: no availability hits.
  - Check light and dark themes, and the console for errors.
- [ ] **Step 6: Run the full suite, then commit.**

### Task 3: Key-command badges, the wrapper popover, docs and the gate

**Files:**
- Modify: `keycmd_site.py`, in `annotate()`: append `[kind, wrapper]` from `avail_site.command_badge` as a 4th `cmdx` field: `[summary, safety, ids, kind, wrapper]`.
- Modify: `build_site.py`, in the map script's `cmdRow(c, x)`: if `x[3]`, add `h("button", {class: "av-b av-" + x[3], type: "button", ...}, x[3] === "i" ? "install first" : "not on every system")` after the safety badge.
  - With no wrapper, the click opens the first card id in `x[2]`, exactly as the existing Decode › link does (`jumpTo` inside the panel, a plain link on the focus end card).
  - With a wrapper (`x[4]`), the click calls `window.__avail.popover(x[4], button)`.
- Modify: `avail_site.py`: implement `popover(name, anchorEl)`, a small `role="dialog"` box with the name's line and the all-systems table. It closes on Escape, an outside click or a second click. Add its CSS.
- Modify: `labs/vm/README.md` (one paragraph: where the site shows the data), `recent_updated.md` (a new numbered section) and `PROGRESS-CHECKPOINT.md` (part 2 done; part 3 next).
- Test: `tests/test_avail.py`, `tests/test_keycmd.py`

**Interfaces:**
- Consumes: Task 1's `command_badge`, and Task 2's `window.__avail.popover`.
- Produces: `cmdx` rows with 5 fields. `focus_site.py` renders them through `M.cmdList` unchanged.

- [ ] **Step 1: Write the failing tests:**

```python
def test_cmdx_rows_carry_the_badge(self):          # tests/test_keycmd.py
    # after annotate(): every cmdx row has 5 fields; row[3] in ("", "i", "n"); row[4] is "" or a wrapper name
    # "sudo" appears as row[4] only when the effective word itself is not "differ"

def test_badge_counts_match_the_rule(self):        # tests/test_avail.py, committed data
    # recompute kinds from availability.tsv with kind(); every cmdx row's row[3] agrees with command_badge
```

- [ ] **Step 2: Run them.** Expected: FAIL.
- [ ] **Step 3: Implement** the `annotate()` change, the `cmdRow` badge, the popover and the docs.
- [ ] **Step 4: Run the gate:**
  - `python3 build_site.py`: "no warnings".
  - `python3 -m unittest discover -s tests`: OK.
  - `docker build --target handbook-build .`: 66 modules, no warnings, tests OK. This builds a project image only; don't touch running containers.
  - `python3 research/prepublish_scan.py artifact.html`: no new findings.
  - The size checks from Task 2.
- [ ] **Step 5: Verify in a browser** (port 8199 as in Task 2):
  - In the map panel, a topic with `sudo …` key commands, plus a topic with `nmap` or `kubectl`.
  - A badge click opens the card, and Back reopens the topic.
  - The wrapper popover opens, and closes on Escape or an outside click.
  - The same badges appear on a focus-mode end card, and Back returns to the focused section.
  - Light and dark themes. No console errors.
- [ ] **Step 6: Commit.**
