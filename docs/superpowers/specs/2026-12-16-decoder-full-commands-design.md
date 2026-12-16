# Full per-system commands on the Decoder cards of the 28 words

Approved by the owner on 16 December 2026 ("Yes, build it"), after a text mockup of the `systemctl` and `jq` cards.
Builds on `2026-11-27-availability-site-design.md` (the cards) and `2026-11-29-availability-alternatives-design.md`
(the alternatives and their proof).

## Why

The 28 words with no works-everywhere command (`-` rows of `availability_alt.tsv`, `sudo` included) show one
line of prose on their Command Decoder card and in the key-command popover:
"No single command works everywhere: Alpine uses OpenRC: rc-service NAME status, rc-status -a for every
runlevel, rc-update show for boot". The owner: "many user need full command not refrence as he has to go
through full guide book". A reader on an unfamiliar system must get the exact command to type from the card
itself, ready to copy.

The owner also decided, the same day, that the module text gets no lines for these 28 words (they run at
1,121 places), and that `sudo` gets one per-system table at the top of `19-cheatsheet.md` (done, e8c8ce8).

## Goals

- Each of the 28 cards (and the popover of a word with no card, such as `sudo`) shows, under its availability
  line, the full command for each system that needs something different: the command as code, the systems it
  is for, and a few words on what it shows.
- Where the only answer is "install it", the card shows the full install command for each system that lacks
  the word, as code, on the card itself (today these sit only in the closed "Show all 5 systems" table).
- Nothing is written from memory: every shown command is checked on the systems it is shown for, in the
  throwaway offline probe VMs, never on the host.

## Non-goals

- No change to the module text, to `availability_alt.tsv`'s 13 proven alternatives or their line.
- No new systems; no Windows or macOS.

## Anti-goals

- A command shown for a system where it does not work.
- A card that grows so long the availability line is lost: at most four tip rows per word.

## Approaches considered

1. **Widen the note** (longer prose in `availability_alt.tsv`): no new data, but still prose, nothing to copy,
   and the 110-character note limit exists so the line stays short. Rejected: it is what the owner rejected.
2. **A new hand-written file of per-system commands, checked in the probe VMs, drawn as rows on the card**
   (chosen): each command is its own row, code-formatted, proven like the alternatives.
3. **Write the commands into the cards' Markdown source by hand**: no proof, and it would drift from the
   availability data. Rejected.

## The design

### Data: `availability_tips.tsv` (hand-written, drafted by Fable 5.2, reviewed)

One row per tip, tab-separated, sorted by word, at most four rows per word, only for words whose
`availability_alt.tsv` row is `-`:

- `name`: the word (must have a `-` row in `availability_alt.tsv`).
- `systems`: the system ids it is shown for, comma-separated, from the `#system` lines of `availability.tsv`.
- `command`: the full command to type, printable ASCII, placeholders in capitals as in `availability_alt.tsv`
  (NAME, HOST, URL, FILE). It may start with `sudo` or `doas` when the step needs root.
- `label`: what it shows or does, at most 60 characters ("is one service running").
- `values`: placeholder values for the check, as in `availability_alt.tsv`.
- `check`: `=` to run the command itself, or a read-only check command that a normal user can run (used when
  the command needs root, the network, or would change the system): for example `command -v rc-service`.

A parser in `labs/vm/probelib.py` validates every row (word, systems, ASCII, label length, placeholders and
values, the check obeying the same rules as an alternative: no sudo/doas/su, no writes into system paths), so
a broken row fails the build naming its line.

### Proof: `availability_tips_proof.tsv` (generated)

`python3 labs/vm/vmctl.py probe --alts` also proves the tips: on each system a tip lists, the check (or the
command, for `=`) runs exactly as an alternative does (offline VM, normal user without sudo or doas rights,
stdin /dev/null, 10 s, must exit 0 and print something). The results go to `availability_tips_proof.tsv` in
the format of `availability_alt_proof.tsv`. The page shows a tip only when it is `ok` on every system it lists
and the proof ran its current check.

### The page

- `avail_site.payload` gains `"t": {name: [[systems, command, label], ...]}` for the proven tips of the names
  in `"n"`. Systems are sent as indexes into `"s"`. Budget: the whole JSON stays within `AVAIL_JSON_MAX`
  (81,920 bytes; 66,445 today).
- Under a `-` word's line, the card shows "No single command works everywhere. On these systems:" and one row
  per tip: the systems' short labels, the command as code, the label. Then, when the word's row has `pkg:` or
  `extra:` cells, "Or install it:" and one row per such system with the full install command, built in the
  page from data it already has (`"s"` install templates and the row codes, as the "Show all" table does).
  When the word has neither tips nor install rows, the old note line stays.
- Rows are plain HTML with `no-index`, readable in both themes, copyable as text; the existing card and
  popover tests in `tests/test_avail.py` are extended to pin the new parts (Python and the node-run script
  build the same parts).

## Left to the builder

- Exact CSS of the rows (follow the existing `.cmd-avail` look, both themes, no external assets).
- Function names beyond `parse_tips` and the payload key `"t"`.
- How the proof pass shares code with the alternatives pass.
