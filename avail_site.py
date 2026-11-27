"""Command availability on the site: where each handbook command is there on a fresh install of each probed
Linux system, worded for the Command Decoder cards, the decode boxes and the key-command badges.

Everything shown comes from three committed files, read at build time; nothing is written from memory:

    availability.tsv            the systems (order, labels, install commands) and every cell
    labs/vm/systems.json        each system's extra repository: its enable command (and its id, which
                                probelib.parse_overrides needs to check an extra: override row)
    availability_overrides.tsv  only the reason of each clash: row, printed verbatim (control characters removed)

No system is named here: systems, their order and their labels come from the TSV header. A card's names are
the first word of each of its Match keys (main spec 5); cards of probelib.EXCLUDED_FAMILIES get nothing.

    kind(row)          "fine", "install" (install first), "differ" (not on every system), "note" or "none"
    sentence(name, ..) the exceptions-only text of one name's row (plain text, not HTML)
    line(names, data)  "a, b: " + sentence, for names with identical rows
    card_lines(card)   a card's lines, or ["On every system checked ✓"], or []
    command_badge(..)  (kind, wrapper) for one roadmap key command: "i", "n" or ""
    payload(here)      the compact object shipped to the page (data_json: the same, as script-safe JSON)

Unit-tested in tests/test_avail.py. Design: docs/superpowers/specs/2026-11-27-availability-site-design.md.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if os.path.join(HERE, "labs", "vm") not in sys.path:
    sys.path.insert(0, os.path.join(HERE, "labs", "vm"))
import command_decoder as cd  # noqa: E402
import probelib as P  # noqa: E402

TSV_FILE = "availability.tsv"
SYSTEMS_FILE = os.path.join("labs", "vm", "systems.json")
OVERRIDES_FILE = "availability_overrides.tsv"
AVAIL_JSON_MAX = 81_920
ALL_FINE = "On every system checked ✓"
SEP = " · "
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
    return out + " Get the intended tool: " + _how(cell[len(P.CLASH):])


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
    import keycmd_site                               # imported here: keycmd_site imports this module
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


def payload(here):
    """The object shipped to the page, one copy of the data, rows deduplicated:
    {"s": [[short, label, install, enable], ...],      systems in TSV order
     "r": [[status per system ..., sentence], ...],     one entry per unique row; sentence() without the names
                                                        prefix ("" for a fine row); a clash row's sentence
                                                        names its name and carries its reason
     "n": {name: index into r},                         every card name and every wrapper of a key command
     "m": {card id without "cmd-": [names]},           Linux cards with something to show, all their names
     "k": {card id without "cmd-": "i" | "n"}}          only cards with a kind
    The page draws a card's lines from "m", "n" and "r" alone: it groups the card's names by row index in name
    order and writes "p, q: " + sentence per group with a sentence, or "On every system checked ✓" when every
    name has a probed row and none has a sentence (tests/test_avail.py pins this to card_lines())."""
    data = load(here)
    table = data["table"]
    ids = [s["id"] for s in data["systems"]]
    _, cards = cd.load_cards(here)
    names, cmap, kinds = [], {}, {}
    for c in cards:
        cid = c["id"][len("cmd-"):]
        ns = _linux_names(c)
        names += ns
        if card_lines(c, data):
            cmap[cid] = ns
        k = BADGE.get(card_kind(c, data))
        if k:
            kinds[cid] = k
    for cmd in _key_commands(here):
        names += P.wrappers_used(cmd)
    rows, at, nmap = [], {}, {}
    for n in sorted(set(names)):
        if n not in table:
            continue
        entry = [table[n][i] for i in ids] + [sentence(n, data)]
        key = tuple(entry)
        if key not in at:
            at[key] = len(rows)
            rows.append(entry)
        nmap[n] = at[key]
    return {"s": [[s["short"], s["label"], s["install"], s["enable"]] for s in data["systems"]],
            "r": rows, "n": nmap, "m": cmap, "k": kinds}


def data_json(here):
    """payload(here) as compact JSON, safe inside <script type="application/json">: "</" is written "<\\/"."""
    return json.dumps(payload(here), separators=(",", ":"), ensure_ascii=False).replace("</", "<\\/")


if __name__ == "__main__":
    blob = data_json(HERE).encode()
    print(f"payload: {len(blob)} bytes (at most {AVAIL_JSON_MAX})")
