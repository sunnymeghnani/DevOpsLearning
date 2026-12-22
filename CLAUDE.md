# DevOps Troubleshooting Handbook

An offline, single-page handbook: `build_site.py` turns the numbered modules, `commands/` cards and JSON catalogs into `index.html`, which GitHub Pages serves from `main`.

## Gate

- Build and test: `docker build --progress=plain --target handbook-build .` — done when it prints no warnings and the test run ends `OK`.
- Export the page: `docker build --target export --output type=local,dest=. .` — `index.html` stays under 16,050,000 bytes.
- Progress lives in `PROGRESS-CHECKPOINT.md`, `recent_updated.md` and the SDD ledgers under `.superpowers/sdd/`.

## Owner's rules

- Run handbook commands only inside the lab containers or the offline probe VMs; this host builds, tests and runs git.
- Push or merge only when the owner asks for it in the session.
- Opus 5.6 plans, reviews and builds (sonnet for small re-reviews). Run one heavy job (Docker build or VM pass) at a time.
- The main copy of this repo is the one on the owner's pendrive (NTFS, `core.fileMode=false`); the copy under the home folder is its backup. At every checkpoint run `.claude/checkpoint.sh` from the pendrive copy. The owner moves between Fedora and Ubuntu with the pendrive, so keep paths relative to the repo.
- Before every push: `research/prepublish_scan.py`, a check for GitHub-worm signs (new workflow files, unknown files, leaked tokens), and an ECC security review of the diff.
- Every fact a module or card states is backed by a lab run or an official source, saved with its link and date under `research/`.
- Write each command so a reader on any listed system can run it: the owner's rule is that a DevOps engineer never knows which OS the client has.
- Put decisions to the owner as numbered questions, recommended answer first.
- Leave `reports/verify/verify-2026-11-17-partial.*` as they are.

## Agent skills

### Issue tracker

Local markdown under `.scratch/` (git-ignored; the repo is public). See `docs/agents/issue-tracker.md`.

### Triage labels

The five default role strings (`needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`). See `docs/agents/triage-labels.md`.

### Domain docs

Single-context: `GLOSSARY.md` and `docs/adr/` at the repo root, created when a term or decision is settled. See `docs/agents/domain.md`.
