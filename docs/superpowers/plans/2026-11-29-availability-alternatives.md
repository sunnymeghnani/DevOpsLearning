# Works-Everywhere Alternatives (Part 3): Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** For every word that decides a "not on every system" key-command badge, show a command that works on all five probed systems. Each command is proven by running it offline in each system's throwaway VM, or else the row explains why no single command works everywhere.

**Architecture:**
- A hand-written `availability_alt.tsv` has four columns: name, alternative, values, note. `labs/vm/probelib.py` parses and validates it.
- A new offline probe pass (`vmctl.py probe --alts`) runs each alternative, with its placeholder values substituted, in each VM as a separate unprivileged user created in the guest (as built; the default user has passwordless sudo/doas). It writes `availability_alt_proof.tsv`.
- `avail_site.py` ships only the rows proven on every system, and draws a "Works everywhere" line on the card and in the popover.

**Tech Stack:** Python 3 stdlib (build and orchestration), POSIX sh (the guest), page JS/CSS inside the offline `index.html`, and `unittest`.

**Spec:** `docs/superpowers/specs/2026-11-29-availability-alternatives-design.md`, which refines §8 of `docs/superpowers/specs/2026-11-20-command-availability-design.md`. Read it together with the part 2 design (`2026-11-27-availability-site-design.md`).

## Global Constraints

- **Host:** nothing is installed on the host, and no handbook command or alternative runs on it. Proofs run only inside probe VMs in the runner container `devops-handbook-vm`.
- **Runner container:** its flags stay as they are (`--cap-drop ALL`, `--security-opt no-new-privileges:true`, `--read-only`, no published ports, `--memory 3g`). One VM at a time. No `--privileged`, no `docker ... prune`. `tests/test_vm_verify.py::test_orchestrator_rules` must keep passing.
- **Alternatives pass, offline:** it boots each system with `restrict=True`, on a separate boot from the online package pass. A system that cannot boot offline gets `?` in its column, and the report says why.
- **Alternatives pass, how commands run:** the exact shown alternative with `values` substituted, run as a separate unprivileged user created in the guest (as built; not the default user, who has passwordless sudo/doas) with a short timeout. Nothing starting with `sudo`/`doas`/`su`, and no `>` into a system path.
- **Logs and reports:** everything written to a report or a kept log goes through `vmctl.scrub()`. Guest text is cleaned of control characters.
- **Site:**
  - An alternative is shown only when every probed system is `ok` in `availability_alt_proof.tsv`.
  - All wording is built in Python. The page uses `textContent`, `mk()` and `no-index`.
  - Nothing names a system (G4).
- **Size:** part 3 adds at most 20 KB (20,480 bytes) to the availability assets (data plus script plus CSS). `index.html` must stay ≤ 15,950,000 bytes.
- **Repo hygiene:** the repository is public, so no personal names, home paths or host names go in any committed file.
- **Git:** work on `main`, commit locally after each task, and **never push**. Commit messages end with `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.
- **Tests:** they are pure (`python3 -m unittest discover -s tests`), with no network, Docker or VM.

## Review Focus

1. **Placeholder injection.** A `values` entry with a space, `;`, `$` or a quote must be rejected, because substitution must never change the command's shape. Tested in Task 1.
2. **An alternative whose first word is `root` somewhere, or missing.** It is rejected at validation, because the proof runs as a normal user. Tested in Task 1.
3. **A system that fails to boot offline.** Its column is `?`, every alternative is hidden on the site, and the other systems still run. Tested in Task 3.
4. **A command that hangs or needs input** (e.g. `top`, or `cat` with no file). The timeout yields `fail`, never a hang. Tested in Task 3.
5. **Proof drift.** If a row's alternative is edited after a proof, the old proof must not count: the proof file stores the exact substituted command, and the site requires a match. Tested in Task 4.

---

### Task 1: The alternatives file format, its validation and coverage (Python only)

**Files:**
- Modify: `labs/vm/probelib.py`
- Create: `availability_alt.tsv`, containing only a header comment explaining the four columns and the rules
- Test: `tests/test_alt.py`

**Interfaces:**
- Consumes: `probelib.parse_tsv`, `PLAIN_NAME`; `avail_site.command_badge` / `kind` for coverage.
- Produces:
  - `parse_alt(text: str, table: dict) -> list[dict]`. Each dict has `name`, `alternative`, `values: dict[str, str]`, `note`. It raises `ValueError` with the line number on any rule break.
  - `substitute(alternative: str, values: dict[str, str]) -> str`: replaces each capital placeholder (`\b[A-Z][A-Z0-9_]{1,}\b`) with its value.
  - `ALT_NOTE_MAX = 110`.
  - `VALUE_RE = re.compile(r"[A-Za-z0-9._/:-]+\Z")`.

- [ ] **Step 1: Write the failing tests** in `tests/test_alt.py`. Use a synthetic `availability.tsv` table, with systems `a-1`, `b-2` and `c-3`, built inside the test:

```python
def test_valid_row_and_dash_row(self):
    rows = P.parse_alt("lsb_release\tcat /etc/os-release\t\tsame facts, no codename line\n"
                       "systemctl\t-\t-\tAlpine uses OpenRC: rc-service NAME status\n", TABLE)
    self.assertEqual(rows[0]["values"], {})
    self.assertEqual(rows[1]["alternative"], "-")

def test_placeholders_need_exactly_matching_values(self):
    ok = P.parse_alt("dig\tgetent hosts HOST\tHOST=localhost\tno DNS server detail\n", TABLE)
    self.assertEqual(P.substitute(ok[0]["alternative"], ok[0]["values"]), "getent hosts localhost")
    for bad in ("dig\tgetent hosts HOST\t\tx\n", "dig\tgetent hosts HOST\tHOST=localhost X=1\tx\n",
                "dig\tgetent hosts HOST\tHOST=a;b\tx\n", "dig\tgetent hosts HOST\tHOST=$(id)\tx\n"):
        with self.assertRaises(ValueError): P.parse_alt(bad, TABLE)

def test_first_word_must_be_y_bb_or_sh_everywhere(self):
    # first word "root" on one system -> ValueError; missing -> ValueError; "bb" on one -> ok

def test_forbidden_shapes(self):
    # alternative starting sudo/doas/su -> ValueError; "> /etc/x" -> ValueError; note > 110 -> ValueError;
    # name without a row -> ValueError; duplicate name -> ValueError

def test_every_differ_word_has_a_row(self):          # committed data
    # every word deciding a "n" key-command badge (avail_site.command_badge over roadmap.json) has a row in
    # availability_alt.tsv. This test is EXPECTED to fail until Task 2 fills the file; mark it
    # @unittest.expectedFailure in Task 1, and Task 2 removes the marker.
```

- [ ] **Step 2: Run** `python3 -m unittest tests.test_alt -v`. Expected: FAIL (`parse_alt` is not defined).
- [ ] **Step 3: Implement** `parse_alt`, `substitute`, `ALT_NOTE_MAX` and `VALUE_RE` in `labs/vm/probelib.py`. Create `availability_alt.tsv` with only its header comment.
- [ ] **Step 4: Run** the tests. Expected: PASS, with the coverage test reported as an expected failure.
- [ ] **Step 5: Run the full suite, then commit.**

### Task 2: Draft the 42 rows (content; drafted by Fable 5.2)

**Files:**
- Modify: `availability_alt.tsv`
- Modify: `tests/test_alt.py` (remove the `expectedFailure` marker)

**Interfaces:**
- Consumes: Task 1's `parse_alt` rules; `availability.tsv`; each word's Decoder card (`commands/*.md`); and the roadmap key commands that use the word.
- Produces: a complete `availability_alt.tsv`, one row for each of the 42 "not on every system" deciding words. Task 3 proves it.

- [ ] **Step 1: List the 42 words.** Use the coverage test's own computation and record the list in the task report.
- [ ] **Step 2: Write one row per word.**
  - Each alternative is read-only and runs as a normal user, offline, and exits by itself.
  - Its first word must be `y`/`bb`/`sh` on all five systems per `availability.tsv`.
  - Prefer files under `/proc` and `/etc`, `getent`, `ip`, `ps`, `cat`, `awk`.
  - The note says what differs, in at most 110 characters.
  - Where no single command works on all five, write `-` with a reason that gives the per-system tip, e.g. `systemctl`: "Alpine uses OpenRC: rc-service NAME status".
  - Never invent a flag: when unsure whether BusyBox supports an option, choose a simpler command. Task 3 will prove it either way.
- [ ] **Step 3: Run** `python3 -m unittest tests.test_alt`. Expected: PASS, with the coverage test now passing.
- [ ] **Step 4: Commit.**

### Task 3: The offline proof pass

**Files:**
- Create: `labs/vm/probe_alt_guest.sh`
- Modify: `labs/vm/vmctl.py` (add `probe --alts`; a full `probe` runs it after the package pass on a separate offline boot), `labs/vm/probelib.py` (add `parse_proof` / `render_proof`), and `labs/vm/README.md`
- Create (generated): `availability_alt_proof.tsv`
- Test: `tests/test_alt.py`

**Interfaces:**
- Consumes: Task 1's `parse_alt` and `substitute`; Task 2's file; `vmctl`'s `VM`, `fetch_image`, `load_systems`, `scrub`, `run_probe`-style per-system isolation and `write_atomic`.
- Produces:
  - `availability_alt_proof.tsv`. Its header has one `#system` line per system, with id, date and sha256. Each row is `name<TAB>command<TAB>status-per-system`, where `command` is the exact substituted line that was run and each status is `ok`, `fail` or `?`.
  - `parse_proof(text) -> (systems, {name: {"command": str, "status": {sys_id: str}}})`.
  - A section in the probe report listing each `fail`, with the first stderr line (scrubbed and cleaned).

- [ ] **Step 1: Write the failing tests.**

```python
def test_proof_round_trip(self):
    # render_proof -> parse_proof gives back the same names, commands and statuses; '?' allowed

def test_guest_script_is_posix_and_times_out(self):
    # `sh -n labs/vm/probe_alt_guest.sh` exits 0; with a stand-in, a command that sleeps past the timeout
    # yields "fail" with a timeout reason, never hangs; a command printing nothing but exiting 0 yields "fail"

def test_offline_boot_failure_marks_column_unknown(self):
    # fake probe_one raising Abort for one system: that column is all '?', the other columns are filled,
    # the report names the reason
```

- [ ] **Step 2: Run them.** Expected: FAIL.
- [ ] **Step 3: Implement.**
  - The guest script reads one command per line on stdin and runs each in its own `sh -c` with `timeout` (or a BusyBox-safe equivalent). It prints `A <index> ok|fail <exit> <first stderr line>`, then a final `D done N`.
  - The host passes the commands through a file copied into the guest. They are never interpolated into a host shell.
  - Boot with `restrict=True`.
- [ ] **Step 4: Run the real pass:** `python3 labs/vm/vmctl.py probe --alts`.
  - Record `docker ps -a`, images and volumes before and after, and check that no runner container or overlay is left.
  - Report every `fail`. Fixing failed **rows** goes back to the Task 2 drafter, through the controller.
- [ ] **Step 5: Run the full suite, then commit** the code and the generated proof file.

### Task 4: The site, docs and gate

**Files:**
- Modify: `avail_site.py` (the payload gains `"a": {name: [alternative, note]}`, holding only rows whose proof is `ok` on every probed system and whose proof `command` equals `substitute(alternative, values)`, plus `-` rows as `["-", note]`; adds the card line and the popover line)
- Modify: `recent_updated.md`, `PROGRESS-CHECKPOINT.md` and `labs/vm/README.md`
- Test: `tests/test_avail.py`

**Interfaces:**
- Consumes: Task 1's `parse_alt` / `substitute`; Task 3's `parse_proof`; and part 2's `payload()`, `rebuild_lines` and `mk()`.
- Produces: under each word's availability line, either `Works everywhere: <code>alternative</code> (note)` or `No single command works everywhere: note`.

- [ ] **Step 1: Write the failing tests.**

```python
def test_alternative_shown_only_when_proven_everywhere(self):
    # synthetic proof: all ok -> in payload "a"; one fail -> absent; one '?' -> absent;
    # proof command differs from substitute(alternative, values) -> absent (drift)

def test_dash_row_shown_with_reason(self):
    # "-" rows appear as ["-", note] regardless of proof

def test_part3_assets_budget(self):
    # bytes added by "a" + the new script/CSS <= 20_480, measured against part 2's assets without "a"
```

- [ ] **Step 2: Run them.** Expected: FAIL.
- [ ] **Step 3: Implement** the payload key and the drawing.
  - **Card:** add the line under the word's own availability line. A word with an alternative but no exception line (e.g. one that is fine everywhere) shows nothing.
  - **Popover:** add the same line.
  - **Rendering:** all text goes in through `textContent`, inside `no-index` elements made by `mk()`.
- [ ] **Step 4: Run the gate.**
  - `python3 build_site.py` ends with "no warnings".
  - The full suite passes.
  - `docker build --target handbook-build .` builds the project image only and passes.
  - `python3 research/prepublish_scan.py artifact.html` finds nothing new.
  - The size checks pass.
- [ ] **Step 5: Verify in a browser.** Serve on 127.0.0.1:8199, then stop the server; don't touch Docker. Check:
  - the `lsb_release` card, a `-` row card (`systemctl`), and the sudo popover;
  - both themes;
  - search for "Works everywhere": no hits.
- [ ] **Step 6: Commit.**
