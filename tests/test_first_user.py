"""Simplest command first: the owner's rules for the commands a first-time user meets (mtr live first, sudo on
root-only commands, the ssh unit name) and the heading snapshot of modules 01 to 26.

Each batch of the plan adds its modules to GUARDED (or, outside 01 to 26, to GUARDED_MTR) and then edits them
until the rules pass. The rules read only the command lines of the fenced blocks, as the Decoder does
(command_decoder._block_lines: prompts stripped, continuations joined, comments and here-documents dropped),
never prose, tables or sample output (an output fence whose "$ cmd" lines only show commands of the command
block before it in the same section: avail_content._is_output). A pipeline or list counts command by command;
a command needs its own `sudo`/`doas`, or a root prompt (`user@host:~#`; a fence line starting "# " is a
comment or already a root shell, and is not read).

Pure tests: no network, no Docker, no VM, nothing from the handbook is executed.
Run: python3 -m unittest tests.test_first_user -v
Plan: docs/superpowers/plans/2026-12-16-first-user-commands.md (Task 2).
Spec: docs/superpowers/specs/2026-12-16-first-user-commands-design.md.
"""
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import avail_content as C  # noqa: E402
import command_decoder as cd  # noqa: E402

# module files the mtr, sudo and sshd rules run over; each batch adds its own
GUARDED: list[str] = ["01-storage-disk.md", "02-network.md", "03-cpu-performance.md", "04-memory.md",
                      "05-processes.md", "06-logs-journal.md", "07-services-systemd.md", "08-dns.md",
                      "09-ssh-remote-access.md", "10-users-permissions-security.md", "11-packages.md",
                      "12-time-ntp.md", "13-kernel-system.md", "14-docker-containers.md", "15-kubernetes.md",
                      "16-aws-cloud.md", "18-web-http-tls.md", "19-cheatsheet.md",
                      "21-case-apache-443-dokploy.md", "22-playbook-ports-inventory.md",
                      "23-playbook-slow-system.md", "24-playbook-network-speed.md",
                      "25-playbook-site-down.md", "26-playbook-containers-k8s.md"]
# files outside 01 to 26 that only the mtr rule checks (Task 9)
GUARDED_MTR: list[str] = ["27-learn-linux.md", "28-learn-networking.md", "31-learn-kubernetes.md",
                          "32-learn-performance-observability.md", "37-learn-security-devsecops.md",
                          "38-learn-databases-ops.md", "40-career-ladder.md", "41-problems-linux-systems.md",
                          "49-observability-stack-problems.md", "52-devops-day-to-day.md", "54-practice-arena.md",
                          "55-paths-onprem-vs-cloud.md", "57-method-protect-risk-ladder.md"]
# (file, exact command line as the reader gives it) -> why a line the sudo rule flags is right as written
ALLOWED: dict[tuple[str, str], str] = {
    ("22-playbook-ports-inventory.md", "ss -Htulpn | while read -r proto _state _rq _sq local _peer users; do"):
        "inside port-inventory.sh (section 8), whose usage line says to run it with sudo",
    ("23-playbook-slow-system.md", "dmesg -T | tail -40"):
        "after sudo -i at the top of the same block (Save a snapshot before you dig)",
    ("23-playbook-slow-system.md", "ss -tnp | grep 9999"):
        "Drill 6: both processes were started by the reader in the same block; ss -p shows a user's own processes",
}

HEADINGS_FIXTURE = ROOT / "tests" / "fixtures" / "first_user_headings.json"
HEADING_RE = re.compile(r"#{1,3} ")                 # '#', '##' and '###' headings; '####' stays in its section
SECTION_RE = re.compile(r"#{2,3} ")                 # the sections the mtr rule looks within
MODULE_RE = re.compile(r"(\d\d)-[\w.-]+\.md")
NOT_IN_SCOPE = ("17", "20")                          # Windows and macOS
CONTAINER_TOOLS = ("docker", "podman", "nerdctl", "kubectl", "crictl", "oc")   # "exec" runs as the container's user
HEREDOC_RE = re.compile(r"<<-?\s*['\"]?([A-Za-z_]+)['\"]?")  # as command_decoder._block_lines

# mtr: plain is the live view with at most these options; a report form is any non-live output mode
MTR_PLAIN = {"-n", "--no-dns", "-4", "-6"}
MTR_PLAIN_LETTERS = set("n46")
MTR_REPORT_LONG = ("--report", "--report-wide", "--csv", "--json", "--xml", "--raw", "--split")
MTR_REPORT_LETTERS = set("rwCjxlp")                 # -r report, -w wide report, -C csv, -j json, -x xml, -l raw, -p split
MTR_VALUE_LETTERS = set("FafyImUPLsBiGQMcoZ")       # the rest of the cluster is this option's value
STRACE_VALUE_LETTERS = set("eopsuabEIOPSX")
SSHD_VALUE_LETTERS = set("CcEfghop")
TCPDUMP_VALUE_LETTERS = set("BcCEFGijmMrsTVwWyzZ")
SS_VALUE_LETTERS = set("fAFN")
ROOT_USERS = ("root", "0", "#0")
JOURNALCTL_VALUE_LETTERS = set("cDFgiMoSUpTt")   # the rest of the cluster is this option's value
IOSTAT_VALUE_LETTERS = set("fgjop")
NC_VALUE_LETTERS = set("IiMmOPpqsTVWwXx")
NC_NAMES = ("nc", "ncat", "netcat")
FORM_HEADS = NC_NAMES + ("dnf", "dnf5", "yum", "iostat")          # the commands form_fault knows
INLINE_RE = re.compile(r"(?<!`)`([^`\n]+)`(?!`)")                  # `inline code` in prose and tables
TIMEOUT_NC_RE = re.compile(r"\btimeout\s+(?:(?:-[ks]|--kill-after|--signal)\s+\S+\s+|-\S+\s+)*(?P<d>\d\S*)\s+(?P<nc>nc|ncat|netcat)\b")   # `timeout 3 nc` = `nc -w 3`
# a full nc command in any fence line (decision trees, samples): options, then a host and a port word
TREE_NC_RE = re.compile(r"\b(?:nc|ncat|netcat)((?: +-[A-Za-z][A-Za-z0-9]*(?: +\d+)?)+) +[\w.<>$:-]+ +(?:\d+(?:-\d+)?|\$\w+|<[\w-]+>|[A-Z]*PORT\b|ssh\b|https?\b)(?![\w.])(?: +-[A-Za-z][A-Za-z0-9]*(?: +\d+)?)*")
MACOS_PAGE = "20-macos.md"                          # every nc there is macOS nc, where -G is the connect limit
MACOS_NC = {("25-playbook-site-down.md", "nc -vz -G 3 192.0.2.10 443"),          # the macOS column of a table
            ("commands/network.md", "nc -zv -G 3 192.0.2.10 443")}              # "macOS:" in the nc card
ARMED_CHECK_RE = re.compile(r"((sudo )?systemctl (list-timers|status)|(sudo |doas )?atq|ps )")   # may follow a rollback
JOINED_RE = re.compile(r"&&|\|\||;")                 # another command on the same line
# a change a rollback must already guard: it may not stand before the arm in the arm's own block
RISKY_RE = re.compile(r"\bufw\b.*\b(enable|delete|insert)\b|\bnetplan (apply|try)\b|\bifreload\b|"
                      r"\bsystemctl (reload|restart) (ssh|sshd)\b|\bnft (-f|flush)\b|\bwg-quick (up|down)\b|"
                      r"\b(ip6?tables) -[IA]\b.*-j DROP\b|\busermod -L\b")
COMMENTED_ARM_RE = re.compile(r"\s*#.*(systemd-run .*--on-active|\| (sudo )?at now)")


def module_text(name: str) -> str:
    return (ROOT / name).read_text(encoding="utf-8-sig")


def all_files() -> list[str]:
    """Every chapter (01 to 57) and every command card file."""
    return ([p.name for p in sorted(ROOT.iterdir()) if MODULE_RE.fullmatch(p.name)]
            + [f"commands/{p.name}" for p in sorted((ROOT / "commands").glob("*.md"))])


def scope_modules() -> list[str]:
    """Modules 01 to 26 that the plan covers: not 17 (Windows) or 20 (macOS)."""
    out = []
    for p in sorted(ROOT.iterdir()):
        m = MODULE_RE.fullmatch(p.name)
        if m and 1 <= int(m.group(1)) <= 26 and m.group(1) not in NOT_IN_SCOPE:
            out.append(p.name)
    return out


def headings(md_text: str) -> list[str]:
    """Every '#', '##' and '###' heading line outside fences, in order (fences tracked as h2_sections does)."""
    return [line.rstrip() for _, line, outside, _ in C._walk(md_text) if outside and HEADING_RE.match(line)]


# --------------------------------------------------------------------------- reading the command lines
def block_lines(block):
    """(line number, command line, root prompt) for every command line of a fenced block: the lines and the
    rules of command_decoder._block_lines (test_reader_matches_decoder keeps them in step), plus where each
    line starts and whether its prompt is a root one ("root@host:~# cmd")."""
    is_cmd = block.lang in cd.CMD_LANGS
    heredoc_end, pending, start, root = None, "", 0, False
    for k, raw in enumerate(block.body):
        n = block.open + 1 + k
        if heredoc_end is not None:
            if raw.strip() == heredoc_end:
                heredoc_end = None
            continue
        line, is_root = raw, False
        pm = cd.PROMPT_RE.match(line)
        if pm:
            line, is_root = pm.group(1), raw[:pm.start(1)].rstrip().endswith("#")
        elif not is_cmd and not pending:
            continue
        if not pending:
            start, root = n, is_root
        line = pending + line
        if line.rstrip().endswith("\\"):
            pending = line.rstrip()[:-1] + " "
            continue
        pending = ""
        hd = HEREDOC_RE.search(line)
        if hd:
            heredoc_end = hd.group(1)
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        yield start, re.sub(r"\s+#\s.*$", "", stripped), root


def _section_starts(md_text: str) -> list[tuple[int, str]]:
    """(line number, heading line) of every '##' and '###' heading outside fences."""
    return [(n, line.rstrip()) for n, line, outside, _ in C._walk(md_text) if outside and SECTION_RE.match(line)]


def command_lines(md_text: str) -> list[tuple[str, int, str, bool]]:
    """(section heading, line number, command line, root prompt) for the command lines of a module's fenced
    blocks, in order. Windows fences are left out; so is a sample-output fence: an output language whose
    "$ cmd" lines (if any) run only commands of the last command block before it in the same section."""
    starts = _section_starts(md_text)

    def section(n):
        return next((h for s, h in reversed(starts) if s < n), "(before the first section)")

    out, own, own_section = [], set(), None
    for block in C._blocks(1, md_text):
        if block.lang in C.WINDOWS_LANGS:
            continue
        head = section(block.open)
        if own_section != head:
            own, own_section = set(), head
        if block.lang in C.OUTPUT_LANGS and own and C._is_output(block.lang, block.text, own):
            continue
        rows = list(block_lines(block))
        if rows:
            own = C._own_commands(md_text.split("\n"), block.close)
        out.extend((head, n, line, root) for n, line, root in rows)
    return out


def _sudo_root(prefix: list[str]) -> bool:
    """True when the wrapper words before a command include sudo or doas, not to another user (-u USER)."""
    root = False
    for i, w in enumerate(prefix):
        if w in ("sudo", "doas"):
            root = True
        elif root and w in ("-u", "--user") and i + 1 < len(prefix):
            root = prefix[i + 1] in ROOT_USERS
        elif root and w.startswith("--user="):
            root = w.split("=", 1)[1] in ROOT_USERS
        elif root and w.startswith("-u") and len(w) > 2:
            root = w[2:] in ROOT_USERS
    return root


def runs(line: str, root: bool = False, _depth: int = 0):
    """(command words, runs as root) for every command in a line: each segment of a pipeline or list, quoted
    scripts (watch 'ss -tnp', sh -c '...'), commands run by nsenter or ip netns exec, and $(...) substitutions
    (these run as the line's own user, not under the sudo of the command around them). A command inside a
    container (docker/kubectl exec) is not followed: it runs as the container's user."""
    if _depth > 4:
        return
    inner = []

    def grab(m):
        inner.append(m.group(1) if m.group(1) is not None else m.group(2))
        return " _ "

    flat = cd.SUBST_RE.sub(grab, line)
    for raw in cd._shell_words(flat):
        words = cd.command_words(raw)
        r = root or _sudo_root(raw[:len(raw) - len(words)])
        while words:
            if " " in words[0]:
                yield from runs(" ".join(words), r, _depth + 1)
                break
            if not cd.WORD_RE.match(words[0]):
                break
            yield words, r
            if cd.normalize_head(words[0]) in CONTAINER_TOOLS:
                break
            nested = cd._nested(words)
            following = cd.command_words(nested)
            r = r or _sudo_root(nested[:len(nested) - len(following)])
            words = following
    for sub in inner:
        yield from runs(sub, root, _depth + 1)


def _letters(words: list[str], value_letters: set) -> tuple[set, set]:
    """(short option letters, long options) of a command's arguments. In a cluster such as "-rwc", the letters
    after one that takes a value are that value; a long option's "=value" is dropped."""
    letters, longs = set(), set()
    for w in words:
        if w.startswith("--") and len(w) > 2:
            longs.add(w.split("=", 1)[0])
        elif w.startswith("-") and len(w) > 1:
            for ch in w[1:]:
                letters.add(ch)
                if ch in value_letters:
                    break
    return letters, longs


# --------------------------------------------------------------------------- the rules
def mtr_kind(words: list[str]):
    """'plain' (the live view, at most -n, -4, -6), 'report' (a non-live output mode) or None for mtr."""
    if cd.normalize_head(words[0]) != "mtr":
        return None
    opts = [w for w in words[1:] if w.startswith("-") and len(w) > 1]
    if all(w in MTR_PLAIN or (not w.startswith("--") and set(w[1:]) <= MTR_PLAIN_LETTERS) for w in opts):
        return "plain"
    letters, longs = _letters(words[1:], MTR_VALUE_LETTERS)
    if letters & MTR_REPORT_LETTERS or longs & set(MTR_REPORT_LONG):
        return "report"
    return None


def root_only(words: list[str]):
    """What makes the command root-only (a short reason), or None: dmesg; ss with p among its option letters
    (--processes); strace attaching to a PID (-p, --attach); lsof; du on an absolute path (/, /var, ...);
    journalctl on the system journal (not --user): a normal user outside adm, wheel or systemd-journal sees only
    their own messages, so a pipe comes back empty and reads as "no errors" (Rulings 11 and 17); iotop; tcpdump, unless it only reads a saved capture (-r); ausearch; sshd in test mode (-T, and -t,
    which also reads the root-only host keys)."""
    head, args = cd.normalize_head(words[0]), words[1:]
    if head in ("dmesg", "lsof", "iotop", "ausearch"):
        return head
    if head == "journalctl":
        user = any(w in ("--user", "--user-unit") or w.startswith("--user-unit=") for w in args)
        return None if user else "journalctl (the system journal)"
    if head == "ss":
        letters, longs = _letters(args, SS_VALUE_LETTERS)
        return "ss -p (process column)" if "p" in letters or "--processes" in longs else None
    if head == "strace":
        letters, longs = _letters(args, STRACE_VALUE_LETTERS)
        return "strace -p (attach)" if "p" in letters or "--attach" in longs else None
    if head == "du":
        return "du on a system path" if any(w.startswith("/") for w in args) else None
    if head == "tcpdump":
        letters, longs = _letters(args, TCPDUMP_VALUE_LETTERS)
        return None if "r" in letters or "--read-file" in longs else "tcpdump (capture)"
    if head == "sshd":
        letters, _ = _letters(args, SSHD_VALUE_LETTERS)
        return "sshd -T/-t (test mode)" if letters & {"T", "t"} else None
    return None


def bare_sshd_unit(words: list[str]) -> bool:
    """journalctl that names the sshd unit and not the ssh unit (the unit is ssh.service on Ubuntu, Debian)."""
    if cd.normalize_head(words[0]) != "journalctl":
        return False
    units, args = set(), words[1:]
    for i, w in enumerate(args):
        if w in ("-u", "--unit") and i + 1 < len(args):
            units.add(args[i + 1])
        elif w.startswith("--unit="):
            units.add(w.split("=", 1)[1])
        elif w.startswith("-") and not w.startswith("--") and len(w) > 2:
            for j, ch in enumerate(w[1:], 2):      # a cluster: -xeu UNIT, -fu UNIT, -uUNIT
                if ch == "u":
                    if w[j:]:
                        units.add(w[j:])
                    elif i + 1 < len(args):
                        units.add(args[i + 1])
                    break
                if ch in JOURNALCTL_VALUE_LETTERS:
                    break
        elif w.startswith("_SYSTEMD_UNIT="):
            units.add(w.split("=", 1)[1])
    units = {u.removesuffix(".service") for u in units}
    return "sshd" in units and "ssh" not in units


def form_fault(words: list[str], mac: bool = False):
    """Why this form of a command misleads or fails on one of the listed systems, or None:
    dnf history without a subcommand (dnf 5 on Fedora: "Missing command."); iostat -x with an interval but without
    -y (the first report is the average since boot); nc -z to a host without -w, or -G on macOS (a filtered port
    hangs for minutes; -G is no connect limit in OpenBSD nc or Ncat). A bare `nc -zv` or `iostat -x` only names
    the tool."""
    head, args = cd.normalize_head(words[0]), words[1:]
    values = [w for w in args if not w.startswith("-")]
    if head in ("dnf", "dnf5", "yum"):
        return "dnf history needs a subcommand (list)" if values == ["history"] else None
    if head == "iostat":
        letters, _ = _letters(args, IOSTAT_VALUE_LETTERS)
        return "iostat -x without -y (since-boot report first)" if values and "x" in letters and "y" not in letters else None
    if head in NC_NAMES:
        letters, longs = _letters(args, NC_VALUE_LETTERS)
        limited = "w" in letters or "--wait" in longs or (mac and "G" in letters)
        return "nc -z without -w (no time limit)" if values and "z" in letters and not limited else None
    return None


def form_runs(line: str, root: bool = False):
    """The command words of runs(), and also the command that docker/kubectl exec or ssh starts elsewhere."""
    for words, _ in runs(line, root):
        yield words
        if cd.normalize_head(words[0]) not in CONTAINER_TOOLS + ("ssh",):
            continue
        for i, w in enumerate(words[1:], 1):
            if " " in w:
                yield from form_runs(w)
            elif cd.normalize_head(w) in FORM_HEADS:
                yield words[i:]
                break


def nc_limited(line: str) -> str:
    """The line with each `timeout N nc` written as `nc -w N`, the limit it has."""
    return TIMEOUT_NC_RE.sub(lambda m: f"{m['nc']} -w {m['d']}", line)


def form_findings(name: str, md_text: str) -> list[tuple[int, str, str]]:
    """(line number, command, reason) for each command in a faulty form: command lines, inline code in prose and
    tables, and a full nc command in any fence (a decision tree, a sample). Outside command lines a bare
    `dnf history` names the tool, so only command lines are held to its subcommand. One report per line."""
    rows = [(n, 0, line, root, False) for _, n, line, root in command_lines(md_text)]
    rows += [(n, 0, m.group(1).strip(), False, True) for n, line, outside, _ in C._walk(md_text) if outside
             for m in INLINE_RE.finditer(line)]
    rows += [(n, 1, m.group(0).strip(), False, True) for n, line, outside, _ in C._walk(md_text) if not outside
             for m in TREE_NC_RE.finditer(nc_limited(line))]
    out, told = [], set()
    for n, _, line, root, inline in sorted(rows):
        mac = name == MACOS_PAGE or (name, line) in MACOS_NC
        why = next((w for words in form_runs(nc_limited(line), root) if (w := form_fault(words, mac))), None)
        if why and not (inline and line == "dnf history") and (n, why) not in told:
            told.add((n, why))
            out.append((n, line, why))
    return out


def _arms(line: str) -> set[str]:
    """Names of the delayed undos a command line schedules ("" for one without a name): systemd-run --on-active,
    `at now`, or a background `sleep N; ufw ... disable` (Alpine has no systemd)."""
    names = set()
    for words, _ in runs(line):
        head = cd.normalize_head(words[0])
        if head == "systemd-run" and any(w.startswith("--on-active") for w in words):
            name = next((w.split("=", 1)[1] for w in words if w.startswith("--unit=")), "")
            name = name or next((b for a, b in zip(words, words[1:]) if a in ("--unit", "-u")), "")
            names.add(name)
        elif head == "at" and any(w.startswith("now") for w in words[1:]):
            names.add("")
    return names | ({"undo-fw"} if re.search(r"\bsleep \d+; ufw\b", line) else set())


def _cancels(line: str) -> set[str]:
    """Names of the delayed undos a command line cancels."""
    names = set(re.findall(r"\bsystemctl stop ([\w-]+)\.timer\b", line))
    names |= set(re.findall(r"\bkill \$\(cat /run/([\w-]+)\.pid\)", line))
    return names | ({""} if re.search(r"\batrm\b", line) else set())


def joined(line: str) -> bool:
    """Another command on the same line: &&, || or ; outside quotes."""
    return bool(JOINED_RE.search(re.sub(r"'[^']*'|\"(?:\\.|[^\"\\])*\"", "", line)))


def rollback_findings(md_text: str) -> list[tuple[int, str]]:
    """(line number, reason) for a rollback block that leaves a reader who pastes all of it without a rollback.
    Arming and checking is one block, the risky change a second, the cancel a third (after a login test).
    The arm and the cancel each stand on a line of their own, and a named arm is checked in its block."""
    blocks = [(b, list(block_lines(b))) for b in C._blocks(1, md_text)
              if b.lang not in C.WINDOWS_LANGS + tuple(C.OUTPUT_LANGS)]
    armed = {name for _, rows in blocks for _, line, _ in rows for name in _arms(line)}
    out = []
    for block, rows in blocks:
        seen = checked = False
        risky = None
        for n, line, _ in rows:
            if not seen and not _arms(line) and RISKY_RE.search(line):
                risky = risky or n
            if _arms(line) and risky:
                out.append((risky, "a risky change before the rollback is armed, in the same block"))
                break
            if _arms(line):
                if joined(line):
                    out.append((n, "the rollback and another command on one line"))
                    break
                seen = True
            elif seen and ARMED_CHECK_RE.match(line) and not joined(line):
                checked = True
            elif seen:
                out.append((n, "in the same block as the rollback it depends on: only the check may follow"))
                break
        if seen and not checked and any(_arms(line) - {""} for _, line, _ in rows):
            out.append((block.open, "a named rollback is armed but not checked in the same block"))
        if any(_cancels(line) & armed for _, line, _ in rows) and \
                not all(_cancels(line) & armed and not joined(line) for _, line, _ in rows):
            out.append((block.open, "a rollback is cancelled in a block that does something else too"))
        if rows and block.lang in cd.CMD_LANGS:
            for k, raw in enumerate(block.body):
                if COMMENTED_ARM_RE.match(raw) and any(n > block.open + 1 + k for n, _, _ in rows):
                    out.append((block.open + 1 + k, "the rollback is only a comment, the change below it is not"))
    return out


def _is_netplan_try(words: list[str]) -> bool:
    return cd.normalize_head(words[0]) == "netplan" and next((w for w in words[1:] if not w.startswith("-")), "") == "try"


def netplan_try_findings(md_text: str) -> list[tuple[int, str]]:
    """(line number, command line) for each command after `netplan try` in its block, on a later line or the same
    one: `netplan try` waits for Enter, so a pasted line after it is lost, or its newline confirms the change."""
    out = []
    for block in C._blocks(1, md_text):
        if block.lang in C.WINDOWS_LANGS + tuple(C.OUTPUT_LANGS):
            continue
        tried = False
        for n, line, _ in block_lines(block):
            late = tried
            for words, _ in runs(line):
                late = late or tried
                tried = tried or _is_netplan_try(words)
            if late:
                out.append((n, line))
    return out


def sudo_findings(name: str, md_text: str) -> list[tuple[int, str, str]]:
    """(line number, command line, what is root-only) for each command line with a root-only command that
    neither its own sudo/doas nor a root prompt covers, before ALLOWED."""
    out = []
    for _, n, line, root in command_lines(md_text):
        for words, as_root in runs(line, root):
            why = root_only(words)
            if why and not as_root:
                out.append((n, line, why))
                break
    return out


# --------------------------------------------------------------------------- the tests
class Lists(unittest.TestCase):
    def test_lists_name_real_files_in_their_range(self):
        scope = set(scope_modules())
        for name in GUARDED:
            with self.subTest(guarded=name):
                self.assertIn(name, scope, "GUARDED takes modules 01 to 26 (not 17, 20)")
        for name in GUARDED_MTR:
            with self.subTest(guarded_mtr=name):
                self.assertTrue((ROOT / name).is_file(), "no such file")
                self.assertNotIn(name, scope, "a module 01 to 26 goes in GUARDED")
        self.assertEqual(len(GUARDED), len(set(GUARDED)))
        self.assertEqual(len(GUARDED_MTR), len(set(GUARDED_MTR)))

    def test_allowed_entries_have_a_reason_and_are_still_needed(self):
        flagged = {(name, line) for name in GUARDED for _, line, _ in sudo_findings(name, module_text(name))}
        for (name, line), reason in ALLOWED.items():
            with self.subTest(file=name, line=line):
                self.assertTrue(reason.strip(), "an ALLOWED entry needs its reason")
                self.assertIn(name, GUARDED, "ALLOWED names a file the sudo rule does not check")
                self.assertIn((name, line), flagged, "stale: the sudo rule no longer flags this line (remove it)")


class Reader(unittest.TestCase):
    def test_reader_matches_decoder(self):
        """block_lines gives the decoder's own command lines, so the rules read what the Decoder reads."""
        for name in scope_modules():
            for block in C._blocks(1, module_text(name)):
                with self.subTest(file=name, line=block.open):
                    self.assertEqual([line for _, line, _ in block_lines(block)],
                                     list(cd._block_lines(block.lang, "\n".join(block.body) + "\n")))

    def test_matching(self):
        def kinds(line):
            return [mtr_kind(w) for w, _ in runs(line)]
        self.assertEqual(kinds("mtr 203.0.113.10"), ["plain"])
        self.assertEqual(kinds("sudo mtr -n -4 HOST"), ["plain"])
        self.assertEqual(kinds("mtr -rwbc 100 HOST > mtr-$(date +%F).txt"), ["report", None])
        self.assertEqual(kinds("mtr --report-wide HOST"), ["report"])
        self.assertEqual(kinds("mtr -T -P 443 HOST"), [None])
        self.assertEqual(kinds("mtr -c 5 -P 80 HOST"), [None])           # -P 80, not --split
        root = {line: [root_only(w) is not None and not r for w, r in runs(line)] for line in (
            "dmesg -T | tail", "sudo dmesg -T | tail", "doas dmesg | tail", "ss -tln", "ss -tulpn",
            "sudo ss -tulpn | sudo tee x", "ss -Htulpn | while read -r a", "strace -o t.txt ./app",
            "strace -fp 1234", "ps -p \"$(sudo lsof -t -i:80)\"", "du -sh ~/data", "du -xh -d1 /",
            "tcpdump -nn -r /tmp/cap.pcap", "tcpdump -ni any port 53", "sshd -T | grep -i port",
            "sudo -u postgres lsof", "sudo nsenter -t 1 -n ss -ltnp", "nsenter -t 1 -n ss -ltnp",
            "docker exec web ss -tlnp", "watch 'ss -tnp'", "sudo watch 'ss -tnp'",
            "journalctl -u app --since today | grep -i error", "sudo journalctl -fu app", "journalctl --user -u app")}
        self.assertEqual(root, {
            "dmesg -T | tail": [True, False], "sudo dmesg -T | tail": [False, False],
            "doas dmesg | tail": [False, False], "ss -tln": [False], "ss -tulpn": [True],
            "sudo ss -tulpn | sudo tee x": [False, False], "ss -Htulpn | while read -r a": [True, False],
            "strace -o t.txt ./app": [False], "strace -fp 1234": [True],
            "ps -p \"$(sudo lsof -t -i:80)\"": [False, False], "du -sh ~/data": [False], "du -xh -d1 /": [True],
            "tcpdump -nn -r /tmp/cap.pcap": [False], "tcpdump -ni any port 53": [True],
            "sshd -T | grep -i port": [True, False], "sudo -u postgres lsof": [True],
            "sudo nsenter -t 1 -n ss -ltnp": [False, False], "nsenter -t 1 -n ss -ltnp": [False, True],
            "docker exec web ss -tlnp": [False], "watch 'ss -tnp'": [True], "sudo watch 'ss -tnp'": [False],
            "journalctl -u app --since today | grep -i error": [True, False], "sudo journalctl -fu app": [False],
            "journalctl --user -u app": [False]})
        self.assertTrue(bare_sshd_unit("journalctl -u sshd -f".split()))
        self.assertTrue(bare_sshd_unit("journalctl --unit=sshd.service".split()))
        self.assertFalse(bare_sshd_unit("journalctl -u ssh -u sshd -f".split()))
        self.assertFalse(bare_sshd_unit("journalctl -u ssh -f".split()))
        for line in ("journalctl -xeu sshd", "journalctl -fu sshd", "sudo journalctl -xeu sshd.service",
                     "journalctl -eu sshd --since today", "journalctl -usshd"):
            with self.subTest(line=line):
                self.assertEqual([bare_sshd_unit(w) for w, _ in runs(line)], [True])
        for line in ("journalctl -xeu ssh -u sshd", "journalctl -u ssh -fu sshd", "sudo journalctl -xeu ssh",
                     "journalctl -p err -b", "journalctl -o cat -u ssh"):
            with self.subTest(line=line):
                self.assertEqual([bare_sshd_unit(w) for w, _ in runs(line)], [False])

    def test_command_forms(self):
        def faulty(line):
            return [n for n, _, _ in form_findings("x.md", f"## A\n\n```bash\n{line}\n```\n")] == [4]
        for line in ("dnf history", "dnf history | head", "sudo dnf -q history", "iostat -x 5 2",
                     "iostat -xm 1 3 nvme1n1", "iostat -x 2 2 | grep sda", "nc -vz HOST 22", "nc -z HOST 22",
                     "java -version; nc -vz HOST 50000", "nc -6 -vz HOST 22", "yum history", "dnf5 history",
                     "docker exec web nc -z db 5432", "kubectl exec -it web -- nc -zv db 5432",
                     "docker run --rm nicolaka/netshoot nc -vz db 5432", "ssh web01 'nc -z 10.0.1.20 5432'",
                     "kubectl run t --rm -it --image=nicolaka/netshoot -- sh -c 'date; nc -vz db 53'",
                     "timeout 3 nc -z HOST 22; nc -z HOST 23", "kubectl exec --request-timeout 5s web -- nc -z db 22",
                     "nc -zv -G 3 HOST 22"):                     # -G is the connect limit only on macOS
            with self.subTest(faulty=line):
                self.assertTrue(faulty(line))
        for line in ("dnf history list", "dnf history list | head", "sudo dnf history undo last", "dnf history info 42",
                     "iostat -xy 5 2", "iostat -xym 1 3 nvme1n1", "iostat -xyz 1 3", "iostat -d 1", "iostat",
                     "nc -zv -w 3 HOST 22", "nc -vz -w3 HOST 22", "nc -zw2 db 5432", "nc -z -w1 HOST 9000",
                     "nc -l 9000", "nc -u -w2 HOST 5353", "timeout 3 nc -z HOST 22", "sudo timeout 5 nc -zv HOST 22",
                     "timeout 3 nc -z HOST 22 || echo closed",
                     "docker exec web nc -z -w 2 db 5432", "ssh web01 'nc -zw3 10.0.1.20 5432'", "ssh web01 uptime",
                     "timeout -s KILL 3 nc -z HOST 22", "timeout -k 2 3 nc -z HOST 22", "nc -zv HOST 22 -w 3"):
            with self.subTest(accepted=line):
                self.assertFalse(faulty(line))
        self.assertEqual(form_findings("20-macos.md", "## A\n\n```bash\nnc -zv -G 3 HOST 22\n```\n"), [])
        prose = "| port | `nc -vz HOST 22` |\n\n`nc -zv`, `iostat -x` and `dnf history` name the tool; `iostat -x 5` does not.\n"
        self.assertEqual([(n, line) for n, line, _ in form_findings("x.md", prose)],
                         [(1, "nc -vz HOST 22"), (3, "iostat -x 5")])
        # plain fences: a decision tree and a sample's "$ cmd" line are read too, and a bash line is reported once
        tree = ("## A\n\n```\nport open?\n├─ nc -zv HOST 22 → refused: nothing listens\n```\n\n"
                "```\n$ nc -vz 10.0.2.9 443\nConnection refused\n```\n\n```bash\nnc -z HOST 22\n```\n\n"
                "```\n├─ nc -zv -w 3 HOST 22 → timed out: a firewall drops it\n$ timeout 3 nc -zv HOST 22\n```\n")
        self.assertEqual([n for n, _, _ in form_findings("x.md", tree)], [5, 9, 14])
        words = "## A\n\n```\nnc -z is a port test\nuse nc -zv for port 5432 checks\n```\n"   # prose in a plain fence
        self.assertEqual(form_findings("x.md", words), [])

    def test_rollback_blocks(self):
        arm = "sudo systemd-run --on-active=5min --unit=undo-fw /usr/sbin/ufw --force disable   # the switch"
        check, cancel = "systemctl list-timers undo-fw.timer   # must list it", "sudo systemctl stop undo-fw.timer"
        alpine = """doas sh -c 'nohup sh -c "sleep 300; ufw --force disable" >/dev/null 2>&1 & echo $! > /run/undo-fw.pid'"""
        kill = "doas sh -c 'kill $(cat /run/undo-fw.pid)'"

        def faults(*blocks):
            return len(rollback_findings("## A\n\n" + "\n\n".join("```bash\n" + "\n".join(b) + "\n```" for b in blocks)))
        for name, blocks in {
                "arm, enable, cancel": [[arm, check, "sudo ufw enable", cancel]],
                "arm, cancel": [[arm, check, cancel]],
                "arm, enable": [[arm, check, "sudo ufw --force enable"], [cancel]],
                "enable, cancel": [[arm, check], ["sudo ufw enable", "# test a new login", cancel]],
                "Alpine": [[alpine, "ps -o pid,args | grep '[u]fw --force'", kill]],
                "at": [["echo 'ufw disable' | sudo at now + 5 minutes", "sudo ufw enable", "sudo atrm 3"]],
                "commented": [["# first: " + arm, "sudo nft -f quarantine.nft"]],
                "arm && enable": [[arm.split("   #")[0] + " && sudo ufw --force enable"], [cancel]],
                "arm; enable": [[arm.split("   #")[0] + "; sudo ufw --force enable"], [cancel]],
                "enable && cancel": [[arm, check], ["sudo ufw --force enable && " + cancel]],
                "check && enable": [[arm, check.split("   #")[0] + " && sudo ufw --force enable"], [cancel]],
                "no check": [[arm], ["sudo ufw --force enable"], [cancel]],
                "change before the arm": [["sudo ufw --force enable", arm, check], [cancel]],
                "netplan before the arm": [["sudo netplan apply", arm.replace("undo-fw", "undo-net"),
                                            check.replace("undo-fw", "undo-net")], [cancel.replace("undo-fw", "undo-net")]],
                "--unit NAME, mixed cancel": [[arm.replace("--unit=", "--unit "), check], ["sudo ufw enable"],
                                              [cancel, "sudo ufw status"]],
                "-u NAME, mixed cancel": [[arm.replace("--unit=", "-u "), check], ["sudo ufw enable"],
                                          [cancel, "sudo ufw status"]],
                "at now+5min": [["echo 'ufw disable' | sudo at now+5min", "sudo ufw enable"]]}.items():
            with self.subTest(faulty=name):
                self.assertTrue(faults(*blocks))
        for name, blocks in {
                "three blocks": [["sudo ufw allow 22/tcp", arm, check], ["sudo ufw enable"], [cancel]],
                "check with sudo": [[arm, "sudo systemctl list-timers undo-fw.timer"], ["sudo ufw enable"], [cancel]],
                "check with status": [[arm, "systemctl status undo-fw.timer"], ["sudo ufw enable"], [cancel]],
                "--unit NAME": [[arm.replace("--unit=", "--unit "), check], ["sudo ufw enable"], [cancel]],
                "-u NAME": [["sudo ufw allow 22/tcp", arm.replace("--unit=", "-u "), check], ["sudo ufw enable"], [cancel]],
                "Alpine": [["doas ufw allow 22/tcp", alpine, "ps -o pid,args | grep '[u]fw --force'"], [kill]],
                "another timer": [["sudo systemctl stop apt-daily.timer", "sudo apt update"]],
                "delayed job": [["ls /tmp", "sudo systemd-run --on-active=30s /bin/touch /tmp/proof"]],
                "all comments": [["# " + arm]]}.items():
            with self.subTest(accepted=name):
                self.assertFalse(faults(*blocks))

    def test_netplan_try_block(self):
        def late(*lines, lang="bash"):
            return [n for n, _ in netplan_try_findings("\n".join(["## A", "", f"```{lang}", *lines, "```"]))]
        self.assertEqual(late("sudo netplan try", "ip -br addr"), [5])
        self.assertEqual(late("sudo netplan try --timeout 120   # wait", "", "# then", "ip a", "ip r"), [7, 8])
        self.assertEqual(late("netplan --debug try", "ip a"), [5])
        self.assertEqual(late("sudo netplan generate && sudo netplan try && ip a"), [4])
        self.assertEqual(late("sudo netplan try; ip a"), [4])
        self.assertEqual(late("$ sudo netplan try", "$ ip a"), [5])
        self.assertEqual(late("sudo netplan generate && sudo netplan try", "# log in from a NEW terminal"), [])
        self.assertEqual(late("sudo netplan generate", "sudo netplan try"), [])
        self.assertEqual(late("sudo netplan apply", "ip a"), [])
        self.assertEqual(late("# sudo netplan try", "ip a"), [])
        self.assertEqual(late("echo 'netplan try'", "ip a"), [])

    def test_output_and_prompts(self):
        md = "\n".join([
            "## Path", "", "```bash", "mtr host", "```", "", "Example:", "```", "$ mtr -rwc 50 host", "HOST: x",
            "```", "", "### Root", "", "```", "root@web01:~# dmesg -T | tail", "$ dmesg -T | tail", "```", "",
            "```bash", "# dmesg -T   (a comment, or a root shell)", "ss -s", "```", ""])
        got = [(h, n, line, root) for h, n, line, root in command_lines(md)]
        self.assertEqual(got, [("## Path", 4, "mtr host", False),
                               ("### Root", 16, "dmesg -T | tail", True),
                               ("### Root", 17, "dmesg -T | tail", False),
                               ("### Root", 22, "ss -s", False)])
        self.assertEqual(sudo_findings("x.md", md), [(17, "dmesg -T | tail", "dmesg")])


class Rules(unittest.TestCase):
    def test_mtr_live_form_first(self):
        for name in GUARDED + GUARDED_MTR:
            seen_plain = {}
            for head, n, line, _ in command_lines(module_text(name)):
                for words, _ in runs(line):
                    kind = mtr_kind(words)
                    if kind == "plain":
                        seen_plain[head] = True
                    elif kind == "report" and not seen_plain.get(head):
                        with self.subTest(file=name, line=n, section=head):
                            self.fail(f"{name}:{n}: report form before a plain `mtr HOST` in {head!r}: {line}")

    def test_root_only_commands_have_sudo(self):
        for name in GUARDED:
            for n, line, why in sudo_findings(name, module_text(name)):
                if (name, line) in ALLOWED:
                    continue
                with self.subTest(file=name, line=n):
                    self.fail(f"{name}:{n}: {why} needs root: start it with sudo (or doas): {line}")

    def test_command_forms(self):
        names = all_files()
        self.assertEqual([n[:2] for n in names if n[0].isdigit()], [f"{i:02}" for i in range(1, 58)])
        for name in names:
            for n, line, why in form_findings(name, module_text(name)):
                with self.subTest(file=name, line=n):
                    self.fail(f"{name}:{n}: {why}: {line}")

    def test_rollback_blocks(self):
        for name in all_files():
            for n, why in rollback_findings(module_text(name)):
                with self.subTest(file=name, line=n):
                    self.fail(f"{name}:{n}: {why}")

    def test_netplan_try_ends_its_block(self):
        for name in all_files():
            for n, line in netplan_try_findings(module_text(name)):
                with self.subTest(file=name, line=n):
                    self.fail(f"{name}:{n}: comes after `netplan try` in the same block, which waits for Enter: {line}")

    def test_no_bare_sshd_unit(self):
        for name in GUARDED:
            for _, n, line, _ in command_lines(module_text(name)):
                for words, _ in runs(line):
                    if bare_sshd_unit(words):
                        with self.subTest(file=name, line=n):
                            self.fail(f"{name}:{n}: the unit is ssh on Ubuntu and Debian: add -u ssh: {line}")

    def test_headings_unchanged(self):
        want = json.loads(HEADINGS_FIXTURE.read_text(encoding="utf-8"))
        self.assertEqual(sorted(want), scope_modules(), "the modules in scope changed")
        for name in scope_modules():
            with self.subTest(file=name):
                self.assertEqual(headings(module_text(name)), want[name])


if __name__ == "__main__":
    unittest.main()
