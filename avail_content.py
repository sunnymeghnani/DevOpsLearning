"""Works-everywhere lines in the module text (part 4 of command availability): the finder and the guard.

A place is one (module, ## section, word): a section of a handbook module (command_decoder.handbook_texts)
whose in-scope code blocks run a word that has a proven alternative in availability_alt.tsv. Each place gets
one added line, which names the word,

    **`WORD` not installed?** On any system: `ALTERNATIVE` (NOTE)

or a reviewed exception in availability_alt_exceptions.tsv (covered or not-applicable).

Where the line goes (insert_after; the guard checks the same walk): after the first block that runs the word,
past its sample output and past the prose that explains it.
  * Sample output: an output fence ("", text, console, output), perhaps after a label such as "Example:",
    that holds no command, or only commands the block itself runs, compared by command word (a "$ cmd"
    transcript of the block, often with other values). A bracketed block (a note) right under an output
    fence ("(Discard columns removed for width.)") belongs to the output.
  * The explanation: the paragraphs, list items, table rows, quotes and blank lines that follow, up to the
    next fence, heading or end of the section; the line goes after the last of them. A label (such as
    "Run:") that introduces the next fence stays with its fence: the line goes before it. A run of "→"
    paragraphs is one explanation, as a "-" list is. A sample-output fence met there (after an introduction
    such as "The answer section:") is crossed too, with its prose.
Two words of one block get their lines one after the other, in the order the words first appear.

    python3 avail_content.py                      the table: one row per place (module, heading, word, blocks,
                                                  after, state, prose lines, suggested line), tab-separated
    python3 avail_content.py --module FILE --todo the same, filtered (--todo: places with no line or exception)
    python3 avail_content.py --check              the guard's findings; exit 1 when there are any
    python3 avail_content.py --same-code REV      the modules whose fenced blocks differ from git show REV:FILE

Read-only: parses Markdown, runs nothing from the handbook (only `git show` for --same-code). Out of scope:
bash (OUT_OF_SCOPE), the Windows and macOS modules (verifylib.SKIP_MODULES), blocks labelled for macOS
(verifylib.platform_reason) and Windows fences (WINDOWS_LANGS). Unit-tested in tests/test_avail_content.py.
Design: docs/superpowers/specs/2026-12-01-availability-content-pass-design.md.
"""
from __future__ import annotations

import argparse
import bisect
import os
import re
import subprocess
import sys
from dataclasses import dataclass

HERE = os.path.dirname(os.path.abspath(__file__))
if os.path.join(HERE, "labs", "vm") not in sys.path:
    sys.path.insert(0, os.path.join(HERE, "labs", "vm"))
import command_decoder as cd  # noqa: E402
import probelib as P  # noqa: E402
import verifylib as V  # noqa: E402

LEAD = "**`{word}` not installed?** On any system: "            # str.format(word=...)
LINE_RE = re.compile(r"\*\*`([^`]+)` not installed\?\*\* On any system: `([^`]+)` \(([^()]+)\)\Z")
CANDIDATE = ("**`", "not installed?**")      # an added line starts with the first; any line holding the second is one
OLD_LEAD = "**Not installed here?**"          # the lead-in before the pilot checkpoint: never valid now
OUT_OF_SCOPE = ("bash",)                       # has an alternative, left out by the design (§2)
OUTPUT_LANGS = ("", "text", "console", "output")
WINDOWS_LANGS = ("powershell", "ps1", "pwsh", "cmd", "bat")
EXC_FILE = "availability_alt_exceptions.tsv"
EXC_KINDS = ("covered", "not-applicable")
EXC_REASON_MAX = 110
# modules whose places are not required yet; each content batch removes its own modules
PENDING = (
    "10-users-permissions-security.md", "11-packages.md", "13-kernel-system.md",
    "16-aws-cloud.md", "19-cheatsheet.md", "21-case-apache-443-dokploy.md", "22-playbook-ports-inventory.md",
    "23-playbook-slow-system.md", "24-playbook-network-speed.md", "25-playbook-site-down.md",
    "26-playbook-containers-k8s.md", "27-learn-linux.md", "28-learn-networking.md",
    "29-learn-webservers-proxies.md", "30-learn-docker.md", "31-learn-kubernetes.md",
    "32-learn-performance-observability.md", "35-deployment-patterns.md", "36-learn-cloud-aws.md",
    "37-learn-security-devsecops.md", "39-learn-senior-architecture.md", "41-problems-linux-systems.md",
    "42-problems-network-dns-tls-vpn.md", "43-traefik-and-reverse-proxies.md",
    "45-dokploy-and-self-hosted-paas.md", "46-problems-kubernetes.md", "48-wazuh-and-security-tools.md",
    "49-observability-stack-problems.md", "50-problems-cloud-iac-proxmox.md",
    "51-problems-databases-storage-backup.md", "52-devops-day-to-day.md",
)

ALT_FILE = "availability_alt.tsv"
TSV_FILE = "availability.tsv"
HEADING_RE = re.compile(r"#{1,6}(?:\s|$)")
FENCE_RE = re.compile(r"^```([^\n]*)\n(.*?)^```", re.S | re.M)    # command_decoder.command_lines' fenced block
LIST_ITEM_RE = re.compile(r"(?:[-*+]|\d+[.)])(?:\s|$)")
LABEL_MAX = 80
VALUE_PATTERN = P.VALUE_RE.pattern.removesuffix(r"\Z")


@dataclass(frozen=True)
class Place:
    module: str        # "01-storage-disk.md"
    heading: str       # normalised, as command_decoder.h2_sections gives it
    word: str
    blocks: tuple      # 1-based line number of the opening fence of every in-scope block that runs the word
    after: int         # 1-based line the added line goes after, for the first block (see insert_after)


@dataclass(frozen=True)
class _Block:
    open: int          # 1-based line of the opening fence
    close: int         # 1-based line of the closing fence
    lang: str
    text: str          # the block's Markdown, both fences included (what command_lines reads)
    body: tuple        # the code lines


def scope_rows(alt_rows: list[dict]) -> dict[str, dict]:
    """name -> row for the words the content pass covers: an alternative, and not left out by the design."""
    return {r["name"]: r for r in alt_rows if r["alternative"] != "-" and r["name"] not in OUT_OF_SCOPE}


def _lang(info: str) -> str:
    return (info.strip().split() or [""])[0].lower()


def _walk(md_text: str):
    """(line number, line, outside a fence, heading line) for every line, fences tracked as h2_sections does.
    A heading line is True for a '## ' line outside fences."""
    fence = None
    for n, line in enumerate(md_text.split("\n"), 1):
        st = line.lstrip()
        edge = False
        if fence is None and st.startswith(("```", "~~~")):
            fence, edge = st[:3], True
        elif fence and st.startswith(fence):
            fence, edge = None, True
        yield n, line, fence is None and not edge, fence is None and line.startswith("## ")


def sections(md_text: str) -> list[tuple[str, int, str]]:
    """(normalised heading, line number of the '## ' line, body) for every '## ' heading outside fences: the
    headings and bodies command_decoder.h2_sections gives, with the line number added."""
    out, head, start, cur = [], None, 0, []
    for n, line, _, is_head in _walk(md_text):
        if is_head:
            if head is not None:
                out.append((head, start, "\n".join(cur)))
            head, start, cur = cd._md_heading_text(line[3:].strip()), n, []
        elif head is not None:
            cur.append(line)
    if head is not None:
        out.append((head, start, "\n".join(cur)))
    return out


def _blocks(first_line: int, body: str) -> list[_Block]:
    """The fenced blocks of a section body whose first line is line `first_line` of the module, found one at a
    time with command_lines' own regular expression."""
    out = []
    for m in FENCE_RE.finditer(body):
        start = first_line + body.count("\n", 0, m.start())
        out.append(_Block(start, start + m.group(0).count("\n"), _lang(m.group(1)), m.group(0),
                          tuple(m.group(2).split("\n")[:-1])))
    return out


def _in_scope(module: str, block: _Block) -> bool:
    return (module not in V.SKIP_MODULES and block.lang not in WINDOWS_LANGS
            and V.platform_reason(list(block.body)) is None)


def block_words(block_md: str, words) -> list[str]:
    """The words of `words` that the fenced block runs (command_lines, segments), in order of first appearance."""
    out = []
    for line in cd.command_lines(block_md):
        for seg in cd.segments(line):
            w = cd.normalize_head(seg[0])
            if w in words and w not in out:
                out.append(w)
    return out


# --------------------------------------------------------------------------- where the line goes
def _next_nonblank(rows: list[str], n: int):
    """1-based number of the first non-blank line after line n, or None."""
    return next((i + 1 for i in range(n, len(rows)) if rows[i].strip()), None)


def _prev_nonblank(rows: list[str], n: int):
    """1-based number of the last non-blank line before line n, or None."""
    return next((i + 1 for i in range(n - 2, -1, -1) if rows[i].strip()), None)


def _is_label(line: str) -> bool:
    """A one-line label such as "Example:": not a fence, heading, list item, table row or quote."""
    s = line.strip()
    return (s.endswith(":") and len(s) <= LABEL_MAX and not s.startswith(("```", "~~~", "#", "|", ">"))
            and not LIST_ITEM_RE.match(s))


def _is_output(lang: str, block_md: str, own: set) -> bool:
    """A sample-output fence of a command block: an output language, and every command line command_lines
    finds in it (often none; a "$ cmd" transcript has some) runs one of `own`, the command block's command
    words. A line is compared by the first word of its first segment (segments, normalize_head), not as text:
    a transcript shows the block's commands with other values ("$ namei -l /data/app/secret.key" after
    "namei -l /var/www/app/config.yml") or piped on ("$ sudo ss -ltnp | grep :443" after "sudo ss -ltnp")."""
    if lang not in OUTPUT_LANGS:
        return False
    for line in cd.command_lines(block_md):
        first = next(cd.segments(line), None)
        if first is not None and cd.normalize_head(first[0]) not in own:
            return False
    return True


def _own_commands(rows: list[str], close: int) -> set:
    """The command words (the first word of every segment) of the block whose closing fence is line `close`."""
    start = next((i + 1 for i in range(close - 2, -1, -1) if rows[i].startswith("```")), close)
    return {cd.normalize_head(seg[0]) for line in cd.command_lines("\n".join(rows[start - 1:close]))
            for seg in cd.segments(line)}


def _output_close(rows: list[str], j: int, own: set):
    """The closing fence line of the sample-output fence (for a block running `own`) opened on line j, or
    None when line j does not open one."""
    if j is None or not rows[j - 1].startswith("```"):
        return None
    close = next((i + 1 for i in range(j, len(rows)) if rows[i].startswith("```")), None)
    if close is None or not _is_output(_lang(rows[j - 1][3:]), "\n".join(rows[j - 1:close]), own):
        return None
    return close


def _output_after(rows: list[str], n: int, own: set):
    """The closing fence line of the sample-output fence that follows line n, over blank lines and at most
    one label, or None when what follows is not such a fence."""
    j = _next_nonblank(rows, n)
    if j is not None and _is_label(rows[j - 1]):
        j = _next_nonblank(rows, j)
    return _output_close(rows, j, own)


def _ends_prose(line: str) -> bool:
    """A fence opening or a heading of any level: where the prose that explains a block stops."""
    return line.lstrip().startswith(("```", "~~~")) or HEADING_RE.match(line) is not None


def _ends_colon(line: str) -> bool:
    """The line ends with ":", also inside bold or italics ("**What it means:**")."""
    return line.rstrip().rstrip("*_ \t").endswith(":")


BOLD_LINE_RE = re.compile(r"\*\*[^*]+\*\*[.!?]?\Z")      # "**Hands-on lab (test VM only)**": a pseudo-heading


def _prose_block(rows: list[str], j: int) -> int:
    """The last line of the block of non-blank lines (paragraph, list, table, quote) that starts on line j:
    it ends before a blank line, a fence or a heading."""
    while j < len(rows) and rows[j].strip() and not _ends_prose(rows[j]):
        j += 1
    return j


def _is_note(rows: list[str], j: int) -> bool:
    """The block of non-blank lines that starts on line j is a bracketed block, a note: its first line starts
    with "(" and its last line ends with ")", as "(Discard columns removed for width.)"."""
    last = _prose_block(rows, j)
    return rows[j - 1].lstrip().startswith("(") and rows[last - 1].rstrip().endswith(")")


def _is_arrow(line: str) -> bool:
    """A paragraph of an arrow list: "→ ens3 is up and routable."."""
    return line.lstrip().startswith("→")


def _placement(rows: list[str], close: int) -> tuple[int, int]:
    """(where the added line goes, the line the walk stopped on) for the block whose closing fence is `close`.
    The walk crosses the block's sample-output run (and a note in brackets right under an output fence: it
    is not the explanation), then takes the first explanation: one block of non-blank lines, plus the block
    after it when the first ends with ":" (a lead such as "Key columns:") and no fence follows, and so on
    while the block taken ends with ":" too (a list item that leads a table). A run of "→" paragraphs is one
    explanation, as a "-" list is: the walk takes them all (a "→ …:" paragraph with its table). When the
    explanation ends with ":" right before a fence, it is that fence's label: the line goes before it (after
    the lead, or right after the output). A sample-output fence right after the explanation is crossed too,
    and the walk starts again past it; any other fence stops the walk. A ":" test ignores
    trailing * and _ ("**What it means:**"). A first block that is one bold line not ending with ":"
    ("**Hands-on lab**") is a pseudo-heading: the walk ends before it. Otherwise the line goes after the
    explanation."""
    own, pos = _own_commands(rows, close), close
    while True:
        while (nxt := _output_after(rows, pos, own)) is not None:
            pos = nxt
        j = _next_nonblank(rows, pos)
        if pos != close and j is not None and rows[pos - 1].startswith("```") and _is_note(rows, j):
            pos = _prose_block(rows, j)                      # a note in brackets under the output belongs to it
            continue
        if j is None or _ends_prose(rows[j - 1]):
            return pos, (j or len(rows) + 1)
        start, last = j, _prose_block(rows, j)
        if start == last and BOLD_LINE_RE.match(rows[j - 1].strip()) and not _ends_colon(rows[j - 1]):
            return pos, j                                    # a bold pseudo-heading ends the walk like a heading
        # took_arrow: some block taken so far (the first, or one a lead brought in) starts with "→"; from then
        # on each next "→" paragraph joins the explanation, also after a table a "→ …:" paragraph introduced
        k, took_arrow = _next_nonblank(rows, last), _is_arrow(rows[j - 1])
        while k is not None and not _ends_prose(rows[k - 1]) and (
                _ends_colon(rows[last - 1]) or (took_arrow and _is_arrow(rows[k - 1]))):
            start, last = k, _prose_block(rows, k)           # a lead and the block it introduces (perhaps a lead),
            took_arrow = took_arrow or _is_arrow(rows[k - 1])   # or the next paragraph of a "→" run
            k = _next_nonblank(rows, last)
        stop = k or len(rows) + 1
        intro = _ends_colon(rows[last - 1])
        if k is not None and (crossed := _output_close(rows, k, own)) is not None:
            pos = crossed                                    # sample output right after the explanation
            continue
        if k is not None and intro and rows[k - 1].lstrip().startswith(("```", "~~~")):
            before = _prev_nonblank(rows, start)
            return (before if before is not None and before > pos else pos), stop   # label stays with its fence
        return last, stop


def insert_after(rows: list[str], close: int) -> int:
    """The line the added line goes after, for the command block whose closing fence is `close`: past its
    sample output (_is_output) and the prose that explains it (see _placement)."""
    return _placement(rows, close)[0]


def places(texts, words) -> list[Place]:
    """Every place of `texts` ((file name, text) pairs) for the words in `words`, in file and section order,
    the words of a section in order of first appearance."""
    out = []
    for module, text in texts:
        rows = _bare(text)
        for heading, line, body in sections(text):
            found = {}
            for b in _blocks(line + 1, body):
                if _in_scope(module, b):
                    for w in block_words(b.text, words):
                        found.setdefault(w, []).append(b)
            for w, bs in found.items():
                out.append(Place(module, heading, w, tuple(b.open for b in bs), insert_after(rows, bs[0].close)))
    return out


# --------------------------------------------------------------------------- the added lines
def render_line(row: dict, command: str | None = None) -> str:
    return f"{LEAD.format(word=row['name'])}`{command or row['alternative']}` ({row['note']})"


def _is_candidate(line: str) -> bool:
    """A line that is meant as an added line: it holds "not installed?**" or the old "Not installed here?"
    anywhere (a list item or quote too); it is a finding unless it fully matches LINE_RE."""
    return CANDIDATE[1] in line or OLD_LEAD.strip("*") in line


def _bare(md_text: str) -> list[str]:
    """The module's lines with its added lines blanked: line numbers stay, and the walk sees the text as it
    was before the lines were added, so a place's position does not move once its line is in."""
    added = {n for n, *_ in added_lines(md_text)}
    return ["" if n in added else r for n, r in enumerate(md_text.split("\n"), 1)]


def command_matches(row: dict, command: str) -> bool:
    """True when `command` is the row's alternative, apart from plain values (VALUE_RE) for its placeholders.
    A placeholder whose value is its own name, or that the note names, is literal; any other matches its own
    name or one plain value, the same at every occurrence."""
    alt, values = row["alternative"], row["values"]
    named = set(P.PLACEHOLDER_RE.findall(row["note"]))
    parts, seen, pos = [], set(), 0
    for m in P.PLACEHOLDER_RE.finditer(alt):
        name = m.group(0)
        parts.append(re.escape(alt[pos:m.start()]))
        if values.get(name) == name or name in named:
            parts.append(re.escape(name))
        elif name in seen:
            parts.append(f"(?P={name})")
        else:
            seen.add(name)
            parts.append(f"(?P<{name}>{re.escape(name)}|{VALUE_PATTERN})")
        pos = m.end()
    parts.append(re.escape(alt[pos:]))
    return re.fullmatch("".join(parts), command) is not None


def added_lines(md_text: str) -> list[tuple[int, str, str, str, str]]:
    """(line number, heading, word, command, note) for every candidate line outside fences (_is_candidate: it
    holds "not installed?**" or "Not installed here?" anywhere); word, command and note are "" when the line,
    stripped, does not fully match LINE_RE. The heading is "" before the first '## '."""
    out, heading = [], ""
    for n, line, outside, is_head in _walk(md_text):
        if is_head:
            heading = cd._md_heading_text(line[3:].strip())
        elif outside and _is_candidate(line):
            m = LINE_RE.match(line.strip())
            out.append((n, heading, *m.groups()) if m else (n, heading, "", "", ""))
    return out


# --------------------------------------------------------------------------- exceptions and the guard
def parse_exceptions(text: str) -> list[dict]:
    """Rows of the exceptions file as {module, heading, word, kind, reason}. Lines starting with # and blank
    lines are skipped. Raises ValueError naming the line for a row that is not five tab-separated fields."""
    out = []
    for n, line in enumerate(text.split("\n"), 1):
        if not line.strip() or line.startswith("#"):
            continue
        fields = line.split("\t")
        if len(fields) != 5:
            raise ValueError(f"{EXC_FILE} line {n}: {len(fields)} tab-separated fields, want 5")
        out.append(dict(zip(("module", "heading", "word", "kind", "reason"), fields)))
    return out


def check(texts, alt_rows, exceptions, pending=()) -> list[str]:
    """The guard's findings, one per problem, as "module: heading: word: what is wrong" ("-" for a word that
    cannot be told); [] when clean. The rules are listed in the task brief and the design (§5.3)."""
    texts = list(texts)
    scope = scope_rows(alt_rows)
    all_places = places(texts, scope)
    place_keys = {(p.module, p.heading, p.word) for p in all_places}
    found = []

    def say(module, heading, word, what):
        found.append(f"{module}: {heading}: {word}: {what}")

    excepted = set()
    prev = None
    for e in exceptions:
        key = (e["module"], e["heading"], e["word"])
        if prev is not None and key == prev:
            say(*key, "exception given twice")
        elif prev is not None and key < prev:
            say(*key, "exception out of order: rows are sorted by module, heading, word")
        prev = key
        if e["module"] in pending:
            say(*key, "exception in a pending module: its places are not handled yet")
            continue
        if key not in place_keys:
            say(*key, "the exception matches no place")
            continue
        excepted.add(key)
        if e["kind"] not in EXC_KINDS:
            say(*key, f"kind {e['kind']!r} is not one of {', '.join(EXC_KINDS)}")
        if not e["reason"].strip():
            say(*key, "empty reason")
        elif len(e["reason"]) > EXC_REASON_MAX:
            say(*key, f"reason longer than {EXC_REASON_MAX} characters")

    for module, text in texts:
        rows = text.split("\n")
        secs = sections(text)
        starts = [line for _, line, _ in secs]

        def sec_of(n):
            i = bisect.bisect_right(starts, n) - 1
            return starts[i] if i >= 0 else None
        mod_places = [p for p in all_places if p.module == module]
        place_at = {(sec_of(p.blocks[0]), p.word): p for p in mod_places}

        lines_of = {}
        for h, line, _ in secs:
            lines_of.setdefault(h, []).append(line)
        for h in sorted({p.heading for p in mod_places}):
            if len(lines_of[h]) > 1:
                say(module, h, "-", f"{len(lines_of[h])} sections have this heading "
                                    f"(lines {', '.join(map(str, lines_of[h]))})")

        lines = added_lines(text)
        bare = _bare(text)
        opened = {b.open: b for _, line, body in secs for b in _blocks(line + 1, body)}
        has_line = {}
        for n, heading, word, command, note in lines:
            shown = word or "-"
            if module in pending:
                say(module, heading, shown, f"line {n}: an added line in a pending module")
                continue
            if OLD_LEAD.strip("*") in rows[n - 1]:
                say(module, heading, "-", f"line {n}: old lead-in {OLD_LEAD}: the lead-in now names the word")
                continue
            if not word:
                say(module, heading, "-", f"line {n}: not {LEAD.format(word='WORD')}`COMMAND` (NOTE) on one line")
                continue
            if word not in scope:
                say(module, heading, word, f"line {n}: {word} has no works-everywhere alternative in scope")
                continue
            if note != scope[word]["note"]:
                say(module, heading, word, f"line {n}: the note is not the current note of {word}")
            if not command_matches(scope[word], command):
                say(module, heading, word, f"line {n}: `{command}` does not match the alternative "
                                           f"`{scope[word]['alternative']}`")
            sec = sec_of(n)
            p = place_at.get((sec, word))
            if p is None:
                say(module, heading, word, f"line {n}: this section runs no in-scope {word} block")
                continue
            if (sec, word) in has_line:
                say(module, heading, word, f"line {n}: a second line for {word} in this section "
                                           f"(the first is on line {has_line[sec, word]})")
                continue
            has_line[sec, word] = n
            # rule 5, with insert_after's own walk over the module without its added lines: the line (with the
            # added lines next to it) must sit where the walk from one of the word's blocks ends
            above = _prev_nonblank(bare, n)
            walks = [(opened[o].close, *_placement(bare, opened[o].close)) for o in p.blocks]
            if not any(end == above for _, end, _ in walks):
                inside = [end for close, end, stop in walks if close <= above < stop]
                if inside:
                    say(module, heading, word, f"line {n}: the block's output, its explanation or a label for "
                                               f"the next fence goes on below; the line goes after line {inside[0]}")
                else:
                    say(module, heading, word, f"line {n}: not after a block of this section that runs {word} "
                                               f"and its explanation (blocks at lines "
                                               f"{', '.join(map(str, p.blocks))})")

        if module in pending:
            continue
        for p in mod_places:
            n = has_line.get((sec_of(p.blocks[0]), p.word))
            exc = (p.module, p.heading, p.word) in excepted
            if n is None and not exc:
                say(module, p.heading, p.word, f"no line and no exception (add the line after line {p.after})")
            elif n is not None and exc:
                say(module, p.heading, p.word, f"both a line (line {n}) and an exception")
    return found


def same_code(old_text: str, new_text: str) -> bool:
    """True when every fenced block, fence lines included, is unchanged and in the same order."""
    return _fenced(old_text) == _fenced(new_text)


def _fenced(md_text: str) -> list[tuple]:
    """Every fenced block as a tuple of its lines, both fences included (fences tracked as h2_sections does)."""
    out, cur, fence = [], None, None
    for line in md_text.split("\n"):
        st = line.lstrip()
        if fence is None and st.startswith(("```", "~~~")):
            fence, cur = st[:3], [line]
        elif fence:
            cur.append(line)
            if st.startswith(fence):
                out.append(tuple(cur))
                fence = None
    if fence:
        out.append(tuple(cur))
    return out


# --------------------------------------------------------------------------- command line
def _read(here: str, name: str) -> str:
    with open(os.path.join(here, name), encoding="utf-8") as fh:
        return fh.read()


def _prose_lines(rows: list[str], start: int, end: int, word: str) -> list[int]:
    """Line numbers in start..end, outside fences and added lines, where `word` appears as a word."""
    pat = re.compile(rf"(?<![\w-]){re.escape(word)}(?![\w-])")
    return [start + i for i, (_, line, outside, _) in enumerate(_walk("\n".join(rows[start - 1:end])))
            if outside and not _is_candidate(line) and pat.search(line)]


def table(texts, alt_rows, exceptions, pending=()) -> list[list[str]]:
    """One row per place: module, heading, word, blocks, after, state, prose lines, suggested line."""
    texts = list(texts)
    scope = scope_rows(alt_rows)
    kinds = {(e["module"], e["heading"], e["word"]): e["kind"] for e in exceptions}
    out = []
    for module, text in texts:
        mod_places = places([(module, text)], scope)
        if not mod_places:
            continue
        rows = text.split("\n")
        starts = [line for _, line, _ in sections(text)]
        ends = [s - 1 for s in starts[1:]] + [len(rows)]

        def span(n):
            i = bisect.bisect_right(starts, n) - 1
            return (starts[i], ends[i]) if i >= 0 else (0, 0)
        have = {(span(n), word) for n, _, word, _, _ in added_lines(text)}
        for p in mod_places:
            sec = span(p.blocks[0])
            if (sec, p.word) in have:
                state = "line"
            elif (module, p.heading, p.word) in kinds:
                state = "exception:" + kinds[module, p.heading, p.word]
            else:
                state = "pending" if module in pending else "todo"
            prose = _prose_lines(rows, sec[0] + 1, sec[1], p.word)
            out.append([module, p.heading, p.word, ",".join(map(str, p.blocks)), str(p.after), state,
                        ",".join(map(str, prose)) or "-", render_line(scope[p.word])])
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Find and guard the works-everywhere lines in the modules (part 4).")
    ap.add_argument("--module", action="append", default=[], metavar="FILE", help="only this module (repeatable)")
    ap.add_argument("--todo", action="store_true", help="only places with neither a line nor an exception")
    ap.add_argument("--check", action="store_true", help="print the guard's findings; exit 1 when there are any")
    ap.add_argument("--same-code", metavar="REV", help="list the modules whose fenced blocks differ from REV")
    args = ap.parse_args(argv)

    texts = list(cd.handbook_texts(HERE))
    names = [f for f, _ in texts]
    unknown = [m for m in args.module if m not in names]
    if unknown:
        print(f"not a handbook module: {', '.join(unknown)}", file=sys.stderr)
        return 2
    if args.same_code:
        differ = []
        for name, new in texts:
            if args.module and name not in args.module:
                continue
            got = subprocess.run(["git", "show", f"{args.same_code}:{name}"], cwd=HERE, capture_output=True)
            if got.returncode != 0:
                differ.append(f"{name}: not in {args.same_code}")
            elif not same_code(got.stdout.decode("utf-8-sig"), new):
                differ.append(name)
        print("\n".join(differ) if differ else "", end="\n" if differ else "")
        return 1 if differ else 0

    alt_rows = P.parse_alt(_read(HERE, ALT_FILE), P.parse_tsv(_read(HERE, TSV_FILE))[1])
    exceptions = parse_exceptions(_read(HERE, EXC_FILE))
    if args.check:
        found = check(texts, alt_rows, exceptions, PENDING)
        for f in found:
            print(f)
        return 1 if found else 0
    for row in table(texts, alt_rows, exceptions, PENDING):
        if args.module and row[0] not in args.module:
            continue
        if args.todo and row[5] not in ("todo", "pending"):
            continue
        print("\t".join(row))
    return 0


if __name__ == "__main__":
    sys.exit(main())
