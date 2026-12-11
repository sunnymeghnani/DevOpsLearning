# Works-Everywhere Lines in the Module Text (Part 4): Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** In every module section that runs one of 13 commands that are not on every Linux system, show that command's proven works-everywhere alternative once, as a plain line after the code block, or record why the section gets no line. A test keeps it that way.

**Architecture:**
- A new top-level module, `avail_content.py`, is the finder and the guard. It uses the project's own parsing (`command_decoder`), lists every "place" (module, `##` section, word), recognises the added lines, reads the exceptions file and returns the guard's findings.
- The module files are edited by hand, in eight batches. Each place gets a line, or a row in `availability_alt_exceptions.tsv`.
- `tests/test_avail_content.py` runs the guard over the real modules. A `PENDING` list of not-yet-edited modules shrinks batch by batch and is removed at the end.

**Tech Stack:** Python 3 standard library and `unittest`; Markdown; Docker for the full build and test gate.

**Spec:** `docs/superpowers/specs/2026-12-01-availability-content-pass-design.md` (approved 8 December). It refines §8a of `docs/superpowers/specs/2026-11-20-command-availability-design.md` and reuses the part 3 design (`2026-11-29-availability-alternatives-design.md`). Executors read all three.

## Global Constraints

- **Who does what (owner's rule):** Fable 5.2 drafts every hand edit and does every review. Opus 5.5 builds the finder and the guard, and runs the gate. Each task below names its implementer and its reviewer. The reviewer is always a separate agent from the implementer.
- **Review before commit:** every batch of hand edits is reviewed by a separate Fable 5.2 reviewer **before** its local commit. Code tasks are reviewed after their commit, as in part 3.
- **Git:** work on `main`; commit locally after each task or batch; **never push**. A commit message ends with the `Co-Authored-By` line of the model that made the commit.
- **Host:** nothing is installed on the host, and no handbook command or alternative runs on it. No VM run is needed: the alternatives were proven in part 3.
- **Tests:** the host has no Python `markdown` library, so the full suite and the site build run only through Docker (`docker build --target handbook-build .`). Pure standard-library tests may run on the host, as in part 3: `python3 -m unittest tests.test_avail_content tests.test_alt tests.test_avail tests.test_probe tests.test_vm_verify`.
- **Site file:** `docker build --target export --output type=local,dest=. .` refreshes `index.html`. It must stay **below 15,950,000 bytes** (it is 15,586,926 now; one test uses a strict "less than").
- **Docker hygiene:** never prune, never touch other containers or images; remove only an image this build made.
- **Modules:** never change a code block or a sample output. No new sections, no restructuring. One line per word per `##` section.
- **The added line:** fixed lead-in `**Not installed here?** On any system: `, then the word's `alternative` from `availability_alt.tsv` as inline code, then the word's `note` in round brackets, unchanged. One physical line, its own paragraph (a blank line before and after).
- **Scope:** the 13 words `dig`, `ethtool`, `findmnt`, `hostnamectl`, `iostat`, `lsb_release`, `lsblk`, `lsof`, `namei`, `networkctl`, `pidstat`, `resolvectl`, `vmstat`. `bash`, the 28 words without an alternative, `17-windows.md`, `20-macos.md` and blocks labelled for macOS or Windows are out of scope.
- **Repo hygiene:** the repository is public: no personal names, home paths or host names in any committed file.
- **Writing:** every added or corrected sentence must be plain, exact and correct for a reader on any of the five probed systems.
- **Ledger:** the controller keeps `.superpowers/sdd/2026-12-08-availability-content-pass/progress.md` (git-ignored), in the style of the part 3 ledger. Batch reports go in the same folder.

## Decisions the design left to the plan (§9)

| Question | Decision | Reason |
|---|---|---|
| Where the finder lives, and its name | `avail_content.py` at the repository root; test file `tests/test_avail_content.py` | The other feature modules are at the root (`avail_site.py`). `probelib.py` is already over 1,000 lines and is about the probe. The file is inside the Docker build context, so the gate runs its tests. |
| The exceptions file | `availability_alt_exceptions.tsv` at the repository root | It sorts next to `availability_alt.tsv`, whose words it is about. |
| How a section is named in that file | The normalised heading that `command_decoder.h2_sections` returns (for example `2 block devices partitions`) | It is the finder's own key, so an edit to a heading's punctuation or markup does not make an exception stale. The finder's table prints it ready to copy. |
| How batches are cut | By module number, eight batches of 15 to 32 places; the first is a small pilot | Neighbouring modules share a style, and a batch stays one reviewable diff. Module 23 has 22 places in 5,827 lines, so it is a batch by itself. |
| How the guard recognises an added line | A line outside code fences that starts with the fixed lead-in. It must then match `LINE_RE` in full. Its word is the in-scope word whose note equals the text in brackets | `dig` and `resolvectl` share one alternative (`getent hosts HOST`), so the command cannot identify the word; the 13 notes are all different. No note contains a bracket or a backtick (checked). |
| Is the finder's table committed? | No. `python3 avail_content.py` prints it on demand | It carries line numbers, which go stale on every edit. The guard recomputes the places itself. Batch reports keep the table as it was for that batch, in the ledger folder. |

## Measured on 8 December (informal read-only run with the project's parsers)

- All 14 words, nothing skipped: **217 places, 150 sections, 43 modules** (the design's figures, confirmed).
- Without `bash`: 199 places. Skipped: 3 places in `20-macos.md` and 1 place whose only block is labelled `# macOS` (module 23, section 17, `iostat`). None in `17-windows.md`.
- **In scope: 195 places, 132 sections, 37 modules.** `README.md` has none. No module has two `##` headings with the same normalised text.
- Per word: `dig` 41, `lsof` 22, `vmstat` 20, `resolvectl` 19, `iostat` 17, `pidstat` 16, `findmnt` 15, `ethtool` 14, `lsblk` 12, `namei` 6, `networkctl` 6, `hostnamectl` 4, `lsb_release` 3.
- The first block of every place is a `bash` fence. 149 are followed directly by an unlabelled or `text` fence; 7 by a one-line label and then an unlabelled fence.
- 15 blocks run two or three of the words (33 places); 5 of them run both `dig` and `resolvectl`.
- 135 places have one block that runs the word; 60 have two or more, so "first block, or a later one" is a real choice.
- About 33 places are in a section that already shows something like the alternative.
- If every place got a line, the module sources would grow by 32,812 bytes. Module prose appears once in `index.html` (the search reads the page), so the page grows by roughly that plus markup: an upper bound of about 45 KB against 363,074 bytes of headroom.

## Review Focus

1. **A line between a command and its sample output.** The guard rejects an added line that is followed by an output fence, and one that is not reachable from a block that runs its word. Tested in Task 2.
2. **Two words, one alternative.** A block with `dig` and `resolvectl` gets two lines with the same command and different notes; each must count for its own word only. Tested in Task 2.
3. **Capital words that are not free placeholders.** `PRETTY_NAME` in the `hostnamectl` alternative is literal (its value is its own name), and `IFACE` appears in the `ethtool` note, so the command must keep `IFACE` too. Tested in Task 2.
4. **A malformed or misplaced lead-in.** A line with the lead-in but no closing bracket, a line wrapped over two lines, or a note that is no longer current is a finding; a lead-in inside a code fence is ignored. Tested in Task 2.
5. **A heading that changes.** A renamed section makes its exception stale (finding), and two sections of one module with the same normalised heading and a place are a finding. Tested in Task 2.
6. **The build reacting to the new prose.** Nothing known scans inline code in prose, but only the Docker gate proves it. Run after the pilot batch (Task 3) and at the end (Task 11).

---

### Task 1: The four items parked from part 3

**Implements:** Opus 5.5. **Reviews:** Fable 5.2.

All four are worth doing. They come first because part 4 copies 13 notes into about a hundred module lines, so the notes should be fully watched before that.

**Files:**
- Modify: `labs/vm/probelib.py` (`reviewed_rows`, `REVIEWED_HEAD`; new `note_words`)
- Modify: `labs/vm/vmctl.py` (`probe_notes_reviewed`)
- Modify: `tests/test_alt.py` (`reviewed_message` and the tests around it)
- Modify: `labs/vm/README.md` ("Notes are tied to the data"), `DOCKER.md` (one sentence)
- Regenerate: `availability_alt_reviewed.tsv`

**Interfaces:**
- Produces: `note_words(alt_rows: list[dict], table: dict) -> dict[str, list[str]]`: for each probed word that a note names, the sorted names of the rows whose note names it. A token is `[A-Za-z0-9][A-Za-z0-9._+-]*` with trailing dots removed; it counts when it has a row in `table` and is not the row's own name. No stop-word list: watching a word too many only costs a re-read.
- Changes: `reviewed_rows(alt_rows, table, ids)` returns the rows for the alternative words **and** for every key of `note_words`.
- Changes: `reviewed_message(changed, got, want, named)` in `tests/test_alt.py`, where `named` is `note_words`' result.

The four items:
1. **Snapshot watches only a word's own cells.** Real: the `ss` note names `netstat`, `curl` names `wget`, `timedatectl` names `date` and `chronyc`, `tracepath` names `traceroute`. On today's data the notes name 30 probed words that have no row of their own, so the snapshot grows from 42 to 72 rows. `availability.tsv` has not changed since 21 November and the notes were reviewed on 30 November, so recording those cells now is honest.
2. **Traceback in `probe --notes-reviewed`.** `P.render_reviewed` can raise `ValueError` outside the `try`. Turn it into `Abort`, so the command prints one `ERROR:` line and returns 1, with the file kept.
3. **Message for a removed word.** Today a word that left the file is told to "re-read its note". New wording, one line per changed word:
   - cells changed: `ss: reviewed {...}, now {...}`, plus ` (named in the note of X, Y)` when the word is watched because notes name it;
   - in the snapshot but no longer wanted: `X: no longer a row of availability_alt.tsv and no note names it: nothing to re-read`;
   - wanted but not in the snapshot: `X: not recorded yet: read the note that names it (Y) against its cells`.
   The closing sentence about `probe --notes-reviewed` stays.
4. **`DOCKER.md`, the Downloads bullet.** Replace "its VMs are online for the package index and run no handbook command." with: "its VMs are online for the package pass, which reads the package index and runs no handbook command; the alternatives pass then boots each system again offline and runs only the alternatives of `availability_alt.tsv`, as a user without sudo or doas rights."

- [ ] **Step 1: Write the failing tests** in `tests/test_alt.py` (synthetic `TABLE`, as the file already does):

```python
def test_note_words_finds_probed_words_named_in_notes(self):
    rows = P.parse_alt("ss\t-\t-\tOnly c-3 lacks it: cat lists them. Or use grep.\n", TABLE)
    self.assertEqual(P.note_words(rows, TABLE), {"cat": ["ss"], "grep": ["ss"]})   # "grep." counts; "ss" itself does not

def test_reviewed_rows_include_named_words(self):
    rows = P.parse_alt("ss\t-\t-\tuse cat\n", TABLE)
    self.assertEqual(set(P.reviewed_rows(rows, TABLE, ["a-1"])), {"ss", "cat"})

def test_the_message_for_removed_and_new_words(self):
    msg = reviewed_message(["cat", "old"], {"old": {"a-1": "y"}}, {"cat": {"a-1": "y"}}, {"cat": ["ss"]})
    self.assertIn("old: no longer a row of availability_alt.tsv and no note names it: nothing to re-read", msg)
    self.assertIn("cat: not recorded yet: read the note that names it (ss) against its cells", msg)

def test_probe_notes_reviewed_reports_a_refused_file_as_an_error(self):
    # X.P.render_reviewed replaced by a function raising ValueError("x"): X.main(["probe", "--notes-reviewed"])
    # returns 1, stderr has one "ERROR:" line and no "Traceback", the existing file is unchanged
```

Update `test_probe_notes_reviewed_writes_the_file_without_docker` and `test_the_message_names_each_word_and_the_fix` for the new signature.

- [ ] **Step 2: Run** `python3 -m unittest tests.test_alt -v`. Expected: the new tests FAIL (`note_words` is not defined).
- [ ] **Step 3: Implement** the three code changes, and update `REVIEWED_HEAD` and the README paragraph to say the file also holds every probed word a note names.
- [ ] **Step 4: Regenerate the snapshot:** `python3 labs/vm/vmctl.py probe --notes-reviewed` (files only: no VM, no container). Expected: 72 rows; `git diff availability_alt_reviewed.tsv` shows only the header comment and 30 added rows, with no existing row changed.
- [ ] **Step 5: Edit the `DOCKER.md` sentence** exactly as given above.
- [ ] **Step 6: Run** `python3 -m unittest tests.test_alt tests.test_avail tests.test_probe tests.test_vm_verify`. Expected: OK.
- [ ] **Step 7: Commit.**

```bash
git add labs/vm/probelib.py labs/vm/vmctl.py tests/test_alt.py labs/vm/README.md DOCKER.md availability_alt_reviewed.tsv
git commit -m "Watch the words a note names, and tidy three small items parked from part 3"
```

### Task 2: The finder, the exceptions file and the guard

**Implements:** Opus 5.5. **Reviews:** Fable 5.2.

**Files:**
- Create: `avail_content.py`
- Create: `availability_alt_exceptions.tsv` (header comment only)
- Create: `tests/test_avail_content.py`

**Interfaces:**
- Consumes: `command_decoder.handbook_texts`, `h2_sections`, `command_lines`, `segments`; `probelib.parse_tsv`, `parse_alt`, `PLACEHOLDER_RE`, `VALUE_RE`; `verifylib.SKIP_MODULES`, `platform_reason`. Standard library only (the test must run on the host).
- Produces (all in `avail_content.py`):

```python
LEAD = "**Not installed here?** On any system: "
LINE_RE = re.compile(r"\*\*Not installed here\?\*\* On any system: `([^`]+)` \(([^()]+)\)\Z")
OUT_OF_SCOPE = ("bash",)                       # has an alternative, left out by the design (§2)
OUTPUT_LANGS = ("", "text", "console", "output")
WINDOWS_LANGS = ("powershell", "ps1", "pwsh", "cmd", "bat")
EXC_FILE = "availability_alt_exceptions.tsv"
EXC_KINDS = ("covered", "not-applicable")
EXC_REASON_MAX = 110
PENDING = (...)                                # the 37 module file names listed under "Batches"; emptied batch by batch

@dataclass(frozen=True)
class Place:
    module: str        # "01-storage-disk.md"
    heading: str       # normalised, as command_decoder.h2_sections gives it
    word: str
    blocks: tuple      # 1-based line number of the opening fence of every in-scope block that runs the word
    after: int         # 1-based line the added line goes after, for the first block (see insert_after)

def scope_rows(alt_rows: list[dict]) -> dict[str, dict]          # name -> row: alternative != "-", name not in OUT_OF_SCOPE
def sections(md_text: str) -> list[tuple[str, int, str]]         # (heading, line number of the "## " line, body)
def block_words(block_md: str, words) -> list[str]               # in-scope words the fenced block runs, in order of first appearance
def insert_after(rows: list[str], close: int) -> int             # rows: the module's lines; close: 1-based line of a closing fence
def places(texts, words) -> list[Place]                          # texts: iterable of (file name, text)
def render_line(row: dict, command: str | None = None) -> str    # LEAD + `command or alternative` + " (" + note + ")"
def command_matches(row: dict, command: str) -> bool
def added_lines(md_text: str) -> list[tuple[int, str, str, str]] # (line number, heading, command, note); "" , "" when LINE_RE fails
def parse_exceptions(text: str) -> list[dict]                    # module, heading, word, kind, reason; ValueError with the line number
def check(texts, alt_rows, exceptions, pending=()) -> list[str]  # the guard's findings; [] when clean
def same_code(old_text: str, new_text: str) -> bool              # every fenced block, fence lines included, is unchanged and in order
def main(argv=None) -> int
```

Rules the signatures do not settle:
- **`sections`** walks the text as `h2_sections` does and adds the line number. A test pins that it returns the same headings and bodies.
- **Blocks** are found with the same regular expression and flags that `command_decoder.command_lines` uses for a fenced block (copy it from there), one block at a time, and each block's words come from `command_lines` and `segments` on that block. A test pins that, section by section, this finds the same in-scope words as `command_lines` on the whole section.
- **Out-of-scope blocks:** a module in `verifylib.SKIP_MODULES`; a block for which `verifylib.platform_reason(lines)` is not `None`; a fence whose language is in `WINDOWS_LANGS`.
- **`insert_after`:** start at the closing fence. Repeatedly look at the next non-blank line. If it is a label (not a fence, heading, list item, table row or quote; ends with `:`; at most 80 characters) and the next non-blank line after it opens a fence, look at that fence instead. If the fence's language is in `OUTPUT_LANGS` and `command_lines` yields nothing for it, move to its closing fence and repeat. Otherwise stop and return the current closing fence's line.
- **`command_matches`:** build the pattern from `row["alternative"]`. A placeholder (`PLACEHOLDER_RE`) is literal when its value in `row["values"]` equals its own name, or when the note contains it. Any other placeholder matches either its own name or one `VALUE_RE` value, the same at every occurrence. Everything else is literal.
- **`check`** returns one finding per problem, as `module: heading: word: what is wrong`:
  1. a line that starts with `LEAD` (outside fences) but does not match `LINE_RE`;
  2. a line whose note is not the current note of an in-scope word;
  3. a line whose command does not match that word's alternative;
  4. a line in a section with no place for its word, or a second line for the same word in a section;
  5. a line in the wrong position: walking up from it, over blank lines, other added lines, and output fences with their labels (the definitions of `insert_after`), the first other thing met must be a block that runs the word; and the first non-blank line after the run of added lines must not open an output fence or be a label followed by one;
  6. a place with neither a line nor an exception, or with both;
  7. an exception that matches no place, has a kind outside `EXC_KINDS`, or has an empty reason or one longer than `EXC_REASON_MAX`; exception rows not sorted by module, heading, word, or duplicated;
  8. two sections of one module with the same heading when either has a place;
  9. for a module in `pending`: any added line or exception (its places are not required yet).
- **`main`:**
  - no option: print the table, one row per place: module, heading, word, `blocks`, `after`, state (`line`, `exception:KIND`, `todo` or `pending`), the line numbers in the section, outside fences, where the word appears in prose (so the editor can check for an "always there" claim), and the line `render_line(row)` suggests;
  - `--module FILE` (repeatable) and `--todo` filter the table;
  - `--check` prints the findings and returns 1 when there are any;
  - `--same-code REV [--module FILE]` compares each module with `git show REV:FILE` through `same_code` (read-only `git`), prints the modules whose code blocks differ and returns 1 when there are any.
- **`availability_alt_exceptions.tsv`** starts with a `#` comment that explains the five tab-separated columns (module, heading, word, kind, reason), the two kinds, the 110-character limit, the sort order, and that `python3 avail_content.py` prints each place's module and heading ready to copy.

- [ ] **Step 1: Write the failing tests** in `tests/test_avail_content.py`. Synthetic module texts and rows are built inside the tests; the made-up rows are `{"name": "dig", "alternative": "getent hosts HOST", "values": {"HOST": "localhost"}, "note": "addresses only"}` and the like.

```python
class Finder(unittest.TestCase):
    def test_a_place_per_word_and_section(self):
        # two ## sections; "dig" in two blocks of the first, "lsblk" in the second, "dig" again inside ### of the first
        # -> exactly [Place(m, "one", "dig", (5, 12, 20), 7), Place(m, "two", "lsblk", (31,), 33)]
    def test_words_inside_wrappers_and_nested_commands_count(self):
        # "sudo lsblk", "docker exec web dig x", "$(dig +short x)" all give a place (the editor decides, not the finder)
    def test_out_of_scope(self):
        # bash is never a place; a block whose first line is "# macOS (Terminal)" is skipped; a ```powershell fence is
        # skipped; "17-windows.md" and "20-macos.md" give no place; a section whose only block is skipped has no place
    def test_insert_after_skips_sample_output(self):
        # bash block then ``` fence -> after the second fence; then ```text too -> after the third;
        # "Example:" label then ``` -> after it; ```yaml next -> stays; another ```bash next -> stays;
        # an unlabelled fence holding "$ dig x" (a command) -> stays; a heading or prose next -> stays
    def test_two_words_in_one_block_keep_first_appearance_order(self):
        # "vmstat 1 5; iostat -xz 1 3" -> block_words == ["vmstat", "iostat"], both places share `after`

class Lines(unittest.TestCase):
    def test_render_and_recognise(self):
        # render_line(row) == "**Not installed here?** On any system: `getent hosts HOST` (addresses only)"
        # added_lines finds it with its section; the same text inside a ``` fence is not found
    def test_command_matches(self):
        # "getent hosts HOST" and "getent hosts app.example.com" match; "getent ahosts HOST", "getent hosts a b",
        # "getent hosts $(id)" and "getent hosts HOST | head" do not
        # two-placeholder row "ls -ld / /DIR /DIR/FILE": "/etc" + "/etc/passwd" matches; "/etc" + "/var/passwd" does not
        # literal: {"alternative": "grep PRETTY_NAME /etc/os-release", "values": {"PRETTY_NAME": "PRETTY_NAME"}}
        #   matches only itself; note "speed is in /sys/class/net/IFACE/speed" keeps IFACE: "... /eth0/operstate" does not match

class Guard(unittest.TestCase):                      # each case: one synthetic module, check(...) == [] or one finding
    def test_clean_module(self): ...                 # a line for one place, an exception for another
    def test_missing_line_is_a_finding(self): ...
    def test_line_and_exception_together(self): ...
    def test_stray_and_duplicate_lines(self): ...    # section without the word; second line for the same word
    def test_dig_and_resolvectl_lines_count_for_their_own_word(self): ...   # same command, two notes, both places satisfied;
                                                     # remove one line -> the finding names the right word
    def test_changed_note_is_a_finding(self): ...    # the row's note edited -> the old line is "not a current note"
    def test_changed_command_is_a_finding(self): ...
    def test_malformed_line(self): ...               # no closing bracket; the note wrapped onto a second line
    def test_position(self): ...                     # line between the command block and its ``` output -> finding;
                                                     # line after a block that does not run the word -> finding;
                                                     # line after a LATER block of the section that runs the word -> clean
    def test_stale_and_bad_exceptions(self): ...     # no such place; kind "skip"; reason of 111 characters; unsorted; duplicate
    def test_duplicate_headings(self): ...
    def test_pending_module(self): ...               # no findings for its missing lines; a line or an exception in it is a finding
    def test_same_code(self): ...                    # prose added -> True; one character changed inside a fence -> False

class Committed(unittest.TestCase):                  # the real files
    def test_sections_agree_with_the_decoder(self):
        # for every handbook text: [(h, body) for h, _, body in C.sections(text)] == cd.h2_sections(text)
    def test_blocks_see_the_decoder_words(self): ... # per section, as described under "Blocks" above
    def test_exceptions_file_parses(self): ...
    def test_every_place_is_handled(self):
        # C.check(texts, alt_rows, exceptions, pending=C.PENDING) == [], with the findings as the failure message
    def test_pending_names_real_modules(self): ...   # every name in PENDING is a module that has at least one place
```

- [ ] **Step 2: Run** `python3 -m unittest tests.test_avail_content -v`. Expected: FAIL (no module `avail_content`).
- [ ] **Step 3: Implement** `avail_content.py` and create the exceptions file with its header.
- [ ] **Step 4: Run** the tests. Expected: PASS.
- [ ] **Step 5: Check the finder against the plan's figures.** Run `python3 avail_content.py | wc -l` and count per module. Expected: 195 places, 132 sections, 37 modules, and the per-module counts in "Batches" below. With `OUT_OF_SCOPE` emptied and the three skip rules off (a temporary local edit, not committed): 217, 150, 43. Any difference goes in the task report with the places that differ.
- [ ] **Step 6: Run** the host suites from Global Constraints. Expected: OK.
- [ ] **Step 7: Commit.**

```bash
git add avail_content.py availability_alt_exceptions.tsv tests/test_avail_content.py
git commit -m "Find every place a module runs a command with a works-everywhere alternative, and guard them"
```

---

## The batch procedure (Tasks 3 to 10)

**Implements (drafts the edits):** Fable 5.2. **Reviews, before the commit:** a separate Fable 5.2.

**Files, every batch:** the batch's module files; `availability_alt_exceptions.tsv`; `avail_content.py` (only the `PENDING` tuple: remove the batch's modules).

**For the editor.** For each place in `python3 avail_content.py --module FILE` (one `--module` per module of the batch), read the blocks the table lists and the prose lines it lists, then decide:

1. **Add the line.** Insert `render_line` output as its own paragraph after the line the table gives (`after`), with a blank line before and after. Use a later block of the section when the first one is a not-applicable use and a later one is covered. When a block runs two of the words, their lines follow each other in the order the words first appear.
   - A placeholder may be replaced by the section's own example value when the value is plain (`[A-Za-z0-9._/:-]+`), for example `getent hosts app.example.com`. Otherwise it stays in capitals.
   - `IFACE` (for `ethtool`) always stays in capitals, because the note names it. `DIR` and `FILE` (for `namei`) stay in capitals unless the section's path has exactly one directory level. `PRETTY_NAME` is literal.
   - The note is copied from `availability_alt.tsv` unchanged.
2. **Record an exception** in `availability_alt_exceptions.tsv`, kept sorted, with a reason of at most 110 characters that a reader of the file can check:
   - `covered`: the section already shows the word's proven alternative itself (the same command, apart from placeholder values) for the same purpose. A command that only resembles it does not count: add the line.
   - `not-applicable`: the alternative cannot stand in for what the section does with the word. The rule of thumb: if what the step needs is something the note says the alternative lacks, the use is not applicable. Defaults per word (the editor decides each place; the reviewer checks each):

   | Word | The alternative stands in for | Not applicable |
   |---|---|---|
   | `dig` | looking up a name's address: `dig NAME`, `dig +short NAME`, `A`, `AAAA` | `@server`, `+trace`, `+norecurse`, other record types (`MX`, `TXT`, `NS`, `SOA`, `CAA`), `-x`, query timing, `dig` run inside `kubectl run` or `docker exec` |
   | `resolvectl` | `query NAME`; `status` (the note says where the DNS servers are) | `flush-caches`, `dns IFACE …`, `revert`, `domain`, `statistics` |
   | `findmnt` | what is mounted, where, with which options | `--verify` |
   | `lsblk` | listing devices and sizes | a step that needs the tree, filesystem type, UUID, serial, model, `ROTA` or mount point |
   | `lsof` | `-p PID`: one process's open files | `-i` (ports), `+L1`, searching by file or directory, `-t` |
   | `vmstat` | a look at load, CPU split and memory | a step that reads `si`/`so` or `bi`/`bo`, or needs a line per second |
   | `iostat` | per-device counters (the note says to read twice) | none expected |
   | `pidstat` | busiest processes by CPU | `-d`, `-r`, `-w`, `-t`, a history of one PID |
   | `ethtool` | link state and error counters: `ethtool IFACE`, `-S` | `-i`, `-k`/`-K`, `-l`/`-L`, `-g` |
   | `hostnamectl` | `hostnamectl`, `--static` | `set-hostname` |
   | `lsb_release` | every use | none expected |
   | `namei` | `namei -l PATH` | none expected |
   | `networkctl` | `list`, `status` | `reconfigure`, `reload` |

   A section about macOS whose block has no `# macOS` label (module 22, section 12, `lsof`) is `not-applicable`: there is no `/proc` on macOS.
3. **Correct an "always there" claim** in the section's prose (never inside a code block), changing as few words as possible. List each corrected line in the batch report.

Anything that seems to need more than the line goes in the batch report, not into the module.

**Steps, every batch:**

- [ ] **Step 1: Save the table** for the batch's modules to `batch-N-table.txt` in the ledger folder, and note `BASE=$(git rev-parse HEAD)`.
- [ ] **Step 2: Make the edits** as above, and remove the batch's modules from `PENDING`.
- [ ] **Step 3: Check on the host.**
  - `python3 avail_content.py --check` prints nothing and returns 0.
  - `python3 avail_content.py --same-code "$BASE" --module FILE …` returns 0 (no code block or sample output changed).
  - `git diff --numstat -- FILE …`: the deleted-line count of each module equals the number of prose corrections the report lists for it.
  - `python3 -m unittest tests.test_avail_content tests.test_alt tests.test_avail` is OK.
- [ ] **Step 4: Write `batch-N-report.md`** in the ledger folder: per place, the decision (line, `covered`, `not-applicable`) and one reason; each prose correction with before and after; anything left for the owner. Do not commit.
- [ ] **Step 5: Review (separate Fable 5.2), on the uncommitted diff.** The reviewer reads every changed section in the module, not only the diff, and checks:
  - each line is true for that section's use, and reads plainly to someone on any of the five systems;
  - each `not-applicable` and `covered` reason is correct, and no place that should have a line was excused;
  - each example value is the section's own and is plain; nothing was added inside a fence; no personal name, path or host name;
  - each prose correction is right and minimal; no "always there" claim near the word was missed;
  - Step 3's commands, run again by the reviewer, give the same results.
- [ ] **Step 6: Fix** what the review found (same drafter), and have the reviewer re-check the fixes.
- [ ] **Step 7: Commit** with the batch's message.

```bash
git add FILE … availability_alt_exceptions.tsv avail_content.py
git commit -m "<the batch's message>"
```

## Batches

| Task | Batch | Modules (places) | Places |
|---|---|---|---|
| 3 | 1, pilot | 01 (7), 02 (1), 03 (2), 04 (2), 05 (1), 08 (2) | 15 |
| 4 | 2 | 10 (2), 11 (1), 13 (2), 16 (1), 19 (6), 21 (4), 22 (6) | 22 |
| 5 | 3 | 23 (22) | 22 |
| 6 | 4 | 24 (10), 25 (5), 26 (7) | 22 |
| 7 | 5 | 27 (13), 28 (9), 29 (2), 30 (2), 31 (4) | 30 |
| 8 | 6 | 32 (19), 35 (2), 36 (9), 37 (2) | 32 |
| 9 | 7 | 39 (5), 41 (14), 42 (9), 43 (1) | 29 |
| 10 | 8 | 45 (4), 46 (4), 48 (1), 49 (2), 50 (2), 51 (2), 52 (8) | 23 |
| | | **37 modules** | **195** |

Module file names: `01-storage-disk.md`, `02-network.md`, `03-cpu-performance.md`, `04-memory.md`, `05-processes.md`, `08-dns.md`, `10-users-permissions-security.md`, `11-packages.md`, `13-kernel-system.md`, `16-aws-cloud.md`, `19-cheatsheet.md`, `21-case-apache-443-dokploy.md`, `22-playbook-ports-inventory.md`, `23-playbook-slow-system.md`, `24-playbook-network-speed.md`, `25-playbook-site-down.md`, `26-playbook-containers-k8s.md`, `27-learn-linux.md`, `28-learn-networking.md`, `29-learn-webservers-proxies.md`, `30-learn-docker.md`, `31-learn-kubernetes.md`, `32-learn-performance-observability.md`, `35-deployment-patterns.md`, `36-learn-cloud-aws.md`, `37-learn-security-devsecops.md`, `39-learn-senior-architecture.md`, `41-problems-linux-systems.md`, `42-problems-network-dns-tls-vpn.md`, `43-traefik-and-reverse-proxies.md`, `45-dokploy-and-self-hosted-paas.md`, `46-problems-kubernetes.md`, `48-wazuh-and-security-tools.md`, `49-observability-stack-problems.md`, `50-problems-cloud-iac-proxmox.md`, `51-problems-databases-storage-backup.md`, `52-devops-day-to-day.md`.

### Task 3: Batch 1, the pilot (modules 01, 02, 03, 04, 05, 08)

Follow the batch procedure. Commit message: `Add works-everywhere lines to the reference modules 01 to 08`.

Then, because this is the first batch (**Opus 5.5 runs these; Fable 5.2 reads the result**):

- [ ] **Step 8: Run the Docker gate.** `docker build --progress=plain --target handbook-build .` Expected: `build_site.py` reports 66 modules and no warnings, and every test passes. Record the test count.
- [ ] **Step 9: Refresh the page.** `docker build --target export --output type=local,dest=. .`, then `stat -c %s index.html`. Record the size and the bytes added per line (growth divided by the lines added). Expected: growth of a few KB, far below the limit.
- [ ] **Step 10: Commit the page.** `git add index.html && git commit -m "Refresh index.html after the pilot batch"`. Remove only the image this build made.
- [ ] **Step 11: Owner checkpoint.** The controller shows the owner two or three pilot sections on the built page (for example module 01 section 2 and module 08 section 1) and asks whether the lead-in and the placement stay as they are (see "Questions for the owner"). A change to the lead-in is made in `LEAD`, `LINE_RE` and the pilot modules before Task 4 starts.

### Task 4: Batch 2 (modules 10, 11, 13, 16, 19, 21, 22)

Follow the batch procedure. Commit message: `Add works-everywhere lines to modules 10 to 22`.

### Task 5: Batch 3 (module 23)

Follow the batch procedure. Commit message: `Add works-everywhere lines to the slow-system playbook`.

### Task 6: Batch 4 (modules 24, 25, 26)

Follow the batch procedure. Commit message: `Add works-everywhere lines to the network, site-down and container playbooks`.

### Task 7: Batch 5 (modules 27, 28, 29, 30, 31)

Follow the batch procedure. Commit message: `Add works-everywhere lines to the learning modules 27 to 31`.

### Task 8: Batch 6 (modules 32, 35, 36, 37)

Follow the batch procedure. Commit message: `Add works-everywhere lines to modules 32 to 37`.

### Task 9: Batch 7 (modules 39, 41, 42, 43)

Follow the batch procedure. Commit message: `Add works-everywhere lines to modules 39 to 43`.

### Task 10: Batch 8 (modules 45, 46, 48, 49, 50, 51, 52)

Follow the batch procedure. Commit message: `Add works-everywhere lines to modules 45 to 52`.

---

### Task 11: Close the guard and run the gate

**Implements:** Opus 5.5. **Reviews:** Fable 5.2. The browser check is done by the controller.

**Files:**
- Modify: `avail_content.py` (remove `PENDING` and the `pending` parameter of `check`), `tests/test_avail_content.py` (remove the pending tests and the `pending=` argument)
- Regenerate: `index.html`

- [ ] **Step 1: Confirm `PENDING` is empty**, then remove it, the parameter and their tests. Run `python3 -m unittest tests.test_avail_content`. Expected: OK, and `python3 avail_content.py --todo` prints no place.
- [ ] **Step 2: Whole-pass code check.** `python3 avail_content.py --same-code <the commit before Task 3>` returns 0 for all 37 modules.
- [ ] **Step 3: Docker gate.** `docker build --progress=plain --target handbook-build .` Expected: 66 modules, no warnings, all tests pass. Record the test count.
- [ ] **Step 4: Refresh and measure.** `docker build --target export --output type=local,dest=. .`; `stat -c %s index.html` must print a number below 15,950,000. Record the size, the growth since 15,586,926, the number of lines added and the number of exceptions of each kind.
- [ ] **Step 5: Scan.** `python3 research/prepublish_scan.py artifact.html` and the same for `index.html`: no personal or secret finding, no external load.
- [ ] **Step 6: Browser check (controller).** Serve the folder on `127.0.0.1` on a free port with a temporary static server, then stop it; do not touch Docker. Check in both themes: one section with a single line; one block followed by two lines; one line that follows sample output; the search finds "On any system"; the Decoder card of `lsblk` still shows its "Works everywhere" line with the same note as the module line.
- [ ] **Step 7: Commit.** Remove only the image this build made.

```bash
git add avail_content.py tests/test_avail_content.py index.html
git commit -m "Guard every module place, and rebuild the page with the works-everywhere lines"
```

### Task 12: Records

**Implements (drafts):** Fable 5.2. **Reviews, before the commit:** a separate Fable 5.2.

**Files:**
- Modify: `recent_updated.md` (new section 39), `PROGRESS-CHECKPOINT.md` (new "read this first" section; the 30 November section becomes "kept for history"), `labs/vm/README.md` ("Works-everywhere alternatives": a short paragraph on the module lines)

- [ ] **Step 1: Write `recent_updated.md` §39**, "Command availability, part 4: works-everywhere lines in the modules", in the style of §38: what it is, with links to the design and this plan; how it is built (`avail_content.py`, the exceptions file, the guard); the numbers from Task 11 (places, lines, exceptions of each kind, prose corrections, bytes, test count); the list of changed modules; what was checked; what is next. Every number comes from the ledger, not from memory.
- [ ] **Step 2: Update `PROGRESS-CHECKPOINT.md`:** part 4 status, the commit range, how many commits `main` is ahead of GitHub (`git rev-list --count origin/main..main`), nothing pushed, and what is next (the owner's decision on the 28 words without an alternative and `sudo`, which the design leaves until the owner has seen this pass).
- [ ] **Step 3: Add to `labs/vm/README.md`:** the module lines repeat each word's note; the guard fails when a note or an alternative changes; the fix is to replace the old note text with the new one across the modules (it is a unique string), then run `python3 avail_content.py --check`. Also: a new section that runs one of the words fails the guard until it has a line or an exception.
- [ ] **Step 4: Review** (separate Fable 5.2): every number and file name is true at this commit; no personal name, path or host name.
- [ ] **Step 5: Commit.**

```bash
git add recent_updated.md PROGRESS-CHECKPOINT.md labs/vm/README.md
git commit -m "Record part 4: works-everywhere lines in the module text"
```

### Task 13: Final whole-branch review

**Reviews:** Fable 5.2 (a fresh agent). **Fixes:** Opus 5.5 for code, Fable 5.2 for module text and documents, each fix reviewed before its commit.

- [ ] **Step 1: Review everything from the commit before Task 1 to `HEAD`**, without `index.html`. The reviewer checks:
  - the design's goals and each anti-goal (§3), one by one, against the result;
  - a sample of at least 40 added lines across all batches, read in their sections, and every exception row;
  - the same word treated the same way across batches (for example `resolvectl status`, `vmstat` with `si`/`so`);
  - the guard: can a line be removed, moved between a command and its output, or duplicated without a test failing? Try each on a scratch copy, never in the repository;
  - Task 1's changes and the documents' numbers.
- [ ] **Step 2: Fix wave** for every Critical and Important finding; Minor findings are fixed or listed in the ledger with a reason.
- [ ] **Step 3: If a module or code file changed,** repeat Task 11 Steps 3 to 5, commit the refreshed `index.html`, and correct the numbers in the Task 12 documents.
- [ ] **Step 4: Close the ledger** with the commit range, the final numbers and "nothing pushed".

## Questions for the owner

1. **Should the lead-in name the command?** It is fixed as `**Not installed here?** On any system: …`. In 15 blocks that run two or three of the words, the reader sees two or three such lines and must tell from the note which command each replaces; in 5 blocks `dig` and `resolvectl` give two lines with the same command. Recommended: keep the approved text for the pilot, look at it on the page at the Task 3 checkpoint, and decide there.
2. **Pause after the pilot?** Recommended: yes (Task 3, Step 11), because a change to the look costs six modules then and 37 later.
