# Command availability on the site (part 2): design

Date: 27 November 2026. Status: written for the owner's approval.

This document refines §7 of `docs/superpowers/specs/2026-11-20-command-availability-design.md`. Where the two differ, this one wins. Everything in that spec's §2 (goals, non-goals, anti-goals), §3 (constraints), §5 (status definitions) and §11 (decisions) still applies.

## 1. Intent

A reader runs a handbook command on another Linux system and gets "command not found". The probe (part 1) now knows, for 566 command names on five fresh systems, whether each name is there, and how to get it where it is not. Part 2 shows that knowledge where the reader meets commands:
- the Command Decoder cards;
- the "Decode the commands used here" boxes;
- the key commands of each roadmap topic.

The aim is to surprise no one, and never to say anything wrong.

## 2. Goals, non-goals, anti-goals

**Goals**

- Every Decoder card says, for each command name on it, where it may not work as the reader expects. A card whose names are all fine everywhere says so in one short line.
- The decode boxes and the key-command lists flag commands that may need installing, so the reader can see this without opening every card.
- Nothing in the code names a system. Systems, their order and their install commands come from the data (§7.5 of the main spec, G4).

**Non-goals**

- Part 3's "works everywhere" alternatives (`availability_alt.tsv`). This design must look right without them, and leave one obvious place for them later.
- A "my system" selector.
- A note under every code block.

**Anti-goals** (part 2 has failed if any of these happen)

- A line that is wrong, or worded so a reader would act wrongly. In particular:
  - a `clash:` name must never read as "installed";
  - an enable command must never be shown as if it works on any system.
- `index.html` over 15,950,000 bytes, or more than 80 KB added.
- Availability text showing up in the site search.
- Any regression in focus mode, the map panel or the existing card lines.

## 3. Constraints

- The page is one offline `index.html` (and `artifact.html`). No network at runtime.
- The data is read at build time from three committed files:
  - `availability.tsv`: the systems in file order, their labels and install commands, and every cell;
  - `labs/vm/systems.json`: only for each system's `extra_repo.enable` command, which the TSV header does not carry;
  - `availability_overrides.tsv`: only for the reason of each `clash:` row. The reason is written to name the program that is really there, so it is printed verbatim, through the existing control-character cleaning.
- There is about 450 KB of room left in `index.html`. The budget for part 2 is 80 KB.
- Light and dark themes. Desktop-first, but nothing may overflow badly at narrower widths.

## 4. Approaches considered

1. **Ship the data once and draw the lines on demand** (chosen). A compact JavaScript object keyed by command name: systems, then one short code per cell. The page script draws a card's lines when the card is shown. `DECODER_SCRIPT` already does this for "Used in".
   - Small: one copy of the data.
   - The text never exists in the page source, so search ignores it for free.
2. **Write the lines into every card at build time.** Simple, but cards are cloned into many decode boxes, so the text would repeat many times. That breaks the budget, and every line would need `no-index` handling.
3. **A separate "Availability" page or table.** Cheap to build, but it doesn't meet the reader where the command is, which is the whole point.

The owner picked approach 1 by agreeing to the design shown on 27 November.

## 5. What the reader sees

### 5.1 Decoder card: one line per command name that is not fine everywhere ("exceptions only", the owner's choice B)

A name is "fine everywhere" when **every** probed system is `y` or `sh`. `root`, `bb`, `bash` and every not-there status are exceptions; `?` cells are ignored.

The line names only the systems that differ, grouped by identical wording:

```
lsb_release   Not installed on Rocky, Fedora (install redhat-lsb-core) · Alpine (not packaged)
              Show all 5 systems ›
```

How each exception is worded on the line, with the short system label from the TSV header:

| Status | Wording on the line |
|---|---|
| `root` | `As root only on Debian (not on a normal user's PATH)` |
| `bb` | `Alpine: BusyBox version (fewer options)` |
| `bash` | `Alpine: bash builtin, this system's shell is not bash` |
| `pkg:X` | `Not installed on S… (install X)` |
| `extra:R:X` | `Not installed on S (install X from R)` |
| `vendor` | `S: from its vendor's repository` |
| `other` | `S: another family's tool` |
| `-` | `S (not packaged)` |
| `clash:HOW` | always its own sentence, never merged: `S: a different program answers to "NAME". <the override row's reason, verbatim> Get the intended tool: <HOW wording>` |
| `?` | nothing for that system. If every system is `?`, nothing at all |

"Show all 5 systems ›", which takes its number from the data, expands an inline table: one row per system, in TSV order. Each row holds:
- `yes` / `yes, as root only` / `BusyBox version` / `shell builtin`;
- or the exact install command: the system's install command from the TSV header plus the package, copyable like other inline code;
- for `extra:`, the enable command from `systems.json` first, labelled "on the fresh cloud image", then the install;
- for `clash:`, the name of the program that is really there, then how to get the intended one;
- `vendor` / `other` / `not packaged` in words.

A card whose names are all fine everywhere gets one line: `On every system checked ✓`. A card with no probed names gets nothing. Names on one card with identical rows share one line (`a2enmod, a2ensite, a2dissite: Not installed on …`).

**Short system label.** The first word of the TSV label (`Rocky Linux 9.9` → `Rocky`). If two systems share a first word, both use their full labels. The expanded table always shows full labels.

**Search.** The main Command Decoder module's cards are live DOM that the site search indexes, so every drawn availability element carries `no-index` (the decode boxes already do).

### 5.2 Two kinds of flag (owner, 27 Nov)

On real data, 161 names are missing from a fresh install of every big system, and 140 more are present on some systems and missing on others. One flag for both would sit on about 84% of key commands, so there are two kinds:

- **install first**: the name is not present on any probed system (no `y`, `root`, `bb`, `sh` or `bash` cell), and at least one cell is actionable. Examples: `nmap`, `kubectl`.
- **not on every system**: the name is present on at least one system and actionable on at least one other. This is the real surprise. Examples: `lsb_release`, and `sudo`, which is missing on Alpine.

An actionable cell is `pkg:`, `extra:`, `vendor`, `-` or `clash:`. `other` (another family's tool, e.g. `apt` on Fedora) is never actionable. The rules use only the data, so no system is singled out (G4).

### 5.3 Decode boxes

The collapsed summary of each "Decode the commands used here" box gains a short suffix that counts the box's **cards**, not the names on them, because a box carries card ids and the reader opens cards:

- `· 2 install first · 3 not on every system`
- Each part is shown only when its count is above 0. If a card has names of both kinds, it counts once, as "not on every system".

### 5.4 Key commands (map panel and focus-mode end card)

Next to the existing safety badge, a small badge, `install first` or `not on every system`, by the §5.2 rule. The command's effective word decides the badge. If that word is fine but a wrapper it uses is not (e.g. `sudo` on Alpine), the wrapper decides it, and `not on every system` wins over `install first`.

Clicking the badge opens the word's card, as the existing Decode › link does. A wrapper has no Decoder card (`sudo` and the other `command_decoder.WRAPPERS` have none), so for a wrapper the click opens a small popover drawn from the shipped data, with the same wording as a card line and the "all systems" table. No new card is written.

The badge goes everywhere `cmdx` rows are drawn: the map panel, and focus mode's "Key commands for this topic".

## 6. Decisions made in the conversation

- Choice B, exceptions only, with a click to see all systems (owner, 27 Nov).
- `root` and BusyBox count as exceptions on the card line (designer; the owner was shown this and can correct it).
- A name clash always gets its own sentence, naming the real program (designer, following the owner's 21 Nov decision).
- Enable commands appear only in the expanded view, labelled "on the fresh cloud image" (designer).
- Approach 1 (owner, by agreeing to the design).
- Two kinds of flag, `install first` and `not on every system` (owner, 27 Nov, after seeing that one flag would cover 84% of key commands).
- Designer's calls after the builder check:
  - the decode-box suffix counts cards;
  - a wrapper with no card gets a popover, not a new card;
  - the `clash:` sentence prints the override reason verbatim;
  - the short label is the label's first word;
  - `root` is worded "not on a normal user's PATH", since the cell does not record the directory;
  - drawn lines carry `no-index`;
  - names with identical rows are merged.

## 7. Left to the builder

- **The compact data format** (short codes per cell, systems listed once), how the page script draws and caches lines, and the CSS. Use theme tokens and the project's existing card-line styling.
- **Where exactly the line sits on a card.** It goes after the existing "Use instead of:" and "Safety" lines, and before "Used in", unless the card layout makes another spot clearly better.
- **How `avail_site.py` hooks into `build_site.py`.** Follow `keycmd_site.py`, and add one field to `cmdx` for §5.3.
- **Mapping a card's names** to `availability.tsv` rows, using the card's `Match:` names as the main spec §5 defines them.
- **Tests:**
  - the wording for every status;
  - grouping by identical wording;
  - the `clash:` sentence;
  - the "On every system checked" line;
  - the box count rule;
  - the badge rule (including wrappers);
  - no system name hard-coded in `avail_site.py`;
  - the size budget;
  - the availability text not being in the search index.
- **A browser QA** of real cards (`lsb_release`, `packer`, `zfs`, `smem`, `ss`), a decode box, the map panel and a focus end card, in both themes.
