# Command availability across Linux systems: design

Date: 20 November 2026. Status: part 1 (the probe, section 6) is built and has produced `availability.tsv`;
parts 2 to 4 (the site, the alternatives, the content pass) are not started.

## 1. Intent and why

A reader ran `lsb_release -a` from the handbook on another machine and was told to install it,
while `hostnamectl` on the same machine answered straight away. The handbook did not warn them.

The cause: the handbook's commands are only verified on Ubuntu 24.04 (`labs/vm/`), where
`lsb_release` happens to be installed. Nothing records where a command is missing, which package
provides it, or what to type instead.

The owner's reason this matters: a DevOps engineer rarely chooses the operating system. It is
whatever the client or the employer already runs, so the handbook has to read correctly on a system
the reader did not pick.

This feature tells the reader, at the point where they meet a command:

1. on which Linux systems it is there on a fresh install,
2. how to install it where it is not,
3. a command that works on every system, when one exists.

Every statement of type 1 and 2 must be a tested fact from a real system, not written from memory.

## 2. Goals, non-goals, anti-goals

**Goals**

- G1. For every command name the Command Decoder knows, record its status on five systems:
  Ubuntu 24.04, Debian 12, Rocky Linux 9 (standing for the RHEL family, AlmaLinux included),
  Fedora (the current stable release at probe time) and Alpine (current stable).
- G2. Show that status on each Command Decoder card, in the per-submodule "Decode the commands
  used here" boxes, and next to roadmap key commands.
- G3. For commands that are not on every system, show a "works everywhere" alternative when a
  sensible one exists, and prove that alternative is itself present on all five.
- G4. Adding a sixth system later (openSUSE, Arch) is one new entry in a list plus a probe run.
  The owner said "any linux": the design must not hard-code five.
- G5. A report that lists, per module, the commands that are not universal.
- G6. A content pass over the modules, driven by that report: wherever a module tells the reader to
  run a non-universal command as the first or only way to get something, the text names the
  works-everywhere command as well (section 8a).

**Non-goals (first version)**

- Testing whether a command's options behave the same on each system. Only presence is recorded,
  plus one flag for Alpine's BusyBox versions (which accept fewer options).
- macOS and Windows. They keep their own modules.
- Rewriting module prose beyond the targeted edits of G6 (no restructuring, no new sections).
- A "my system" selector that hides the other systems' notes.
- A note under every code block (too heavy for the size budget, see section 3).

**Anti-goals (it has failed if any of these happen)**

- A note that is wrong: says "installed" where it is not, or names a package that does not provide
  the command.
- Any handbook command executed on the host, or anything installed on the host.
- `index.html` going over 15,950,000 bytes.
- Personal names, home paths or host names in any committed file.

## 3. Constraints (from the existing project)

- **Host safety.** Probing happens only inside throwaway VMs run by QEMU in the existing runner
  container (`devops-handbook-vm:local`, started with `--cap-drop ALL`, `/dev/kvm`, no published
  ports). No host installs, no boot services, never touch other containers or images.
- **Images are checked before use.** Today the Ubuntu image is used only after `SHA256SUMS.gpg`
  verifies against Ubuntu's keyring and the image's sha256 matches. Each new system gets the
  strongest check its publisher offers (see section 6.2).
- **Size.** `index.html` is 15,500,082 bytes; the limit is 15,950,000 (asserted by several tests as
  `SIZE_LIMIT`). This feature may add at most **80 KB** to `index.html`.
- **One offline file.** No external loads. Data ships inside `index.html`.
- **Generators follow one pattern.** A feature is a `*_site.py` module that exports CSS, a script
  and build-time functions, wired into `build_site.py` (see `keycmd_site.py`, `focus_site.py`), with
  a `tests/test_*.py` file of pure tests (no Docker, no VM).
- **Public repository.** Everything written to a report or kept log goes through `scrub()` in
  `labs/vm/vmctl.py`.
- **Work stays local.** No push without the owner asking.
- **The host changes.** The owner works on this project from more than one machine (Fedora now,
  Ubuntu 26.04 next; the project folder travels on a removable drive). Nothing in this feature may
  depend on the host's distribution or on tools installed on the host beyond Docker, KVM and
  Python 3 from the standard library. Everything else runs inside the runner container or the VMs.
  `availability.tsv` is committed data, so the site builds on a host that has never run the probe.

## 4. Approaches considered

**A. Probe official cloud images in throwaway VMs (chosen by the owner).** Boot each system's
official generic cloud image, test every command name, ask the package manager about the missing
ones. Every note is a tested fact and the run can be repeated when a new release comes out. Costs
the most to build: four new images to fetch, check and boot, one of them Alpine.

**B. Probe official container images.** Minutes to build (`docker run debian:12 ...`). Rejected:
container images are stripped down. They have no systemd, so `hostnamectl`, `journalctl` and
`systemctl` would be reported missing, which is false on a real server. The handbook is about
servers.

**C. Write the notes from general knowledge, spot-check a sample.** Fastest. Rejected by the
owner: nothing proves the notes, and this handbook's value rests on verified content.

**Presentation.** Chosen: one compact line on the Decoder card, a count on the decode box, a badge
on key commands. Rejected: a note under every code block (about 18,000 command uses; far over the
80 KB budget and noisy).

## 5. Definitions (these are decisions, so every builder uses the same ones)

- **Command name.** The first word of each `Match:` key on a Command Decoder card (`commands/*.md`,
  parsed by `command_decoder.load_cards`). `Match: docker compose, docker` gives the name `docker`.
- **The probe list** is the union of:
  1. the command names of every card **except** the cards in `commands/windows-and-macos.md`
     (those tools are not Linux tools; their cards get no availability line at all);
  2. the effective command word of every roadmap key command, as `command_decoder.command_words`
     finds it after stripping wrappers (so `sudo ss -ltnp` contributes `ss`);
  3. the wrapper words themselves when a key command uses them (`sudo`, `doas`, `watch`,
     `timeout`, ...: the members of `command_decoder.WRAPPERS`). Alpine, for one, may not ship
     `sudo`, and the reader needs to know.

  A word is only probed if it is a plain name: lower-case letters, digits, `.`, `_`, `+`, `-`, no
  `/`. Absolute paths such as `/var/ossec/bin/...` are skipped. The report lists every skipped word
  and every excluded card so a person can check the exclusions.
  (Card keys are stored lower-cased, so `command_decoder.POWERSHELL_RE` cannot be used to spot
  PowerShell names; the family exclusion replaces it.)
- **Whose shell and PATH.** The probe asks the question the reader would ask after logging in over
  SSH: it uses the image's own default login user, unchanged (only the SSH key is added), and runs
  the presence script through that user's own login shell started as an interactive login shell
  (non-interactive bash hides aliases). So the PATH, the builtins and the aliases are the ones a
  person gets: bash on most systems, BusyBox ash on Alpine. An alias that stands in front of a real
  program is classified by the program; an alias with no program behind it counts as `sh`.
- **Fresh install.** The system's official generic cloud image, booted once, before any package is
  installed. For Ubuntu this is the plain cloud image, **not** the verify VM's prepared image
  (which has many extra packages).
- **Status of a name on a system**, exactly one of:

  | Code | Meaning | How it is decided |
  |---|---|---|
  | `y` | there on a fresh install, on a normal user's PATH | `command -v NAME` succeeds as the login user |
  | `root` | there, but only on root's PATH (`/usr/sbin`, `/sbin`) | fails as the user, succeeds with root's PATH |
  | `bb` | there, as a BusyBox applet (fewer options) | resolves to the busybox binary |
  | `sh` | a builtin or keyword of this system's login shell, no separate program | `command -v` prints a bare name, not a path |
  | `bash` | a bash builtin, and this system's login shell is not bash | missing here, and `sh` under bash on another probed system |
  | `other` | belongs to another distribution family; not meant to be installed here (`apt` on Fedora, `dnf` on Debian) | override file, see 6.3 |
  | `vendor` | not there; comes from its vendor's own repository, not the system's (`kubectl`, `terraform`) | not packaged, and listed in the override file, see 6.3 |
  | `pkg:NAME` | not there; package `NAME` from the default repositories provides it | package manager query |
  | `extra:REPO:NAME` | not there; provided by `NAME` in an extra repository (EPEL on Rocky, `community` on Alpine if not enabled by default) | package manager query with that repository enabled |
  | `-` | not there and no package found | both queries empty |
  | `clash:HOW` | a program **is** there under this name, but it is a different tool from the one the handbook means (`packer` on Rocky 9 is cracklib's, not HashiCorp Packer). `HOW` says how to get the intended tool and is one of `vendor`, `pkg:NAME`, `extra:REPO:NAME`, `-` | override file only, see 6.3 (owner decision, 21 Nov) |
  | `?` | not probed yet on this system (a name added after the last probe, or a run that did not finish for this system) | no result recorded; the site shows nothing for it |

- **Universal.** A name is universal when its status is `y`, `sh` or `bb` on every probed system.
  A `clash:` cell is never universal: the intended tool is not there.
  `vendor` and `other` names are never universal, but they are not "may need installing" either:
  they get their own wording (7.1) and are left out of the decode-box count (7.2).
  `root` counts as present but is still shown, because "command not found" as a normal user is the
  same surprise for the reader.
- **Works-everywhere alternative.** A command line, written by hand, whose own first word is `y` or
  `sh` on every probed system. Example: for `lsb_release`, `cat /etc/os-release`.

## 6. Part 1: the probe

### 6.1 Shape

A new subcommand of the existing tool: `python3 labs/vm/vmctl.py probe [--systems a,b] [--check]`.
It reuses the runner container, the named volume, `VM`, `dx`, `scrub` and the lock in `vmctl.py`.
It does **not** reuse the verify pass: it never runs a handbook command.

Systems live in one data file, `labs/vm/systems.json`: one entry per system with an id, a display
label, the image URL, how to check the image, the login user, and the package-query recipe. Adding
a system is adding an entry (G4). The existing Ubuntu constants in `vmctl.py` stay as they are for
`prepare`/`verify`; the probe reads `systems.json`.

For each system the probe:

1. Fetches the image into the volume's cache and checks it (6.2). A failed check aborts that
   system and nothing boots.
2. Boots it on a throwaway overlay with a first-boot seed that only adds the SSH key to the image's
   own default login user. It must not create a user or set a shell (see "Whose shell and PATH").
3. **Presence pass**, before anything is installed: sends one POSIX `sh` script over SSH that takes
   the list of names on stdin and prints one line per name with its status (`y`, `root`, `bb`, `sh`
   or missing). The script is plain POSIX `sh` so that the same text runs under bash and under
   BusyBox `ash`; it must not need Python in the guest.
4. **Package pass**, for the missing names only: asks the system's package manager which package
   provides each one, first with the default repositories, then with the extra repository. This
   pass is online and may install a lookup tool inside the VM (for example `apt-file`). Queries must
   be batched; one process per name is too slow.
5. Powers the VM off and deletes its overlay.

Network: the probe VM is online for the package pass, like `prepare` is today (QEMU user
networking without `restrict=on`). That is acceptable because no handbook command runs in it.
The runner container keeps its existing restrictions.

The systems are probed one after another: the runner container's limits (3 GB of memory, one
fixed SSH forward) fit one VM at a time and are not to be raised for this. The time target is
soft: about 30 minutes for all systems on a machine with KVM; slower is acceptable, a wrong note
is not.

### 6.2 Checking each image

Rule: use the strongest check the publisher offers, in this order: a signature verified against the
publisher's key shipped in the runner image, either over the checksum file (`gpg-detached`,
`gpg-clearsign`) or, where the publisher signs the image file itself, over the image (`gpg-image`:
the image's detached signature is checked before the image is used, then its sha256 is computed
locally and recorded); else a checksum file fetched over HTTPS from the publisher's own domain
(`https-sums`). Record which one was used, per system, in the data file header and in the report.
The builder must confirm each publisher's current scheme from its documentation rather than from
memory, and add the needed public keys to `labs/vm/Dockerfile` (which rebuilds the
runner image; its janitor label must not change).

### 6.3 Output

- `availability.tsv` at the repository root (next to `keycmd_notes.tsv`), committed. Tab-separated:
  the name, then one column per system holding a status code from section 5. Header comment lines
  give, per system: label, image file name, image sha256, check method, probe date. Rows sorted by
  name so re-runs produce small diffs.
- `reports/availability/availability-YYYY-MM-DD.md`: totals per system, the non-universal names
  grouped by handbook module (G5), and the check method per image. Written through `scrub()`.
- `probe --check` (no VM): lists probe-list names that have no row in `availability.tsv`.

**Overrides.** A package manager's answer can be true and still mislead: on a RHEL-family system
`docker` may be "provided" by a compatibility shim for another tool; `apt` may be packaged on
Fedora; `kubectl` may come back as not packaged although everyone installs it from its vendor.
`availability_overrides.tsv` (repository root, hand-kept, small) corrects these: name, system id
or `*`, the status to use (`other`, `vendor`, or a specific `pkg:NAME`), and a reason of at most
110 characters. The probe applies it when writing `availability.tsv` and the report lists every
override applied with its reason. Rules: an override may never turn a missing command into `y`,
`root`, `bb` or `sh`; `vendor` may only be applied where the probe itself found the name absent.

Added by the owner's decisions of 21 November:
- An override may set `-` (not packaged) where the probe found the name absent. It never claims
  presence, so it is safe; use it when the only package answer is an unrelated program (`smem` on
  Alpine, whose only answer is `cfitsio`).
- An override may set `extra:REPO:NAME` where the probe found the name absent, but only on a single
  system (never `*`) and only with that system's own extra repository id from `systems.json`. Use
  it when the default archive's package is the wrong implementation and the right one lives in the
  extra repository (`zfs` on Debian 12: `zfsutils-linux` from `contrib`, not `zfs-fuse`).
- `clash:HOW` is the one override allowed on a **present** cell (`y`, `root`, `bb`): only on a single
  system, never `*`, and only with a reason naming the program that is really there. It keeps the
  fact that something answers to the name and tells the reader how to get the intended tool.
- Debian 12 gets `contrib` as its extra repository in `systems.json`, so the probe asks it with the
  same evidence rule as EPEL on Rocky.
Seed for the `vendor` list: the tools `labs/vm/verifylib.py` already classes as EXTERNAL.

### 6.4 If a system cannot be probed

Alpine is the likely hard one (different init, different first-boot tooling, no bash). If a system
cannot be made to boot and answer within a bounded effort, the builder stops and reports back with
what was tried; the feature then ships with the systems that work and the report says which system
is absent and why. A system is never filled in from memory.

## 7. Part 2: the site

New module `avail_site.py`, wired into `build_site.py` like `keycmd_site.py`. It reads
`availability.tsv` and `availability_alt.tsv` (section 8) at build time.

**7.1 Decoder card.** Under the card's existing Instead of / Safety lines, one "Available" line per
command name on the card that is not universal, plus a "Works everywhere" line when an alternative
exists. Sketch (values are placeholders until probed):

```
lsb_release   Ubuntu: yes · Debian: install lsb-release · Rocky: … · Fedora: … · Alpine: …
              Works everywhere: cat /etc/os-release
```

A card whose names are all universal gets one short line saying so ("On every system checked"),
so the reader can tell "checked and fine" from "not checked". A name with no row yet shows nothing.

Wording per status: `y` "yes"; `root` "yes, as root (it is in /usr/sbin)"; `bb` "yes, BusyBox
version (fewer options)"; `sh` "yes (shell builtin)"; `bash` "bash builtin: this system's shell is
not bash"; `pkg:X` "install X" with that system's install command; `extra:R:X` "install X from R";
`other` "another family's tool"; `vendor` "from its vendor's repository"; `-` "not packaged".

(The card's existing line is rendered as "Use instead of:", from the `Instead of:` field.)

**7.2 Decode boxes.** The collapsed summary of a submodule's box gains a short suffix when any of
its commands is not universal, for example "· 2 may need installing". Opening the box shows the
cards, which already carry 7.1's lines.

**7.3 Key commands.** In the 3D map's "Key commands" lists, a small badge next to the safety badge
when the command's effective command word (or a wrapper it uses) may need installing. It links to
the card. Note where this lives: the lists and the safety badge are drawn by the map script inside
`build_site.py`; `keycmd_site.py` only supplies the per-command data (`cmdx`) and the CSS. So the
badge needs one more field in that data and a few lines in the map script.

**7.4 Size and search.** The data ships once, as a compact JavaScript object keyed by name; the
lines are drawn by the page script when a card or box is shown (the pattern `DECODER_SCRIPT`
already uses for "Used in"). Availability text is excluded from the site search (`no-index`), so
searching "Debian" does not return every card. Budget: at most 80 KB added to `index.html`.

**7.5 Systems shown.** Taken from `availability.tsv`'s header, in file order. No system name is
hard-coded in `avail_site.py` (G4).

## 8. Part 3: works-everywhere alternatives

`availability_alt.tsv` at the repository root, written by hand: name, alternative command line,
and a note of at most 110 characters saying what differs (for example "same facts, no codename
line").

- **Required** for every non-universal name that appears in a roadmap key command
  (`roadmap.json` "commands" lists), unless no sensible alternative exists; then the row says so
  explicitly with `-` and a reason.
- **Optional** for other names.
- A test checks every alternative's first word is `y` or `sh` on all probed systems according to
  `availability.tsv`, so an alternative can never itself be a command that needs installing.

This part can only start after part 1 has produced real data.

## 8a. Part 4: the content pass

Driven by the report from part 1 and the alternatives from part 3. For each module, in the places
where a non-universal command is the first or only way the text offers to get something:

- keep the original command, and add the works-everywhere command beside it, in the module's
  existing step format (Goal / commands / sample output / What it means);
- where a code block's comment or the prose says or implies "this is always there", correct it;
- do not restructure sections, add new sections, or change sample outputs that were verified.

Scope rule so this stays bounded: only names that have a row in `availability_alt.tsv` are touched.
Each edited module is rebuilt and its unit tests re-run; the changed modules are listed in
`recent_updated.md`. The edits are made module by module so they can be reviewed as separate diffs.

## 9. Tests (pure, no VM)

`tests/test_avail.py`, in the style of `tests/test_keycmd.py`:

- `availability.tsv` parses; every cell is a valid status code; rows are sorted; the header names
  each system's image, sha256, check method and date.
- Every plain-name effective command word and wrapper of a roadmap key command has a row (the core
  is never unprobed).
- Overrides: valid status, a reason, and the two rules in 6.3.
- Alternatives: the rule in section 8.
- Built page: a known non-universal name shows its line on its card; a universal card shows the
  "every system" line; a decode box with a non-universal command shows the suffix; the search index
  does not contain availability text; `index.html` is within `SIZE_LIMIT`.
- Probe unit tests on recorded sample output: parsing the presence script's lines and each package
  manager's answer into status codes. The guest script itself is checked with `sh -n` only.
- `vmctl.py` rules already asserted by `tests/test_vm_verify.py` (no `--privileged`, no published
  ports, no prune commands) must still pass.

## 10. Order of work

1. Part 1 (probe and data). Useful alone: the report already answers "what is missing where".
2. Part 2 (site), built against the real `availability.tsv`.
3. Part 3 (alternatives), then rebuild.
4. Part 4 (content pass), module by module.

Each part ends with the unit tests passing and a short entry in `recent_updated.md`. Nothing is
pushed.

## 11. Decisions and who made them

| Decision | Made by |
|---|---|
| Systems: Ubuntu, Debian 12, Rocky/AlmaLinux 9, Fedora, Alpine; "any linux" | Owner |
| Evidence from real throwaway VMs | Owner |
| "any linux" means easy to add systems, not more than five now | Designer's reading; owner can correct |
| Rocky Linux 9 stands for the RHEL family (AlmaLinux not probed separately) | Designer |
| "Fresh install" = the official generic cloud image | Designer |
| Status codes, including `root` and `bb` | Designer |
| Shown on Decoder cards, decode boxes and key commands; not under every code block | Designer, agreed by owner in outline |
| 80 KB budget | Designer |
| Alternatives required only for key commands | Designer |
| Probe through the default user's own login shell and PATH; new `bash` status | Designer, after the reviewer's question |
| Windows/macOS cards excluded; `sudo` and other wrappers probed | Designer, after the reviewer's question |
| Hand-kept override file with `other` and `vendor` statuses | Designer, after the reviewer's question |
| VMs probed one at a time; 30 minutes is a soft target | Designer |
| Content pass over modules (part 4); nothing may depend on the host system | Owner |
| Five systems only: Ubuntu 24.04, not 26.04 (26.04 was tried and worked, 21 Nov) | Owner |
| Overrides stay per system; G4 means one `systems.json` entry plus that system's override rows | Owner (by keeping 24.04 only) |
| Ubuntu 24.04 `mysql*` commands keep the MariaDB packages | Owner, 21 Nov |
| A **name-clash** marking for a present name that is a different program (first case: `packer` on Rocky 9 is cracklib's, not HashiCorp Packer). The cell says "another program uses this name" and how to get the intended tool. Build it before part 2 renders anything | Owner, 21 Nov |
| Overrides may set `-` (not packaged); it never claims presence (first case: `smem` on Alpine, whose only answer is the unrelated `cfitsio`) | Owner, 21 Nov |
| Debian 12 `zfs`/`zpool`: point at OpenZFS `zfsutils-linux` from Debian's `contrib` section (with a note that `contrib` must be enabled, as Debian's own ZFS guide says), not the old `zfs-fuse`. OpenZFS is also what TrueNAS SCALE (Debian-based) ships | Owner left it to the designer, 21 Nov |

## 12. Left to the builder

- The exact image URLs, check scheme and public keys per system (confirm from each publisher).
- How to pass the SSH key and user to each image on first boot.
- The package-query commands per package manager and how to batch them.
- The compact encoding of the data inside `index.html`, within the 80 KB budget.
- CSS and exact wording details, matching the existing Decoder card style.
- Whether the probe lives in `vmctl.py` or a sibling module that imports from it.
