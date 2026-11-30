# Works-everywhere alternatives (part 3): design

Date: 29 November 2026. Status: approved by the owner (29 November), with two designer's calls after the builder check (§5 `values`, §6 offline boot).

This design refines §8 of `docs/superpowers/specs/2026-11-20-command-availability-design.md`. Where the two differ, this document wins. The main spec's §2 (goals and anti-goals), §3 (constraints) and §5 (status definitions) still apply. So do the part 2 design (`2026-11-27-availability-site-design.md`) and its code (`avail_site.py`).

## 1. Intent

Part 2 tells a reader, for example, that `lsb_release` is "not on every system". Part 3 gives them a command that **does** work on all five probed systems, where one exists:

```
lsb_release   Works everywhere: cat /etc/os-release   (same facts, no codename line)
```

Every alternative must be **proven**: it is actually run on all five systems by the probe's throwaway VMs, never assumed. When no single command works everywhere, the row says so and explains why. The reason gives the per-system tip, for example `systemctl` → "none: Alpine uses OpenRC (`rc-service NAME status`)".

## 2. Goals, non-goals, anti-goals

**Goals**
- A row in `availability_alt.tsv` for every word that decides a **"not on every system"** key-command badge (42 words on today's data).
- Each row is either:
  - a works-everywhere command, proven to run on all five systems; or
  - `-` with a reason, which may name the per-system tip.
- The alternative appears on the Decoder card and in the part 2 popover, next to that word's availability line.

**Non-goals**
- Alternatives for **"install first"** tools (`docker`, `kubectl`, `terraform`, …). They are missing everywhere, and the card already says how to install them. Rows for them are optional, and none are written now.
- Rewriting module prose. That is part 4.
- Behaviour equivalence beyond what the note states. The note says what differs, and the alternative is not claimed to be identical.

**Anti-goals** (part 3 has failed if any of these happen)
- An alternative that does not actually work on one of the five systems.
- An alternative that needs root, `sudo` or a network connection to prove itself.
- Anything run on the host. Every test runs only inside the probe VMs.
- `index.html` over 15,950,000 bytes, or part 3 adding more than 20 KB.

## 3. Owner's decision (29 November): option A

"Works everywhere" means **one command for all five systems**. A BusyBox version on Alpine counts, because the VM run proves the exact command line works there. If there is no shared command, the row is `-` and its reason carries the per-system tip (option B's tip, as reason text only).

This replaces the main spec's §8 test rule ("first word is `y` or `sh` everywhere"), which almost nothing would pass, since `cat` and `grep` are BusyBox on Alpine. The new rule is that the alternative's first word is present everywhere (`y`, `bb` or `sh`, but not `root`), **and** its test command succeeded in every VM.

## 4. Approaches considered

1. **Hand-written rows, proven by running them in the probe VMs** (chosen). The VMs from part 1 already boot each image, log in as the default user and run a guest script. One more pass runs each row's test command as that user, offline, and records the exit code and whether it printed anything.
2. **Proof from the data alone.** Check only that the first word is present in `availability.tsv`. This is cheaper, but it proves the program exists, not that this exact command line works (BusyBox options, file paths). Rejected, because it would break the "never wrong" anti-goal.
3. **Proof by running on the host.** Forbidden by the project rule that handbook commands never run on this machine.

## 5. The data file: `availability_alt.tsv`

One row per word. It has four tab-separated fields, hand-written and committed:

| Field | Meaning |
|---|---|
| `name` | the word, a `PLAIN_NAME` that has a row in `availability.tsv` |
| `alternative` | the command line shown to the reader. It may use placeholders in capitals (`NAME`, `HOST`, `FILE`), or `-` when there is none |
| `values` | the placeholder values used to prove the alternative, as `NAME=value` pairs separated by spaces (e.g. `HOST=localhost`), or empty when the alternative has no placeholders. The proof runs **exactly the shown alternative** with these values substituted, so the shown and tested lines can never drift apart (designer's call after the builder check). `-` when `alternative` is `-` |
| `note` | at most 110 characters. For an alternative, it says what differs ("same facts, no codename line"). For `-`, it gives the reason, naming the per-system tip |

**Validation at build time and in tests:**
- every field is present;
- the name has a row in the data;
- the alternative's first word is `y`, `bb` or `sh` on every probed system;
- every capital placeholder in the alternative has a value, and no value is left over; values are plain (`[A-Za-z0-9._/:-]+`), so substitution cannot change the command's shape;
- an alternative that cannot be proven this way (it never exits, needs input, or needs root) is written as `-` with a reason;
- the note is at most 110 characters;
- the substituted command never starts with `sudo`, `doas` or `su`, and contains no `>` into a system path.

A test also checks that every word deciding a "not on every system" badge has a row.

## 6. The proof: a new probe pass

`python3 labs/vm/vmctl.py probe --alts` (and part of a full probe run):
1. Boot each system **offline**: its own boot with the network cut (`restrict=True`, as the verify VM does), separate from the online boot the package pass needs. This is the designer's call after the builder check: "offline" is enforced, not left to the row author. If a system cannot boot or answer offline, its column is `?`, so none of its alternatives are shown (fails closed), and the report says why.
2. Run each non-`-` row's alternative, with its `values` substituted, as the default user with a short timeout. Each command runs in its own shell from a script copied into the guest, and is never interpolated into the host's shell.
3. Record per system: `ok` (exit 0 and some output), or `fail` with the exit code and the first line of stderr.

The results go to a committed file next to `availability.tsv`, `availability_alt_proof.tsv` (name, then one column per system: `ok` / `fail` / `?`), plus a section in the probe report.

The site shows an alternative **only if every probed system is `ok`**. A row that fails anywhere shows nothing, and the report lists it so a person can fix the row.

The probe VMs keep part 1's rules: an image check before boot, scrubbed logs, no installs, one VM at a time, and nothing left behind.

## 7. On the site

- **Card line** (part 2's availability line for that word): add a second line under it.
  - With a proven alternative: `Works everywhere: <code>alternative</code> (<note>)`.
  - With `-`: `No single command works everywhere: <note>`.
- **Part 2 popover:** the same line under the word's availability line.
- **Key-command badges and decode-box counts:** unchanged.
- **Data:** the payload gains a compact map from name to `[alternative, note]` (or `["-", note]`), for proven rows only.
- **Wording, escaping and search:** same rules as part 2. The wording is built in Python; the page writes text with `textContent`, uses `mk()` and adds `no-index`.
- **Budget for part 3:** at most 20 KB added to `index.html`. This is a separate budget from part 2's.

## 8. Who writes the rows

- **Drafting:** Fable 5.2 drafts the 42 rows (alternative, test and note), reasoning from each command's purpose in the handbook (its Decoder card and the key commands that use it).
- **Proof and fixes:** the VM pass proves each one, and rows that fail are fixed and re-proven.
- **Review:** a separate Fable 5.2 review checks every row's claim and note for accuracy.
- **Code:** Opus 5.5 builds the pass and the site code.

## 9. Left to the builder

- The exact guest script and how results come back. Follow `probe_guest.sh` and the package pass.
- The column layout of the proof file and the report section.
- Where the "Works everywhere" line sits relative to the "Show all N systems" table.
- Tests:
  - TSV validation;
  - the coverage of "not on every system" words;
  - the proof parsing;
  - "shown only when all ok";
  - wording and escaping;
  - the budget;
  - the G4 rule that no system names are hard-coded.

## 10. As built (30 November)

What the build changed from the text above:
- **Who runs the proof.** The default cloud user has passwordless sudo or doas, so the proof does not run as that user. The guest script creates a separate unprivileged user inside the throwaway offline VM, checks that `sudo -n true` and `doas -n true` both fail for it, and runs each alternative as that user.
- **The proof file** has a `command` column holding the exact line that ran (the alternative with its values substituted). The site shows an alternative only when that column equals the current alternative with its values, so editing an alternative or its values hides it until it is proven again.
- **`-` rows ship without a proof:** they have no command to run, so the site shows their reason whatever the proof file says.
- **Notes are tied to the data.** `availability_alt_reviewed.tsv` records each word's `availability.tsv` cells as they were when its note was last reviewed. A test fails, naming the word, when a probe run changes those cells; after re-reading the note, `python3 labs/vm/vmctl.py probe --notes-reviewed` records the new cells. The coverage test also runs both ways: a row whose word no longer decides a "not on every system" badge fails.
