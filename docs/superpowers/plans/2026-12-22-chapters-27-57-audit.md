# Chapters 27 to 57, First-User Audit: Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** The commands in chapters 27 to 57 work as written for a first-time user, on the system in front of them.

**Architecture:** Task 0 fixes the known faults in all chapters and adds guards for them. Then one task per batch of the design, each with the same steps. Every hit of the survey is read before it is changed: about half were false in the sample.

**Tech Stack:** Markdown modules, Python 3 `unittest`, `labs/vm/vmctl.py`, Docker gate.

**Spec:** `docs/superpowers/specs/2026-12-22-chapters-27-57-audit-design.md` (approved 22 December 2026). Survey and hit lists: `.scratch/audit-27-57/`.

## Global Constraints

- Starts after the command visuals are merged: both change `index.html`, and one heavy job (Docker build or VM pass) runs at a time.
- One implementer at a time, on Opus; a fresh reviewer after each task.
- Handbook commands run only in lab containers or the offline VMs.
- Every changed fact has a VM run or an official page, saved with link and date in `research/2026-12-22-chapters-27-57-sources.md`.
- Heading ids do not change. Sample output changes only with a new run.
- `index.html` stays under 15,950,000 bytes; each task reports its bytes.
- Local commits only.

## Review Focus

- A flag added to a command whose sample output below it no longer matches (`iostat -y` drops the first report).
- `nc` behaves differently on Alpine: a closed port prints nothing and exits 1.
- A table row corrected while the same command in the prose beside it stays wrong, or the reverse.
- `sudo` added inside a container, a root script, Proxmox or OPNsense, where it does not exist.
- A command inside sample output or a quoted file changed by a search and replace.

---

### Task 0: Known faults, all chapters

**Files:**
- Modify: `27-learn-linux.md`, `33-learn-cicd-iac-sre.md`, `36-learn-cloud-aws.md`, `37-learn-security-devsecops.md`, `38-learn-databases-ops.md`, `43-traefik-and-reverse-proxies.md`, `46-problems-kubernetes.md`, `47-cicd-gitlab-jenkins-actions-argocd.md`, `48-wazuh-and-security-tools.md`, the chapter file `57-*.md`
- Test: `tests/test_first_user.py`

**Interfaces:**
- Produces: `form_findings(name: str, md_text: str) -> list[tuple[int, str, str]]` (line number, command, reason), built on `command_lines()` and `runs()` like `sudo_findings()`, and used for chapters 27 to 57.

- [ ] **Step 1: Failing test.** `form_findings` reports these command lines, and nothing for the form on the right:

| Reported | Accepted |
|---|---|
| `dnf history`, `dnf history \| head` | `dnf history list`, `sudo dnf history undo last` |
| `iostat -x 5 2`, `iostat -xm 1 3 nvme1n1` | `iostat -xy 5 2`, `iostat -xym 1 3 nvme1n1` |
| `nc -vz HOST 22`, `nc -z HOST 22` | `nc -zv -w 3 HOST 22`, `nc -zw2 db 5432` |

- [ ] **Step 2: Run it.** `python3 -m unittest tests.test_first_user`: fails on the lines listed in step 3.
- [ ] **Step 3: Fix the command lines.**
  - `dnf history list`: 27:2219, 2229, 2237, 6343.
  - `iostat` with `-y`: 36:2806, 36:2878, 38:5916, 38:5949, 46:519. Where a sample follows, compare it with a VM run.
  - `nc -zv -w 3`: 43:1597, 47:1555, 48:715, 48:1479, 48:2272.
  - `helm`: 46:1816 gets the same Helm 4 comment as 46:1772.
  - 57:126: `sudo` on `journalctl`, `ss -ltnp`, `sshd -t` and `visudo -c`.
- [ ] **Step 4: Read the tables and prose.** `nc` without `-w` also stands in tables of 28 to 31, 33, 35, 37, 38, 40, 48 and 55. A cell that gives a full command to run gets `-w 3`; a cell that only names the tool stays.
- [ ] **Step 5: sops.** Read the official page on `sops -e` and `sops -d` (33:4934, 4943; 37:3866, 3910, 3911). Change them only if the page calls the short forms deprecated; save the page either way.
- [ ] **Step 6: Gate, then commit.** `docker build --progress=plain --target handbook-build .` ends `OK` with no warnings; export the page; `git commit` by path.

### Tasks 1 to 11: one per batch

The batches and how each is checked are in the design's table, in that order. Every task has these steps:

- [ ] **Step 1: Read the hits** of its chapters in `.scratch/audit-27-57/hits.json` and `firstcmd.json`. Write one verdict per hit (fix, or false and why) to `.superpowers/sdd/2026-12-22-chapters-27-57-audit/batch-N-verdicts.tsv`.
- [ ] **Step 2: Read the chapter's tables and prose** for commands the script cannot see.
- [ ] **Step 3: Other systems.** A chapter written for Ubuntu gets one table under its introduction: package, service, path and firewall names on Debian, Rocky, Fedora and Alpine, only for what the chapter uses. A section gets a line of its own only where its command fails elsewhere.
- [ ] **Step 4: Simplest form first.** Chapters 41 to 52: add the plain form only where the filter hides something the reader must learn to read. Other chapters: the rule of the first design.
- [ ] **Step 5: sudo.** Add the chapters to the `sudo` guard (a second list beside `GUARDED`, for 27 to 57) and fix what it reports.
- [ ] **Step 6: Prove it.** Run the changed commands in the VMs named for the batch, or save the official page.
- [ ] **Step 7: Gate, export, commit** by path, as in Task 0.
- [ ] **Step 8: Review** by a fresh reviewer; fix Critical and Important findings before the next batch.

### Last task: whole-audit review

- [ ] One reviewer reads the full diff against the design; one fix wave; records and backup (`.claude/checkpoint.sh`). A push needs the owner's word.
