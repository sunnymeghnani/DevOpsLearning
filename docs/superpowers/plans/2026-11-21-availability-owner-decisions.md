# Plan: the owner's data decisions for the availability probe (follow-up to part 1)

Spec: `docs/superpowers/specs/2026-11-20-command-availability-design.md`. The binding parts are §5 (the `clash:HOW` row and universality) and §6.3 ("Added by the owner's decisions of 21 November"). Section §11 records the decisions themselves.

Goal: put three owner decisions into the data before part 2 renders anything:
- `smem` on Alpine becomes "not packaged";
- `packer` on Rocky becomes a name clash;
- `zfs`/`zpool` on Debian 12 come from `contrib`.

Ubuntu's `mysql*` stays MariaDB; there is nothing to do for it.

## Global Constraints

- Nothing is installed on the host, and no handbook command runs on the host. Probing happens only in VMs inside the runner container `devops-handbook-vm`.
- The host needs only Docker, `/dev/kvm` and the Python 3 standard library. No host-specific code, and no test that reads host files.
- Runner container flags stay as they are: `--cap-drop ALL`, `--security-opt no-new-privileges:true`, `--read-only`, no published ports, `--memory 3g`. One VM at a time. No `--privileged`, no `docker ... prune`. `tests/test_vm_verify.py::test_orchestrator_rules` must keep passing.
- An image is never booted unless its check passed. A status is never written from memory: every override row needs evidence and a reason of at most 110 characters.
- Everything written to a report or a kept log goes through `vmctl.scrub()`, and guest text goes through the existing control-character cleaning.
- The repository is public: no personal names, home paths or host names in any committed file.
- Work on `main`. Commit locally after each task, and **never push**. Commit messages end with `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.
- Tests are pure: no Docker, no VM, no network.
- Probe VMs may use the network for package metadata. Nothing is installed in a guest.

---

### Task 1: Overrides may set `-` and `extra:REPO:NAME`

**Files:** `labs/vm/probelib.py`, `labs/vm/vmctl.py` (only if override validation needs the systems list), `availability_overrides.tsv`, `tests/test_probe.py`, `labs/vm/README.md`.

1. Extend `OVERRIDE_RE` (and whatever validates override rows) so that a status may also be `-`, or `extra:REPO:NAME`.
   - `-` follows the same rule as `vendor`: it applies only where the probe found the name absent, never on `y`/`root`/`bb`/`sh`/`bash`.
   - `extra:REPO:NAME`:
     - is allowed only for a single system (a `*` row is rejected when the file is read);
     - REPO must equal that system's own `extra_repo.id` in `systems.json`, otherwise the row is rejected with a clear error;
     - it applies only where the probe found the name absent.
2. Tests:
   - `-` is accepted and applied over `pkg:`;
   - `-` is refused on a present cell;
   - `extra:` with `*` is rejected;
   - `extra:` with another system's repo id is rejected;
   - `extra:` is accepted for the system's own repo.
3. Add the row `smem	alpine	-	<reason>`. The reason says the only package answer, cfitsio, is an unrelated FITS library. The evidence is the kept probe answer.
4. README: update the override rules.
5. Run the focused tests, then commit.

(The `zfs` row waits for Task 3, because Debian has no extra repo yet.)

### Task 2: The `clash:HOW` status

**Files:** `labs/vm/probelib.py`, `availability_overrides.tsv`, `tests/test_probe.py`, `labs/vm/README.md`.

1. `STATUS_RE` accepts `clash:vendor`, `clash:-`, `clash:pkg:NAME` and `clash:extra:REPO:NAME`. The TSV parse and render round-trip it.
2. Overrides may set `clash:HOW`, with these limits:
   - on a single system only (a `*` row is rejected);
   - only on a present cell (`y`, `root`, `bb`), so this is the one exception to "never change a present cell";
   - never on `sh`/`bash`;
   - a `clash:extra:REPO:NAME` must use that system's own repo id (the same check as Task 1).
3. `is_universal`: a row with any `clash:` cell is not universal.
4. `derive_bash` and any other code that branches on statuses must treat `clash:` safely. Check every place that matches on status prefixes.
5. The report:
   - counts `clash:` cells in the totals (a new column or line);
   - lists them in a "Name clashes" section with the reason, through the existing cleaning.
6. Tests:
   - parse/render round trip;
   - accepted on `y` and `root`;
   - refused on missing, `sh` and `bash`;
   - refused with `*`;
   - `is_universal` is False with a clash;
   - the report section is present.
7. Add the row `packer	rocky-9	clash:vendor	<reason>`. The reason says `/usr/sbin/packer` is cracklib's program, and that HashiCorp Packer comes from HashiCorp's repo. The evidence is the probe answer plus the package owning `/usr/sbin/packer`, checked in a throwaway Rocky VM from metadata only (`rpm -qf` on the fresh image is fine, since it is a read-only query).
8. README: document the status. Run the focused tests, then commit.

### Task 3: Debian `contrib` as an extra repository, a full run and the docs

**Files:** `labs/vm/systems.json`, `labs/vm/probe_pkg_apt.sh`, `labs/vm/vmctl.py` (if needed), `availability_overrides.tsv`, `availability.tsv`, `reports/availability/`, `tests/test_probe.py`, the fixtures, `labs/vm/README.md`, `recent_updated.md`, `PROGRESS-CHECKPOINT.md`.

1. In `systems.json`, give debian-12 `"extra_repo": {"id": "contrib", "enable": "<the exact command a learner runs to enable contrib on a fresh Debian 12 cloud image>"}`.
   - Read the real sources file in a throwaway Debian VM to see whether it uses deb822 `debian.sources` or `sources.list`, and write the command for that format.
   - The command must be correct and safe to paste.
2. `probe_pkg_apt.sh`: when `$1` names an extra component, it also queries that component's Contents files and labels those answers with the repo id.
   - Do this without changing the guest's own apt configuration permanently. Prefer a temporary sources file passed through apt options, like the existing temporary apt.conf.
   - Lookups stay literal and batched, and nothing is installed.
   - Ubuntu passes no extra id, so its behaviour must not change.
3. Tests: the stand-in test for the apt script covers an extra component and its repo labelling, plus the unchanged no-extra path. Save a scrubbed fixture of the real output.
4. Add override rows, with evidence from the probe's own contrib answer:
   - `zfs	debian-12	extra:contrib:zfsutils-linux	<reason>`
   - `zpool	debian-12	extra:contrib:zfsutils-linux	<reason>`
5. Run one full five-system probe (`python3 labs/vm/vmctl.py probe`).
   - Explain every changed cell versus HEAD before the run. Expected changes: smem/alpine, packer/rocky-9, zfs and zpool on debian-12, plus any Debian name that had no default answer and now gets a contrib answer (`-` → `extra:contrib:…`). List each of those.
   - `probe --check` must exit 0.
6. Docs:
   - README: describe Debian's extra repository, and update "Known limits" (the zfs-fuse note is no longer true for Debian).
   - `recent_updated.md`: a new numbered section.
   - `PROGRESS-CHECKPOINT.md`: the follow-up is done, and part 2 is next.
7. Gate:
   - the full host suite;
   - `docker build --target handbook-build .` (66 modules, no warnings, tests OK);
   - `python3 research/prepublish_scan.py` on `availability.tsv` and the report;
   - the Docker inventory before and after, with no runner container or overlay left.
8. Commit.
