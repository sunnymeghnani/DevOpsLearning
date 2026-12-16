# Command Decoder: Plain Form First Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Every Command Decoder card (`commands/*.md`) shows the plainest command that answers its question first, with one line on how to read its output, then keeps the flagged form as the lesson; every command line runs as written for a normal user (sudo where root is needed); no Prefer-table row tells a beginner to swap a plain command for a flag-heavy one.

**Architecture:** One small code change gives the card format an optional `**Start with:**` pair (command line + how-to-read line) above `**Read the command:**`, checked by `command_decoder.py` and rendered on two lines. A new guard test (`tests/test_decoder_first_user.py`) pins the owner's rules over a file list that grows one batch at a time. Thirteen content batches follow the five audit groups, network first. A VM pass checks the facts the text asserts about a system; a fix wave applies what it finds.

**Tech Stack:** Markdown cards, Python 3 `unittest`, `command_decoder.py`, helpers from `tests/test_first_user.py`, `labs/vm/vmctl.py` (`prove_system`), Docker gate.

**Owner's brief and audit (input to every task):** `/home/sunny/handbook-scratch/commands-audit/brief.md`; per group `findings-<group>.md` (proposed text, reasons, sources), `verdicts-<group>.tsv` (one row per place), `summary-<group>.md`. Groups: A-network, B-linux, C-shell-apps, D-containers-cloud, E-windows-macos. Totals: 616 places (460 cards + 156 Prefer rows and inner lines), 259 fine / 218 change / 139 wrong. Line numbers are from commit 272d84c: locate each place by its text, not its number.

**Facts already proven in the VMs (binding for wording):** `.superpowers/sdd/2026-12-16-first-user-commands/facts.md` (dmesg refused for a normal user on Ubuntu, Debian, Fedora, Alpine; unit `ssh` on Ubuntu, `sshd` on Rocky/Fedora, both on Debian; Yama ptrace). Rulings 11 and 17 of that ledger carry over: `journalctl` lines that read system units get `sudo`.

## Owner decisions (17 Dec 2026, binding)

1. New card line `**Start with:** \`plain form\`` plus one line on how to read its output, above `**Read the command:**`, which keeps the flagged form as the lesson.
2. `sudo` on every command line that needs root. PostgreSQL tools: `sudo -u postgres`. Docker: one "docker group or sudo" note in the family intro, no `sudo docker` on the lines. Proxmox tools (`qm`, `pct`, `pvecm`, `pveum`, `proxmox-backup-manager`): no sudo; one note in the family intro of `cloud-iac-cicd.md`, "run these as root on the Proxmox node (you log in as root there; sudo is not installed by default)", and the word "root on the node" in each such card's Safety line (planner's decision; the owner may overrule).
3. mtr: plain `mtr 8.8.8.8` live first; the ticket form is `mtr -rwbc 100 8.8.8.8`; `-z` is an optional extra with its own table row ("which network owns a hop; it needs DNS to the internet and shows `AS???` without it"). Same as chapter 02.
4. Alpine/BusyBox: one line per affected card ("Alpine: ..."), no more.

Controller defaults: Windows samples assume Windows PowerShell 5.1, with one note for PowerShell 7 in the family intro; RFC 1918 addresses are fine for LAN/internal examples (public examples stay in 192.0.2.x, 198.51.100.x, 203.0.113.x; 8.8.8.8 only as "a public resolver to test the path to the internet"); playbook variables (`$B`, `$PW`, `${DIGEST}`, ...) become literal example paths; where a card pairs a read tool with a changing tool, the read-only form is the Start-with/Read line and the changing form goes lower with its warning; a Prefer row never tells a beginner to replace a plain command with a flag-heavy one.

## Global Constraints

- The Start-with pair is exactly two source lines, then an empty line: `**Start with:** \`command\`` (nothing else on the line), then one plain sentence line of at most 240 characters on how to read the output (what to look at first, what "good" looks like, how to quit a live view). It sits after `**In one line:**` and before `**Read the command:**`.
- A Start-with command may carry a flag when the bare command is worse for a beginner (`ping -c 4 HOST` stops by itself; `sudo ss -tulpn`); its reading line then says what the flag does in a few words.
- Keep each card's `### ` heading and `Match:` line unchanged (anchors `#cmd-<slug>`, the per-submodule boxes and module links depend on them; Task 2's snapshot test). Keep every existing sample output, Trap, Why, Compared-with and Next-step text unless a finding names it; a flag that leaves the Read line keeps its table row.
- A sample output stays under the command that produces it. If the Read line changes, the output block is the output of the new Read line (or of the Start-with command, and the text says which).
- `sudo` only where root is needed; never inside sample output. Alpine readers type `doas` (INTRO.md says so once, Task 3); the cards do not repeat it.
- Size: `index.html` and `artifact.html` stay under 15,950,000 bytes. Each batch has a growth allowance for its `commands/` files (table below); the builder reports bytes before and after (`wc -c`).
- Do not touch modules `NN-*.md` (other agents are editing 24–57 on this branch), `tests/test_first_user.py`, or any file outside the task's list. Commit with explicit paths (`git add <files>`), never `git add -A` or `git commit -a`. If the gate fails on a file outside the task, report it; do not fix it.
- Nothing the handbook says to run runs on the host. One heavy job (Docker build, VM pass) at a time; ask the controller before starting one.
- No push, no merge into `main`.

## Size estimate

Measured at 272d84c: `index.html` 15,690,454 bytes, `artifact.html` 15,714,197 (the tighter one: 235,803 bytes of room). Each card is in the page once (the boxes copy cards in the browser), and the Decoder section is 1,567,880 bytes for 1,174,591 bytes of Markdown, so one added Markdown byte costs about 1.15 to 1.33 page bytes.

- 460 cards; 340 have a Read line with flags or a pipe. A Start-with pair is 105 to 260 bytes of Markdown (the mtr pair is 105). Expected: about 300 pairs x 200 B = 60 KB.
- sudo on about 250 lines (5 to 17 B each): 3 KB. Alpine lines, about 45 x 110 B: 5 KB. Moved changing forms, new table rows, Prefer-row rewrites, notes: about 17 KB.
- Expected total about 85 KB of Markdown, about 100 KB in the page. Worst case (340 pairs at 300 B, every allowance used) 126 KB of Markdown, about 150 KB in the page, plus about 1.4 KB for the `<br>` tags.
- **It fits**: 86 to 136 KB of room remain on `artifact.html`. That room is shared with the parallel work on modules 24–57; the controller checks the real number at each gate and stops a batch that would leave under 40 KB.

Fallback, in this order, if the page comes within 40 KB of the limit: (1) cap the how-to-read line at 120 characters and let it point at the card's own "What the output tells you" instead of repeating it (saves about 25 KB); (2) no Start-with pair on audited-"fine" cards whose Read line has one flag (list them in `READ_STANDS`; saves about 15 KB); (3) cut sample outputs in edited cards to 8 lines; (4) ask the owner to raise `SIZE_LIMIT` (the artifact limit is 16 MiB = 16,777,216 bytes).

## Review Focus

1. The Start-with command really is the plainest form that answers the card's question on the five systems (`availability.tsv`), and its reading line is true for the output of that command, not of the flagged one.
2. The Read line still teaches: every flag in it has a table row; a flag moved out of it keeps its row; `-z` on the mtr card is a row, not part of the line.
3. `sudo` is on every line that needs root and on none that does not (`ss -tln` without `-p`, `df -h`, `ping`, `kubectl`, `docker`); `sudo -u postgres` on the pg tools; no sudo in sample output.
4. A changing or destructive form sits below the read-only form and keeps its warning; no card now leads with `--force`, `-f -l`, `mklabel`, `--cluster-reset`, `delete`.
5. Sample output sits under the command that prints it.
6. A system fact the audit marks "verify" is worded so that it stays true if the VM disagrees, and is listed in the ledger under `VERIFY` for Task 16.
7. `### ` headings and `Match:` lines unchanged; each batch within its byte allowance; every entry in `READ_STANDS`, `ROW_STANDS`, `ALLOWED_SUDO` has a reason a reviewer accepts.

---

### Task 1: The "Start with" line in the card format (TDD)

**Files:**
- Modify: `command_decoder.py` (constants after `REQUIRED_PARTS` line 47–48; new helpers before `def slug` line 257; `decoder_markdown` line 427; `check_family` line 592–594)
- Modify: `tests/test_command_decoder.py`
- Modify: `commands/README.md` (the card template and its rules; not published)

**Interfaces (produced, used by Task 2 and every batch):**
- `command_decoder.START_PART = "**Start with:**"`, `READ_PART = "**Read the command:**"`, `START_NOTE_MAX = 240`
- `command_decoder.labelled(body_md, label) -> list[tuple[int, str, str]]`: (line index, first code span, text after it) for each line outside a fence that starts with `label`
- `command_decoder.start_problems(body_md) -> list[str]`: what is wrong with a card's Start-with pair; `[]` when the pair is right or absent
- `command_decoder.start_break(body_md) -> str`: the body with `<br>` after the Start-with line

The pair is optional in this task (no card has one yet, so `REQUIRED_PARTS` does not change); Task 2's guard makes it required per file.

- [ ] **Step 1: Write the failing tests.** In `tests/test_command_decoder.py` extend the import with `decoder_markdown, start_break, start_problems` and add:

```python
GOOD = ("**In one line:** x.\n\n**Start with:** `mtr 8.8.8.8`\n"
        "Watch it for 30 to 60 s, then read `Loss%` on the last row. `q` quits.\n\n"
        "**Read the command:** `mtr -rwbc 100 8.8.8.8`\n\n| Part | Meaning |\n|---|---|\n| `-r` | report |\n\n"
        "**Why it is effective:** y.\n\n**Trap:** z.\n\n**Next step:** n.\n")


class StartWith(unittest.TestCase):
    def test_a_right_pair_and_no_pair_have_no_problems(self):
        self.assertEqual(start_problems(GOOD), [])
        self.assertEqual(start_problems(GOOD.replace("**Start with:** `mtr 8.8.8.8`\nWatch", "Watch")), [])

    def test_what_is_wrong_is_named(self):
        def first(body):
            return (start_problems(body) or [""])[0]
        self.assertIn("one plain line right below", first(GOOD.replace("Watch it", "\nWatch it")))
        self.assertIn("repeats the Read command", first(GOOD.replace("`mtr 8.8.8.8`", "`mtr -rwbc 100 8.8.8.8`")))
        self.assertIn("nothing else", first(GOOD.replace("`mtr 8.8.8.8`", "`mtr 8.8.8.8` live")))
        self.assertIn("nothing else", first(GOOD.replace("`mtr 8.8.8.8`", "mtr 8.8.8.8")))
        self.assertIn("over 240", first(GOOD.replace("Watch it", "Watch it " + "x" * 240)))
        self.assertIn("empty line after", first(GOOD.replace("quits.\n\n", "quits.\n")))
        blocks = GOOD.split("\n\n")
        self.assertIn("above **Read the command:**",
                      first("\n\n".join([blocks[0], blocks[2], blocks[1]] + blocks[3:])))
        self.assertIn("more than one", first(GOOD.replace("**Read", "**Start with:** `mtr -n 8.8.8.8`\nSame.\n\n**Read")))

    def test_a_label_inside_a_fence_is_not_a_pair(self):
        self.assertEqual(start_problems("```\n**Start with:** x\n```\n\n**Read the command:** `a -b`\n"), [])

    def test_the_page_keeps_the_pair_on_two_lines(self):
        self.assertIn("**Start with:** `mtr 8.8.8.8`<br>\nWatch it", start_break(GOOD))
        self.assertEqual(start_break("**Read the command:** `a`\n"), "**Read the command:** `a`\n")
        with tempfile.TemporaryDirectory() as d:
            os.mkdir(os.path.join(d, "commands"))
            Path(d, "commands", "x.md").write_text("# Fam\n\nIntro.\n\n### mtr — where\nMatch: mtr\n\n" + GOOD,
                                                   encoding="utf-8")
            page = decoder_markdown(d)
        self.assertIn("**Start with:** `mtr 8.8.8.8`<br>\n", page)
        import markdown
        out = markdown.Markdown(extensions=["fenced_code", "tables", "toc", "md_in_html"]).convert(page)
        self.assertIn("<strong>Start with:</strong> <code>mtr 8.8.8.8</code><br>", out)
```

Add `import os` and `import tempfile` at the top. In `Cards.test_every_card_is_complete_and_unique`, after the `REQUIRED_PARTS` loop, add `self.assertEqual(start_problems(c["body_md"]), [], (c["file"], c["name"]))`.

- [ ] **Step 2:** Run `python3 -m unittest tests.test_command_decoder -v`. Expected: FAIL with `ImportError: cannot import name 'start_break'`.

- [ ] **Step 3: Implement.** In `command_decoder.py`, after `REQUIRED_PARTS`:

```python
# optional pair above "Read the command": the plain form a first-time user runs, then how to read its output
START_PART = "**Start with:**"
READ_PART = "**Read the command:**"
START_NOTE_MAX = 240
CODE_SPAN_RE = re.compile(r"(`+)(.+?)\1")
```

Before `def slug`:

```python
def labelled(body_md, label):
    """[(line index, first code span, text after it)] for each line outside a fence that starts with label."""
    out, fence = [], None
    for i, line in enumerate(body_md.split("\n")):
        st = line.lstrip()
        if fence is None and st.startswith(("```", "~~~")):
            fence = st[:3]
        elif fence:
            if st.startswith(fence):
                fence = None
        elif line.startswith(label):
            rest = line[len(label):].strip()
            m = CODE_SPAN_RE.match(rest)
            out.append((i, m.group(2).strip() if m else "", rest[m.end():].strip() if m else rest))
    return out


def start_problems(body_md):
    """What is wrong with a card's "**Start with:**" pair ([] when it is right, or the card has none):
    the label line holds one command in backticks and nothing else; the next line is one plain line on
    how to read the output, then an empty line; the pair sits below "In one line" and above "Read the
    command", and its command is not the Read command again."""
    starts = labelled(body_md, START_PART)
    if not starts:
        return []
    problems, lines = [], body_md.split("\n")
    i, cmd, rest = starts[0]
    if len(starts) > 1:
        problems.append("more than one **Start with:** line")
    if not cmd or rest:
        problems.append("**Start with:** holds the plain command in backticks and nothing else")
    note = lines[i + 1].strip() if i + 1 < len(lines) else ""
    if not note or note.startswith(("**", "|", "```", "~~~", "#", "- ", "* ")):
        problems.append("**Start with:** needs one plain line right below it on how to read the output")
    elif len(note) > START_NOTE_MAX:
        problems.append(f"the line under **Start with:** is over {START_NOTE_MAX} characters")
    elif i + 2 < len(lines) and lines[i + 2].strip():
        problems.append("leave an empty line after the line under **Start with:**")
    reads = labelled(body_md, READ_PART)
    if not reads or reads[0][0] < i:
        problems.append("**Start with:** goes above **Read the command:**")
    elif cmd and cmd == reads[0][1]:
        problems.append("**Start with:** repeats the Read command: give the plainer form")
    one = [j for j, l in enumerate(lines) if l.startswith("**In one line:**")]
    if one and one[0] > i:
        problems.append("**Start with:** goes below **In one line:**")
    return problems


def start_break(body_md):
    """The Start-with line and its how-to-read line are one paragraph in the source; a <br> keeps them
    on two lines in the page."""
    return re.sub(r"(?m)^(\*\*Start with:\*\* .*\S)[ \t]*\n(?=\S)", r"\1<br>\n", body_md)
```

In `decoder_markdown` replace `out += [c["body_md"], "",` with `out += [start_break(c["body_md"]), "",`. In `check_family`, after the `REQUIRED_PARTS` loop: `problems += [f'{c["name"]}: {p}' for p in start_problems(c["body_md"])]`.

- [ ] **Step 4:** Run `python3 -m unittest tests.test_command_decoder -v`. Expected: PASS for `Matcher`, `Cards`, `StartWith` (`SiteIntegration` reads the built `index.html`; it passes on the current build because no card has a pair yet).
- [ ] **Step 5:** `commands/README.md`: add the pair to the card template between "In one line" and "Read the command", and three rule lines: what the pair is (the Global Constraint's wording); "Read the command keeps the flagged form; a Prefer row never replaces a plain command with a flag-heavy one"; "the pair does not count toward the 180–420 words".
- [ ] **Step 6:** Gate: `docker build --progress=plain --target handbook-build .`. Expected: `no warnings`, `Ran N tests`, `OK`.
- [ ] **Step 7:** Commit: `git add command_decoder.py tests/test_command_decoder.py commands/README.md && git commit -m "Decoder cards: an optional Start-with line (plain form + how to read it) above Read the command"`

### Task 2: The guard for the Decoder

**Files:**
- Create: `tests/test_decoder_first_user.py`
- Create: `tests/fixtures/decoder_card_headings.json`

A new file, not an edit of `tests/test_first_user.py` (another task of the earlier plan is still editing that one). It reuses that file's readers: `sys.path.insert(0, str(Path(__file__).parent)); import test_first_user as FU` (works under `unittest discover -s tests` and under `python3 -m unittest tests.test_decoder_first_user`).

**Interfaces (produced, used by Tasks 3–15, 17, 18):**
- `GUARDED_CARDS: list[str]`: files under `commands/` the rules run over (starts empty; each batch adds its own; `INTRO.md` is allowed).
- `READ_STANDS: dict[tuple[str, str], str]`: (file, card name) -> why a flagged Read line needs no Start-with pair (the flagged form is already the plainest safe form, e.g. `docker logs -f --tail 100 c1`).
- `ROW_STANDS: dict[tuple[str, str], str]`: (file, text of the row's first cell) -> why a Prefer row the rule flags is right.
- `ALLOWED_SUDO: dict[tuple[str, str], str]`: (file, command) -> why a line the sudo rule flags is right as written.
- `ALPINE_CARDS: dict[tuple[str, str], str]`: (file, card name) -> the finding that asks for an Alpine line; the card body must contain "Alpine".
- `places(name) -> list[tuple[int, str, str, str]]`: (line number, kind, card name or "", command) with kind one of `prefer-from`, `prefer-to` (each code span of a Prefer-table cell), `start`, `read`, `part` (a Part-column code span that is a whole command: its first word, after `sudo`, is a card key), `fence` (command lines of fenced blocks, read with `FU.block_lines`).
- `weight(command) -> int`: option letters + long options + pipeline stages beyond the first + quoted arguments that hold a space, after `command_decoder.command_words` strips the wrappers. For `windows-and-macos.md`, a word starting with `-` or `/` followed by a letter is an option.

- [ ] **Step 1: Write the tests** (each rule its own method, a `subTest` per file and line, lists as above):
  - `test_start_with_where_the_read_line_has_flags`: a card whose Read command has `weight >= 2` has a Start-with pair, unless it is in `READ_STANDS`.
  - `test_start_is_the_plainer_form`: `weight(start) <= weight(read)`, the start has no pipe unless the Read line has one, and `command_decoder.start_problems` is empty.
  - `test_root_commands_have_sudo`: over every place except `prefer-from`: `FU.root_only(words)` plus a Decoder table `ROOT_HEADS` built from the audit's "missing sudo" rows (firewall: `ufw`, `iptables*`, `nft`, `firewall-cmd`, `fail2ban-client`, `cscli`; accounts: `usermod`, `useradd`, `userdel`, `visudo`, `aa-status`, `setcap`, `setsebool`, `lastb`, `lynis`; disk: `mdadm`, `fdisk`, `parted`, `sgdisk`, `growpart`, `fsck`, `e2fsck`, `tune2fs`, `losetup`, `lvextend`, `pvs`/`vgs`/`lvs`, `mount`, `umount`, `truncate` on a system path, `chattr`, `smartctl`; process: `smem`, `turbostat`, `perf`, `execsnoop-bpfcc`, `py-spy`; packages: `apt`/`apt-get`/`dnf`/`snap` with a changing subcommand, `apt-get update`, `apt-mark hold`, `unattended-upgrade`; services: `journalctl` on system units (Ruling 11), `systemctl` with a changing subcommand, `sysctl -w`, `modprobe`, `reboot`, `shutdown`, `crontab -u`; node tools: `nsenter`, `crictl`, `ctr`, `dockerd`, `kubeadm`; apps: `postmap`, `filebeat`, `restic` on a system path, `mysqldump`, `mysqlbinlog`, `xtrabackup`, `gitlab-runner`; macOS: `fs_usage`, `softwareupdate -i`, `log collect`, `sysdiagnose`). A flagged command must run under `sudo`/`doas` (`FU.runs`), or be in `ALLOWED_SUDO`.
  - `test_postgres_tools_run_as_postgres`: `psql`, `pg_dump`, `pg_restore`, `pg_basebackup`, `pg_ctlcluster`, `pgbackrest` run under `sudo -u postgres` (or name a host with `-h`).
  - `test_docker_and_proxmox_notes`: when guarded, the intro of `docker-and-containers.md` (text before the first `### `) contains "docker group" once and no place there starts with `sudo docker`; the intro of `cloud-iac-cicd.md` contains "root on the Proxmox node"; `qm`, `pct`, `pvecm`, `pveum`, `proxmox-backup-manager` lines carry no sudo.
  - `test_mtr`: the text `-rwbzc` is nowhere in a guarded file; no `prefer-to` span is an mtr report form (`FU.mtr_kind`); the mtr card's start is `plain`, its Read command is `mtr -rwbc 100 8.8.8.8`, and its table has a row whose Part cell is `` `-z` ``.
  - `test_prefer_rows_do_not_trade_plain_for_flag_heavy`: a row whose `prefer-from` command has weight 0 and whose first `prefer-to` span has `weight >= 2` fails, unless in `ROW_STANDS`.
  - `test_no_playbook_variables`: no `start`, `read` or `prefer-to` span holds `$B`, `$PW`, `${DIGEST}` or another upper-case shell variable other than `$HOME`, `$USER`, `$PATH`, `$PWD` (PowerShell `$_` and `$env:` are not shell variables).
  - `test_windows_service_tool`: in `windows-and-macos.md` no command span starts with `sc ` (it is `sc.exe`; `sc` is Set-Content in PowerShell 5.1).
  - `test_alpine_lines`: every `ALPINE_CARDS` card of a guarded file contains "Alpine".
  - `test_card_headings_and_keys_unchanged`: the `### ` lines and `Match:` lines of every family file equal `tests/fixtures/decoder_card_headings.json`.
  - `test_lists`: every list entry names a real file and card, has a reason, and is still needed (stale entries fail, as `FU` does for `ALLOWED`).
  - a `Reader` class with fixed examples for `places`, `weight` and the sudo table (at least: the mtr card as it is today, `sudo ss -tlnp 'sport = :443'` = weight 2, `df -h` = 1, `kubectl get pods -A -o wide` = 2, `Get-WinEvent -FilterHashtable @{...} -MaxEvents 30`, `sudo -u postgres pg_dump appdb`, `ufw status` flagged, `sudo ufw status` not).
- [ ] **Step 2:** Generate `tests/fixtures/decoder_card_headings.json` from the files at this commit (file -> list of `### ` and `Match:` lines, in order).
- [ ] **Step 3:** Run `python3 -m unittest tests.test_decoder_first_user -v`. Expected: PASS (`GUARDED_CARDS` is empty). Then, without committing it, set `GUARDED_CARDS` to all 18 family files plus `INTRO.md` and write to the report: the failures per rule and file, and every "missing sudo" row of the five `verdicts-*.tsv` the sudo rule does **not** flag, each with the reason (not a code line; outside the places; needs a new head). Expected RED on at least: `network.md` mtr card (no pair, `-rwbzc`), `INTRO.md:31` and `network.md:7` (Prefer rows), `firewall-and-intrusion.md` (sudo, 17 places), the pg cards, `windows-and-macos.md` `sc qc`. Set the list back to empty.
- [ ] **Step 4:** Gate: `docker build --progress=plain --target handbook-build .`. Expected: `no warnings`, `OK`.
- [ ] **Step 5:** Commit: `git add tests/test_decoder_first_user.py tests/fixtures/decoder_card_headings.json && git commit -m "Guard the Decoder's first-user rules: Start with, sudo, mtr, Prefer rows, headings unchanged"`

### Tasks 3–15: The content batches

Every batch has the same steps; only its files, findings and allowance differ.

- [ ] **Step 1:** Note `wc -c` of the batch's files. Add them to `GUARDED_CARDS`; run `python3 -m unittest tests.test_decoder_first_user -v`. Expected: FAIL on the places the findings list (a rule that passes already: say so in the report).
- [ ] **Step 2:** Apply every "change" and "wrong" row of the batch's files from `verdicts-<group>.tsv`, with the proposed text of `findings-<group>.md`, reworded to the owner decisions: where the audit proposes "make the plain form the Read line", add the Start-with pair instead and keep the flagged Read line (exception: a Read line that changes state or is wrong for the card becomes the read-only or correct form, and the changing form moves into the table or below it with its warning). Then give every other card the guard flags (audited "fine", flagged Read line) a Start-with pair written from the card's own text, or a `READ_STANDS` entry with the reason. Add `sudo`, the Alpine line (register the card in `ALPINE_CARDS`), literal paths for playbook variables. A finding judged not to apply gets one line in the report with the reason, and no edit.
- [ ] **Step 3:** Every system fact a finding marks "verify", "check in the ... VM" or "from memory": word it so it holds either way where possible, and add a line `VERIFY: <file>:<card>: <claim>` to the report (the controller copies it to the ledger for Task 16).
- [ ] **Step 4:** Run `python3 -m unittest tests.test_decoder_first_user tests.test_command_decoder -v` and `python3 command_decoder.py --check commands/<file>` for each file. Expected: PASS (the `SiteIntegration` class needs the build of Step 5), no `PROBLEM:` line. Note `wc -c` again; the growth is within the allowance, or the report says why not.
- [ ] **Step 5:** Gate once: `docker build --progress=plain --target handbook-build .`. Expected: `no warnings`, `Ran N tests`, `OK`.
- [ ] **Step 6:** Commit the batch's files and `tests/test_decoder_first_user.py` by path, message `Decoder first-user, batch N: <files>`.

| Task | Group | Files (size, cards, flagged Read lines) | Findings file and IDs | Change + wrong | Allowance (Markdown) |
|---|---|---|---|---|---|
| 3 | A | `INTRO.md` (3.9 KB), `network.md` (96.6 KB, 34, 23) | `findings-A-network.md` F1–F3, F5–F25, F30 (network and INTRO places); INTRO rows F4, F6–F9 | 31 | 9 KB |
| 4 | A | `dns-web-tls.md` (67.4 KB, 25, 15), `firewall-and-intrusion.md` (37.3 KB, 12, 6) | `findings-A-network.md` F4, F5 (card), F26–F29, F31–F40 | 32 | 8 KB |
| 5 | A | `users-permissions-ssh.md` (81.4 KB, 29, 21) | `findings-A-network.md` F41–F52 | 22 | 8 KB |
| 6 | B | `processes-cpu-memory.md` (70.0 KB, 28, 24), `more-linux-tools.md` (16.4 KB, 8, 4) | `findings-B-linux.md` F1–F19, F61–F64, G1–G5 in these files | 29 | 10 KB |
| 7 | B | `disk-and-storage.md` (78.6 KB, 28, 23) | `findings-B-linux.md` F20–F41, G1–G4 in this file | 29 | 8.5 KB |
| 8 | B | `services-logs-boot.md` (90.2 KB, 38, 24) | `findings-B-linux.md` F42–F60, G1–G5 in this file | 30 | 9 KB |
| 9 | C | `text-and-files.md` (58.7 KB, 27, 21), `shell-basics.md` (23.4 KB, 11, 8) | `findings-C-shell-apps.md` F1–F30, C1, C4, C5 | 32 | 10.5 KB |
| 10 | C | `packages-and-supply-chain.md` (53.9 KB, 20, 14), `more-apps-and-services.md` (34.5 KB, 17, 12) | `findings-C-shell-apps.md` F31–F51, C1, C2 (the Alpine/dnf line only; no new card) | 21 | 9.5 KB |
| 11 | C | `databases-backup-observability.md` (63.9 KB, 24, 19) | `findings-C-shell-apps.md` F52–F69, C3, C6 | 18 | 7.5 KB |
| 12 | D | `docker-and-containers.md` (85.4 KB, 34, 29) | `findings-D-containers-cloud.md` F1–F22 | 24 | 10.5 KB |
| 13 | D | `kubernetes.md` (105.0 KB, 39, 37) | `findings-D-containers-cloud.md` F23–F47 | 25 | 13 KB |
| 14 | D | `cloud-iac-cicd.md` (95.2 KB, 39, 31) | `findings-D-containers-cloud.md` F48–F66 | 22 | 11 KB |
| 15 | E | `windows-and-macos.md` (109.1 KB, 47, 29) | `findings-E-windows-macos.md` E1–E38 | 42 | 11 KB |

Batch notes:
- **Task 3** holds the owner's example. The mtr card: Start with `mtr 8.8.8.8` ("watch it for 30 to 60 s; read `Loss%` on the last row first: that is the loss to the destination; `q` quits"); Read `mtr -rwbc 100 8.8.8.8` "for the ticket"; `-z` as its own row; Next step says "send the `-rwbc 100` report". `INTRO.md`: the opening paragraph, the card-parts table (new row "**Start with** | the plain form to run first, and how to read it"), the mtr Prefer row (`ping 8.8.8.8` -> `mtr 8.8.8.8`), one line "On Alpine type `doas` where a command says `sudo`", and rows F4, F6–F9 (their owning families come later; a later batch whose card disagrees with an INTRO row fixes the row and says so).
- **Task 4:** F38 (`iptables-legacy -S 2>/dev/null | wc -l` prints a false 0 without sudo) is the worst place of the audit: add the trap sentence. The `ufw enable` prompt, ncat's words and the firewall-cmd message go to `VERIFY`; do not print an unverified exact string as sample output.
- **Tasks 6–8:** `top`, `df`, `journalctl`, `systemctl status`, `dmesg`, `lsblk`, `iotop`: plain or live form as Start with, the batch/ticket form stays the Read line. Disk cards: read-only first (`sudo umount /data`, `sudo mdadm --detail /dev/md0`, `sudo fdisk -l`, `sudo fsck -n`, `swapon --show`). F60: the Linux reboot card reads `sudo reboot`; the Windows `shutdown /r /o /t 0` becomes a labelled row. Debian's root-only PATH (G4): write `sudo` on those tools and add the claim to `VERIFY`.
- **Task 11:** every pg tool `sudo -u postgres`; mysqldump with `sudo` and `> appdb.sql`, `--source-data` noted as MySQL-only.
- **Task 12:** the one docker-group note in the intro (F1); `sudo` on `nsenter`, `crictl`, `ctr`, `dockerd`.
- **Task 14:** the Proxmox note; AWS cards the audit left "fine" because every option is required go to `READ_STANDS` with that reason.
- **Task 15:** the intro says "samples are from Windows PowerShell 5.1; PowerShell 7 prints some columns differently and has no `sc`/`curl` aliases"; "elevated" in the Safety line of each card E14, E17, E19, E21 names; `sc.exe` in all five places; `sudo` on `fs_usage`, `softwareupdate -i -a`, `log collect`. Nothing in this file can be checked in the Linux VMs: every "verify" here is doc-checked only (Task 16).

### Task 16: Check the "verify in lab" facts (controller)

**Files:** none in the repo. Output: `<workspace>/facts.md`. May start any time after Task 2 (it touches no repo file) and must be complete before Task 17. Uses `labs/vm/vmctl.py` `prove_system` on the five systems of `labs/vm/systems.json`, one VM at a time, offline; commands run inside the VM only. A check that needs root or a package the offline image lacks is marked so in `facts.md` and decided from the vendor's documentation.

- [ ] **Step 1: Alpine 3.24, BusyBox flags** (each as a normal user; record exit status and the first line of output):
  - `ip -br addr`, `ip -s link` (A F30); `ping -c 1 -M do -s 1472 127.0.0.1` (A F13); `traceroute -T` accepted? (A F14); `nc -zv 127.0.0.1 22` result word (A F18); `last -x` (A F51)
  - `top -b -n 1 -o %CPU` (B F6); `ps aux` prints rows, `ps -eo pid,comm --sort=-rss`, `ps -o rss= -p 1` (B F7, summary g); `lsof -i :22` (B F13); `df -h -x tmpfs` (B F20); `du -h --max-depth=1 /tmp` and `du -h -d 1 /tmp` (B F21); `fuser -vm /` (B F23); `dmesg -T`, `dmesg --level=err` (B F44); `shutdown` present? (B F60)
  - `less +F`, `less +G` (C F8); `find /tmp -size +1G`, `find -printf`, `find -newermt` (C F12, F13); `ls -l --time-style=long-iso` and `ls -l --full-time` (C F14); `date -d '1 hour ago'` and `date -d @0` (C F21); `mktemp /tmp/x.XXXX` and `mktemp /tmp/x.XXXXXX` (C F22); `zcat -f` on a plain file (C F3); `tar --zstd` (C F18); `apk list --upgradable` (C C2); `read -s` in ash (C F25)
  - `nsenter --help`, `unshare --help`: the flags the docker card uses (D F3)
- [ ] **Step 2: the other systems:**
  - Debian 12: a normal user's `$PATH` holds `/usr/sbin`? `command -v swapon sysctl fdisk losetup modinfo` (B G4; D F18: dockerd lives in `/usr/sbin`)
  - Ubuntu 24.04: `apt-cache madison nginx` (C F33: the version the card pins); `ufw enable` prompt text (A F36; needs root: run with the image's sudo user, or doc-check); the non-root message of `apt-get update`, `apt-mark hold`, `snap install` (C)
  - Rocky 9: `dnf history` as a normal user (C F38); `grubby --default-kernel` as a normal user (B summary g); `nc`/ncat result lines if `nmap-ncat` is in the image, else doc-check (A F18); `update-ca-certificates` absent, `update-ca-trust` present (A F31)
  - Fedora: `dnf config-manager setopt` accepted by dnf 5 (C F38); `nc -zv 127.0.0.1 22` words (ncat is `nc` there); `dockerd-rootless-setuptool.sh` on PATH? (D F22)
  - All four with procps-ng: `top -b -n 1`: is the first frame's `%Cpu(s)` the average since boot? (B summary f) Compare with `top -b -n 2 -d 1`.
  - Every `VERIFY:` line the batches added to the ledger.
- [ ] **Step 3: doc-checked only** (no machine here; cite the vendor page in `facts.md`): firewall-cmd's polkit message without root (package not in the offline images); Alpine Postfix `lmdb:` (C F44); etcd pod name `etcd-NODE` (D F40); every Windows item: `sc` = Set-Content in 5.1 (E18), `Get-ChildItem $_` in 5.1 (E20), `w32tm /query /status` unelevated and nltest elevation (E19), `netsh wlan` Location permission on 24H2 (E12), `wusa /quiet` (E34); every macOS item: `sshd-session` in `log show` on macOS 15 (E25), `periodic` gone on macOS 15 (E27), which `tmutil` verbs need sudo or Full Disk Access (E28).
- [ ] **Step 4:** Write `facts.md`: one table (claim, finding, system, result, run log directory or source URL), then "What the text may say" per claim. For each fact that differs from what a batch wrote, add a ledger ruling naming the card.

### Task 17: The fix wave

**Files:** the `commands/*.md` cards the ledger names; `tests/test_decoder_first_user.py`.

- [ ] **Step 1:** Collect from the ledger: every deferred Minor of Tasks 3–15, every ruling of Task 16, every INTRO row a later batch found out of step with its card.
- [ ] **Step 2:** Apply them. Where Task 16 disproved a claim, the VM wins: reword the Alpine line or remove it; print exact output strings only where `facts.md` has them.
- [ ] **Step 3:** Replace the `GUARDED_CARDS` literal with every family file (`command_decoder.family_files(ROOT)`) plus `INTRO.md`, so a new family file is guarded from its first commit. Re-read every `READ_STANDS`, `ROW_STANDS`, `ALLOWED_SUDO` entry and delete the ones no longer needed.
- [ ] **Step 4:** Run `python3 -m unittest tests.test_decoder_first_user tests.test_command_decoder -v`, `python3 command_decoder.py --coverage` (the unmatched list is the same as at Task 2), then the gate. Expected: PASS, `no warnings`, `OK`.
- [ ] **Step 5:** Commit by path, message `Decoder first-user: fix wave (VM facts, deferred minors)`.

### Task 18: Build, check, record (controller)

- [ ] **Step 1:** `docker build --target export --output type=local,dest=. .`; `python3 -I research/prepublish_scan.py index.html`. Expected: 0 personal/secret findings, 0 external loads, no new public IPv4 address; `index.html` and `artifact.html` under 15,950,000 bytes. Record both sizes and the growth against the estimate above.
- [ ] **Step 2:** In the built-in browser, both themes: the Decoder's intro table, the mtr card (the pair on two lines, the Read line `mtr -rwbc 100 8.8.8.8`, the `-z` row), one card per group (`ss`, `journalctl`, `tar`, `kubectl get`, `Get-WinEvent`), and the same mtr card opened inside module 02's "Decode the commands used here" box; screenshots for the owner.
- [ ] **Step 3:** Record in `recent_updated.md` and `PROGRESS-CHECKPOINT.md`; commit locally, no push.
