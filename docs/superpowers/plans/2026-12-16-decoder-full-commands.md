# Full per-system commands on the Decoder cards: Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** The 28 words with no works-everywhere command show, on their Decoder card and key-command popover, the full command for each system (tips proven in the offline probe VMs) and the full install commands, instead of one line of prose.

**Architecture:** A hand-written `availability_tips.tsv`, validated by `probelib.parse_tips`, is proven by the existing `probe --alts` pass (same offline VM boot, same guest script, each tip run only on the systems it lists) into a generated `availability_tips_proof.tsv`. `avail_site.payload` ships the proven tips as `"t"`; the page script draws them, plus install rows built from data it already has, under the word's line.

**Tech Stack:** Python 3 standard library, the page script (plain JS, tested in node by `tests/test_avail.py`), the probe runner (`labs/vm/vmctl.py`, Docker + KVM).

**Spec:** `docs/superpowers/specs/2026-12-16-decoder-full-commands-design.md`

## Global Constraints

- Only words whose `availability_alt.tsv` row is `-` get tips; at most four tip rows per word.
- `label` at most 60 characters; `command` printable ASCII; placeholders in capitals as in `availability_alt.tsv`, with `values` in its format (`NAME=value`, single spaces, values match `VALUE_RE`).
- `check` is `=` (run the command itself) or a read-only command for a normal user; whatever runs obeys the alternatives' rules: no sudo/doas/su, no redirect into an absolute path other than /dev/null, /dev/stdout, /dev/stderr. A `command` with `check` `=` must therefore not use sudo or doas.
- Nothing runs on the host: proofs run only in the offline probe VMs (`python3 labs/vm/vmctl.py probe --alts`).
- A tip is shown only when its proof row's command is the current substituted check and its status is `ok` on every system it lists.
- Page text, exact: `No single command works everywhere. On these systems:` (tips header), `Or install it:` (install header after tips), `Install it:` (install header with no tips, under the unchanged note line `No single command works everywhere: NOTE`).
- The whole availability JSON stays within `AVAIL_JSON_MAX` (81,920 bytes; 66,445 today), and the existing asset budget tests in `tests/test_avail.py` stay green unchanged; every added element carries `no-index`.
- Gate: `docker build --progress=plain --target handbook-build .` passes; the module text does not change.
- Commit messages end with `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`; never push.

## Review Focus

1. A tip listing a system whose proof is `?` (that VM could not boot, or the check changed since) must not be shown: pinned in Task 4.
2. A word with both tips and missing-package cells (`curl`: Alpine tip and `doas apk add curl`): tips block first, then `Or install it:`: pinned in Task 4.
3. An `extra:` cell (Rocky's EPEL for `ufw`): the install row shows the enable command before the install command, exactly as the "Show all" table does: pinned in Task 4.
4. A card line with several names sharing a row: each name's tips are headed by the name, as alternative lines are: pinned in Task 4.
5. A tip row edited after its proof (command or check changed): hidden until re-proven: pinned in Task 4; and a malformed row fails the build naming its line: pinned in Task 1.

---

### Task 1: The tips file and its parser

**Files:**
- Create: `availability_tips.tsv` (header comment only, no tip rows yet)
- Modify: `labs/vm/probelib.py`
- Test: `tests/test_alt.py`

**Interfaces:**
- Produces: `probelib.parse_tips(text: str, table: dict, alt_rows: list[dict], system_ids: list[str]) -> list[dict]`, each dict `{"id": "NAME.K", "name", "systems": [id, ...], "command", "label", "values": {..}, "check": str}` where `K` is the 1-based position of the row among its word's rows in file order and `check` is the command that the proof runs, values substituted (`substitute(command, values)` when the column is `=`, else `substitute(check_column, values)`). Constants `TIPS_FILE = "availability_tips.tsv"`, `TIPS_PER_WORD = 4`, `TIP_LABEL_MAX = 60`.

- [ ] **Step 1: Write the failing tests** in a new `class TipsParse(unittest.TestCase)` in `tests/test_alt.py`, using a small table and alt rows built as the existing tests there build them:
  - `test_valid_rows_parse`: two `systemctl` rows (`alpine` / `rc-service NAME status` / `is one service running` / `NAME=sshd` / `command -v rc-service`, and `alpine` / `rc-status -a` / `every service, by runlevel` / empty / `=`) give ids `systemctl.1`, `systemctl.2`, systems `["alpine"]`, and checks `command -v rc-service` and `rc-status -a`.
  - one test per refusal, each asserting `ValueError` whose message starts `availability_tips.tsv line N:`: wrong field count (six columns: name, systems, command, label, values, check); word whose alt row is not `-`; word with no alt row; unknown system id; a fifth row for one word; label of 61 characters; non-ASCII command; placeholder without value and value left over; `check` `=` on a command starting `doas`; a check that writes `> /etc/x`; a control character; rows not sorted by name.
  - `test_committed_tips_parse`: the committed `availability_tips.tsv` parses against the committed `availability.tsv` and `availability_alt.tsv`.

- [ ] **Step 2: Run them to see them fail**
Run: `python3 -m unittest tests.test_alt -v`
Expected: the new tests ERROR with `AttributeError: module 'probelib' has no attribute 'parse_tips'`.

- [ ] **Step 3: Implement `parse_tips` in `labs/vm/probelib.py`**, next to `parse_alt`, reusing its helpers (`_alt_values`, `PLACEHOLDER_RE`, `substitute`, `_alt_scan`, `_runs_privileged`, `ALT_REDIRECT_OK`, `ALT_PRINTABLE`, `CONTROL`) so the check is held to exactly the alternatives' rules; placeholders are matched against the command and the check together. Write `availability_tips.tsv`'s header comment in the style of `availability_alt.tsv`'s (what the file is, who checks it, the six columns, the rules above, that `#` and blank lines are skipped). Rows are data only, with no column-name row, like `availability_alt.tsv`.

- [ ] **Step 4: Run the tests to see them pass**
Run: `python3 -m unittest tests.test_alt tests.test_probe -v`
Expected: all OK.

- [ ] **Step 5: Commit**
```bash
git add availability_tips.tsv labs/vm/probelib.py tests/test_alt.py
git commit -m "Add availability_tips.tsv and its parser: full per-system commands for the words with no alternative"
```

### Task 2: Draft the tips (content; Fable 5.2)

**Files:**
- Modify: `availability_tips.tsv`

**Interfaces:**
- Consumes: `parse_tips` (Task 1) as the format check.

- [ ] **Step 1: Draft rows for each of the 28 words** of `availability_alt.tsv` with `-`. Sources, in this order: the word's `availability_alt.tsv` note, its `availability.tsv` cells, and how the handbook modules use the word (grep the modules); never memory alone. For each system where the word is missing or different, the command a reader types instead, ready to copy. A word whose only answer is "install it" gets no tip rows (the page builds install rows itself). Prefer `check` `=` when the command is read-only and works offline for a normal user; otherwise a check that proves the tool or file the command needs exists there (`command -v rc-service`, `test -r /etc/network/interfaces && echo ok`).

- [ ] **Step 2: Check the format**
Run: `python3 -m unittest tests.test_alt.TipsParse -v`
Expected: OK, including `test_committed_tips_parse`.

- [ ] **Step 3: Write the drafting report** listing per word: its rows, the source of each, and the words left with no rows and why.

- [ ] **Step 4: Commit**
```bash
git add availability_tips.tsv
git commit -m "Draft the per-system commands for the words with no alternative"
```

### Task 3: Prove the tips in the alternatives pass

**Files:**
- Modify: `labs/vm/probelib.py`, `labs/vm/vmctl.py`
- `availability_tips_proof.tsv` is created only by running the probe (Task 5), never by hand
- Test: `tests/test_probe.py`

**Interfaces:**
- Consumes: `parse_tips` (Task 1).
- Produces: `vmctl.TIPS_FILE`, `vmctl.TIPS_PROOF = ROOT / "availability_tips_proof.tsv"`; `vmctl.tip_commands(table: dict) -> list[tuple[str, str, list[str]]]` (tip id, substituted check, systems), sorted by id; `probelib.parse_proof(text, file="availability_alt_proof.tsv")` and `probelib.render_proof(systems, rows, head=PROOF_HEAD)` gain the keyword so the same format serves `availability_tips_proof.tsv` with its own `TIPS_PROOF_HEAD` (error messages name the file given). The tips proof file has the alternatives proof file's exact format; a tip's status on a system it does not list is `?`.

- [ ] **Step 1: Write the failing tests** in `tests/test_probe.py`:
  - `test_tip_commands_from_file`: a temporary tips file gives `[("systemctl.1", "command -v rc-service", ["alpine"]), ...]`.
  - `test_each_system_runs_only_its_tips`: with `prove_system` replaced by a fake that records its commands, the pass gives `alpine` the alternatives plus `systemctl.1`, and `ubuntu-24.04` the alternatives only.
  - `test_tips_proof_written_and_alt_proof_unchanged`: after a faked pass, `availability_tips_proof.tsv` (temporary path) parses with `parse_proof(..., file="availability_tips_proof.tsv")`, has `ok` for `systemctl.1` on alpine and `?` elsewhere, and the alternatives proof equals what it was without tips.
  - `test_render_proof_names_its_file`: a bad row rendered with `head=TIPS_PROOF_HEAD` and parsed with `file="availability_tips_proof.tsv"` raises a message starting `availability_tips_proof.tsv line`.

- [ ] **Step 2: Run them to see them fail**
Run: `python3 -m unittest tests.test_probe -v`
Expected: the new tests ERROR (missing names).

- [ ] **Step 3: Implement** `tip_commands`, the keyword arguments, and the pass: `alts_pass` builds each system's command list as the alternatives plus the tips that list that system (one guest run per system, one boot, as now), splits the results back by id, and writes `availability_tips_proof.tsv` with `assemble_proof` and `render_proof` the same way `write_alt_outputs` writes the alternatives proof (one atomic write each); tip fails appear in the same report under their tip id. Update the `probe --alts` help text and the `vmctl.py` usage docstring to name the tips.

- [ ] **Step 4: Run the tests to see them pass**
Run: `python3 -m unittest tests.test_probe tests.test_alt -v`
Expected: all OK.

- [ ] **Step 5: Commit**
```bash
git add labs/vm/probelib.py labs/vm/vmctl.py tests/test_probe.py
git commit -m "Prove the per-system commands in the alternatives pass, into availability_tips_proof.tsv"
```

### Task 4: Draw the tips and install rows on the cards

**Files:**
- Modify: `avail_site.py`
- Test: `tests/test_avail.py`

**Interfaces:**
- Consumes: `parse_tips`, `parse_proof(..., file=...)` (Tasks 1, 3).
- Produces: `avail_site.tips(here, data) -> dict[str, list[list]]`: `{name: [[[system index, ...], command, label], ...]}`, the proven tips only, in file order; `payload` gains `"t"` (only names in `"n"`); `avail_site.tip_parts(name, data, tips) -> list[list]`: the lines drawn under the name, each a list of `[kind, text]` with kind `"t"` text, `"c"` code, `"e"` the label before an enable command, exactly what the page script draws (the node tests compare the two).

- [ ] **Step 1: Write the failing tests** in `tests/test_avail.py`, building a temporary tree as the existing alternative tests do:
  - `test_tip_shown_only_when_proven_on_its_systems`: a tip `ok` on alpine is in `"t"`; the same tip with alpine `?` or `fail` is not; a tip whose proof command differs from its current check is not.
  - `test_no_tips_file_ships_no_tips`: no `availability_tips.tsv` or no proof file gives `"t": {}` and the old note line.
  - `test_tip_parts_tips_then_install`: for `curl` (Alpine `pkg:curl`, one proven Alpine tip `wget -qO- URL` / `fetch a page (BusyBox wget)`), `tip_parts` gives the header `No single command works everywhere. On these systems:`, the row `[["t","Alpine:"],["c","wget -qO- URL"],["t","fetch a page (BusyBox wget)"]]`, then `Or install it:` and `[["t","Alpine:"],["c","doas apk add curl"]]`.
  - `test_tip_parts_install_only_keeps_note`: a `-` word with no tips and a `pkg:` cell gives the note line `No single command works everywhere: NOTE`, then `Install it:` and its install rows.
  - `test_tip_parts_extra_repo`: an `extra:epel:ufw` cell on Rocky gives `[["t","Rocky:"],["e","on the fresh cloud image:"],["c", ENABLE],["t","then"],["c","sudo dnf install ufw"]]`, matching what `rows()` draws in the table.
  - In the node classes (`@unittest.skipUnless(shutil.which("node"), ...)`), `test_page_draws_tip_parts_for_every_card`: for every card and popover name with a `"t"` or `"a"` entry, the script's drawn parts equal `tip_parts`; and `test_tips_not_indexed`: every added element carries `no-index`.
  - `test_payload_fits_the_budget` stays as is and must pass with the committed tips.

- [ ] **Step 2: Run them to see them fail**
Run: `python3 -m unittest tests.test_avail -v`
Expected: the new tests ERROR (missing `tips`, `tip_parts`).

- [ ] **Step 3: Implement** `tips`, `tip_parts`, the `"t"` key, and in the page script the drawing under each `-` name's line (inside the existing `/*@alt-draw@*/` part, so `avail_script(alt=False)` still leaves part 3 out): systems as their short labels joined by `, ` and followed by `:`; install rows only for `pkg:` and `extra:` cells, built with the script's existing `inst()` and enable logic. Style the rows in `avail_css` after `.av-alt` (both themes, no external assets).

- [ ] **Step 4: Run the tests to see them pass**
Run: `python3 -m unittest tests.test_avail -v` then `python3 avail_site.py`
Expected: all OK; the payload line reports at most 81,920 bytes.

- [ ] **Step 5: Commit**
```bash
git add avail_site.py tests/test_avail.py
git commit -m "Show the proven per-system commands and the install commands on the Decoder cards"
```

### Task 5: Prove, build and check (controller)

- [ ] **Step 1:** Run `python3 labs/vm/vmctl.py probe --alts` (Docker + KVM, offline VMs, in the background). Expected: every system's `ok`/`fail` counts printed, `availability_tips_proof.tsv` written, the alternatives proof unchanged apart from dates. Any tip `fail`: send its row back to Task 2's drafter with the report's exit status and stderr, then re-run.
- [ ] **Step 2:** `docker build --progress=plain --target handbook-build .` passes; `docker build --target export --output type=local,dest=. .`; `python3 -I research/prepublish_scan.py index.html` gives 0 findings.
- [ ] **Step 3:** Open the page in the built-in browser: the `systemctl`, `curl`, `jq` and `ufw` cards and the `sudo` popover, both themes; screenshot for the owner.
- [ ] **Step 4:** Record in `recent_updated.md` and `PROGRESS-CHECKPOINT.md`; commit locally, no push.
