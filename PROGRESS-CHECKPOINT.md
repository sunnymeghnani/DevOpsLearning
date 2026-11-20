# Progress checkpoint, 20 November 2026

Read this first when continuing on another machine. Everything listed below is committed. The full history is in `recent_updated.md`, and the project overview is in `PROJECT-SUMMARY.md`.

## Update, 20 November (later): read this before the sections below

**Done and pushed**

- GitHub secret scanning flagged four Docker Swarm join tokens in `reports/verify/verify-2026-11-15.json`. They were dead tokens printed inside the deleted verify VM. Commit `7fac70d` masks them and makes `scrub()` in `labs/vm/vmctl.py` mask any future ones. The four alerts are closed on GitHub as "Revoked". See `recent_updated.md` §33.

**Cross-platform command notes: design approved, part 1 half built (committed locally, not pushed)**

- Design (approved by the owner): `docs/superpowers/specs/2026-11-20-command-availability-design.md`. It records where each command is installed on a fresh Ubuntu, Debian, Rocky/AlmaLinux, Fedora and Alpine, how to install it where it is missing, and a works-everywhere alternative. Four parts: the probe, the site, the alternatives, a content pass over the modules.
- Plan for part 1 (the probe): `docs/superpowers/plans/2026-11-20-command-availability-part1-probe.md`, eight tasks.
- **Tasks 1 to 4 are done and reviewed** (commits `c208a86` to `51719bf`): `labs/vm/probelib.py` (the probe list of 566 command names, status rules, overrides, the `availability.tsv` format, the report text), `labs/vm/probe_guest.sh` (the check that runs inside each VM), `availability_overrides.tsv` (empty for now), `tests/test_probe.py` (62 tests).
- **Tasks 5 to 8 are not started.** They need Docker and KVM: the systems list and image checks, booting each system, the package lookups and the first real `availability.tsv`, then documentation and Ubuntu 26.04 as a sixth system.
- The build ledger, with every review result and decision, is `.superpowers/sdd/2026-11-20-command-availability-part1-probe/progress.md`. It is ignored by git but travels with this folder. Read it before continuing; it lists what to carry into tasks 5 to 7.
- **Before task 5 on the next machine:** run `python3 -m unittest tests.test_probe -v`. On this Fedora host the in-VM script could only be run under bash; on Ubuntu `sh` is dash, and the BusyBox test runs if `busybox` is installed. Then run the Docker gate (`docker build --target handbook-build .`).
- On a Fedora host, every `docker` call made from inside the Claude app logs one harmless SELinux `nnp_transition` denial (nothing is blocked). Ubuntu does not have this.
- `reports/verify/verify-2026-11-17-partial.*`: the interrupted run. Still not to be committed.

**Agreed next features, in this order**

1. Cross-platform command notes (see above): finish part 1 (tasks 5 to 8), then plan and build parts 2 to 4 against the real data.
2. Visual step-by-step walkthroughs, starting with a pilot for playbook 25 ("Site down"): follow a request through DNS, port, TLS, proxy and database, with a "break one hop" control that shows the command exposing each fault. Wanted look: 3D isometric drawings (the project's own artwork), and guess-first questions for the reader. Only a throwaway sketch exists so far; no design document yet. Budget: `index.html` has about 450 KB of headroom.

**Working agreements made today**

- Work locally. Do not push unless the owner asks for that push.
- Design, planning and review are done in the main session; the build work is handed to Opus 5.5.
- The host changes between sessions (Fedora today, Ubuntu 26.04 next). Nothing may depend on the host beyond Docker, KVM and Python 3.

**When continuing on another machine**

- Sign in to GitHub once with `gh auth login --web --git-protocol https` (install `gh` first). Without it, `git push` over HTTPS has no credentials.
- The host may not have Python's `markdown` library, so 11 unit tests cannot load there. Run the full gate in Docker instead: `docker build --target handbook-build .`
- Last full check in Docker (20 November, before the probe work): 66 modules built, no warnings; 221 tests ran and passed, 3 skipped. The probe's own tests (`tests.test_probe`, `tests.test_vm_verify`: 94 tests, 1 skipped) were last run on the host after task 4; the Docker gate has not been re-run since. The four `ComposeWiring` tests cannot run inside the image (`compose.yaml` is left out of it by `.dockerignore`); they pass when run on the host.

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
- `index.html` must stay at or under 15,950,000 bytes.

## Build and test

```bash
python3 build_site.py
python3 -m unittest discover -s tests
python3 -m http.server 8174   # then open http://localhost:8174/index.html
```
