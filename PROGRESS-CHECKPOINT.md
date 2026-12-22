# Progress checkpoint, 22 December 2026

Read this first when continuing on another machine. Everything listed below is committed. The full history is in `recent_updated.md`, and the project overview is in `PROJECT-SUMMARY.md`.

## Update, 22 December, 18:30 (shutdown): read this first

- **Live:** `main` on GitHub is at `5d3c79d`. Everything after it is local on `first-user-commands`. **The owner said: no push now.**
- **Main copy:** the pendrive; its backup is the copy under the home folder (`.claude/checkpoint.sh`).
- **Done:** command visuals (`recent_updated.md` section 43), typing box fixed and checked. Page limit 16,050,000 bytes (owner, 22 December).
- **Audit of chapters 27-57, Task 0:** known errors fixed (`c1157a1`, `dbca771`, `9bd0f76`); review fixes in `54fefbb`: every firewall rollback is now three blocks (arm and check, enable, cancel after a login test). `54fefbb` still needs a short re-review.
- **Also done:** `nc` with a time limit in chapters 01 to 26 and the cards, and a wider test (`ff286bf`; 776 tests OK, page 15,945,292 bytes). Not yet reviewed. No handbook file is half done.
- **Reading for batches 5 to 11:** proposals are saved in that folder, none applied; most faults come from reading and still need a VM or an official page. The end of `progress.md` lists the worst ones per chapter. Not fully read: chapter 37 (go on from line 6880) and chapter 39 (from line 1629); the other 20 are read in full. Line numbers are from `54fefbb`.
- **Next, in order:** re-review `54fefbb` and `ff286bf` (questions in `progress.md`); finish reading 37 and 39; one task for the lockout and data-loss faults of ALL chapters; then batch 1a (chapter 27), 1b (28), 2 to 11 with `batch-brief.md`, one writer at a time.
- **Before any push:** the owner's word, then the prepublish scan, the GitHub-worm check and the ECC security review of the diff.
- **To ask the owner:** push the lockout fix before the audit is finished? The live chapter 42 still uses `at`, which is on no fresh system. More big figures or not. Chapter 48: stay on Wazuh 4.14 with a version note (recommended) or rewrite for 5.x? Chapter 31: which Kubernetes version for the labs (1.37 suggested)? Check both on the official release pages before asking.

## Update, 19 December

- **The repo lives at `/home/sunny/external/programming/troubleshooting`** (the `/home/sunny/Projects/...` path named below no longer exists). A copy is kept on the USB stick at `Devops/troubleshooting`; keep both identical, and run heavy jobs one at a time when working on the stick.
- **Branch `first-user-commands` (local, not pushed, not merged):** the owner's plain-command-first rule. Modules: Tasks 1–9 done and reviewed. Command Decoder: all 18 tasks done and reviewed, 308 cards now open with a **Start with:** line. Full record: `recent_updated.md` §42.
- **Next:** Task 10 of the modules plan (VM checks of Rulings 16 and 20 plus the deferred minors in `.superpowers/sdd/2026-12-16-first-user-commands/progress.md`); a whole-branch review; the owner's OK to merge into `main` and later to push. Also open: the chapters 27–57 command audit (Ruling 22 items), the `decoder-full-commands` branch's final review, the Anatomy DNS figure pilot.
- **Page size limit:** answered on 22 December: raised to 16,050,000 bytes.


Read this first when continuing on another machine. Everything listed below is committed. The full history is in `recent_updated.md`, and the project overview is in `PROJECT-SUMMARY.md`.

## Update, 16 December (late): read this first

- **The repo now lives at `/home/sunny/Projects/Devops/troubleshooting`** (internal disk). The USB stick disconnected under heavy parallel I/O and its NTFS was damaged; everything was copied and checked (2,759 files checksum-equal, `git fsck --full` clean, refs equal the bundle `/home/sunny/handbook-scratch/handbook-2026-12-16.bundle`). Older notes below that say "on this drive" mean the stick. If work goes back onto a stick: one heavy job (Docker build, VM pass, worktree) at a time.
- **Decoder full commands: built on branch `decoder-full-commands`, not merged, not pushed.** Commits f6790c0, 13d348f, 0c55994, c0c3c53, 4750e12, the records commit 3de6a4b and the fix wave 850fc4e, 8ceb8ee. 30 per-system commands for 19 words, each proven in the offline VMs: 13 ran as shown; the other 17 need root or the network, so a stand-in check proved the tool or file they need is there (for example that `nft` or `doas` exists). Each command shows only when its proof row passed. Full install commands for every system that lacks the tool. Gate 658 tests OK; payload 69,143 of 81,920 bytes; page 15,690,454 bytes. Full record: `recent_updated.md` §41. Ledger: `.superpowers/sdd/2026-12-16-decoder-full-commands/progress.md`.
- **Next:** the final whole-branch review of `decoder-full-commands`, then the owner's OK to merge it into `main` (and later to push). In parallel: the owner's every-command first-user review (lead with the simplest command, e.g. `mtr HOST` before `mtr -rwzbc 100 HOST`); its audit is in `/home/sunny/handbook-scratch/first-user-audit/`, changes to follow in reviewed batches.

## Update, 16 December: read this first

- **Part 4 is complete.** The final review (Task 13) said **Ready**: 0 Critical, 0 Important, 8 Minor. The one fix wave that followed it is done: the code part is `09e9ab3`, and the records part is the commit that carries this section. See `.superpowers/sdd/2026-12-08-availability-content-pass/final-review.md` and `fixwave-report.md` in the same folder.
- **Commits:** `6771848..09e9ab3`, then this records commit. All of them were pushed on 16 December (`6771848..65b99c8`); local `main` is ahead of `origin/main` only by the records commits made since.
- **Pushed on 16 December** after a security check of the repo and this machine (news of the "AI Hulud" GitHub worm; nothing found). `origin/main` is at `65b99c8`. The same day the repo was set to run only GitHub's own Actions, and Dependabot alerts were turned on; a Pages rebuild under the new rule succeeded. Branch protection on `main` is still off.
- **Thin list decided (16 December): the owner keeps all 22 lines.** No module changes. Each is correct on all five systems, and on a system without the tool it is the reader's only hint. Eight of them repeat a command their block already runs (23:2412, 24:1671, 25:1251, 27:4327, 52:825, 19:131, 23:336, 13:24); they stay all the same.
- **The 28 words and `sudo` decided (16 December).** The 28 words without an alternative get no lines in the module text (they run at 1,121 places; part 4's 13 words needed 101). The owner then asked for their Command Decoder cards to give the full command for each system, not a reference: that is the next piece of work and needs a design first. `sudo` gets one note, said once: a per-system table at the top of `19-cheatsheet.md` (Alpine: `doas`; Debian with a root password: `su -`).
- **Next:** the Decoder cards for the 28 words (design first), the two lines to look at on the page (21:1864, 21:2026), then the rest of the "Next, in order" list in the "15 December (evening)" section below (its items 1 and 2 are done).
- **Deferred, with reasons:** final review Minors 7 and 8, the carried Minors and the `--notes-reviewed` help line in `labs/vm/vmctl.py`; see `.superpowers/sdd/2026-12-08-availability-content-pass/final-review.md` §6 and the "Task 13" lines of `progress.md` in the same folder.

## Update, 15 December (evening): the details of part 4; its commit count and gate figure were brought up to date on 16 December

**Part 4, works-everywhere lines in the module text, is DONE locally and NOT pushed.** The owner reviews it first; nothing goes to GitHub until the owner says go. The lively site refresh (the next section) is pushed: `origin/main` is at 6771848.

- **Design:** `docs/superpowers/specs/2026-12-01-availability-content-pass-design.md`. **Plan:** `docs/superpowers/plans/2026-12-08-availability-content-pass.md`. **Full record:** `recent_updated.md` §40.
- **Ledger** (git-ignored, on this drive): `.superpowers/sdd/2026-12-08-availability-content-pass/progress.md`. It has every ruling, the batch reviews (`batch-N-review.md`), `task-11-report.md` and the deferred Minor findings.

**Git:**
- Local `main` is **17 commits ahead** of `origin/main`, once the 16 December records commit lands (16 at `09e9ab3`). Check with `git rev-list --count origin/main..HEAD`.
- Part 4's commits since the push: `6771848..09e9ab3`, then the 16 December records commit.
  - Placement fixes in `avail_content.py`: 8c7ce0e, 3614c56, b595233, d6d0321, 76ba3ba.
  - Batches 2 to 8: d75d88c, 330f985, 969531d, 9fd1960, b6d7705, 635cce8, 62f9c2d.
  - Guard closed and `index.html` rebuilt: 42734c7.
  - Records: a6aa13d; the shutdown checkpoint: bc23ff4.
  - Fix wave after the final review (own paragraph guarded, a line indented as code refused, one usage line in `labs/vm/vmctl.py`): 09e9ab3.
- Part 4's earlier commits are already on GitHub, from b1700b1 to 965254a: the plan (b1700b1), the four items parked from part 3 (dd86004), the tool (3b314ed, e533d1f), the pilot (849a15f, cacbc25), the owner's pilot decisions (bc87034, 79708a5, 3d54399, 01e8dce), the callout style (e5ea3e2) and the page refresh (98b9e90).
- The working tree has two old untracked verify reports (`reports/verify/verify-2026-11-17-partial.*`); leave them.

**Numbers** (from the ledger's Task 11 report; the gate line is from the fix-wave report):
- 195 places in 37 modules: 101 lines, 90 `not-applicable`, 4 `covered`, 0 prose corrections. `availability_alt_exceptions.tsv` has 94 rows.
- `index.html`: 15,686,172 bytes (+21,790 over 15,664,382). The standing cap is 15,950,000, so about 264 KB of headroom is left.
- Docker gate: 66 modules, no warnings, 624 tests OK (5 skipped). It was 623 before the fix wave added one guard test. The fix wave left `index.html` unchanged.
- `python3 avail_content.py --check` is clean; `--todo` prints nothing.

**The owner's decisions:**
- 11 December: the lead-in names the command, and the line goes after the output's explanation.
- 15 December: no line where `dig` is read for an AAAA record (24 §14, 42 §5, 43 §6, 45 §6).

**Tool fixes made before the batches were applied:** (a) a lead-in nested in a list keeps its table; (b) a bracketed note under an output fence is part of the output; (c) a run of "→" paragraphs is one explanation.

**Alpine `top` finding:** BusyBox `top` on Alpine 3.24.4 shows no steal field. So 23 §13 and 36 §4, which read `vmstat` only for steal, are `not-applicable`.

**The final review (Task 13) ran: Ready,** with 0 Critical, 0 Important and 8 Minor (2 of them for the owner). The fix wave `09e9ab3` closed Minors 1 and 2: the guard now holds each line as its own paragraph and refuses a line indented as code. No module changed, and `python3 avail_content.py --check` is still clean.

**Next, in order:**
1. The owner reviews part 4; then the push.
2. The owner looks at the lines that are true but thin (the list below) and says which to keep. **Done 16 December: keep all 22.**
   - Also for the owner, one look on the page: 21:1864 (`lsb_release`) and 21:2026 (`dig`) stand 38 and 45 lines below the start of their command's block, after a long run of "→" paragraphs. That is tool fix (c) applied as written, and the lead-in names the command. No change is proposed.
3. The owner decides on the 28 words without an alternative, and on `sudo`. The design leaves this until the owner has seen this pass.
4. Two content notes found in review, outside part 4's scope:
   - 36:2498 says steal is "visible in `top`". That is untrue on Alpine's BusyBox `top`.
   - 26:2400 refers to `findmnt` before the block that first runs it (26:2407).
5. Teaching pages for Spec Kit and Anatomy (design with the owner). Notes: `.superpowers/research/2026-12-14-speckit-anatomy-notes.md`.
6. The Anatomy DNS figure pilot. Installing Anatomy needs the owner's OK. The page has about 264 KB of headroom.

**"True but thin" lines, for the owner** (22 lines, as module:line; each is correct on all five systems, but adds little where it stands; the batch drafts in the ledger hold a ready exception row for most of them):
- `resolvectl`, where the block only asks for the status or the DNS servers, so only the note answers the step: 26:1778, 30:2962, 31:3125, 36:813, 39:404, 42:1773.
- `resolvectl`, a near repeat of a `getent` command the block already runs: 23:2412, 24:1671, 25:1251, 27:4327, 52:825.
- `pidstat`, where the block already runs `top` or the text prefers a rolling view to a snapshot: 19:131, 23:336, 32:793.
- `ethtool`, where the step reads speed or duplex and only the note gives the speed: 19:149, 23:662.
- `lsblk`: 16:110 (follows a bullet about serial numbers, which the alternative does not show), 36:2862 (the reader must convert 1 KiB blocks to GB).
- `networkctl`: 28:1201 (the step wants the gateway; the block's own `ip route` gives it).
- `dig`: 42:1775 (the explanation never reads the answer).
- `findmnt`: 51:182 (the explanation is about other commands).
- `hostnamectl`: 13:24 (the block already runs `uname -a` and `cat /etc/os-release`).

## Update, 15 December (earlier), the lively refresh: kept for history; it is pushed now, and its "Next" and "Git" lines are superseded by the section above

**The lively site refresh is complete and committed locally, not pushed.** The owner asked to push to GitHub only after reviewing it ("after completeion push it to github", then "but make sure to review me first"). So nothing goes to GitHub until the owner has looked and says go.

Design: `docs/superpowers/specs/2026-12-14-lively-site-refresh-design.md`. Plan: `docs/superpowers/plans/2026-12-14-lively-site-refresh.md`. Rules: `docs/constitution.md` (only the owner changes it; Fable designs and reviews, Opus builds).

**What the refresh gives the reader:**
- One module per view.
- Two looks on the same toggle: Glow (dark) and Bright (light).
- One colour per command-reference module.
- Lucide line icons, with their licence in the pages (and in `THIRD_PARTY.md`).
- A module header with a breadcrumb.
- Section badges that show the heading's own number.
- A reading progress rail.
- Symptom chips, with the remaining symptoms as plain text after them.
- A "Next module" card at the end of each module.
- "Sample output" only on real command output.
- Reduced motion stops every animation; print gives only the open module; phone and keyboard rules (44px targets on phones, 2px focus rings on the new controls).

**The owner's decisions:**
- 14 December: Glow and Bright; Lucide icons; print only the open module; keep the three loops; start building.
- 15 December: a badge shows the heading's number; chips plus the rest of the symptoms as text; the icon licence goes in the pages.

**Fixed along the way:**
- `artifact.html` now declares UTF-8. The owner saw garbled emoji when opening it locally.
- The phone top bar: its rows now sit inside the bar and the sidebar button stays on screen (pre-existing, not caused by the refresh).

**Numbers:**
- Docker gate: 66 modules, no warnings, 622 tests OK (5 skipped for environment reasons).
- `index.html`: 15,664,382 bytes (the standing cap is 15,950,000).
- Converge check: 60 rows, 49 met, 11 changed with a reason, 0 gaps.

**Where the trail is:** the ledger folder `.superpowers/sdd/2026-12-14-lively-site-refresh/` (git-ignored, on this drive): `progress.md` (every ruling), `converge.md`, `byhand.md`, `final-review.md`, `final-rereview.md` and `screens/`.

**Follow-ups after the refresh** (from `converge.md`, "Deferred, not gaps"):
- Give the non-output text fences their real Markdown languages in a content pass, then shrink `UNLABELLED_FENCES`.
- The top bar's emoji (🧰, 🗺️, 🌓, ☰) are not yet icons.
- The 3D map overlay's control edges are under 3:1.
- Check in Firefox, Safari and real Windows forced colours (only Chromium was checked).
- The labs health-probe console error (`/api/labs/health`) when the page is served statically or in a frame.
- Modules 40, 54 and 55 have numbered headings without badges (a question for the owner).

**Next, in order:**
1. The owner reviews the refresh; then push.
2. Part 4 content batches 2-8 (all drafted, none applied). First the three `avail_content.py` placement fixes and the Alpine `top` steal check. See the part-4 ledger, `.superpowers/sdd/2026-12-08-availability-content-pass/progress.md`.
3. Teaching pages for Spec Kit and Anatomy (design with the owner). Notes: `.superpowers/research/2026-12-14-speckit-anatomy-notes.md`.
4. The Anatomy DNS figure pilot (installing Anatomy needs the owner's OK).

**Git:** local `main` is 104 commits ahead of `origin/main`.

## Update, 11 December: kept for history; superseded by the 15 December section above

**Part 4, works-everywhere lines in the module text, is IN PROGRESS** (committed locally, nothing pushed). Design: `docs/superpowers/specs/2026-12-01-availability-content-pass-design.md` (approved 8 December; the owner's pilot decisions are its §11). Plan: `docs/superpowers/plans/2026-12-08-availability-content-pass.md`. The build ledger (git-ignored, on this drive) is `.superpowers/sdd/2026-12-08-availability-content-pass/progress.md`: read it first, it has every ruling and the exact next step.

- **Done:** Task 1 (the four items parked from part 3); Task 2 (`avail_content.py`, the finder and guard, with `availability_alt_exceptions.tsv` and `tests/test_avail_content.py`); Task 3, the pilot batch (modules 01, 02, 03, 04, 05, 08: 7 lines, 8 exceptions), with the Docker gate (66 modules, no warnings, 527 tests OK) and a refreshed `index.html` (15,588,338 bytes).
- **Owner's decisions at the pilot (11 December):** the line names the command (`**`iostat` not installed?** On any system: …`), and it goes after the output's explanation, not between the output and the text that explains it. Built in 79708a5, tightened in 3d54399 and 01e8dce (the line goes after the first explanation, never mid-paragraph, never before its own output), each reviewed.
- **State at shutdown (11 December, 17:15):** everything committed, working tree clean apart from two old untracked verify reports. The line is also styled as a small teal callout (e5ea3e2, the owner asked for a livelier look with the UI/UX skill). Last Docker gate: 66 modules, no warnings, 531 tests OK; `index.html` 15,590,115 bytes (98b9e90).
- **Next, in order:**
  1. Show the owner the restyled pilot pages (module 01 iostat and lsblk, 08 dig) and get a go for batch 2.
  2. Batches 2 to 8 (Tasks 4 to 10; batch 3 must check 23 networkctl, see the ledger), Task 11 (close the guard), Task 12 (records: also the stale output rule in the plan and the four parked items still listed below), Task 13 (final review with the deferred Minor list in the ledger).
  3. After part 4: a whole-site visual refresh as its own design → plan → build project (owner's choice "Both, line first"), then "Troubleshooting paths" (IncidentLab-style structure: page, investigate, fix, post-mortem, on our own VM-checked scenarios), then the visual walkthrough pilot.
- **Plugins (11 December):** ECC and superpowers now come from the owner's claude.ai account plugins; the duplicate local copies were removed (backups in `~/.claude/`, not in this repo). cmem-pro needs a sign-in with `/mcp`.
- **Host:** still Fedora 45 (the move to Ubuntu has not happened yet); build and tests only through Docker, as before.

## Update, 30 November: kept for history; the next step in it is superseded by the section above

**Part 3, works-everywhere alternatives, is COMPLETE** (all four plan tasks, the final review and its fix wave are done; committed locally, not pushed)

- **What it does:** for each of the 42 words that make a key command "not on every system", the site now says, under that word's availability line on its Command Decoder card and in the key-command popover, either "Works everywhere: `command` (what differs)" or "No single command works everywhere: reason". 14 words have such a command and 28 have a reason instead.
- **How it is built:**
  - the rows are hand-written in `availability_alt.tsv` and validated by `parse_alt` in `labs/vm/probelib.py`;
  - `python3 labs/vm/vmctl.py probe --alts` proves each command by running it offline, as an unprivileged user, in every system's throwaway VM, and writes `availability_alt_proof.tsv` (all 14 are `ok` on all five systems);
  - `avail_site.py` ships a command only when every system is `ok` and the proof ran exactly that command;
  - the notes are tied to the data: `availability_alt_reviewed.tsv` records the cells each note was checked against, a test names any word whose cells a probe run changes, and `python3 labs/vm/vmctl.py probe --notes-reviewed` records them again after the note is re-read (no VM, no container).
- **Summary and numbers:** `recent_updated.md` §38. Where it shows on the site, and the notes rule: `labs/vm/README.md`, "Works-everywhere alternatives". Part 3 adds 6,117 bytes; `index.html` is 15,586,926 bytes.
- **Checked:** the Docker gate passes (66 modules, no warnings, 496 tests); the prepublish scan finds 0 personal or secret findings; the built page was checked in a browser (a card with an alternative, a card with a "no single command" row, the popover on a `sudo` key command, the search not finding the new lines, both themes); the final whole-branch review said ready after its fixes, which are in.
- **What is next, in order:**
  1. part 4, the content pass over the modules (where the prose assumes a command is on every system);
  2. the owner's "Troubleshooting paths" idea (described in the 29 November section below), which needs a design with the owner first;
  3. the visual step-by-step walkthrough pilot for playbook 25 (Site down).
- **On this machine:** the host has no Python `markdown` library, so build and run the full tests through Docker (`docker build --target handbook-build .`), and refresh `index.html` with `docker build --target export --output type=local,dest=. .` (see `DOCKER.md`).

**Git:** local `main` is 57 commits ahead of GitHub (this checkpoint included); nothing is pushed. Push only when the owner asks.

**Next session runs on Ubuntu (switching from Fedora after 30 November)**

- **Start here:** open this folder, ask Claude to read this file, then the part-3 ledger `.superpowers/sdd/2026-11-29-availability-alternatives/progress.md` (git-ignored; it travels on the drive). Claude's own saved notes stay in the Fedora home, so the working agreements are written out below.
- **Working agreements:**
  - Fable 5.2 plans, designs and reviews (and drafts content such as note text); Opus 5.5 implements. Each task is built, then reviewed by a separate agent, then committed locally.
  - Decisions go to the owner as questions with the recommended option marked.
  - Work locally; push only when the owner asks for that push.
  - Nothing may depend on the host beyond Docker, KVM and Python 3. Never run handbook commands or alternatives on the host; only in lab containers or the probe/verify VMs.
- **First things to run on Ubuntu:**
  ```bash
  git config core.fileMode false
  ```
  ```bash
  python3 -m unittest discover -s tests
  ```
  ```bash
  python3 labs/vm/vmctl.py check
  ```
  - `core.fileMode false` is already set in this repository's `.git/config`; run it again only if `git status` shows hundreds of files changed with no content change (a drive mounted so every file looks executable).
  - If the host has no Python `markdown` library, 11 tests cannot load; build and run the full gate in Docker instead: `docker build --target handbook-build .`
  - Ubuntu's `sh` is dash, and installing `busybox` there lets the BusyBox tests run too (they are skipped on Fedora).
- **Differences from Fedora:**
  - No SELinux alerts (Ubuntu uses AppArmor).
  - The probe's VM images and the runner image `devops-handbook-vm:local` live in each machine's own Docker, so the first probe run on Ubuntu downloads them again (about 2.5 GB for five systems) and rebuilds the runner image.
  - The served site on port 8173 (`docker compose up -d --build`) is per machine too.
  - Before any push: sign in once with `gh auth login --web --git-protocol https` (install `gh` first).
- **Small items parked for part 4** (all in the ledger): the notes snapshot watches only a word's own cells, so a note that names another command (`ss` names `netstat`) is not flagged when that command's cells change; `probe --notes-reviewed` shows a raw traceback in one unlikely error case; the snapshot test's message wording for a removed word; one `DOCKER.md` sentence still says the probe VMs are online. (All four were done in part 4, Task 1, commit dd86004.)

## Update, 29 November (evening): kept for history; the part-3 status in it is superseded by the section above

**Part 3, works-everywhere alternatives, is IN PROGRESS** (committed locally, not pushed)

- **Design (approved):** `docs/superpowers/specs/2026-11-29-availability-alternatives-design.md`. The owner chose option A: one command works on all five systems, and BusyBox counts. Every alternative is proven by running it in an offline probe VM, and when no single command works everywhere, the row is `-` with a reason and a per-system tip.
- **Plan:** `docs/superpowers/plans/2026-11-29-availability-alternatives.md`, 4 tasks. **Ledger:** `.superpowers/sdd/2026-11-29-availability-alternatives/progress.md` (git-ignored; it travels with this folder).
- **Task 1 DONE and reviewed** (commits `6218ac5..f385320`): `parse_alt` / `substitute` in `labs/vm/probelib.py`, `tests/test_alt.py`, and the header of `availability_alt.tsv`. The coverage test is marked expected-failure until the rows exist.
- **Task 2 NOT STARTED.** This is drafting the 42 rows, done by Fable 5.2. Its first attempt was stopped for this checkpoint before it wrote anything. Re-dispatch it from `task-2-brief.md` plus the controller decisions in the ledger. The 42 words and their statuses are in `task-1-report.md`.
- **Carried into Task 3** (a ledger ruling): the default cloud user has passwordless sudo/doas, so the proof must run each alternative as a separate unprivileged user, created inside the throwaway offline guest. It must also first assert that `sudo -n true` / `doas -n true` fail for that user.
- **Tasks 3 and 4** (the offline proof pass, and the site) are not started.

**Next idea, agreed for after part 3: "Troubleshooting paths", or why each command, in what order**

The owner's idea, 29 November: troubleshooting is a chain of reasons. Example, a Docker container keeps crashing:
1. `docker ps -a`: find the container ID, and see whether it exited or is restarting, and with which code.
2. `docker logs ID`: the app usually says why it died.
3. `docker inspect ID`: check `State.OOMKilled`, `ExitCode` and the restart count.
4. `dmesg | grep -i oom`: the kernel killed it for memory.

Each step says why you run it now, what you look for, and where to go next ("if logs are empty → step 4"). People should know why and where they use each command.

- **The proposed shape** (needs a design with the owner first):
  - compact per-symptom paths, one line per step (command · why now · look for · next);
  - a "Where you'd use this" line on each Decoder card, linking to the path steps that use it.
- **Source:** the steps are extracted from the existing playbooks, which already have 682 "Why this step" entries, decision trees and the "Container exits immediately or restart-loops" playbook. Nothing is written from memory.
- **Who does what:** Fable 5.2 extracts and fact-checks the chains, Opus 5.5 builds, and Fable 5.2 reviews.
- **Pair it** with the agreed "visual step-by-step walkthrough" pilot for playbook 25 (Site down).

**Fedora machine notes** (from 20 November):
- Every `docker` call made from the Claude app logs one harmless SELinux `nnp_transition` denial; nothing is blocked.
- The VM images live in each machine's own Docker volume, so the probe re-downloads them (about 2.5 GB for five systems) and rebuilds `devops-handbook-vm:local`.
- **First thing to run:**
  ```bash
  python3 -m unittest discover -s tests
  ```
  ```bash
  python3 labs/vm/vmctl.py check
  ```
- BusyBox tests run only where `busybox` is installed.
- **Serving the handbook:** one port, 8173, through `docker compose up -d --build`. `.claude/launch.json` has a single `handbook` entry.
- **Agents:** Opus 5.5 builds; Fable 5.2 does every review, QA and design check. Commit locally; push only when the owner asks.

**Git:** local `main` is 47 commits ahead of GitHub; nothing is pushed.

## Update, 27 November: kept for history

**Cross-platform command notes, part 2 (the site): DONE, committed locally, not pushed**

- `avail_site.py` turns `availability.tsv` into lines on the Command Decoder cards ("Show all 5 systems" opens a table with each install command), a count on each decode box, and an `install first` / `not on every system` badge on each roadmap key command (the map panel and focus mode's end card). A badge decided by a wrapper (`sudo`) or by a word with no card (`pvesm`) opens a small popover. Summary and counts: `recent_updated.md` §37; where the data shows on the site: `labs/vm/README.md` "Where the site shows it".
- Plan tasks 1 to 3 are done; ledger: `.superpowers/sdd/2026-11-27-availability-site/progress.md`. `index.html` is 15,580,192 bytes, inside the part-2 cap of 15,586,682.
- **Reviews:** each task was reviewed by Fable 5.2, and the final whole-branch review said ready.
- **Final fix wave (finished on 29 November, re-reviewed clean):**
  - an asset budget test replaces the page-growth test;
  - a build guard on clash reasons;
  - popover keyboard handling: Tab past × and Shift+Tab return focus to a visible badge;
  - the badge gets `no-index` and `aria-expanded`;
  - the G4 test now derives its names from the data.

  It was interrupted by a shutdown, so its first commit is still labelled "WIP" (`9e3ac47`). The finished state is `b5899e2`.
- **Live:** the served container on 8173 was rebuilt on 29 November and shows part 2.
- **Agents:** Opus 5.5 builds; Fable 5.2 does every review, QA and design check (owner's rule, 27 November).

**Also done on 27 November:** SimuVeda System Design Lab (https://sysdesign.simuveda.in/) was added to the Practice Arena, with lab links on 13 topics. It passed QA (`recent_updated.md` §36).

**Next: part 3, works-everywhere alternatives** (spec `docs/superpowers/specs/2026-11-20-command-availability-design.md`), then part 4 (the content pass). Part 3 needs a design and a plan first.

**Still open:**

1. The verify-VM re-run of the changed modules (Next steps, item 1 below).
2. An independent QA of the "Next topic" end card (A below) and of the VM content fixes (B below).
3. Republishing the claude.ai artifact.

**Git:** local `main` is ahead of GitHub. Nothing is pushed; push only when the owner asks. `reports/verify/verify-2026-11-17-partial.*` is still not to be committed.

## Update, 21 November: kept for history; the "Next" in it is superseded by the section above

**Cross-platform command notes, part 1 (the probe): DONE, committed locally, not pushed**

- `python3 labs/vm/vmctl.py probe` boots each system's official cloud image in a throwaway VM inside the runner container and records, for the 566 command names the handbook uses, whether each is there on a fresh install and which package provides it where it is not. Nothing is installed and no handbook command runs. How to run it, add a system and the known limits: `labs/vm/README.md` "Command availability probe". Summary and counts: `recent_updated.md` §34.
- Five systems are probed: Ubuntu 24.04, Debian 12, Rocky 9.9, Fedora 45, Alpine 3.24.4. Ubuntu 26.04 was tried as a sixth and worked (one `systems.json` entry, no code change, but 37 override rows of its own); the owner chose to keep only Ubuntu 24.04, so it was removed (`recent_updated.md` §34).
- Outputs, committed: `availability.tsv`, `reports/availability/availability-2026-11-21.md` (from the follow-up's full run of all five on 21 November, 3 min 30 s), `availability_overrides.tsv`.
- Plan tasks 1 to 7 are done and reviewed; task 8 (the documentation, the full gate, the Ubuntu 26.04 trial) is done and reviewed; its fix round removes 26.04 by the owner's ruling. Ledger: `.superpowers/sdd/2026-11-20-command-availability-part1-probe/progress.md`.

**Final whole-branch review: clean** after one fix wave (commits `cad52b7`, `bc0b565`): report text cleaned of control characters, safer `scrub()`, UTF-8 decoding, the bash rule, atomic report, 23 more override rows (mc, httpd, needs-restarting, apache2, nginx, zfs on Ubuntu, Proxmox tools and more). 353 tests pass on the host; the Docker gate passes.

**Owner decisions of 21 November (spec section 11): DONE, committed locally, not pushed.** The follow-up is built and applied by one full five-system run (3 min 30 s): a "name clash" status `clash:HOW` (`packer` on Rocky is `clash:vendor`), overrides allowed to say `-` (`smem` on Alpine), and Debian 12's `contrib` as its extra repository, so `zfs`/`zpool` there point at `zfsutils-linux` from `contrib` instead of `zfs-fuse`. MySQL on Ubuntu stays MariaDB. 378 tests pass; `probe --check` exits 0. Summary: `recent_updated.md` §35; ledger: `.superpowers/sdd/2026-11-21-availability-owner-decisions/progress.md`.

**Next: part 2, the site**, now that the owner's follow-up is done (spec section 7: `avail_site.py`, the "Available" lines on Decoder cards, the decode-box count, the key-command badge, within 80 KB). It needs a plan first; part 1's data is ready for it. Then part 3 (alternatives) and part 4 (the content pass).

**Still open from before (not done by part 1):**

1. The verify-VM re-run of the changed modules (Next steps, item 1 below).
2. An independent QA of the "Next topic" end card (A below) and of the VM content fixes (B below).
3. Republishing the claude.ai artifact.

**Git:** local `main` is ahead of GitHub (20 commits before this one, more now). Nothing is pushed; push only when the owner asks. `reports/verify/verify-2026-11-17-partial.*` is still not to be committed.

## Update, 20 November (later): kept for history; the part-1 status in it is superseded by the section above

**Done and pushed**

- GitHub secret scanning flagged four Docker Swarm join tokens in `reports/verify/verify-2026-11-15.json`. They were dead tokens printed inside the deleted verify VM. Commit `7fac70d` masks them and makes `scrub()` in `labs/vm/vmctl.py` mask any future ones. The four alerts are closed on GitHub as "Revoked". See `recent_updated.md` §33.

**Cross-platform command notes: design approved, part 1 half built (committed locally, not pushed)**

- Design (approved by the owner): `docs/superpowers/specs/2026-11-20-command-availability-design.md`. It records where each command is installed on a fresh Ubuntu, Debian, Rocky/AlmaLinux, Fedora and Alpine, how to install it where it is missing, and a works-everywhere alternative. Four parts: the probe, the site, the alternatives, a content pass over the modules.
- Plan for part 1 (the probe): `docs/superpowers/plans/2026-11-20-command-availability-part1-probe.md`, eight tasks.
- **Tasks 1 to 4 are done and reviewed** (commits `c208a86` to `51719bf`): `labs/vm/probelib.py` (the probe list of 566 command names, status rules, overrides, the `availability.tsv` format, the report text), `labs/vm/probe_guest.sh` (the check that runs inside each VM), `availability_overrides.tsv` (empty for now), `tests/test_probe.py` (62 tests).
- **Task 5 (the systems list and image checks) was started and stopped half-way** on 20 November at 17:46, because the machine was shutting down. Its changes are **saved in a local commit whose subject starts with `WIP:`** so nothing is lost, but they are **unfinished and unreviewed**: `labs/vm/systems.json` (new), `labs/vm/vmctl.py`, `labs/vm/Dockerfile`, `tests/test_probe.py`. With them in place the unit tests pass (99 tests, 1 skipped). The builder's notes, with the facts it confirmed for each system and the next steps, are in `.superpowers/sdd/2026-11-20-command-availability-part1-probe/task-5-report.md`. To continue: read that report, finish and verify the task (`python3 labs/vm/vmctl.py probe --fetch-only` must give one `ok` line per system), then have the whole of task 5 reviewed (everything after commit `e380998`) and commit the fixes on top.
  - What the real download showed: the Ubuntu 24.04 and Debian 12 images downloaded and passed their checks. For Rocky 9 the checksum file and its signature verified, but the image download stalled at about 126 MB after 47 minutes (a slow mirror; try again or pick another official mirror). Fedora and Alpine were not reached.
  - Open points, also in the ledger: (1) Alpine signs the image itself, not the checksum file, so it needs a fourth check kind, `gpg-image`; the entry as written will fail until that is added. (2) The default login users `ubuntu` and `fedora` were not confirmed on a publisher page; the first boot in task 6 settles them.
  - The downloaded images live in the Docker volume `devops-handbook-vm` **inside the Fedora installation's Docker only**. Under Ubuntu they are downloaded again (roughly 2.5 GB for five systems), and the runner image `devops-handbook-vm:local` is rebuilt.
- **Tasks 6 to 8 are not started.** They need Docker and KVM: booting each system, the package lookups and the first real `availability.tsv`, then documentation and Ubuntu 26.04 as a sixth system.
- The build ledger, with every review result and decision, is `.superpowers/sdd/2026-11-20-command-availability-part1-probe/progress.md`. It is ignored by git but travels with this folder. Read it before continuing; it lists what to carry into tasks 5 to 7.
- **First thing in the next session:** run `python3 -m unittest tests.test_probe tests.test_vm_verify -v` (with the uncommitted task 5 changes in place) to see where task 5 stands. The BusyBox test runs only if `busybox` is installed.
- On a Fedora host, every `docker` call made from inside the Claude app logs one harmless SELinux `nnp_transition` denial (nothing is blocked). Ubuntu does not have this.
- `reports/verify/verify-2026-11-17-partial.*`: the interrupted run. Still not to be committed.

**Agreed next features, in this order**

1. Cross-platform command notes (see above): finish part 1 (tasks 5 to 8), then plan and build parts 2 to 4 against the real data.
2. Visual step-by-step walkthroughs, starting with a pilot for playbook 25 ("Site down"): follow a request through DNS, port, TLS, proxy and database, with a "break one hop" control that shows the command exposing each fault. Wanted look: 3D isometric drawings (the project's own artwork), and guess-first questions for the reader. Only a throwaway sketch exists so far; no design document yet. Budget: `index.html` has about 450 KB of headroom.

**Working agreements made today**

- Work locally. Do not push unless the owner asks for that push.
- Design, planning and review are done in the main session; the build work is handed to Opus 5.5 agents, one task at a time, each followed by a separate Opus 5.5 review. Each finished task is committed locally.
- Decisions are put to the owner as questions with the recommended option marked.
- The host changes between sessions (Fedora today, Ubuntu 26.04 next). Nothing may depend on the host beyond Docker, KVM and Python 3.

**Switching from Fedora to Ubuntu (planned for the evening of 20 November)**

- Everything is in this folder: the commits, the design, the plan, this file and the build ledger (`.superpowers/`, ignored by git). Nothing needed lives in the Fedora home directory.
- Start the session by asking Claude to read this file, then the ledger named above. Claude's own saved notes stay behind in the Fedora home, so the working agreements are written out below.
- The folder may be mounted at a different path under Ubuntu. All paths in the plan and the ledger are relative to the repository root.
- Check the tools first: `python3 labs/vm/vmctl.py check` (Docker, `/dev/kvm`, free space).
- The local `main` is ahead of GitHub. Do not push unless the owner asks.

**When continuing on another machine**

- Sign in to GitHub once with `gh auth login --web --git-protocol https` (install `gh` first). Without it, `git push` over HTTPS has no credentials.
- The host may not have Python's `markdown` library, so 11 unit tests cannot load there. Run the full gate in Docker instead: `docker build --target handbook-build .`
- Last full check in Docker (20 November, before the probe work): 66 modules built, no warnings; 221 tests ran and passed, 3 skipped. The Docker gate was re-run after task 4 (commit `e380998`): 66 modules, no warnings; 283 tests passed, 4 skipped. The build image's `sh` is dash, so the in-VM script's tests have run under bash and dash; BusyBox ash is still unverified until the Alpine VM runs. The four `ComposeWiring` tests cannot run inside the image (`compose.yaml` is left out of it by `.dockerignore`); they pass when run on the host.

## Done, independently QA'd: GO

1. **Verify VM** (`labs/vm/`, guide at `labs/vm/README.md`, the "Verify VM" section of `DOCKER.md`).
   - What it is: a throwaway Ubuntu 24.04 VM. QEMU runs inside the container `devops-handbook-vm:local` with `/dev/kvm`, all capabilities dropped, and no network during verify.
   - What it runs: the handbook's commands, then the 25 lab rooms.
   - Results: `reports/verify/verify-2026-11-15.md`. Rooms: 22 PASS, plus 3 DIFFERS (03, 14 and 19 behave differently on a real VM).
   - Commands:
     ```bash
     python3 labs/vm/vmctl.py check
     python3 labs/vm/vmctl.py prepare
     python3 labs/vm/vmctl.py verify [--commands] [--modules N,M] [--rooms N,M] [--keep-going]
     python3 labs/vm/vmctl.py report --run STAMP
     python3 labs/vm/vmctl.py clean [--runs]
     ```
2. **Focus mode** (`focus_site.py`).
   - Opening a roadmap topic shows only that topic's sections, using URLs like `#read.TOPIC.ANCHOR`.
   - Each section has Previous/Next and an end card.
   - Unreached topics are locked in the whole-module view.
   - "Show whole module" shows only that module.
   - Area-wide "Sources" lists become a "Related incidents (N) ›" link.
   - Nested sections are de-duplicated.
3. **Key commands explained** (`keycmd_site.py`, `keycmd_notes.tsv`).
   - Every roadmap key command (455 uses, 416 unique) gets a one-line summary, a safety badge (read-only / adds load / changes state / dangerous) and a "Decode ›" link to its Command Decoder card.
   - A fact-check pass corrected 40 of the summaries. The safety policy is in the TSV header.
4. **Janitor** (`docker/janitor/`). It removes only this project's own old images and build cache.

## Committed but NOT yet independently QA'd

- **A. Whole-module end card.** In learning mode it leads with the map's "Next topic: …". "Next module in the book: X (🔒 N locked) ›" is now a secondary button, shown only when that module has unlocked sections.
- **B. Content fixes from the verify VM report,** in modules 09, 13, 14, 23, 24, 27, 32, 33, 37, 38, 40, 42, 47 and 52, plus `commands/cloud-iac-cicd.md` and `roadmap.json`:
  - the `sudo -iu … bash -c` heredoc;
  - the psql typo lab;
  - `df --output` without `-i`;
  - sysctl, prose and mcelog text inside bash blocks;
  - config text in the wrong fences;
  - macOS labels;
  - install hints for certbot-dns-cloudflare, git-filter-repo and `docker debug`;
  - `sudo nft … | sudo tee`.
- **State:** 221 unit tests pass, and the build reports no warnings.

## Next steps

1. **Re-run the VM check on the changed modules.** A run started on 17 November was interrupted by a shutdown, so its partial report is not committed. Run the command below, which takes about 40–60 minutes, then compare the results against `verify-2026-11-15`:
   ```bash
   python3 labs/vm/vmctl.py verify --commands --modules 9,13,14,23,24,27,30,32,33,37,38,39,40,42,44,45,47,52 --keep-going
   ```
   The VM needs a Linux host with KVM and Docker.
2. **Get an independent QA of A and B,** plus the VM results.
3. **Publish:** log the work in `recent_updated.md`, commit and push, then republish the claude.ai artifact after running `python3 research/prepublish_scan.py artifact.html`.
4. **Open items:**
   - Module 38's lab state leaking between blocks: check that it is fixed.
   - chrony is not in the VM image.
   - `/proc/PID` stand-ins are not detected by the runner.
   - In narrow windows (≤ 800 px), the top bar overlaps the focus bar.

## Rules that still apply

- **Never** run handbook troubleshooting commands on the host. Run them only in lab containers or the verify VM.
- Labs and VMs are ephemeral: no host installs and no boot services.
- Never touch, stop or prune other containers or images on the machine.
- This repo is **public**:
  - no personal names, paths, emails or tokens in content;
  - commit with the GitHub noreply email;
  - never force-push;
  - scan staged files before every push.
- Rooms and drills come from community-reported incidents only.
- `index.html` must stay at or under 16,050,000 bytes.

## Build and test

```bash
python3 build_site.py
python3 -m unittest discover -s tests
python3 -m http.server 8174   # then open http://localhost:8174/index.html
```
