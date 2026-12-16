# Simplest Command First Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Every troubleshooting step in the cheatsheet, playbooks 21–26 and reference modules 01–18 leads with the plainest command and how to read it, then the advanced form with each flag explained, and every command runs as written (sudo where root is needed).

**Architecture:** Content edits to the Markdown modules, in seven batches by file group, driven by the audit's findings (F1–F47). A new guard test pins the owner's rules (mtr live first, sudo on root-only commands, headings unchanged) and grows one file list per batch. Facts the text will assert about a system are checked first in the offline probe VMs.

**Tech Stack:** Markdown modules, Python 3 `unittest`, `avail_content.py` helpers, `labs/vm/vmctl.py` (`prove_system`), Docker gate.

**Spec:** `docs/superpowers/specs/2026-12-16-first-user-commands-design.md`

**Findings (input to every batch):** `/home/sunny/handbook-scratch/first-user-audit/findings.md` (F1–F48, proposed text, sources), `research.md` (sources), `places_verdicts.tsv` (one row per place). Line numbers there are from commit 889f636: locate each place by its text, not its number.

## Global Constraints

- sudo on each command that needs root (the owner's decision); Alpine readers use `doas` per the table at the top of `19-cheatsheet.md`; the text does not repeat that table.
- mtr: the plain live form first (`mtr HOST`: run it live 30 to 60 s, read Loss% on the last row, q quits); the ticket form is `mtr -rwbc 100 HOST`; `-z` is explained as an extra ("which network owns a hop; it needs DNS to the internet and shows AS??? without it").
- Each changed place: "Start here" plain form + how to read its output, then the advanced form introduced by why you would want it, one plain line per flag.
- Keep every existing sample output, "Why this step (now)", "Next step", warning and part-4 works-everywhere line; `python3 avail_content.py --check` stays clean and `--todo` prints nothing.
- Do not rename or reorder `#`/`##`/`###` headings (anchors, search and links depend on them).
- Example addresses stay in the documentation ranges (192.0.2.x, 198.51.100.x, 203.0.113.x); 8.8.8.8 only as "a public resolver to test the path to the internet".
- `index.html` stays under 15,950,000 bytes; the prepublish scan finds no new finding.
- Out of scope: F48 (BusyBox flags on Alpine) and the learning chapters 27–40, except the grouped lines F44–F46 the spec names.
- Nothing the handbook says to run runs on the host; facts come from the offline probe VMs. One heavy job (Docker build, VM pass) at a time.
- No push, no merge into `main`.

## Review Focus

1. A command moved below the plain form keeps its sample output and explanation right after it; a reader never sees output under the wrong command.
2. A part-4 works-everywhere line stays after the output it belongs to and still names a command its block runs (`avail_content.py --check`, in every batch).
3. `sudo` goes only on commands that need root (`ss -tuln` without `-p`, `df -h`, `ping` do not), never inside sample output or on prompts already shown as root (`#`).
4. A finding that claims a system behaviour (dmesg restricted, journal not persistent, `ssh` vs `sshd`) is worded from Task 1's VM facts; where the VM disagrees with the audit, the VM wins.
5. Headings and anchors are unchanged (Task 2's heading snapshot test).

---

### Task 1: Check the system facts in the offline VMs (controller)

**Files:** none in the repo. Output: `<workspace>/facts.md` (the plan's SDD workspace).

- [ ] **Step 1:** With `labs/vm/vmctl.py`'s `prove_system(system, commands, host_dir)` (offline boot, commands run as a user without sudo/doas, status `ok` = exit 0 and stdout), run on all five systems of `labs/vm/systems.json`, one VM at a time, these yes/no commands:
  - `dmesg_user`: `dmesg | head -n 1`
  - `dmesg_restrict`: `grep -qx 1 /proc/sys/kernel/dmesg_restrict && echo yes`
  - `journal_persistent`: `test -d /var/log/journal && echo yes`
  - `unit_ssh`: `systemctl cat ssh.service >/dev/null 2>&1 && echo yes`
  - `unit_sshd`: `systemctl cat sshd.service >/dev/null 2>&1 && echo yes`
  - `ptrace_scope1`: `grep -qx 1 /proc/sys/kernel/yama/ptrace_scope && echo yes`
- [ ] **Step 2:** Write `facts.md`: one table, fact × system, `ok`/`fail`, with the run's log directory. Expected: Ubuntu and Debian `dmesg_user` fail (the audit's claim); record what the VMs say either way.
- [ ] **Step 3:** For each fact that differs from the audit, add a ledger ruling naming the findings whose wording changes.

### Task 2: The guard test

**Files:**
- Create: `tests/test_first_user.py`
- Create: `tests/fixtures/first_user_headings.json`

**Interfaces:**
- Produces, at the top of `tests/test_first_user.py`:
  - `GUARDED: list[str]`: module files each batch adds itself to (starts empty); the mtr, sudo and sshd rules run over it.
  - `GUARDED_MTR: list[str]`: files outside 01–26 that only the mtr rule checks (Task 9; starts empty).
  - `ALLOWED: dict[tuple[str, str], str]`: (file, exact command line) → the reason a line the sudo rule would flag is right as written (e.g. `lsof -p $$` on your own shell). Each entry needs a reason; a reviewer reads them all.

- [ ] **Step 1: Write the tests.** Use `avail_content.sections`/`_fenced`/`_is_output` to read only command lines of shell fences (not sample output, not prose). Rules, each its own test method with a `subTest` per file and line:
  - `test_mtr_live_form_first`: in each `##`/`###` section, a command `mtr` with `-r`/`--report` must come after a plain `mtr` command in the same section (plain = no option other than `-n`, `-4`, `-6`).
  - `test_root_only_commands_have_sudo`: a command line that runs `dmesg`, `ss` with `p` in its option letters, `strace -p`, `lsof`, `du` on `/`, `iotop`, `tcpdump`, `ausearch` or `sshd -T` starts with `sudo `, `doas ` or a root prompt `# `.
  - `test_no_bare_sshd_unit`: no command `journalctl -u sshd` without a second `-u ssh`.
  - `test_headings_unchanged`: the `#`/`##`/`###` heading texts of every module in scope (01–26, not 17 or 20) equal `tests/fixtures/first_user_headings.json`.
- [ ] **Step 2:** Generate `tests/fixtures/first_user_headings.json` from the modules at this commit (a dict: file → list of heading lines).
- [ ] **Step 3:** Run `python3 -m unittest tests.test_first_user -v`. Expected: PASS (GUARDED is empty; the heading test passes on the snapshot). Then set `GUARDED = ["19-cheatsheet.md"]` temporarily and confirm `test_mtr_live_form_first` and `test_root_only_commands_have_sudo` FAIL on today's cheatsheet; set it back to empty.
- [ ] **Step 4:** Commit: `git add tests/test_first_user.py tests/fixtures/first_user_headings.json && git commit -m "Guard the first-user rules: mtr live first, sudo on root-only commands, headings unchanged"`

### Tasks 3–9: The batches

Every batch task has the same steps; only its files and findings differ.

- [ ] **Step 1:** Add the batch's files to `GUARDED`; run `python3 -m unittest tests.test_first_user -v`. Expected: FAIL on the places the findings list (if a rule passes already, say so in the report).
- [ ] **Step 2:** Apply each listed finding with the proposed text from `findings.md`, worded per Task 1's `facts.md` and the Global Constraints. A finding judged not to apply gets one line in the report with the reason (and no edit).
- [ ] **Step 3:** Run `python3 -m unittest tests.test_first_user -v` and `python3 avail_content.py --check`. Expected: PASS, clean.
- [ ] **Step 4:** Run the gate once: `docker build --progress=plain --target handbook-build .`. Expected: `no warnings`, `Ran N tests`, `OK`.
- [ ] **Step 5:** Commit the batch's files and `tests/test_first_user.py`, message `First-user commands, batch N: <files>`.

| Task | Files | Findings |
|---|---|---|
| 3 | `19-cheatsheet.md` | F1–F11 |
| 4 | `24-*.md`, `25-*.md` | F12, F13, F14, F15, F16, F17, and F44's places in 24 |
| 5 | `26-*.md` | F20–F31, and F33's place in 26 |
| 6 | `21-*.md`, `22-*.md`, `23-*.md` | F18, F19, F32, F33's places in 21–23 |
| 7 | `01-*.md` … `09-*.md` | F34–F39, F41, F42, F43 and F47 (sudo) in these files |
| 8 | `10-*.md` … `18-*.md` (not 17) | F38, F40, F42 and F47 in these files |
| 9 | the files F44, F45, F46 name outside 01–26 | F44, F45, F46 (add each touched file to `GUARDED_MTR`) |

### Task 10: Build, check, record (controller)

- [ ] **Step 1:** `docker build --target export --output type=local,dest=. .`; `python3 -I research/prepublish_scan.py index.html`. Expected: 0 personal/secret findings, 0 external loads, the same six public IPv4 addresses; `index.html` under 15,950,000 bytes.
- [ ] **Step 2:** In the built-in browser: playbook 24 Step 3 (mtr), 24 Step 2 (ping), the cheatsheet's network block, module 06's journalctl section, both themes; screenshots for the owner.
- [ ] **Step 3:** Record in `recent_updated.md` (§42) and `PROGRESS-CHECKPOINT.md`; commit locally, no push.
