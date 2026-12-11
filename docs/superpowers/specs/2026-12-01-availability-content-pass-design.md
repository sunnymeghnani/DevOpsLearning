# Works-everywhere commands in the module text (part 4): design

Date: 1 December 2026. Status: approved by the owner on 8 December 2026.

This design refines §8a of `docs/superpowers/specs/2026-11-20-command-availability-design.md` (part 4, the content pass). Where the two differ, this document wins. The main spec's goals, anti-goals and constraints still apply, and so does the part 3 design (`2026-11-29-availability-alternatives-design.md`), whose proven alternatives this part reuses.

## 1. Intent

A DevOps engineer rarely chooses the operating system: it is whatever the client or employer runs. Parts 1 to 3 already tell the reader, on each Command Decoder card and in the key-command popover, where a command is installed and, for 14 commands, which command works on every probed system instead (Ubuntu 24.04, Debian 12, Rocky 9.9, Fedora 45, Alpine 3.24). But a reader following a module's steps reads the step, not the card. Part 4 puts the works-everywhere command into the module text itself, at the point where the reader meets the original command, so the steps still work on a system that lacks it.

## 2. Owner's decisions (1 December)

- **Scope: only the words that have a proven alternative** in `availability_alt.tsv`. The 28 words with no single works-everywhere command, `sudo` included, are left for a later decision, made after the owner has seen this pass in a few modules.
  - Of the 14 such words, **`bash` is left out** (designer's call after the builder check): its alternative, `sh -n FILE`, is a syntax check, while every one of its 18 uses in the modules runs a script or a shell (`bash script.sh`, `bash -c '…'`, a container shell). A syntax-check line there would mislead. So part 4 covers 13 words: `dig`, `ethtool`, `findmnt`, `hostnamectl`, `iostat`, `lsb_release`, `lsblk`, `lsof`, `namei`, `networkctl`, `pidstat`, `resolvectl`, `vmstat`.
- **Approach: a finder, hand edits, and a guard** (see §5): a script lists every place, a person-quality editing pass writes each line by hand, a reviewer checks it, and a test keeps the lines from being lost later.

## 3. Goals, non-goals, anti-goals

**Goals**
- In every **section** of a handbook module (a `##` heading of the files `command_decoder.handbook_texts` returns: the numbered modules and `README.md`, minus the Windows and macOS modules, see below) whose code blocks run one of the 13 words in a way its alternative can stand in for, the section shows that word's works-everywhere command once, next to the first such code block.
- Where the section's prose or a code comment says or implies the command is always there ("every system has", "built in"), the text is corrected.
- A place gets no added line, and is recorded as a reviewed exception with a reason, in two cases (designer's call after the builder check; it follows from the anti-goal "a wrong line"):
  - **covered**: the section already offers an equivalent command that works everywhere for the same purpose;
  - **not applicable**: the alternative cannot stand in for what the section does with the word. Examples found by the builder check: a use that changes state (`hostnamectl set-hostname`, `ethtool -K`, `networkctl reconfigure`, `resolvectl flush-caches`); a use the note itself rules out (`lsof -i :PORT`, `findmnt --verify`, `dig @server`, `dig +trace`); the word run somewhere else (inside `docker exec …` or `kubectl run …`).
  - When the first block that runs the word is a not-applicable use but a later block in the same section is one the alternative covers, the line goes after that later block.
- **Windows and macOS are out of scope**, as in the main spec: the finder skips `17-windows.md` and `20-macos.md`, and skips code blocks labelled as macOS or Windows elsewhere (the verify VM's `labs/vm/verifylib.py` already recognises those labels). "On any system" means the five probed Linux systems.
- A test keeps every place covered: a later edit that removes a line, or a new section that starts using one of the 14 words, fails until it is handled.

Measured on 30 November: the 14 words appear in **217 word-and-section places** across about 150 sections of 43 modules (before leaving out `bash`, the Windows and macOS modules and macOS-labelled blocks). Roughly 20 of those sections already show something close to the alternative, and the builder check found many not-applicable uses, so each place needs a judgement; a large share may end up as exceptions.

**Non-goals**
- The 28 words without an alternative, and `sudo`.
- Restructuring sections, adding sections, or rewriting prose beyond the added line and any correction of an "always there" claim.
- Editing code blocks or sample outputs (they were checked by the verify VM). The added line goes outside the code block.
- The Decoder cards (`commands/*.md`), interview packs, drills and labs: the cards already carry the alternative, and the rest are not module steps.
- Editing every use of a word: one line per section, not per use.

**Anti-goals** (part 4 has failed if any of these happen)
- An added command that is not the proven alternative (a different command, an extra option, a value that changes its shape).
- A line placed in a section that does not run the word, or more than one line for the same word in a section.
- A changed code block or sample output.
- `index.html` at or over 15,950,000 bytes (one existing test uses a strict "less than"), or the build or any test failing.
- Personal names, home paths or host names in any committed file.

## 4. What the reader sees

The added line sits after the code block that runs the word (see §3 for which block), as its own short paragraph. It never goes between a command and its sample output: when the command block is followed immediately by output fences (an unlabelled fence, or one labelled `text`, `console` or `output`, possibly after a one-line label such as `Example:`), the line goes after the last of them. A following config fence (`ini`, `yaml`, `nginx` and the like) or another `bash` block is not output, so the line goes before it (designer's call after the builder check: only 3 of the 217 places use an `Example:` label; about 159 are followed directly by an unlabelled or `text` fence).

```
**Not installed here?** On any system: `cat /proc/partitions` (block devices and their sizes in 1 KiB blocks only;
no tree, filesystem type, UUID or mount point)
```

- The lead-in is fixed text: `**Not installed here?** On any system: `.
- The command is the word's `alternative` from `availability_alt.tsv`. Its capital placeholders may be replaced by the section's own example value where that reads better (for example `getent hosts app.example.com` in a section about `dig app.example.com`), provided the value is plain (`[A-Za-z0-9._/:-]+`, the same rule as part 3); otherwise the placeholder stays in capitals.
- The text in brackets is the word's `note` from `availability_alt.tsv`, unchanged, so the module and the card say the same thing.
- When one code block runs two of the 14 words, two lines follow it, in the order the words first appear.
- The line is ordinary prose: it is searchable, unlike the card lines (that is intended; the reader may search "On any system").

This look is the designer's call; the owner can change the lead-in or the placement when reviewing this document.

## 5. How it is built

### 5.1 The finder (code)

A small script lists every place: module file, section heading, word, the line number of the first code block in the section that runs the word, and the line it would add (lead-in, alternative, note). It uses the project's own parsing (`command_decoder.handbook_texts`, `h2_sections`, `command_lines`, `segments`) so it sees the same words the site sees. It prints a table for the editors and is the single definition of "a place" for the guard.

### 5.2 The hand edits (content)

The edits are made module by module, in batches of a few modules each, so each batch is a separate, reviewable diff. For each place the editor decides one of:
- **add** the line, at the position the finder names (adjusting only if the first code block is not a sensible spot, for example a block that only shows output);
- **exception**, of one of the two kinds in §3 (`covered` or `not-applicable`): no line is added, and the place, the kind and a one-line reason are recorded in a committed exceptions file;
- **correct** an "always there" claim in the section, in addition to either of the above.

Rules for the editor: never touch a code block or sample output; never change the alternative command beyond plain placeholder values; keep the note text as it is in `availability_alt.tsv`; no new sections. When a place seems to need more than the line (for example a whole procedure that only works on systemd systems), the editor records it in the batch report instead of rewriting the section.

### 5.3 The guard (code)

A pure test, in the style of the part 3 tests:
- For every place the finder lists, the section contains an added line for that word whose command matches the word's alternative (literally, apart from plain placeholder values), or the place is in the exceptions file.
- Every added line in a module belongs to a place the finder lists (no stray or duplicated lines).
- Every exception still matches a place the finder lists (a stale exception fails), and has a reason of at most 110 characters.
- Every added line's bracketed text equals the word's current note in `availability_alt.tsv`, so a later change to a note is caught in both places.

The exceptions file is a small committed TSV next to `availability_alt.tsv`: module, section heading, word, kind (`covered` or `not-applicable`), reason.

## 6. Constraints

- **Host:** nothing is installed on the host and nothing from the handbook runs on it. No VM run is needed: the added commands are the part 3 alternatives, already proven on all five systems.
- **Build:** this host has no Python `markdown` library, so the site is built and the full tests run through Docker (`docker build --target handbook-build .`), and `index.html` is refreshed with `docker build --target export --output type=local,dest=. .`, as `DOCKER.md` describes.
- **Size:** at most about 200 lines of about 150 bytes each add roughly 30 KB; `index.html` (15,586,926 bytes now) must stay below 15,950,000 bytes.
- **Records:** the changed modules are listed in a new section of `recent_updated.md`; `PROGRESS-CHECKPOINT.md` is updated.
- **Git:** commit locally after each batch; never push.

## 7. Who does what (owner's rules)

- **Fable 5.2** writes the plan, drafts the hand edits (content), and reviews every batch and the code.
- **Opus 5.5** builds the finder and the guard, and runs the gate.
- A separate reviewer checks each batch before it is committed.

## 8. Approaches considered

1. **A finder, hand edits and a guard** (chosen by the owner). Careful: each place gets a judgement, wrong "always there" prose gets fixed, and the guard keeps the coverage from decaying. Slower: about 40 modules of hand edits.
2. **Lines inserted automatically at build time.** Fast and consistent, without touching the module files, but it cannot tell when a section already covers the case, cannot fix wrong prose, and reads as mechanical. Rejected by the owner.
3. **A line at every use.** Hundreds of repeated lines; noise. Dropped.

## 9. Left to the builder and the plan

- Where the finder lives and what it is called, and the name of the exceptions file.
- How the batches are cut (by module group, size, or both).
- How the guard recognises an added line (it may rely on the fixed lead-in).
- Whether the finder's table is committed as a report or only printed.

## 10. Builder check (1 December)

A reviewer read this design as a builder would and checked its numbers against the project (217 places, 150 sections, 43 modules: confirmed). Its three questions were settled as designer's calls, recorded above: a second exception kind, "not applicable", with `bash` left out of scope (§2, §3); Windows and macOS modules and labelled blocks skipped (§3); the line placed after any output fences that follow the command block (§4). It also corrected the sample note for `lsblk` (§4) and the size boundary (§3, §6).

## 11. Owner's decisions at the pilot (11 December)

The owner looked at the pilot batch (modules 01, 02, 03, 04, 05 and 08) on the built page and changed two things in §4. Where §4 differs, this section wins.

- **The lead-in names the command.** The line reads `**`WORD` not installed?** On any system: `ALTERNATIVE` (NOTE)`, for example ``**`iostat` not installed?** On any system: `cat /proc/diskstats` (raw counters since boot for each device, not rates per interval: read it twice and compare)``. A block that runs two of the words is followed by two lines that each say which command they stand in for.
- **The line goes after the output's explanation.** When the command block and its sample output are followed directly by prose that explains them (a paragraph, a list, a table), the line goes after that prose, before the next code block or heading, so the explanation is never read as describing the alternative. A label that introduces the next code block stays with that block.

A transcript of the block's own commands (an output fence holding `$ CMD` and its output) counts as sample output (builder's ruling during the build, from the §4 rule that the line never goes between a command and its output).
