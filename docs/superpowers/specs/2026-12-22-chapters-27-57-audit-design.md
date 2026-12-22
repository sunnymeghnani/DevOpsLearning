# Chapters 27 to 57, first-user audit: design

Status: draft, 22 December 2026. The owner chose this audit as the next work; questions 1 and 2 below are open.

## Why

Chapters 01 to 26 and the 460 command cards follow the first-user rules (`2026-12-16-first-user-commands-design.md`): start with the simplest useful command, write `sudo` where root is needed, and say what to use on another system. Chapters 27 to 57 have never been checked against them. The owner's goal is "make sure everything is working as it is".

## What a survey found

A script parsed all 31 chapters on 22 December: 122,882 lines, 2,496 shell blocks, 8,855 command lines. The counts are candidates. In a sample of 56 hits, 26 were false, so every hit is read before it is changed.

| Rule | Candidates | Where most are |
|---|---|---|
| A block opens with a heavy command | 295 of 1,040 blocks | 29, 43, 52, 49 |
| `journalctl` without `sudo` | 78 lines, and up to 124 table rows with a bare `journalctl`, `dmesg` or `ss -p` | 27, 32, 41 |
| Tools of one Linux family, no word on the others | 133 sections, 51 of them only `ufw` | 35, 37, 41 |
| Debian paths or unit names only | 115 sections | 29, 27, 35 |
| Placeholders with no legend | one chapter | 48 |

Known faults, fixed first:

- `dnf history` without a subcommand fails on Fedora: chapter 27, lines 2219, 2229, 2237 and 6343. Use `dnf history list`.
- `helm --atomic` at 46:1816 does not mention the Helm 4 name, `--rollback-on-failure`.
- Checked in a VM, then fixed: `iostat -x` without `-y` (five places), `nc -vz` without `-w` (four places), the `sops -e` and `-d` forms (four places), and the table at 57:126.

## Rules

The rules of the first design apply. The owner's standing rules settle these points:

- `journalctl` on the system journal gets `sudo`, as in chapters 01 to 26.
- A chapter whose shell is already root (Proxmox, OPNsense) says so once; its lines get no `sudo`.
- What no lab can run is checked against official documentation, saved under `research/` with its link and date.
- All 31 chapters are in scope. Those with almost no commands (34, 40, 54 to 57) come last: tables and prose only.
- Heading ids do not change. Sample output changes only with a new run.

## Open questions for the owner

1. **Other Linux systems.** Recommended: one short table at the top of each Ubuntu-based chapter with the package, service, path and firewall names on the other systems, plus a line inside a section only where its command fails elsewhere. The alternative is a note in every flagged section, which repeats the same words more than 100 times and makes the page larger.
2. **Simplest command first in the problem chapters (41 to 52).** Recommended: add the plain form only where the filter hides something the reader must learn to read. The alternative is a plain form before every heavy first command, about 150 more lines.

## Batches

Each batch: read every hit, fix, run what a VM can run, gate, a separate review, a local commit. One batch and one heavy job at a time.

| Batch | Chapters | How it is checked |
|---|---|---|
| 0 | known faults above, across chapters | VM, official pages |
| 1 | 27, 28 Linux and networking basics | VM, all five systems |
| 2 | 41, 42 host and network problems | VM; OPNsense from its documentation |
| 3 | 32, 49 performance, monitoring | VM; stack images |
| 4 | 29, 35, 43 web servers, deployment, proxies | VM |
| 5 | 30, 44, 45 Docker, Swarm, Dokploy | VM; Dokploy from its documentation |
| 6 | 31, 46 Kubernetes | documentation, or a cluster if one fits in a VM |
| 7 | 38, 51 databases, backup | VM for PostgreSQL and MySQL |
| 8 | 37, 48 security, Wazuh | VM for hardening; Wazuh from its documentation |
| 9 | 33, 47, 52, 53 CI/CD, daily work | mostly documentation |
| 10 | 36, 39, 50 AWS, architecture, Proxmox | documentation |
| 11 | 34, 40, 54 to 57 tables and prose | reading |

## Tests

- From batch 0, for all chapters: `iostat -x` has `-y`, `nc -z` has `-w`, `dnf history` has a subcommand.
- After each batch its chapters join the `sudo` guard in `tests/test_first_user.py`, which accepts only 01 to 26 today.
- "Simplest first" and "names the other systems" stay review lists: a script is wrong too often to block a build.

## Size

The page may grow only within the 15,950,000-byte limit, and the command visuals use part of the same room. Each batch states its bytes; a batch that does not fit stops and goes to the owner.
