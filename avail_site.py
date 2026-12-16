"""Command availability on the site: where each handbook command is there on a fresh install of each probed
Linux system, worded for the Command Decoder cards, the decode boxes and the key-command badges.

Everything shown comes from committed files, read at build time; nothing is written from memory:

    availability.tsv            the systems (order, labels, install commands) and every cell
    labs/vm/systems.json        each system's extra repository: its enable command (and its id, which
                                probelib.parse_overrides needs to check an extra: override row)
    availability_overrides.tsv  only the reason of each clash: row, printed verbatim (control characters removed)
    availability_alt.tsv        part 3: a works-everywhere alternative (or "-" and why there is none) per word
    availability_alt_proof.tsv  part 3: whether each alternative ran on each system; only proven ones are shown
    availability_tips.tsv       the full command per system for the words with no alternative ("-" rows)
    availability_tips_proof.tsv whether each of those ran on the systems it lists; only proven ones are shown

No system is named here: systems, their order and their labels come from the TSV header. A card's names are
the first word of each of its Match keys (main spec 5); cards of probelib.EXCLUDED_FAMILIES get nothing.

    kind(row)          "fine", "install" (install first), "differ" (not on every system), "note" or "none"
    sentence(name, ..) the exceptions-only text of one name's row (plain text, not HTML)
    line(names, data)  "a, b: " + sentence, for names with identical rows
    card_lines(card)   a card's lines, or ["On every system checked ✓"], or []
    command_badge(..)  (kind, wrapper) for one roadmap key command: "i", "n" or ""
    alternatives(..)   part 3: {name: [alternative, note]} for the rows proven on every system, plus "-" rows
    alt_parts(entry)   part 3: the wording of one alternative's line, "Works everywhere: ..." or "No single ..."
    tips(here, data)   {name: [[system indexes], command, label]} for the proven tips of availability_tips.tsv
    tip_parts(..)      every line drawn under a name's line: its alternative's line, or for a "-" word its tips
                       and install rows (or the note line and install rows, or the note line alone)
    payload(here)      the compact object shipped to the page (data_json: the same, as script-safe JSON)
    data_script(here)  that JSON in <script type="application/json" id="avail-data">, once per build
    AVAIL_CSS, AVAIL_SCRIPT  the page side: build_site puts the data and the script after DECODER_SCRIPT. The
                       script draws each Decoder card's lines (after its .cmd-meta, else its heading), the
                       "Show all N systems" table, and each decode box's count; every element it adds carries
                       no-index. It exposes window.__avail (data, draw, lines, rows, ..., popover): popover(name,
                       button) is the key-command badge's box for a name with no card (keycmd_site, build_site).
                       Under each word's line, on the card and in the popover, it places that word's alternative
                       line, or for a "-" word the lines of tip_parts(). avail_script(alt=False) /
                       avail_css(alt=False) are the same without part 3 (the budget test measures what part 3
                       adds).

Unit-tested in tests/test_avail.py. Design: docs/superpowers/specs/2026-11-27-availability-site-design.md.
"""
import functools
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if os.path.join(HERE, "labs", "vm") not in sys.path:
    sys.path.insert(0, os.path.join(HERE, "labs", "vm"))
import command_decoder as cd  # noqa: E402
import probelib as P  # noqa: E402
from page_slim import minify_css, minify_script  # noqa: E402

TSV_FILE = "availability.tsv"
SYSTEMS_FILE = os.path.join("labs", "vm", "systems.json")
OVERRIDES_FILE = "availability_overrides.tsv"
ALT_FILE = "availability_alt.tsv"
PROOF_FILE = "availability_alt_proof.tsv"
TIPS_PROOF_FILE = "availability_tips_proof.tsv"   # its tips file is probelib.TIPS_FILE
TIPS_HEAD = "No single command works everywhere. On these systems:"
TIPS_OR_INSTALL = "Or install it:"              # the install rows after the tips
TIPS_INSTALL = "Install it:"                    # the install rows under the note line (no tips)
ENABLE_LABEL = "on the fresh cloud image:"      # in front of an extra repository's enable command
ALT_YES = "Works everywhere: "                  # then the alternative as code, then " (note)"
ALT_NO = "No single command works everywhere: "   # then the note
AVAIL_JSON_MAX = 81_920
ALL_FINE = "On every system checked ✓"
SEP = " · "
CLASH_GET = "Get the intended tool: "     # the page script splits a clash sentence on this and SEP
PRESENT = ("y", "root", "bb", "sh", "bash")     # the name is there in some form (never a clash: cell)
FINE = ("y", "sh")                               # what needs no word at all
BADGE = {"install": "i", "differ": "n"}


def _actionable(cell):
    """A cell the reader can act on: install a package, add a repository, go to the vendor, or learn that
    nothing is packaged or that another program answers to the name. "other" never is."""
    return cell in ("vendor", "-") or cell.startswith(("pkg:", "extra:", P.CLASH))


def kind(row):
    """One name's row {system id: status} -> "fine" (every probed cell y or sh), "install" (no cell present,
    one actionable), "differ" (one present, one actionable), "note" (exceptions, none actionable: root, bb,
    bash, other) or "none" (no row, or every cell "?")."""
    cells = [c for c in (row or {}).values() if c != "?"]
    if not cells:
        return "none"
    if all(c in FINE for c in cells):
        return "fine"
    present = any(c in PRESENT for c in cells)
    if any(_actionable(c) for c in cells):
        return "differ" if present else "install"
    return "note"


def short_labels(labels):
    """The first word of each label; a label whose first word another label shares stays whole."""
    first = [(lb.split() or [lb])[0] for lb in labels]
    return [f if first.count(f) == 1 else lb for f, lb in zip(first, labels)]


def _read(here, name):
    with open(os.path.join(here, name), encoding="utf-8-sig") as f:
        return f.read()


def clean(s):
    """Text from a data file, safe to print as one line: probelib's control-character rule."""
    return P.CONTROL.sub("", s)


def load(here):
    """{"systems": [{"id", "short", "label", "install", "enable"}], "table": {name: {id: status}},
    "clash": {(name, id): reason}}. A clash reason is kept only where the TSV cell holds that clash: status."""
    systems, table = P.parse_tsv(_read(here, TSV_FILE))
    extra = {s["id"]: s.get("extra_repo") or {} for s in json.loads(_read(here, SYSTEMS_FILE))["systems"]}
    overrides = P.parse_overrides(_read(here, OVERRIDES_FILE), {i: e.get("id") for i, e in extra.items()})
    clash = {(o["name"], o["system"]): clean(o["reason"]) for o in overrides
             if o["status"].startswith(P.CLASH) and table.get(o["name"], {}).get(o["system"]) == o["status"]}
    for o in overrides:     # the page's clashPart() finds a clash part by these words: a reason must not hold them
        bad = o["status"].startswith(P.CLASH) and next((t for t in (CLASH_GET, SEP) if t in clean(o["reason"])), None)
        if bad:
            raise ValueError(f"clash reason for {o['name']} on {o['system']} holds {bad!r}, which the page "
                             "uses to split the sentence")
    shorts = short_labels([s["label"] for s in systems])
    return {"systems": [{"id": s["id"], "short": sh, "label": s["label"], "install": s["install"],
                         "enable": extra.get(s["id"], {}).get("enable") or ""} for s, sh in zip(systems, shorts)],
            "table": table, "clash": clash}


def _how(how):
    """The HOW of a clash:HOW cell in words: how to get the handbook's tool."""
    if how == "vendor":
        return "from its vendor's repository"
    if how == "-":
        return "not packaged"
    if how.startswith("pkg:"):
        return f"install {how[4:]}"
    _, repo, pkg = how.split(":", 2)
    return f"install {pkg} from {repo}"


# status -> how a group of systems S with that status is worded (main spec 5, design 5.1)
def _wording(cell):
    if cell == "root":
        return lambda s: f"As root only on {s} (not on a normal user's PATH)"
    if cell == "bb":
        return lambda s: f"{s}: BusyBox version (fewer options)"
    if cell == "bash":
        return lambda s: f"{s}: bash builtin, this system's shell is not bash"
    if cell == "vendor":
        return lambda s: f"{s}: from its vendor's repository"
    if cell == "other":
        return lambda s: f"{s}: another family's tool"
    if cell == "-":
        return lambda s: f"{s} (not packaged)"
    if cell.startswith("pkg:"):
        return lambda s: f"Not installed on {s} (install {cell[4:]})"
    if cell.startswith("extra:"):
        _, repo, pkg = cell.split(":", 2)
        return lambda s: f"Not installed on {s} (install {pkg} from {repo})"
    return None                                  # y, sh, ?: nothing to say


def _clash_sentence(short, name, cell, reason):
    out = f'{short}: a different program answers to "{name}".'
    if reason:
        out += " " + reason + ("" if reason.endswith((".", "!", "?")) else ".")
    return out + " " + CLASH_GET + _how(cell[len(P.CLASH):])


def sentence(name, data):
    """The exceptions-only text of one name's row, without the names prefix: "<part> · <part>". Systems with
    the same wording share a part, in TSV order; a clash: cell is always a part of its own, naming `name` and
    carrying its reason. "" when no system is an exception (fine everywhere, or not probed, or no row)."""
    row = data["table"].get(name) or {}
    groups = []                                      # [key, [short labels], wording]
    for s in data["systems"]:
        cell = row.get(s["id"], "?")
        if cell.startswith(P.CLASH):
            reason = data["clash"].get((name, s["id"]), "")
            groups.append([None, [], lambda _, sh=s["short"], c=cell, r=reason: _clash_sentence(sh, name, c, r)])
            continue
        word = _wording(cell)
        if word is None:
            continue
        for g in groups:
            if g[0] == cell:
                g[1].append(s["short"])
                break
        else:
            groups.append([cell, [s["short"]], word])
    return SEP.join(w(", ".join(shorts)) for _, shorts, w in groups)


def line(names, data):
    """The line for `names`, which share one row: "a, b: " + sentence(); "" when there is nothing to say."""
    text = sentence(names[0], data)
    return ", ".join(names) + ": " + text if text else ""


def card_names(card):
    """The first word of each Match key, unique, in key order (keys are stored lower-cased)."""
    out = []
    for k in card["keys"]:
        w = k.split()[0] if k.split() else ""
        if w and w not in out:
            out.append(w)
    return out


def _linux_names(card):
    """The names of a card that gets availability lines: none for the excluded families' cards."""
    return [] if card["file"] in P.EXCLUDED_FAMILIES else card_names(card)


def card_lines(card, data):
    """A card's lines: one per group of names with identical rows that are not fine everywhere (a name with a
    clash: cell is always alone); ["On every system checked ✓"] when every name is fine; [] when the card is
    excluded, or has no probed name, or mixes fine and unprobed names only."""
    names = _linux_names(card)
    table = data["table"]
    kinds = {n: kind(table.get(n)) for n in names}
    if not names or all(k == "none" for k in kinds.values()):
        return []
    if all(k == "fine" for k in kinds.values()):
        return [ALL_FINE]
    groups = []                                      # [row, [names]]
    for n in names:
        if kinds[n] in ("fine", "none"):
            continue
        row = table[n]
        alone = any(c.startswith(P.CLASH) for c in row.values())
        for g in groups:
            if not alone and g[0] == row and not any(c.startswith(P.CLASH) for c in g[0].values()):
                g[1].append(n)
                break
        else:
            groups.append([row, [n]])
    return [line(ns, data) for _, ns in groups]


def card_kind(card, data):
    """"differ" if any of the card's names is, else "install" if any is, else ""."""
    kinds = {kind(data["table"].get(n)) for n in _linux_names(card)}
    return "differ" if "differ" in kinds else "install" if "install" in kinds else ""


def effective_word(cmd, index, sub_tools):
    """The command word of a key command that decides its badge: the word whose card keycmd_site puts first
    (the one its Decode link opens), else the first command word segments() finds; "" when there is none.
    Wrappers are already stripped (command_decoder.command_words)."""
    import keycmd_site                               # imported here: keycmd_site imports this module at its top
    segs = list(cd.segments(cmd))
    if not segs:
        return ""
    cards = keycmd_site.command_cards(cmd, index, sub_tools)
    if cards:
        for ws in segs:
            c = next((index[k] for k in cd.candidate_keys(ws, sub_tools) if k in index), None)
            if c is not None and c["id"] == cards[0]["id"]:
                return cd.normalize_head(ws[0])
    return cd.normalize_head(segs[0][0])


def command_badge(cmd, index, sub_tools, data):
    """(kind, wrapper) for one key command: kind "i" (install first), "n" (not on every system) or "". The
    effective word decides only when its kind is install or differ. When it is fine, note or none, the
    wrappers it uses decide (sudo, timeout, ...: probelib.wrappers_used), "n" over "i", and `wrapper` names
    the one that decided ("sudo du -xah": du is a note, sudo is differ, so ("n", "sudo"))."""
    table = data["table"]
    own = BADGE.get(kind(table.get(effective_word(cmd, index, sub_tools))), "")
    if own:
        return own, ""
    best = ("", "")
    for w in P.wrappers_used(cmd):
        k = BADGE.get(kind(table.get(w)), "")
        if k == "n":
            return k, w
        if k and not best[0]:
            best = (k, w)
    return best


def _key_commands(here):
    with open(os.path.join(here, "roadmap.json"), encoding="utf-8-sig") as f:
        roadmap = json.load(f)
    return [str(c) for n in roadmap.get("nodes") or [] for c in n.get("commands") or []]


def alternatives(here, data):
    """{name: [alternative, note]} from availability_alt.tsv (validated by probelib.parse_alt, so a broken row
    fails the build naming its line): a "-" row always, as ["-", note]; an alternative only when
    availability_alt_proof.tsv has its row, proves every system of availability.tsv, says ok for every system
    it lists, and ran exactly substitute(alternative, values). The alternative is kept as written (placeholders
    in capitals), never the substituted command. No availability_alt.tsv: {}; no proof file: "-" rows only."""
    if not os.path.exists(os.path.join(here, ALT_FILE)):
        return {}
    rows = P.parse_alt(_read(here, ALT_FILE), data["table"])
    proven, proof = set(), {}
    if os.path.exists(os.path.join(here, PROOF_FILE)):
        systems, proof = P.parse_proof(_read(here, PROOF_FILE))
        proven = {s["id"] for s in systems}
    ids = {s["id"] for s in data["systems"]}
    out = {}
    for r in rows:
        name, alt = r["name"], r["alternative"]
        if alt == "-":
            out[name] = ["-", r["note"]]
            continue
        p = proof.get(name)
        if (p and ids and ids <= proven and all(st == "ok" for st in p["status"].values())
                and p["command"] == P.substitute(alt, r["values"])):
            out[name] = [alt, r["note"]]
    return out


def alt_parts(entry):
    """One alternative's line, [alternative, note] -> [[kind, text], ...] with kind "t" text or "c" code:
    "Works everywhere: " + <code>alternative</code> + " (note)", or for "-" "No single command works
    everywhere: " + note. The page script builds the same parts (tests/test_avail.py runs it in node)."""
    alt, note = entry
    if alt == "-":
        return [["t", ALT_NO + note]]
    return [["t", ALT_YES], ["c", alt], ["t", f" ({note})"]]


def alt_text(entry):
    """alt_parts(entry) as plain text."""
    return "".join(t for _, t in alt_parts(entry))


def tips(here, data):
    """{name: [[[system index, ...], command, label], ...]} from availability_tips.tsv (validated by
    probelib.parse_tips whenever the file exists, so a broken row fails the build naming its line): the tips
    whose row in availability_tips_proof.tsv ran exactly their current check (values substituted) and says ok
    on every system they list, in file order. System indexes point into data["systems"] (payload "s"), in
    system order. The command is kept as written (placeholders in capitals). No tips file, no
    availability_alt.tsv or no proof file: {}."""
    if not all(os.path.exists(os.path.join(here, f)) for f in (P.TIPS_FILE, ALT_FILE)):
        return {}
    ids = [s["id"] for s in data["systems"]]
    rows = P.parse_tips(_read(here, P.TIPS_FILE), data["table"], P.parse_alt(_read(here, ALT_FILE), data["table"]), ids)
    if not os.path.exists(os.path.join(here, TIPS_PROOF_FILE)):
        return {}
    _, proof = P.parse_proof(_read(here, TIPS_PROOF_FILE), file=TIPS_PROOF_FILE)
    out = {}
    for t in rows:
        p = proof.get(t["id"])
        if p and p["command"] == t["check"] and all(p["status"].get(i) == "ok" for i in t["systems"]):
            out.setdefault(t["name"], []).append([sorted(ids.index(i) for i in t["systems"]), t["command"], t["label"]])
    return out


def _inst(install, pkg):
    """A system's install command for one package, as the page script's inst()."""
    return install.replace("{pkg}", pkg) if "{pkg}" in install else install + " " + pkg


def install_parts(system, cell):
    """The parts of a pkg: or extra: cell on `system` (a load() system), as the "Show all" table draws them:
    the install command; for extra:, first ENABLE_LABEL, the enable command and "then" when the system has an
    enable command, else the install command and "from <repository>"."""
    if cell.startswith("pkg:"):
        return [["c", _inst(system["install"], cell[4:])]]
    _, repo, pkg = cell.split(":", 2)
    if system["enable"]:
        return [["e", ENABLE_LABEL], ["c", system["enable"]], ["t", "then"], ["c", _inst(system["install"], pkg)]]
    return [["c", _inst(system["install"], pkg)], ["t", "from " + repo]]


def tip_parts(name, data, tips, alts):
    """Every line the page draws under `name`'s line: a list of lines, each a list of [kind, text] parts (kind
    "t" text, "c" code, "e" the label in front of an enable command). `tips` is tips() (payload "t"), `alts`
    alternatives() (payload "a"); `data` is load().
      - no entry in `alts`: [] (nothing drawn)
      - a works-everywhere alternative: [alt_parts(entry)], its one line
      - a "-" word: with tips, [[TIPS_HEAD]] then one row per tip, [<systems' short labels joined ", "> + ":",
        command as code, label]; without, the note line alt_parts(entry). Then, when the word's row has pkg: or
        extra: cells, [[TIPS_OR_INSTALL]] (after tips) or [[TIPS_INSTALL]] (after the note) and one row per such
        system in system order, [<short> + ":"] + install_parts().
    How the page draws them (tests/test_avail.py TipsPage reads them back from the drawn elements): each line is
    a no-index <p>, "c" a <code>, "e" a <span class="av-e">, "t" a text node. The first line and every later
    line of one part (a header) are .av-alt, their parts written one after another (an alternative's parts
    carry their own spaces); every later line of several parts is a row, .av-tip, its parts written with one
    space between them. When the word's line names several words, the first line of each is headed by
    <b>name:</b> and a space."""
    entry = alts.get(name)
    if not entry:
        return []
    if entry[0] != "-":
        return [alt_parts(entry)]
    systems, row = data["systems"], data["table"].get(name) or {}
    rows = [[["t", ", ".join(systems[i]["short"] for i in t[0]) + ":"], ["c", t[1]], ["t", t[2]]]
            for t in tips.get(name, [])]
    inst = [[["t", s["short"] + ":"]] + install_parts(s, row[s["id"]]) for s in systems
            if row.get(s["id"], "?").startswith(("pkg:", "extra:"))]
    out = [[["t", TIPS_HEAD]]] + rows if rows else [alt_parts(entry)]
    if inst:
        out += [[["t", TIPS_OR_INSTALL if rows else TIPS_INSTALL]]] + inst
    return out


def payload(here):
    """The object shipped to the page, one copy of the data, rows deduplicated:
    {"s": [[short, label, install, enable], ...],      systems in TSV order
     "r": [["code code ...", sentence, kind], ...],     one entry per unique row: the status per system, space-
                                                        joined in system order; sentence() without the names
                                                        prefix ("" when nothing is an exception; a clash row's
                                                        sentence names its name and carries its reason); the
                                                        row's badge kind "i", "n" or ""
     "n": {name: index into r},                         every card name, and every key command's effective
                                                        word and wrappers
     "m": {card id without "cmd-": "name name ..."},   a card's names, space-joined, left out when they are
                                                        exactly the card's id
     "x": [card id without "cmd-", ...],                cards that get nothing although their id is in "n"
                                                        (normally empty)
     "a": {name: [alternative, note]},                  part 3, alternatives() for the names in "n": the page
                                                        puts alt_parts() under the line of each name that has
                                                        one ("-" as the alternative: no single command)
     "t": {name: [[[system index, ...], command, label], ...]}}
                                                        tips() for the names in "n": the proven per-system
                                                        commands of the "-" words, system indexes into "s"
    How the page draws a card (tests/test_avail.py pins this to card_lines() and card_kind() for every card):
    the card's names are m[id] split on spaces, or [id] when the id has no "m" entry; a card in "x" gets
    nothing. Group the names by row index IN ORDER OF FIRST APPEARANCE among the names (keep the groups in an
    array or a Map, never in an object keyed by row index: numeric keys iterate in ascending order), and write
    "p, q: " + sentence for each group with a sentence. When no group has a sentence, write "On every system
    checked ✓" only if every name has a row with a probed cell (not "?"), else nothing. The card's kind is "n"
    if any of its names' rows is "n", else "i" if any is "i", else none. Under a line, each of its names with
    an "a" entry gets its alternative's line, headed by the name when the line has several names; the all-fine
    line gets none. For a "-" word, the lines under it are tip_parts() (its tips and install rows), drawn as its
    docstring says."""
    data = load(here)
    table = data["table"]
    ids = [s["id"] for s in data["systems"]]
    _, cards = cd.load_cards(here)
    index, sub_tools = cd.key_index(cards)
    names = []
    for c in cards:
        names += _linux_names(c)
    for cmd in _key_commands(here):
        names.append(effective_word(cmd, index, sub_tools))
        names += P.wrappers_used(cmd)
    rows, at, nmap = [], {}, {}
    for n in sorted(set(names)):
        if n not in table:
            continue
        entry = [" ".join(table[n][i] for i in ids), sentence(n, data), BADGE.get(kind(table[n]), "")]
        key = tuple(entry)
        if key not in at:
            at[key] = len(rows)
            rows.append(entry)
        nmap[n] = at[key]
    cmap, skip = {}, []
    for c in cards:
        cid = c["id"][len("cmd-"):]
        ns = _linux_names(c)
        if card_lines(c, data) or card_kind(c, data):
            if ns != [cid]:
                cmap[cid] = " ".join(ns)
        elif cid in nmap and ns != [cid]:          # the page's fallback [cid] would draw a line it must not
            skip.append(cid)
    alts = alternatives(here, data)
    tps = tips(here, data)
    return {"s": [[s["short"], s["label"], s["install"], s["enable"]] for s in data["systems"]],
            "r": rows, "n": nmap, "m": cmap, "x": skip, "a": {n: alts[n] for n in sorted(alts) if n in nmap},
            "t": {n: tps[n] for n in sorted(tps) if n in nmap}}


def data_json(here):
    """payload(here) as compact JSON, safe inside <script type="application/json">: every "<" is written
    "\\u003c", so no reason can close the element or open a comment."""
    return json.dumps(payload(here), separators=(",", ":"), ensure_ascii=False).replace("<", "\\u003c")


@functools.lru_cache(maxsize=None)
def data_script(here):
    """The data element the page script reads once: <script type="application/json" id="avail-data">. Built
    once per build (index.html and artifact.html share it). build_site fills its placeholders after this text
    is in the page, so a placeholder-shaped string in the data is refused rather than silently replaced."""
    js = data_json(here)
    if re.search(r"__[A-Z_]+__", js):
        raise ValueError("availability data holds a page-template placeholder: " + re.search(r"__[A-Z_]+__", js)[0])
    return f'<script type="application/json" id="avail-data">{js}</script>'


# Small dim lines like .cmd-used, a compact table; theme tokens only (light and dark).
_CSS = """
.cmd-avail { font-size:12.8px; color:var(--fg-dim); margin:-4px 0 10px; padding:2px 0 2px 10px; border-left:2px solid var(--border); }
.cmd-avail .av-line { margin:0 0 2px; line-height:1.5; }
.cmd-avail .av-line b { color:var(--fg); font-weight:600; }
.cmd-avail .av-all { margin:2px 0 0; }
#main .cmd-avail .av-all > summary { cursor:pointer; color:var(--accent); font-weight:500; display:inline-block; }
#main .cmd-avail .av-all > summary::before { display:none; }
.cmd-avail .av-name { margin:8px 0 3px; }
.cmd-card .cmd-avail .av-t { font-size:12.5px; border-collapse:collapse; margin:0 0 6px; width:100%; }
.cmd-avail .av-t th, .cmd-avail .av-t td { text-align:left; vertical-align:top; padding:3px 8px; border:1px solid var(--border); color:var(--fg); }
.cmd-avail .av-t th { background:var(--bg3); font-weight:600; width:28%; }
.cmd-avail .av-t td { background:var(--bg2); }
.cmd-avail .av-t code { white-space:normal; overflow-wrap:anywhere; }
.cmd-avail .av-e { color:var(--fg-dim); font-style:italic; }
.cmd-sec .av-sum { color:var(--fg-dim); font-weight:500; }
.av-b { font:inherit; font-size:11px; font-weight:600; line-height:17px; margin:0 6px 0 0; padding:0 7px; border-radius:999px; white-space:nowrap; vertical-align:1px; cursor:pointer; border:1px dashed var(--border); background:var(--bg3); color:var(--fg-dim); }
.av-n { color:var(--accent); border-color:color-mix(in srgb, var(--accent) 50%, transparent); }
.av-b:hover { border-style:solid; }
.av-b:focus-visible, .av-x:focus-visible { outline:2px solid var(--accent); outline-offset:1px; }
.cmd-avail.av-pop { position:fixed; z-index:120; margin:0; width:max-content; max-width:min(440px, calc(100vw - 16px)); max-height:calc(100vh - 16px); overflow:auto; box-sizing:border-box; padding:8px 30px 6px 12px; background:var(--bg2); border:1px solid var(--border); border-radius:8px; box-shadow:0 6px 20px color-mix(in srgb, var(--fg) 22%, transparent); text-align:left; white-space:normal; }
.av-pop:focus { outline:none; }
.av-pop .av-name { display:none; }
.av-pop .av-t { font-size:12.5px; border-collapse:collapse; margin:6px 0 4px; width:100%; }
.av-x { position:absolute; top:4px; right:4px; font:inherit; font-size:15px; line-height:1; padding:2px 6px; border:0; border-radius:4px; background:none; color:var(--fg-dim); cursor:pointer; }
"""
# part 3: the alternative's line, indented under the word's line
_ALT_CSS = """
.cmd-avail .av-alt { margin:0 0 4px 10px; line-height:1.5; }
.cmd-avail .av-alt b { color:var(--fg); font-weight:600; }
.cmd-avail .av-alt code { white-space:normal; overflow-wrap:anywhere; }
.cmd-avail .av-tip { margin:0 0 3px 22px; padding-left:12px; text-indent:-12px; line-height:1.5; }
.cmd-avail .av-tip code { white-space:normal; overflow-wrap:anywhere; color:var(--fg); }
"""


def avail_css(alt=True):
    """The availability CSS; alt=False leaves out part 3's rules."""
    return minify_css(_CSS + (_ALT_CSS if alt else ""))


AVAIL_CSS = avail_css()

# The page script. It draws from the data element only, with textContent; it follows payload()'s docstring
# (tests/test_avail.py rebuild_lines / rebuild_kind pin the same algorithm, and its PageScript tests run this
# script in node against card_lines() and card_kind() for every card).
_SCRIPT = r"""<script>
/* Command availability (avail_site.py): each Decoder card's lines and its "Show all N systems" table, and the
   count on each decode box, drawn from the shipped data. None of this text is in the page source, and every
   element drawn carries no-index, so the search never sees it. */
(() => {
  const W = window, doc = document, src = doc.getElementById("avail-data");
  let D = null;
  try { D = src && JSON.parse(src.textContent); } catch (e) { D = null; }
  if (!D) return;
  const N = new Map(Object.entries(D.n)), M = new Map(Object.entries(D.m)), X = new Set(D.x);
  /*@alt-def@*/
  const ALL = "On every system checked ✓", SEP = " · ";
  const WORD = new Map([["y", "yes"], ["root", "yes, as root only"], ["bb", "BusyBox version"], ["sh", "shell builtin"],
    ["bash", "bash builtin (this system's shell is not bash)"], ["vendor", "from its vendor's repository"],
    ["other", "another family's tool"], ["-", "not packaged"]]);
  const row = n => (N.has(n) ? D.r[N.get(n)] : null);
  /* a card's names: none for a card in x, m[id] split on spaces, else [id] */
  const names = id => (X.has(id) ? [] : M.has(id) ? M.get(id).split(" ") : [id]);
  /* [[names prefix, sentence], ...]: group by row in order of first appearance; prefix "" on the all-fine line */
  function lines(ns) {
    const groups = [];
    let probed = 0;
    for (const n of ns) {
      const r = row(n);
      if (!r) continue;
      if (r[0].split(" ").some(c => c !== "?")) probed++;
      if (!r[1]) continue;
      const i = N.get(n), g = groups.find(x => x[0] === i);
      if (g) g[1].push(n); else groups.push([i, [n]]);
    }
    if (!probed) return [];
    if (!groups.length) return probed === ns.length ? [["", ALL]] : [];
    return groups.map(g => [g[1].join(", ") + ":", D.r[g[0]][1]/*@alt-names@*/]);
  }
  /* "n" (not on every system) if any name's row is n, else "i" (install first) if any is, else "" */
  function kind(ns) {
    let k = "";
    for (const n of ns) {
      const r = row(n);
      if (r && r[2] === "n") return "n";
      if (r && r[2] === "i") k = "i";
    }
    return k;
  }
  const inst = (s, p) => (s[2].includes("{pkg}") ? s[2].split("{pkg}").join(p) : s[2] + " " + p);
  /* a pkg: or extra: cell's parts on system s (avail_site.install_parts): the install command, after the
     enable command when the system has one for its extra repository */
  function get(s, c) {
    if (c.startsWith("pkg:")) return [["c", inst(s, c.slice(4))]];
    const rest = c.slice(6), k = rest.indexOf(":"), pkg = rest.slice(k + 1);
    return s[3] ? [["e", "on the fresh cloud image:"], ["c", s[3]], ["t", "then"], ["c", inst(s, pkg)]]
      : [["c", inst(s, pkg)], ["t", "from " + rest.slice(0, k)]];
  }
  /* a clash row's own part of the sentence for the system with this short label */
  function clashPart(sentence, short) {
    const head = short + ": a different program answers to ";
    for (let at = sentence.indexOf(head); at >= 0; at = sentence.indexOf(head, at + 1)) {
      if (at && sentence.slice(at - SEP.length, at) !== SEP) continue;
      const get = sentence.indexOf("Get the intended tool: ", at), end = get < 0 ? -1 : sentence.indexOf(SEP, get);
      return end < 0 ? sentence.slice(at) : sentence.slice(at, end);
    }
    return "";
  }
  /* one name's expanded table: [[full label, [[kind, text], ...]], ...] in system order, "?" left out;
     kind "t" text, "c" a command, "e" the label in front of an enable command */
  function rows(n) {
    const r = row(n), out = [];
    if (!r) return out;
    const codes = r[0].split(" ");
    D.s.forEach((s, i) => {
      const c = codes[i] || "?";
      let parts;
      if (c === "?") return;
      if (WORD.has(c)) parts = [["t", WORD.get(c)]];
      else if (c.startsWith("pkg:") || c.startsWith("extra:")) parts = get(s, c);
      else if (c.startsWith("clash:")) {
        const part = clashPart(r[1], s[0]);             /* the row header names the system: drop "<short>: " */
        parts = [["t", part ? part.slice(s[0].length + 2) : "a different program answers to \"" + n + "\""]];
      }
      else parts = [["t", c]];
      out.push([s[1], parts]);
    });
    return out;
  }
  /* the names with an exception, grouped as lines() groups them (same row, first appearance); a clash row's
     names stay alone */
  function groups(ns) {
    const out = [];
    for (const n of ns) {
      const r = row(n);
      if (!r || !r[1]) continue;
      const i = N.get(n), g = r[0].includes("clash:") ? null : out.find(x => x[0] === i);
      if (g) g[1].push(n); else out.push([i, [n]]);
    }
    return out.map(g => g[1]);
  }
  /* a decode box's suffix: its cards counted once each by card kind, "not on every system" first in rank */
  function suffix(ids) {
    const seen = new Set();
    let i = 0, n = 0;
    for (const id of ids) {
      if (!id || seen.has(id)) continue;
      seen.add(id);
      const k = kind(names(id));
      if (k === "n") n++; else if (k === "i") i++;
    }
    return (i ? SEP + i + " install first" : "") + (n ? SEP + n + " not on every system" : "");
  }
  const mk = (tag, cls, text) => {
    const e = doc.createElement(tag);
    e.className = cls ? "no-index " + cls : "no-index";
    if (text != null) e.textContent = text;
    return e;
  };
  /* the lines and the closed "Show all" box for these names (or, for the popover, the lines and the open
     table), or null when there is nothing to say */
  function build(ns, pop) {
    const ls = lines(ns);
    if (!ls.length) return null;
    const box = mk("div", pop ? "cmd-avail av-pop" : "cmd-avail");
    for (const [pre, text/*@alt-gn@*/] of ls) {
      const p = mk("p", "av-line");
      if (pre) { p.appendChild(mk("b", "", pre)); p.appendChild(doc.createTextNode(" ")); }
      p.appendChild(doc.createTextNode(text));
      box.appendChild(p);
      /*@alt-draw@*/
    }
    const ex = ns.filter(n => { const r = row(n); return r && r[1]; });
    if (pop) box.appendChild(tables(ex));
    else if (ex.length) {
      const d = mk("details", "av-all");
      d.setAttribute("data-names", ex.join(" "));
      d.appendChild(mk("summary", "", "Show all " + D.s.length + " systems ›"));
      box.appendChild(d);
    }
    return box;
  }
  /* the all-systems tables for these names: one block per group of names that share a row, headed by them */
  function tables(ns) {
    const wrap = mk("div", "av-tables");
    for (const g of groups(ns)) {
      const rs = rows(g[0]);
      if (!rs.length) continue;
      const h = mk("p", "av-name"), t = mk("table", "av-t"), tb = mk("tbody");
      g.forEach((n, j) => { if (j) h.appendChild(doc.createTextNode(", ")); h.appendChild(mk("code", "", n)); });
      for (const [label, parts] of rs) {
        const tr = mk("tr"), th = mk("th", "", label), td = mk("td");
        th.scope = "row";
        parts.forEach(([k, text], j) => {
          if (j) td.appendChild(doc.createTextNode(" "));
          td.appendChild(k === "c" ? mk("code", "", text) : k === "e" ? mk("span", "av-e", text) : doc.createTextNode(text));
        });
        tr.appendChild(th); tr.appendChild(td); tb.appendChild(tr);
      }
      t.appendChild(tb); wrap.appendChild(h); wrap.appendChild(t);
    }
    return wrap;
  }
  /* the table inside a "Show all" box, built the first time it opens */
  function table(d) {
    if (!d.querySelector(".av-tables")) d.appendChild(tables((d.getAttribute("data-names") || "").split(" ")));
  }
  /* a Decoder card, or its copy in a decode box (no id: its "full card" link names it) */
  function draw(card) {
    if (!card || card.querySelector(":scope > .cmd-avail")) return null;
    const a = card.querySelector("a.cmd-full"), id = card.id || (a ? a.getAttribute("href") : "");
    if (!/^#?cmd-/.test(id)) return null;
    const box = build(names(id.replace(/^#?cmd-/, "")));
    if (!box) return null;
    const at = card.querySelector(":scope > .cmd-meta") || card.querySelector(":scope > h3, :scope > h4");
    if (at) at.after(box); else card.prepend(box);
    return box;
  }
  function all() {
    doc.querySelectorAll(".cmd-card[id^=\"cmd-\"], .cmd-fill > .cmd-card").forEach(draw);
    doc.querySelectorAll("details.cmd-sec[data-cmds] > summary").forEach(s => {
      if (s.querySelector(".av-sum")) return;
      const t = suffix(s.parentNode.getAttribute("data-cmds").split(" "));
      if (t) s.appendChild(mk("span", "av-sum", t));
    });
  }
  /* registered after the decoder script's listener, so a box's copies exist when this runs */
  doc.addEventListener("toggle", e => {
    const t = e.target;
    if (!t || !t.classList || !t.open) return;
    if (t.classList.contains("av-all")) table(t);
    else if (t.classList.contains("cmd-sec")) t.querySelectorAll(".cmd-fill > .cmd-card").forEach(draw);
  }, true);
  /* a card the address points at (or into) is drawn now, so a fresh load of #cmd-... does not jump later */
  try {
    const at = location.hash && doc.getElementById(decodeURIComponent(location.hash.slice(1)));
    if (at && at.closest) draw(at.closest(".cmd-card[id^=\"cmd-\"]"));
  } catch (e) { /* a malformed address: the idle pass draws it */ }
  const idle = cb => (W.requestIdleCallback ? W.requestIdleCallback(cb, { timeout: 1000 }) : setTimeout(cb, 200));
  if (doc.readyState === "loading") doc.addEventListener("DOMContentLoaded", () => idle(all)); else idle(all);
  /* popover(name, button): a key-command badge's box for a name with no card to open (a wrapper such as sudo,
     or a word the Decoder has no card for): its card line and the all-systems table. One at a time, inside the
     viewport (below the button, else above it); Escape, a click outside or a second click on the button close
     it and focus goes back to the button. Returns the box, or null when it closed or has nothing to show. */
  let pop = null;
  function shut(back) {
    const p = pop;
    if (!p) return;
    pop = null;
    /* listeners first: removing a box that holds focus fires a synchronous focusout, which must not refocus */
    for (const [t, f] of p.on) W.removeEventListener(t, f, true);
    p.box.remove();
    p.at.setAttribute("aria-expanded", "false");
    if (back) p.at.focus({ preventScroll: true });
  }
  function popover(n, at) {
    const again = pop && pop.at === at;
    shut(again);
    const box = !again && at && row(n) && build([n], 1);
    if (!box) return null;
    box.setAttribute("role", "dialog");
    box.setAttribute("aria-label", "Where " + n + " is installed");
    box.tabIndex = -1;
    const x = mk("button", "av-x", "×");
    x.type = "button";
    x.setAttribute("aria-label", "Close");
    x.addEventListener("click", () => shut(1));
    box.appendChild(x);
    (at.closest("[aria-modal]") || doc.body).appendChild(box);
    const r = at.getBoundingClientRect(), w = box.offsetWidth, hh = box.offsetHeight, vw = W.innerWidth, vh = W.innerHeight;
    let top = r.bottom + 6;
    if (top + hh > vh - 8 && r.top - hh - 6 >= 8) top = r.top - hh - 6;
    box.style.left = Math.max(8, Math.min(r.left, vw - w - 8)) + "px";
    box.style.top = Math.max(8, Math.min(top, vh - hh - 8)) + "px";
    /* every handler first checks the button is still in the page: a redrawn panel leaves the box with nothing to return to */
    const live = f => e => { if (!at.isConnected) shut(0); else f(e); };
    /* Tab past × or Shift+Tab before the first control closes it with focus straight back on the button: letting the
       browser move focus first would scroll the panel (and could land on the skip link) before the button got it back */
    const on = [["keydown", e => { if (e.key === "Escape") { e.preventDefault(); e.stopPropagation(); shut(1); }
        else if (e.key === "Tab" && box.contains(e.target)) {
          const first = box.querySelectorAll("a[href],button,input,select,textarea,[tabindex]:not([tabindex=\"-1\"])")[0] || x;
          if (e.shiftKey ? e.target === first || e.target === box : e.target === x) { e.preventDefault(); shut(1); } } }],
      ["pointerdown", e => { if (!box.contains(e.target) && !at.contains(e.target)) shut(1); }],
      ["scroll", e => { if (!box.contains(e.target)) shut(0); }], ["resize", () => shut(0)],
      /* any other focus move out of the box (relatedTarget null too) closes it; focus goes back to the button once
         that move has finished, scrolling the button into view if the move scrolled it away */
      ["focusout", e => { const t = e.relatedTarget;
        if (box.contains(e.target) && !box.contains(t) && t !== at) { shut(0); setTimeout(() => { if (at.isConnected) at.focus(); }, 0); } }]]
      .map(([t, f]) => [t, live(f)]);
    for (const [t, f] of on) W.addEventListener(t, f, true);
    pop = { box, at, on };
    at.setAttribute("aria-expanded", "true");
    box.focus({ preventScroll: true });
    return box;
  }
  window.__avail = { data: D, names, lines, kind, rows, groups, suffix, build, table, draw, popover/*@alt-export@*/ };
})();
</script>"""

# part 3, spliced into _SCRIPT: the wording comes from ALT_YES / ALT_NO, as alt_parts() builds it
_ALT_JS = {
    "/*@alt-def@*/": r"""const A = new Map(Object.entries(D.a || {})), YES = """ + json.dumps(ALT_YES) + ", NO = "
                     + json.dumps(ALT_NO) + r""", T = new Map(Object.entries(D.t || {})), TH = """
                     + json.dumps(TIPS_HEAD) + ", OR = " + json.dumps(TIPS_OR_INSTALL) + ", IN = "
                     + json.dumps(TIPS_INSTALL) + r""";
  /* a word's alternative line as avail_site.alt_parts(): [[kind, text], ...], kind "t" text or "c" code; null
     when the word has none */
  function alt(n) {
    const a = A.get(n);
    return !a ? null : a[0] === "-" ? [["t", NO + a[1]]] : [["t", YES], ["c", a[0]], ["t", " (" + a[1] + ")"]];
  }
  /* every line under a word's line, as avail_site.tip_parts(): its alternative's line; for a "-" word its tips
     (or the note line), then its install rows */
  function tip(n) {
    const a = alt(n);
    if (!a || A.get(n)[0] !== "-") return a ? [a] : [];
    const r = row(n), codes = r ? r[0].split(" ") : [], ins = [];
    const ts = (T.get(n) || []).map(t => [["t", t[0].map(i => D.s[i][0]).join(", ") + ":"], ["c", t[1]], ["t", t[2]]]);
    D.s.forEach((s, i) => {
      const c = codes[i] || "?";
      if (c.startsWith("pkg:") || c.startsWith("extra:")) ins.push([["t", s[0] + ":"]].concat(get(s, c)));
    });
    const out = ts.length ? [[["t", TH]]].concat(ts) : [a];
    return ins.length ? out.concat([[["t", ts.length ? OR : IN]]], ins) : out;
  }""",
    "/*@alt-names@*/": ", g[1]",
    "/*@alt-gn@*/": ", gn",
    # under a line, each of its names' lines (tip_parts): the name first when the line has several; a later
    # line of several parts is a row, its parts one space apart
    "/*@alt-draw@*/": r"""for (const n of gn || []) {
        tip(n).forEach((parts, j) => {
          const w = j && parts.length > 1, q = mk("p", w ? "av-tip" : "av-alt");
          if (!j && gn.length > 1) { q.appendChild(mk("b", "", n + ":")); q.appendChild(doc.createTextNode(" ")); }
          parts.forEach(([k, t], i) => {
            if (w && i) q.appendChild(doc.createTextNode(" "));
            q.appendChild(k === "c" ? mk("code", "", t) : k === "e" ? mk("span", "av-e", t) : doc.createTextNode(t));
          });
          box.appendChild(q);
        });
      }""",
    "/*@alt-export@*/": ", alt, tip",
}


def avail_script(alt=True):
    """The page script; alt=False leaves out part 3 (its alternative lines)."""
    src = _SCRIPT
    for mark, code in _ALT_JS.items():
        src = src.replace(mark, code if alt else "")
    return minify_script(src)


AVAIL_SCRIPT = avail_script()


if __name__ == "__main__":
    blob = data_json(HERE).encode()
    print(f"payload: {len(blob)} bytes (at most {AVAIL_JSON_MAX})")
