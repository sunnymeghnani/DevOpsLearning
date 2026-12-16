# Simplest command first: the troubleshooting commands for a first-time user

Date: 16 December 2026. Branch: `first-user-commands` (from `decoder-full-commands`; `main` untouched).

## Intent

The owner: "why did you first tell user to use argument?? here i know we can use mtr 8.8.8.8 and we will go
through the result and will get where the loss is", then "the mtr was one example i gave check for all the
command ... make sure its perfect". A reader who opens a troubleshooting step should meet the plainest command
that answers the question, learn to read its output, and only then the advanced form, with each flag explained
in one plain line and the reason to use it. Every command must run as written on the systems it is shown for.

## Input

The audit in `/home/sunny/handbook-scratch/first-user-audit/` (`findings.md`, `research.md`, `summary.md`,
`places_verdicts.tsv`): 599 places checked, 540 fine, 40 change, 12 wrong; findings F1 to F48 with proposed text
and sources (man pages, vendor docs, BusyBox source).

## The owner's decisions (16 December)

1. **sudo on each command that needs root** (not one note per module). Alpine readers use `doas`, per the table
   at the top of `19-cheatsheet.md`; the text does not repeat that table.
2. **mtr ticket form is `mtr -rwbc 100 HOST`.** `-z` (AS numbers) is explained as an extra, "when you need to know
   which network owns a hop; it needs DNS to the internet and shows AS??? without it".
3. **Scope: the cheatsheet (19), the playbooks (21 to 26) and the reference modules (01 to 18)**, plus the grouped
   lines elsewhere that lead with the same report-first or outdated forms (F44 mtr, F45 `kubectl get events
   --sort-by`, F46 `iostat -xz` without `-y`). The learning chapters 27 to 40 are a later, separate pass.

## The rule for each changed place

- **Start here:** the plainest form first, with one line on how to read its output (for mtr: run it live 30 to
  60 s, read Loss% on the last row, q quits).
- **Then the advanced form**, introduced by why you would want it ("for the ticket", "busy server", "for
  scripts"), with one plain line per flag.
- Keep every existing sample output, "Why this step (now)", "Next step", warning and works-everywhere line (part
  4's lines and their guard stay as they are).
- Example addresses stay in the documentation ranges; 8.8.8.8 only as "a public resolver to test the path to the
  internet".

## Correctness before wording

A finding that says a command fails or misleads on a system is checked before the text says so, in the offline
probe VMs, never on the host: `sysctl kernel.dmesg_restrict` on each of the five, whether the journal persists
across reboots (`/var/log/journal`), `ssh` vs `sshd` unit names. If the VM disagrees with the audit, the VM wins.

## Out of scope (later, on the owner's go)

- F48: BusyBox flags on Alpine (`dmesg -T`, `iostat -x`, `ps aux`...). A note on the Alpine Decoder cards or a
  flag-level probe is its own piece of work.
- The learning chapters 27 to 40.

## How it gets built

Batches by file group (cheatsheet; playbook 24 and 25; playbook 26; playbooks 21 to 23; reference 01 to 09;
reference 10 to 18; the grouped lines elsewhere). Each batch: Opus applies the findings, the gate runs
(`docker build --target handbook-build .`, with `avail_content.py --check` clean), a separate Fable reviewer reads
every changed line against the findings and the sources, then commit. One heavy job at a time. Nothing is pushed
or merged until the owner says so.

## Done means

Every F1 to F47 place is changed or carries a recorded reason it was left; the gate passes; `index.html` stays
under its 15,950,000-byte cap; the prepublish scan finds nothing new; the mtr step and the cheatsheet are checked
in the browser in both themes; records in `recent_updated.md` and `PROGRESS-CHECKPOINT.md`.
