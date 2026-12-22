# Command visuals: design

Owner's decisions, 22 December 2026: three kinds of visual (Q13), a box to type the command (Q14), the anatomy skill on a separate offline page with one figure first (Q15). "First figure out how to use it, then start the whole procedure with all commands."

## Why

A first-time user under pressure should see what a command looks at, what each piece of it means, and which line of its output matters. Research (`.scratch/command-anatomy/research-visual-explainers.md`): motion helps when the movement is the lesson; a still picture is as good otherwise; the command, the bad sign and the next action must read without motion or a click.

## Parts

| Part | Where | What |
|---|---|---|
| A. Command pieces | every card (460), in `index.html` | the "Read the command" line split into coloured pieces: program, action, option, value, target. Point at or tab to a piece and its row in the Part/Meaning table lights up, and the other way round. Built in the browser from the table already on the card, so cards add no bytes. A piece with no row stays plain; the 56 options without a row get one by hand. |
| B. Moving scenes | about 30 cards, about 8 shared scenes | network path, connections, DNS, TLS, firewall, SSH tunnel, rollout, signals. One player, one data block per scene, in the style of the approved mtr sample. |
| C. Typing box | the cards with a scene, and the figure page | the user types the command. Known pieces light up and the scene follows. An unknown option gets "this card does not explain X", never a guess. Labelled "simulation, example numbers". It runs nothing and sends nothing. |
| D. Explained output | `df`, `free`, `vmstat`, `iostat`, `journalctl`, `systemctl status`, `kubectl describe` | the card's own sample output, with the line that matters marked and one sentence on what it means. |
| E. Big figures | a separate offline page per figure, made with the anatomy skill | first the Linux server; more only after the owner has seen it. |

## Order

E (one figure) for the owner to judge, then A, D, B with C.

## The first figure: web01 on the bench

One rack server with its lid off, on a workbench. Each command lights the part it asks about. All numbers come from the cards' own sample output, so the figure and the handbook agree.

| Command | Part | What it shows |
|---|---|---|
| `df -h` | two drive sleds with a level gauge each | `/` 61%, `/data` 98% |
| `free -h` | memory modules with a level gauge | 7.8Gi total, 812Mi available |
| `top` | processor, cooler and fan, with a dial | 34.9 id, 37.3 wa: waiting for the disk |
| `sudo ss -ltnp` | a row of small port doors | 443 open to every address, 3306 only from this machine, 8081 open |
| `systemctl list-units --type=service` | a bank of switches with lamps | apache2 running, ufw exited, lab-fail failed |
| `sudo journalctl -u docker -e` | a paper strip printer | the "Failed to start docker.service" lines |

The panel beside it shows the command, the real sample output with the telling line marked, what it means and the next command. The caption says which parts are pictures only: a real server has no switches for its services, no paper printer, and its port numbers are not sockets on the case.

## Constraints

- `docs/constitution.md` holds: offline, nothing loaded from outside, contrast 4.5:1 in both themes, keyboard with visible focus, still under `prefers-reduced-motion`, colour never the only signal, no heading id changed.
- `index.html` stays under 15,950,000 bytes. A to D may add at most 40,000 bytes together; a scene that does not fit goes to the separate page.
- The anatomy kit is MIT licensed (Copyright (c) 2026 Ryan): its notice ships in the page and next to the source.
- Nothing is published to the anatomy gallery. No push without the owner's word.
- Text on a visual is plain and short; the smallest text on a phone is 12 px.

## Approaches considered

1. **The skill for every command.** Rejected: its smallest page is 127 KB.
2. **Own light engine only.** Fits, but the owner wants the rich figures too.
3. **Both (chosen).** Light pieces and scenes inside the handbook, rich figures on their own page.

## Not included

Running real commands, a scene for all 460 cards, 3D turning figures (the skill calls them beta).
