# Command Availability, Part 1 (the probe): Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** A `vmctl.py probe` command that boots each Linux system's official cloud image in a throwaway VM, records where every handbook command is present on a fresh install, and writes `availability.tsv` plus a report.

**Architecture:** Pure logic lives in a new `labs/vm/probelib.py` (no Docker, fully unit-tested), the way `verifylib.py` does for the verify pass. `labs/vm/vmctl.py` gains a thin `probe` subcommand that reuses its runner container, `VM` class, `dx`, `scrub` and lock. Systems are data in `labs/vm/systems.json`; guest-side work is three small POSIX shell scripts that print one fixed line format.

**Tech Stack:** Python 3 standard library only on the host; Docker + QEMU/KVM in the existing runner image; POSIX `sh` in the guests.

**Spec:** `docs/superpowers/specs/2026-11-20-command-availability-design.md` (this plan covers its part 1: sections 5 and 6, and the probe tests of section 9). Parts 2 to 4 get their own plans once `availability.tsv` holds real data.

## Global Constraints

- Nothing is installed on the host and no handbook command runs on the host. Probing happens only in VMs inside the runner container `devops-handbook-vm`.
- Host needs only Docker, `/dev/kvm` and Python 3 standard library. No host-distribution-specific code (the owner alternates between Fedora and Ubuntu 26.04).
- Runner container flags stay as they are: `--cap-drop ALL`, `--security-opt no-new-privileges:true`, `--read-only`, no published ports, `--memory 3g`. One VM at a time. No `--privileged`, no `docker ... prune` (asserted by `tests/test_vm_verify.py::test_orchestrator_rules`, which must keep passing).
- An image is never booted unless its check passed. Use the strongest check the publisher offers; record which one.
- A status is never written from memory. If a system cannot be probed, its column stays `?` and the report says why.
- Everything written to a report or kept log goes through `vmctl.scrub()`.
- The repository is public: no personal names, home paths or host names in any committed file.
- Commit locally after each task. **Never push.**
- Work on `main` (the project has no branch workflow). Commit messages end with `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.
- Tests are pure (`python3 -m unittest tests.test_probe`): no Docker, no VM, no network.
- On Fedora, every `docker` call made from inside the Claude app logs one harmless SELinux `nnp_transition` denial. It blocks nothing. Tasks 1 to 4 need no Docker at all.

## Review Focus

1. **Aliases and functions.** `command -v which` can print `alias which=...` or a function name on some systems. Expected: status `sh` (present, not a program), never "missing". Test in Task 2.
2. **Symlink chains.** `nc`, `vi`, `python` are often links to another program; on Alpine most tools link to BusyBox. Expected: `bb` only when the final target's file name is exactly `busybox`; any other link is `y`. Test in Task 2.
3. **Names with regex characters.** `g++`, `c++`, `ld.so` contain `+` and `.`. Expected: they are probed and looked up literally, never as a pattern. Test in Tasks 1 and 4.
4. **An interrupted run.** A shutdown killed the 17 November verify run half-way. Expected: `availability.tsv` is replaced atomically, and a system whose probe did not finish keeps its previous column. Test in Task 3.
5. **An image that fails its check or cannot boot.** Expected: that system is skipped with a clear reason, the other systems still run, and its column is not touched. Test in Task 6.

---

## File structure

| File | Responsibility |
|---|---|
| `labs/vm/probelib.py` (new) | Pure: probe list, parsing guest output, status rules, overrides, TSV read/write, report text |
| `labs/vm/probe_guest.sh` (new) | Guest presence pass. POSIX `sh`. Reads names on stdin, prints `S` and `P` lines |
| `labs/vm/probe_pkg_apt.sh`, `probe_pkg_dnf.sh`, `probe_pkg_apk.sh` (new) | Guest package pass per package-manager family. Print `K` lines |
| `labs/vm/systems.json` (new) | One entry per system |
| `labs/vm/vmctl.py` (modify) | `probe` subcommand: fetch and check images, boot, run the two passes, write outputs |
| `labs/vm/Dockerfile` (modify) | Publisher keys needed to check the new images |
| `availability.tsv` (new, generated, committed) | The data |
| `availability_overrides.tsv` (new, hand-kept) | Corrections for true-but-misleading package answers |
| `reports/availability/availability-YYYY-MM-DD.md` (generated) | Human report |
| `tests/test_probe.py` (new) | Pure tests |
| `tests/fixtures/probe/` (new) | Recorded guest output used by the parser tests |
| `labs/vm/README.md`, `DOCKER.md`, `recent_updated.md` (modify) | Usage and log |

**Guest line protocol** (tab-separated, one record per line; any other line is ignored):

```
S	shell	bash                 facts: shell, path, os (PRETTY_NAME from /etc/os-release)
P	lsb_release	missing      presence: y | root | bb | sh | missing
K	lsb_release	default	lsb-release      package answer: name, repository id ("default" or the extra repo's id), package
```

---

### Task 1: The probe list

**Files:**
- Create: `labs/vm/probelib.py`
- Test: `tests/test_probe.py`

**Interfaces:**
- Consumes: `command_decoder.load_cards(here)`, `command_decoder.segments(line)`, `command_decoder._shell_words(line)`, `command_decoder.WRAPPERS`, `command_decoder.ENV_ASSIGN_RE`; `roadmap.json` (`nodes[].commands` is a list of command strings).
- Produces:
  - `PLAIN_NAME = re.compile(r"[a-z0-9][a-z0-9._+-]*\Z")`
  - `EXCLUDED_FAMILIES = ("windows-and-macos.md",)`
  - `probe_list(here: str) -> dict` with keys `"names"` (sorted list of str), `"skipped"` (sorted list of `(word, reason)`), `"excluded_cards"` (sorted list of card names).
  - `wrappers_used(line: str) -> list[str]`
  - `split_plain(words: list[str]) -> tuple[list[str], list[str]]` (sorted unique plain names, sorted unique other words)

- [ ] **Step 1: Write the failing tests**

```python
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "labs" / "vm"))
import probelib as P

class ProbeList(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pl = P.probe_list(str(ROOT))

    def test_card_names_and_key_command_words(self):
        names = set(self.pl["names"])
        for n in ("lsb_release", "hostnamectl", "ss", "df", "docker", "kubectl"):
            self.assertIn(n, names)
        self.assertEqual(self.pl["names"], sorted(names))          # sorted, no duplicates

    def test_wrappers_are_probed(self):
        self.assertIn("sudo", self.pl["names"])                    # 94 key commands start with sudo
        self.assertEqual(P.wrappers_used("sudo -u postgres psql -c 'select 1'"), ["sudo"])
        self.assertEqual(P.wrappers_used("FOO=1 timeout 5 curl -s x | sudo tee f"), ["timeout", "sudo"])
        self.assertEqual(P.wrappers_used("df -h"), [])

    def test_windows_and_macos_cards_are_excluded(self):
        names = set(self.pl["names"])
        for n in ("ipconfig", "netsh", "diskutil", "get-process"):
            self.assertNotIn(n, names)
        self.assertTrue(self.pl["excluded_cards"])

    def test_only_plain_names(self):
        for n in self.pl["names"]:
            self.assertRegex(n, P.PLAIN_NAME)
        for word, reason in self.pl["skipped"]:
            self.assertIsNone(P.PLAIN_NAME.match(word), word)
            self.assertEqual(reason, "not a plain name")
        self.assertEqual(P.split_plain(["ss", "/var/ossec/bin/agent_control", "Get-Process", "g++", "ss"]),
                         (["g++", "ss"], ["/var/ossec/bin/agent_control", "Get-Process"]))
        self.assertTrue(P.PLAIN_NAME.match("g++") and P.PLAIN_NAME.match("ld.so"))
        self.assertFalse(P.PLAIN_NAME.match("Get-Process") or P.PLAIN_NAME.match("/usr/bin/x") or P.PLAIN_NAME.match("!"))
```

- [ ] **Step 2: Run** `python3 -m unittest tests.test_probe -v`. Expected: ERROR, `No module named 'probelib'`.

- [ ] **Step 3: Implement `probe_list` and `wrappers_used` in `labs/vm/probelib.py`**

The list is the union of: (a) the first word of every `Match` key of every card whose `file` is not in `EXCLUDED_FAMILIES`; (b) for every roadmap key command, `words[0]` of every list `command_decoder.segments(cmd)` yields, plus the first word of `command_decoder.command_words(raw)` for each raw segment of `_shell_words(cmd)` (this second source is what catches absolute paths, which `segments` drops); (c) `wrappers_used(cmd)` for every key command. Key-command words are taken as written, not lower-cased, so a PowerShell name such as `Get-Process` fails `PLAIN_NAME` instead of being probed. All collected words go through `split_plain`; a word that fails `PLAIN_NAME` goes to `skipped` with the reason `"not a plain name"`. A name that only excluded cards carry is not probed. `wrappers_used` walks each raw segment of `_shell_words(line)` from its start, skipping `VAR=x` words and option words, and collects words that are in `WRAPPERS`, in order, without duplicates.

- [ ] **Step 4: Run** the tests. Expected: 4 tests, OK.

- [ ] **Step 5: Commit** `git add labs/vm/probelib.py tests/test_probe.py && git commit -m "Add the probe list for command availability"`

---

### Task 2: The guest presence script and its parser

**Files:**
- Create: `labs/vm/probe_guest.sh`
- Modify: `labs/vm/probelib.py`
- Test: `tests/test_probe.py`

**Interfaces:**
- Produces: `GUEST_SCRIPT = Path(__file__).with_name("probe_guest.sh")`; `parse_presence(text: str) -> tuple[dict, dict]` returning `(facts, presence)` where `facts` has keys `shell`, `path`, `os` and `presence` maps name to one of `y root bb sh missing`.

Script contract. It reads names from stdin, one per line, and for each prints one `P` line:

| Result of `command -v NAME` in the current shell | Printed |
|---|---|
| a path, whose fully resolved target's file name is `busybox` | `bb` |
| any other path | `y` |
| output that is not a path (a bare name, `alias ...`, a function) | `sh` |
| nothing, but found when `PATH` is extended with `/usr/local/sbin:/usr/sbin:/sbin` | `root` |
| nothing either way | `missing` |

The extra directories come from the environment variable `PROBE_ROOT_PATH` when it is set (the tests use this); the default is the three directories above.

It first prints `S shell` (the file name of the running shell, from `/proc/$$/exe` when readable, else `$0`), `S path` and `S os`. It uses only POSIX `sh` features and no external command except `readlink` and `sed` (present in BusyBox). The host runs it as `exec "$SHELL" -il /tmp/probe_guest.sh < names` (an interactive login shell, so the PATH, builtins and aliases are the ones a person gets after SSH; non-interactive bash hides aliases). When `command -v` prints `alias ...`, the script looks for a program of that name on PATH: found means `y` or `bb` as for any path, not found means `sh`.

- [ ] **Step 1: Write the failing tests**

```python
class GuestScript(unittest.TestCase):
    def run_script(self, names, path=None, shell="sh", root_path=None):
        env = dict(os.environ, **({"PATH": path} if path else {}), **({"PROBE_ROOT_PATH": root_path} if root_path else {}))
        p = subprocess.run([shell, str(P.GUEST_SCRIPT)], input="\n".join(names) + "\n",
                           capture_output=True, text=True, env=env, timeout=30)
        self.assertEqual(p.returncode, 0, p.stderr)
        return P.parse_presence(p.stdout)

    def test_syntax_is_posix(self):
        self.assertEqual(subprocess.run(["sh", "-n", str(P.GUEST_SCRIPT)]).returncode, 0)
        src = P.GUEST_SCRIPT.read_text()
        for bashism in ("[[", "local ", "function ", "<<<", "${!", "declare "):
            self.assertNotIn(bashism, src)

    def test_program_builtin_and_missing(self):
        facts, pres = self.run_script(["sh", "cd", "no-such-command-zz9"])
        self.assertEqual(pres, {"sh": "y", "cd": "sh", "no-such-command-zz9": "missing"})
        self.assertTrue(facts["shell"] and facts["path"])

    def test_busybox_link_chain_and_plain_link(self):
        with tempfile.TemporaryDirectory() as d:
            real = shutil.which("true")
            shutil.copy(real, f"{d}/busybox")                      # a real file named busybox (a stand-in)
            os.symlink(f"{d}/busybox", f"{d}/hop"); os.symlink(f"{d}/hop", f"{d}/wget")   # two-step chain
            os.symlink(real, f"{d}/othertool")
            _, pres = self.run_script(["wget", "othertool"], path=f"{d}:/usr/bin:/bin")
        self.assertEqual(pres, {"wget": "bb", "othertool": "y"})

    def test_root_only_path(self):
        with tempfile.TemporaryDirectory() as d:
            shutil.copy(shutil.which("true"), f"{d}/fdisk-zz9")
            _, pres = self.run_script(["fdisk-zz9", "sh"], path="/usr/bin:/bin", root_path=d)
        self.assertEqual(pres, {"fdisk-zz9": "root", "sh": "y"})

    def test_alias_output_counts_as_shell(self):
        self.assertEqual(P.parse_presence("S\tshell\tbash\nP\twhich\tsh\nnoise line\nP\tbad\n")[1], {"which": "sh"})

    def test_names_with_plus_and_dot(self):
        _, pres = self.run_script(["g++-no-such", "ld.so-no-such"])
        self.assertEqual(set(pres.values()), {"missing"})

    @unittest.skipUnless(shutil.which("busybox"), "busybox not installed here")
    def test_runs_under_busybox_ash(self):
        p = subprocess.run(["busybox", "ash", str(P.GUEST_SCRIPT)], input="cd\n", capture_output=True, text=True)
        self.assertEqual(P.parse_presence(p.stdout)[1], {"cd": "sh"})
```

- [ ] **Step 2: Run** the tests. Expected: FAIL (`GUEST_SCRIPT` missing).

- [ ] **Step 3: Write `labs/vm/probe_guest.sh` and `parse_presence`.** The parser ignores any line that is not `S<TAB>k<TAB>v` or `P<TAB>name<TAB>code` with a valid code.

- [ ] **Step 4: Run** the tests. Expected: OK (one may be skipped where `busybox` is absent).

- [ ] **Step 5: Commit** `git add labs/vm/probe_guest.sh labs/vm/probelib.py tests/test_probe.py && git commit -m "Add the guest presence script and its parser"`

---

### Task 3: Status rules, overrides and the data file

**Files:**
- Modify: `labs/vm/probelib.py`
- Create: `availability_overrides.tsv` (header comments only for now)
- Test: `tests/test_probe.py`

**Interfaces:**
- Consumes: `presence` from Task 2; package answers `dict[name, list[(repo, package)]]` (produced by Task 4's `parse_packages`).
- Produces:
  - `STATUS_RE = re.compile(r"(y|root|bb|sh|bash|other|vendor|-|\?|pkg:[A-Za-z0-9][A-Za-z0-9.+_-]*|extra:[a-z0-9-]+:[A-Za-z0-9][A-Za-z0-9.+_-]*)\Z")`
  - `resolve(presence: str, answers: list[tuple[str, str]], name: str) -> str`
  - `pick_package(name: str, packages: list[str]) -> str`
  - `derive_bash(table: dict[str, dict[str, str]], shells: dict[str, str]) -> None` (in place)
  - `parse_overrides(text: str) -> list[dict]` (keys `name`, `system`, `status`, `reason`); `apply_overrides(table, overrides) -> list[dict]` (the ones applied)
  - `is_universal(row: dict[str, str]) -> bool`
  - `render_tsv(systems: list[dict], table: dict[str, dict[str, str]]) -> str`; `parse_tsv(text: str) -> tuple[list[dict], dict]`
  - `merge_columns(old: dict, new: dict, probed_ids: list[str], all_ids: list[str], names: list[str]) -> dict`
  - `write_atomic(path: Path, text: str) -> None`

Rules:

- `resolve`: presence `y`/`root`/`bb`/`sh` returns itself. `missing` with a `default` answer returns `pkg:` + `pick_package`; else with an extra-repository answer returns `extra:REPO:PKG`; else `-`.
- `pick_package`: the package named exactly like the command; else the shortest name; ties broken alphabetically.
- `derive_bash`: for a name that is `sh` on at least one system whose shell is `bash`, every system whose shell is not `bash` and whose status is `-` or starts with `pkg:`/`extra:` becomes `bash`.
- Overrides file: tab-separated `name`, `system` (an id or `*`), `status`, `reason` (at most 110 characters). Allowed statuses: `other`, `vendor`, `pkg:NAME`. An override is ignored, and reported as rejected, when the cell is `y`, `root`, `bb`, `sh` or `?`. `vendor` applies only to a cell that is `-` or `pkg:`/`extra:`.
- `is_universal`: every cell is `y`, `sh` or `bb`.
- TSV: comment lines starting `#`, then one `#system` line per system with tab-separated `id`, `label`, `image`, `sha256`, `check`, `date`, `shell`, `install`; then a header row `name` + ids; then rows sorted by name. `parse_tsv(render_tsv(s, t)) == (s, t)`.
- `merge_columns`: result has every name in `names` and every id in `all_ids`; a cell comes from `new` when its system is in `probed_ids`, else from `old`, else `?`.

- [ ] **Step 1: Write the failing tests**

```python
class Status(unittest.TestCase):
    def test_resolve(self):
        self.assertEqual(P.resolve("y", [], "ss"), "y")
        self.assertEqual(P.resolve("missing", [("default", "lsb-release")], "lsb_release"), "pkg:lsb-release")
        self.assertEqual(P.resolve("missing", [("epel", "htop")], "htop"), "extra:epel:htop")
        self.assertEqual(P.resolve("missing", [("epel", "x"), ("default", "y")], "x"), "pkg:y")   # default repo wins
        self.assertEqual(P.resolve("missing", [], "nope"), "-")

    def test_pick_package(self):
        self.assertEqual(P.pick_package("dig", ["bind9-dnsutils", "dig", "knot-dnsutils"]), "dig")
        self.assertEqual(P.pick_package("nc", ["netcat-traditional", "ncat", "netcat-openbsd"]), "ncat")
        self.assertEqual(P.pick_package("x", ["bb", "aa"]), "aa")

    def test_derive_bash(self):
        t = {"shopt": {"deb": "sh", "alp": "-"}, "htop": {"deb": "pkg:htop", "alp": "pkg:htop"},
             "time": {"deb": "sh", "alp": "bb"}}
        P.derive_bash(t, {"deb": "bash", "alp": "ash"})
        self.assertEqual(t["shopt"], {"deb": "sh", "alp": "bash"})
        self.assertEqual(t["htop"]["alp"], "pkg:htop")             # not a builtin anywhere: untouched
        self.assertEqual(t["time"]["alp"], "bb")                    # present: untouched

    def test_overrides(self):
        t = {"kubectl": {"a": "-", "b": "y"}, "apt": {"a": "y", "b": "pkg:apt"}, "docker": {"a": "pkg:podman-docker", "b": "?"}}
        ov = P.parse_overrides("# c\nkubectl\t*\tvendor\tinstalled from the Kubernetes repository\n"
                               "apt\tb\tother\tDebian-family package manager\n"
                               "docker\t*\tvendor\tinstalled from Docker's repository\n")
        applied = P.apply_overrides(t, ov)
        self.assertEqual(t["kubectl"], {"a": "vendor", "b": "y"})   # never overrides a present command
        self.assertEqual(t["apt"], {"a": "y", "b": "other"})
        self.assertEqual(t["docker"], {"a": "vendor", "b": "?"})    # never overrides an unprobed cell
        self.assertEqual(len(applied), 3)
        with self.assertRaises(ValueError):
            P.parse_overrides("x\t*\ty\tcannot claim presence\n")
        with self.assertRaises(ValueError):
            P.parse_overrides("x\t*\tvendor\t" + "r" * 111 + "\n")

    def test_universal(self):
        self.assertTrue(P.is_universal({"a": "y", "b": "bb", "c": "sh"}))
        for s in ("root", "pkg:x", "-", "vendor", "other", "bash", "?"):
            self.assertFalse(P.is_universal({"a": "y", "b": s}))

    def test_tsv_round_trip_and_validation(self):
        systems = [{"id": "debian-12", "label": "Debian 12", "image": "d.qcow2", "sha256": "a" * 64,
                    "check": "https-sums", "date": "2026-11-20", "shell": "bash", "install": "sudo apt install {pkg}"}]
        table = {"ss": {"debian-12": "y"}, "g++": {"debian-12": "pkg:g++"}}
        text = P.render_tsv(systems, table)
        self.assertEqual(P.parse_tsv(text), (systems, table))
        self.assertLess(text.index("\ng++\t"), text.index("\nss\t"))            # rows sorted by name
        with self.assertRaises(ValueError):
            P.parse_tsv(text.replace("\tpkg:g++", "\tinstalled"))                # not a status code

    def test_merge_keeps_unprobed_columns(self):
        old = {"ss": {"a": "y", "b": "y"}}
        new = {"ss": {"a": "root"}, "new": {"a": "y"}}
        got = P.merge_columns(old, new, probed_ids=["a"], all_ids=["a", "b"], names=["new", "ss"])
        self.assertEqual(got, {"new": {"a": "y", "b": "?"}, "ss": {"a": "root", "b": "y"}})

    def test_write_atomic_leaves_no_partial_file(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "availability.tsv"
            p.write_text("old")
            P.write_atomic(p, "new")
            self.assertEqual(p.read_text(), "new")
            self.assertEqual([f.name for f in Path(d).iterdir()], ["availability.tsv"])
```

- [ ] **Step 2: Run** the tests. Expected: FAIL (`resolve` not defined).
- [ ] **Step 3: Implement** the functions above in `labs/vm/probelib.py`; create `availability_overrides.tsv` holding only comment lines that document its four columns and the rules.
- [ ] **Step 4: Run** the tests. Expected: OK.
- [ ] **Step 5: Commit** `git add labs/vm/probelib.py availability_overrides.tsv tests/test_probe.py && git commit -m "Add availability status rules, overrides and the data file format"`

---

### Task 4: Package answers and the report text

**Files:**
- Modify: `labs/vm/probelib.py`
- Test: `tests/test_probe.py`

**Interfaces:**
- Produces:
  - `file_paths(name: str) -> list[str]` returning exactly `["/usr/bin/NAME", "/bin/NAME", "/usr/sbin/NAME", "/sbin/NAME"]`
  - `parse_packages(text: str) -> dict[str, list[tuple[str, str]]]` from `K` lines, in input order, duplicates removed
  - `modules_using(here: str) -> dict[str, set[str]]` (module file name to the plain names its code blocks run), using `command_decoder.handbook_texts`, `command_lines` and `segments`
  - `render_report(date: str, systems: list[dict], table: dict, uses: dict[str, set[str]], probe_list: dict, applied: list[dict], not_probed: dict[str, str]) -> str`

The report (Markdown) has, in this order: a title with the date; a table of systems (label, image, check method, shell, date); a "Not probed" list when `not_probed` is non-empty (system and reason); totals per system (how many names per status group: present, needs install, extra repository, vendor/other, not packaged); "Not on every system, by module" (one sub-heading per module, listing each non-universal name with its cells); "Overrides applied" (name, system, status, reason); "Skipped words" and "Excluded cards" from the probe list.

- [ ] **Step 1: Write the failing tests**

```python
class PackagesAndReport(unittest.TestCase):
    def test_file_paths_are_literal(self):
        self.assertEqual(P.file_paths("g++"), ["/usr/bin/g++", "/bin/g++", "/usr/sbin/g++", "/sbin/g++"])

    def test_parse_packages(self):
        text = "K\tdig\tdefault\tbind9-dnsutils\nK\tdig\tdefault\tbind9-dnsutils\nK\thtop\tepel\thtop\njunk\nK\tbad\n"
        self.assertEqual(P.parse_packages(text), {"dig": [("default", "bind9-dnsutils")], "htop": [("epel", "htop")]})

    def test_modules_using(self):
        uses = P.modules_using(str(ROOT))
        self.assertIn("lsb_release", set().union(*uses.values()))
        self.assertTrue(all(re.fullmatch(r"\d\d-[\w.-]+\.md|README\.md", m) for m in uses))

    def test_report_sections(self):
        systems = [{"id": "a", "label": "System A", "image": "a.img", "sha256": "0" * 64, "check": "gpg-detached",
                    "date": "2026-11-20", "shell": "bash", "install": "x {pkg}"}]
        md = P.render_report("2026-11-20", systems, {"ss": {"a": "y"}, "lsb_release": {"a": "pkg:lsb-release"}},
                             {"27-learn-linux.md": {"ss", "lsb_release"}}, {"names": [], "skipped": [("/x/y", "not a plain name")],
                             "excluded_cards": ["ipconfig"]}, [], {"alpine": "image check failed"})
        for needle in ("# Command availability report, 2026-11-20", "System A", "gpg-detached", "## Not probed",
                       "alpine", "image check failed", "### `27-learn-linux.md`", "lsb_release", "pkg:lsb-release",
                       "## Skipped words", "/x/y", "## Excluded cards", "ipconfig"):
            self.assertIn(needle, md)
        self.assertNotIn("`ss`", md.split("## Not on every system, by module")[1].split("## ")[0])   # universal names are not listed
```

- [ ] **Step 2: Run** the tests. Expected: FAIL (`file_paths` not defined).
- [ ] **Step 3: Implement** the four functions.
- [ ] **Step 4: Run** the tests. Expected: OK.
- [ ] **Step 5: Commit** `git add labs/vm/probelib.py tests/test_probe.py && git commit -m "Parse package answers and render the availability report"`

---

### Task 5: Systems, images and their checks

This task needs the network and Docker. Facts about each publisher come from that publisher's own documentation, read during this task, not from memory.

**Files:**
- Create: `labs/vm/systems.json`
- Modify: `labs/vm/vmctl.py`, `labs/vm/Dockerfile`
- Test: `tests/test_probe.py`

**Interfaces:**
- Produces:
  - `systems.json`: `{"systems": [ {entry}, ... ]}`, each entry with `id`, `label`, `os_release` (`{"ID": ..., "VERSION_ID": ...}` as the booted image's `/etc/os-release` gives them), `family` (`apt`, `dnf` or `apk`), `image_url`, `image_name`, `check` (`{"kind": "gpg-detached" | "gpg-clearsign" | "gpg-image" | "https-sums", "sums_url": ..., "sig_url": ... or null, "keyring": ... or null, "algo": "sha256" | "sha512"}`; `gpg-image`: `sig_url` is a detached signature over the image itself), `user` (the image's default login user), `seed` (`"cloud-init"` or `"tiny-cloud"`), `install` (for example `"sudo apt install {pkg}"`), `extra_repo` (`null` or `{"id": ..., "enable": shell command}`), `source` (URL of the publisher page the facts came from).
  - In `vmctl.py`: `load_systems() -> list[dict]`; `fetch_image(system: dict, download: bool) -> str` (returns the image's sha256; raises `Abort` naming the system and the failed check); argparse subcommand `probe` with `--systems ID,ID`, `--fetch-only`, `--check`.
- Entries, in this order: `ubuntu-24.04`, `debian-12`, `rocky-9`, `fedora` (current stable; put the release number in `label`), `alpine` (current stable; number in `label`).

- [ ] **Step 1: Write the failing test**

```python
class Systems(unittest.TestCase):
    def test_systems_file(self):
        systems = json.loads((ROOT / "labs/vm/systems.json").read_text())["systems"]
        self.assertEqual([s["id"] for s in systems][:5], ["ubuntu-24.04", "debian-12", "rocky-9", "fedora", "alpine"])
        for s in systems:
            self.assertEqual(set(s), {"id", "label", "os_release", "family", "image_url", "image_name", "check",
                                      "user", "seed", "install", "extra_repo", "source"})
            self.assertIn(s["family"], ("apt", "dnf", "apk"))
            self.assertIn(s["check"]["kind"], ("gpg-detached", "gpg-clearsign", "gpg-image", "https-sums"))
            self.assertTrue(s["image_url"].startswith("https://") and s["check"]["sums_url"].startswith("https://"))
            self.assertTrue(s["source"].startswith("https://"))
            self.assertIn("{pkg}", s["install"])
            if s["check"]["kind"] in ("gpg-detached", "gpg-clearsign", "gpg-image"):
                self.assertTrue(s["check"]["keyring"])
            if s["check"]["kind"] in ("gpg-detached", "gpg-image"):
                self.assertTrue(s["check"]["sig_url"].startswith("https://"))

    def test_probe_is_wired_and_locked(self):
        src = (ROOT / "labs/vm/vmctl.py").read_text()
        self.assertIn('sub.add_parser("probe"', src)
        self.assertRegex(src, r'if args\.cmd in \([^)]*"probe"[^)]*\):\s*\n\s*lock = take_lock\(\)')
```

- [ ] **Step 2: Run** the tests. Expected: FAIL (no `systems.json`).
- [ ] **Step 3: Research and write `systems.json`.** For each system find, on the publisher's own site: the generic cloud image for x86_64 in qcow2 (or raw) form, its checksum file, whether that file is signed and with which key, and the image's default login user. Use the strongest check on offer. Put the page you took it from in `source`.
- [ ] **Step 4: Add the needed public keys to `labs/vm/Dockerfile`** from distribution packages where they exist (keep `RUN : devops-handbook-vm` and the `LABEL` line unchanged), and implement `load_systems`, `fetch_image` and the `probe` subcommand skeleton in `vmctl.py`. `fetch_image` generalises the existing `verify_base`: it stores files under `/vm/cache/<id>/`, verifies the checksum file by `check.kind`, then compares the image's digest. Leave `verify_base` and the Ubuntu constants as they are. Add `"probe"` to the lock and cleanup conditions in `main()`. `probe --fetch-only` calls `start_container(network=True)` and `fetch_image(s, download=True)` for each selected system, catching `Abort` per system and printing `ID: ok sha256 ...` or `ID: FAILED reason`.
- [ ] **Step 5: Run** `python3 -m unittest tests.test_probe tests.test_vm_verify`. Expected: OK.
- [ ] **Step 6: Verify for real:** `python3 labs/vm/vmctl.py probe --fetch-only`. Expected: one `ok` line per system. For a system that fails, stop and report what the publisher offers; do not weaken another system's check to match.
- [ ] **Step 7: Commit** `git add labs/vm/systems.json labs/vm/vmctl.py labs/vm/Dockerfile tests/test_probe.py && git commit -m "Add the probe's systems list and per-publisher image checks"`

---

### Task 6: Boot each system and run the presence pass

**Files:**
- Modify: `labs/vm/vmctl.py`
- Test: `tests/test_probe.py`

**Interfaces:**
- Consumes: `fetch_image`, `load_systems` (Task 5); `VM`, `dx`, `ensure_key`, `scrub`, `RUNS` (existing); `probelib.GUEST_SCRIPT`, `parse_presence`, `probe_list`.
- Produces:
  - `probe_seed(system: dict, pubkey: str) -> dict[str, str]` (file name to content for the first-boot seed)
  - `probe_system(system: dict, names: list[str], host_dir: Path) -> dict` returning `{"sha256", "facts", "presence", "packages"}` (`packages` is `{}` until Task 7)
  - `run_probe(systems: list[dict], names: list[str], probe_one=probe_system, host_dir: Path | None = None) -> tuple[dict, dict]` returning `(results by id, not_probed by id)`. It calls `probe_one(system, names, host_dir)` for each system in order; an `Abort` from one system puts its message in `not_probed` and the loop continues.

The seed adds the SSH public key to the image's own default user and nothing else: no `users:` block, no `shell:`, no packages. `ssh_cmd` currently logs in as `lab`; give it a `user` parameter defaulting to `"lab"` and have `VM` carry the user. `cmd_probe` starts the runner with `start_container(network=True)`, as `prepare` does, and probe VMs boot with `restrict=False` (the package pass in Task 7 needs the network); each VM is powered off and deleted after its passes. Kept logs (serial console, raw guest output) go under `labs/vm/runs/probe-STAMP/<id>/` through `scrub()`.

- [ ] **Step 1: Write the failing tests**

```python
class ProbeRun(unittest.TestCase):
    def test_seed_adds_only_the_key(self):
        X = vmctl()
        seed = X.probe_seed({"id": "debian-12", "seed": "cloud-init", "user": "debian"}, "ssh-ed25519 AAAA test")
        text = "\n".join(seed.values())
        self.assertIn("ssh-ed25519 AAAA test", text)
        for banned in ("users:", "shell:", "packages:", "runcmd:", "sudo:"):
            self.assertNotIn(banned, text)

    def test_one_failing_system_does_not_stop_the_rest(self):
        X = vmctl()
        def fake(system, names, host_dir=None):
            if system["id"] == "alpine":
                raise X.Abort("alpine: image check failed")
            return {"sha256": "0" * 64, "facts": {"shell": "bash"}, "presence": {n: "y" for n in names}, "packages": {}}
        results, not_probed = X.run_probe([{"id": "debian-12"}, {"id": "alpine"}, {"id": "fedora"}], ["ss"], probe_one=fake)
        self.assertEqual(sorted(results), ["debian-12", "fedora"])
        self.assertEqual(not_probed, {"alpine": "alpine: image check failed"})
```

(`vmctl()` is the loader helper already defined at the top of `tests/test_vm_verify.py`; copy it into `tests/test_probe.py`.)

- [ ] **Step 2: Run** the tests. Expected: FAIL (`probe_seed` not defined).
- [ ] **Step 3: Implement** `probe_seed`, `probe_system`, `run_probe`, and have `cmd_probe` (without `--fetch-only`) run the presence pass and print, per system, the counts of `y`, `root`, `bb`, `sh` and `missing`.
- [ ] **Step 4: Run** `python3 -m unittest tests.test_probe tests.test_vm_verify`. Expected: OK.
- [ ] **Step 5: Verify for real, one system at a time:** `python3 labs/vm/vmctl.py probe --systems debian-12`, then each other id. Expected: a counts line per system and `lsb_release`, `hostnamectl`, `ss`, `sudo` each showing a believable status in the kept raw output. If a system cannot be made to boot and answer after a bounded effort (Alpine is the likely one), stop on that system, leave it in `not_probed`, and report what was tried.
- [ ] **Step 6: Commit** `git add labs/vm/vmctl.py tests/test_probe.py && git commit -m "Boot each system and record which commands are present"`

---

### Task 7: The package pass, the outputs, and `--check`

**Files:**
- Create: `labs/vm/probe_pkg_apt.sh`, `labs/vm/probe_pkg_dnf.sh`, `labs/vm/probe_pkg_apk.sh`, `tests/fixtures/probe/*.txt`
- Modify: `labs/vm/vmctl.py`, `availability_overrides.tsv`
- Create (generated): `availability.tsv`, `reports/availability/availability-YYYY-MM-DD.md`
- Test: `tests/test_probe.py`

**Interfaces:**
- Consumes: everything from Tasks 1 to 6.
- Produces: the three guest scripts. Each reads the missing names on stdin and takes the extra repository id as `$1` (empty when the system has none). For each name it prints one `K name repo package` line per package that ships one of `probelib.file_paths(name)`, with `repo` `default` for the system's standard repositories and the id for the extra one. Lookups are literal (no pattern matching on the name) and batched: no package-manager process per name. `probe_system` fills `packages` with `parse_packages` of that output.

`cmd_probe` then: builds the table with `resolve`, runs `derive_bash` and `apply_overrides`, merges with the existing file through `merge_columns`, writes `availability.tsv` with `write_atomic`, and writes the report through `scrub()`. `probe --check` (no container) prints the probe-list names that have no row, or whose row is all `?`, and exits 1 when there are any.

- [ ] **Step 1: Write the failing tests**

```python
class Outputs(unittest.TestCase):
    def test_guest_package_scripts_are_posix_and_literal(self):
        for fam in ("apt", "dnf", "apk"):
            path = ROOT / f"labs/vm/probe_pkg_{fam}.sh"
            self.assertEqual(subprocess.run(["sh", "-n", str(path)]).returncode, 0, fam)

    def test_recorded_package_output_parses(self):
        for f in sorted((ROOT / "tests/fixtures/probe").glob("packages-*.txt")):
            got = P.parse_packages(f.read_text())
            self.assertTrue(got, f.name)
            for name, answers in got.items():
                self.assertRegex(name, P.PLAIN_NAME)
                for repo, pkg in answers:
                    self.assertRegex(P.resolve("missing", [(repo, pkg)], name), P.STATUS_RE)

    def test_committed_data_is_valid_and_covers_key_commands(self):
        systems, table = P.parse_tsv((ROOT / "availability.tsv").read_text())
        self.assertGreaterEqual(len(systems), 1)
        for s in systems:
            self.assertRegex(s["sha256"], r"[0-9a-f]{64}\Z")
        roadmap = json.loads((ROOT / "roadmap.json").read_text(encoding="utf-8-sig"))
        import command_decoder as C
        for node in roadmap["nodes"]:
            for cmd in node.get("commands") or []:
                for words in C.segments(cmd):
                    w = words[0].lower()
                    if P.PLAIN_NAME.match(w):
                        self.assertIn(w, table, cmd)
                for w in P.wrappers_used(cmd):
                    if P.PLAIN_NAME.match(w):
                        self.assertIn(w, table, cmd)
```

- [ ] **Step 2: Run** the tests. Expected: FAIL (scripts and data missing).
- [ ] **Step 3: Write the three guest scripts** (confirm each package manager's file-to-package query from its own manual) and wire the package pass into `probe_system`. Save one real output per family as `tests/fixtures/probe/packages-<family>.txt` (scrubbed).
- [ ] **Step 4: Implement the output writing and `--check`** in `cmd_probe`.
- [ ] **Step 5: Run the full probe:** `python3 labs/vm/vmctl.py probe`. Expected: `availability.tsv` and the report written; note the total run time in the report.
- [ ] **Step 6: Review the report by eye and seed `availability_overrides.tsv`.** Add `vendor` rows for names in `verifylib.EXTERNAL` that came back as not packaged or as a misleading package, `other` rows for package managers offered on another family, and a `pkg:` correction wherever the chosen package is a compatibility shim. Each row needs its reason. Re-run `python3 labs/vm/vmctl.py probe` and confirm the "Overrides applied" section.
- [ ] **Step 7: Run** `python3 -m unittest tests.test_probe tests.test_vm_verify` and `python3 labs/vm/vmctl.py probe --check`. Expected: OK, and `--check` exits 0.
- [ ] **Step 8: Commit** `git add labs/vm/ availability.tsv availability_overrides.tsv reports/availability tests/ && git commit -m "Probe package availability and write availability.tsv"`

---

### Task 8: A sixth system, the documentation and the full gate

**Files:**
- Modify: `labs/vm/systems.json`, `labs/vm/README.md`, `DOCKER.md`, `recent_updated.md`, `PROGRESS-CHECKPOINT.md`

- [ ] **Step 1: Add `ubuntu-26.04` as a sixth entry in `systems.json`** (the owner's next machine, and the proof that adding a system is one entry). Run `python3 labs/vm/vmctl.py probe --systems ubuntu-26.04`. Expected: a new column, the other columns unchanged in `git diff availability.tsv`. If no released cloud image exists yet, leave the entry out and say so in the log entry. If adding it needed any change outside `systems.json` (and a key in the `Dockerfile`), report that: it means goal G4 is not met.
- [ ] **Step 2: Document.** `labs/vm/README.md`: a "Command availability probe" section (what it does, the commands, where the outputs go, how to add a system, the online-VM note). `DOCKER.md`: one row in its command table. `recent_updated.md`: a new numbered section with the systems probed, the check method per image, the counts and the run time. `PROGRESS-CHECKPOINT.md`: move part 1 to done and name part 2 as next.
- [ ] **Step 3: Run the full gate in Docker:** `docker build --target handbook-build .` Expected: `built 66 modules, 3D map on, no warnings` and all tests OK. Then `python3 research/prepublish_scan.py availability.tsv` and the same for the report: 0 personal or secret findings.
- [ ] **Step 4: Commit** `git add -A labs/vm availability.tsv reports/availability README.md DOCKER.md recent_updated.md PROGRESS-CHECKPOINT.md && git commit -m "Document the availability probe and add Ubuntu 26.04"` (stage only the files this task touched; do not stage `reports/verify/verify-2026-11-17-partial.*`).
