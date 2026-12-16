"""Command availability on the site (avail_site.py): the wording, grouping and classification drawn from
availability.tsv. Pure tests: no network, no Docker, nothing from the handbook is executed.

Run: python3 -m unittest tests.test_avail -v
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = str(Path(__file__).resolve().parents[1])
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "labs", "vm"))
import avail_site as A  # noqa: E402
import command_decoder as cd  # noqa: E402
import page_slim  # noqa: E402
import probelib as P  # noqa: E402

SYS = ["a-1", "b-2", "c-3"]           # synthetic ids; nothing here is a real system
LABELS = {"a-1": "Alpha Linux 1", "b-2": "Beta 2", "c-3": "Gamma 3"}
CLASH_REASON = 'cracklib <owns> /usr/sbin/packer & "more"\x07\x1b[31m'
ROWS = {
    "r1": ["root", "bb", "bash"],
    "r2": ["pkg:x", "pkg:x", "extra:contrib:x"],
    "r3": ["vendor", "other", "-"],
    "packer": ["clash:vendor", "vendor", "vendor"],
    "pk2": ["clash:vendor", "vendor", "vendor"],     # same row as packer, no override reason
    "p": ["y", "pkg:p", "pkg:p"],
    "q": ["y", "pkg:p", "pkg:p"],
    "r": ["y", "sh", "y"],
    "fine2": ["y", "y", "?"],
    "unk": ["?", "?", "?"],
    "ss": ["y", "y", "y"],
    "sudo": ["y", "y", "pkg:sudo"],
    "timeout": ["pkg:t", "pkg:t", "pkg:t"],
    "nmap": ["pkg:nmap", "pkg:nmap", "pkg:nmap"],
    "lsx": ["y", "-", "y"],
    "rootonly": ["root", "y", "y"],
}


def make_tree(d, labels=LABELS, rows=ROWS, overrides=None):
    """A minimal checkout in `d`: the three build inputs avail_site reads."""
    systems = [{"id": i, "label": labels[i], "image": "img", "sha256": "0" * 64, "check": "c", "date": "2026-01-01",
                "shell": "busybox" if i == "c-3" else "bash", "install": f"pm-{i} install {{pkg}}"} for i in labels]
    table = {n: dict(zip(labels, cells)) for n, cells in rows.items()}
    Path(d, "availability.tsv").write_text(P.render_tsv(systems, table), encoding="utf-8")
    os.makedirs(os.path.join(d, "labs", "vm"), exist_ok=True)
    js = {"systems": [{"id": i, "extra_repo": ({"id": "contrib", "enable": "enable-contrib-now"} if i == "c-3" else None)}
                      for i in labels]}
    Path(d, "labs", "vm", "systems.json").write_text(json.dumps(js), encoding="utf-8")
    if overrides is None:
        overrides = f"# comment\npacker\ta-1\tclash:vendor\t{CLASH_REASON}\nr3\t*\tother\tnot used by the site\n"
    Path(d, "availability_overrides.tsv").write_text(overrides, encoding="utf-8")


# part 3: availability_alt.tsv rows for the synthetic tree (every alternative starts with ss, y on every system)
ALT_NOTE_P = 'same <b>facts</b> & "more" `x`'
ALT_ROWS = (
    ("p", "ss -a", "", ALT_NOTE_P),                    # proven ok everywhere: shipped
    ("q", "ss -b", "", "fails on one system"),         # one fail: not shipped
    ("lsx", "ss -c", "", "not proven on one"),         # one "?": not shipped
    ("nmap", "ss HOST", "HOST=localhost", "drift"),    # the proof ran another command: not shipped
    ("r1", "ss -d", "", "never proven"),               # no proof row: not shipped
    ("r", "ss -e", "", "fine everywhere"),             # proven, but the word has no exception line
    ("sudo", "-", "-", "Gamma uses another tool: other-tool COMMAND"),
)
ALT_PROOF = {"p": ("ss -a", ["ok", "ok", "ok"]), "q": ("ss -b", ["ok", "fail", "ok"]),
             "lsx": ("ss -c", ["ok", "ok", "?"]), "nmap": ("ss otherhost", ["ok", "ok", "ok"]),
             "r": ("ss -e", ["ok", "ok", "ok"])}
ALT_CARDS = ("# Net\n\n" + "".join(f"### {n} — t\nMatch: {n}\n\nbody\n\n" for n in ("p", "q", "lsx", "nmap", "r1", "r", "ss"))
             + "### pq — two names, one row\nMatch: p, q\n\nbody\n")


def alt_text(rows=ALT_ROWS):
    return "# comment\n" + "".join("\t".join(r) + "\n" for r in rows)


def proof_text(proof=ALT_PROOF, ids=SYS):
    systems = [{"id": i, "date": "2026-01-01", "sha256": "0" * 64} for i in ids]
    return P.render_proof(systems, {n: {"command": c, "status": dict(zip(ids, st))} for n, (c, st) in proof.items()})


def make_alt_tree(d, alt=None, proof=None, rows=ROWS):
    """make_tree plus cards, a roadmap (sudo as a key command's wrapper), availability_alt.tsv and, unless
    proof is False, availability_alt_proof.tsv."""
    make_tree(d, rows=rows)
    os.makedirs(os.path.join(d, "commands"), exist_ok=True)
    Path(d, "commands", "net.md").write_text(ALT_CARDS, encoding="utf-8")
    Path(d, "roadmap.json").write_text(json.dumps({"nodes": [{"id": "t", "commands": ["sudo ss -ltnp"]}]}),
                                       encoding="utf-8")
    Path(d, "availability_alt.tsv").write_text(alt_text() if alt is None else alt, encoding="utf-8")
    if proof is not False:
        Path(d, "availability_alt_proof.tsv").write_text(proof_text() if proof is None else proof, encoding="utf-8")


def _page_names(pl, card_id):
    """A card's names as the page finds them: none for a card in "x", m[id] split on spaces, else [id]."""
    if card_id in pl["x"]:
        return []
    return pl["m"][card_id].split(" ") if card_id in pl["m"] else [card_id]


def rebuild_lines(pl, card_id):
    """A card's lines from the payload alone, the way the page script must draw them (see payload()): group the
    card's names by row index in order of first appearance, kept in a list (as the JS must keep them in an
    array or a Map, not an object keyed by row index); write "p, q: " + the row's sentence for each group with
    a sentence; else "On every system checked ✓" when every name has a probed row; else nothing."""
    names = _page_names(pl, card_id)
    rows = {n: pl["r"][pl["n"][n]] for n in names if n in pl["n"]}
    probed = [n for n in names if n in rows and any(c != "?" for c in rows[n][0].split(" "))]
    if not probed:
        return []
    groups = []                                       # [[row index, [names]], ...] in first-appearance order
    for n in names:
        if n in rows and rows[n][1]:
            g = next((g for g in groups if g[0] == pl["n"][n]), None)
            if g is None:
                groups.append([pl["n"][n], [n]])
            else:
                g[1].append(n)
    if not groups:
        return ["On every system checked \u2713"] if len(probed) == len(names) else []
    return [", ".join(ns) + ": " + pl["r"][i][1] for i, ns in groups]


def rebuild_kind(pl, card_id):
    """A card's kind from the payload alone, as the page computes it: "differ" if any of its names' rows is
    "n", else "install" if any is "i", else ""."""
    kinds = {pl["r"][pl["n"][n]][2] for n in _page_names(pl, card_id) if n in pl["n"]}
    return "differ" if "n" in kinds else "install" if "i" in kinds else ""


def card(cid, keys, file="linux.md"):
    return {"id": "cmd-" + cid, "name": cid, "keys": keys, "file": file, "family": file}


class Synthetic(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        make_tree(cls.tmp.name)
        cls.data = A.load(cls.tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_load(self):
        s = self.data["systems"]
        self.assertEqual([x["id"] for x in s], SYS)
        self.assertEqual([x["short"] for x in s], ["Alpha", "Beta", "Gamma"])
        self.assertEqual(s[0]["label"], "Alpha Linux 1")
        self.assertEqual(s[1]["install"], "pm-b-2 install {pkg}")
        self.assertEqual([x["enable"] for x in s], ["", "", "enable-contrib-now"])
        self.assertEqual(self.data["table"]["r2"]["c-3"], "extra:contrib:x")
        # only clash: rows give reasons, control characters removed, < & " kept as text
        self.assertEqual(self.data["clash"], {("packer", "a-1"): 'cracklib <owns> /usr/sbin/packer & "more"[31m'})

    def test_kind_rules(self):
        self.assertEqual(A.kind({"a-1": "y", "b-2": "sh", "c-3": "y"}), "fine")
        self.assertEqual(A.kind({"a-1": "pkg:x", "b-2": "vendor", "c-3": "-"}), "install")
        self.assertEqual(A.kind({"a-1": "y", "b-2": "pkg:x", "c-3": "y"}), "differ")
        self.assertEqual(A.kind({"a-1": "y", "b-2": "clash:vendor", "c-3": "y"}), "differ")
        self.assertEqual(A.kind({"a-1": "root", "b-2": "bb", "c-3": "other"}), "note")
        self.assertEqual(A.kind({"a-1": "?", "b-2": "?", "c-3": "?"}), "none")
        self.assertEqual(A.kind({"a-1": "other", "b-2": "pkg:x", "c-3": "other"}), "install")
        # more edges: "?" is ignored, a missing row is none, bash counts as present, clash is never present
        self.assertEqual(A.kind({"a-1": "y", "b-2": "?", "c-3": "sh"}), "fine")
        self.assertEqual(A.kind(None), "none")
        self.assertEqual(A.kind({}), "none")
        self.assertEqual(A.kind({"a-1": "bash", "b-2": "-", "c-3": "?"}), "differ")
        self.assertEqual(A.kind({"a-1": "clash:vendor", "b-2": "vendor", "c-3": "vendor"}), "install")
        self.assertEqual(A.kind({"a-1": "extra:r:x", "b-2": "?", "c-3": "?"}), "install")
        self.assertEqual(A.kind({"a-1": "other", "b-2": "other", "c-3": "other"}), "note")
        self.assertEqual(A.kind({"a-1": "y", "b-2": "bb", "c-3": "y"}), "note")

    def test_wording_per_status(self):
        r1 = A.line(["r1"], self.data)
        self.assertEqual(r1, "r1: As root only on Alpha (not on a normal user's PATH) · Beta: BusyBox version "
                             "(fewer options) · Gamma: bash builtin, this system's shell is not bash")
        r2 = A.line(["r2"], self.data)
        self.assertEqual(r2, "r2: Not installed on Alpha, Beta (install x) · Not installed on Gamma (install x from contrib)")
        r3 = A.line(["r3"], self.data)
        self.assertEqual(r3, "r3: Alpha: from its vendor's repository · Beta: another family's tool · Gamma (not packaged)")
        for frag in ("As root only on Alpha (not on a normal user's PATH)", "Beta: BusyBox version (fewer options)",
                     "Gamma: bash builtin, this system's shell is not bash"):
            self.assertIn(frag, r1)
        # "?" cells say nothing; a name with no exception has no line at all
        self.assertEqual(A.line(["fine2"], self.data), "")
        self.assertEqual(A.line(["unk"], self.data), "")
        self.assertEqual(A.line(["nosuchname"], self.data), "")

    def test_grouping_follows_tsv_order(self):
        data = dict(self.data, table={"g": {"a-1": "-", "b-2": "pkg:z", "c-3": "-"}})
        self.assertEqual(A.line(["g"], data), "g: Alpha, Gamma (not packaged) · Not installed on Beta (install z)")
        data = dict(self.data, table={"g": {"a-1": "pkg:z", "b-2": "pkg:w", "c-3": "pkg:z"}})
        self.assertEqual(A.line(["g"], data), "g: Not installed on Alpha, Gamma (install z) · Not installed on Beta (install w)")

    def test_clash_is_its_own_sentence_with_the_reason_verbatim(self):
        ln = A.line(["packer"], self.data)
        self.assertIn('Alpha: a different program answers to "packer".', ln)
        self.assertIn('cracklib <owns> /usr/sbin/packer & "more"[31m', ln)
        self.assertNotIn("\x07", ln)
        self.assertNotIn("\x1b", ln)
        self.assertIn("Get the intended tool: from its vendor's repository", ln)
        self.assertEqual(ln, "packer: Alpha: a different program answers to \"packer\". "
                             "cracklib <owns> /usr/sbin/packer & \"more\"[31m. Get the intended tool: from its vendor's "
                             "repository · Beta, Gamma: from its vendor's repository")
        # the clash never merges with another name, even one with the same row
        lines = A.card_lines(card("pk", ["packer", "pk2"]), self.data)
        self.assertEqual(len(lines), 2)
        self.assertTrue(lines[0].startswith("packer: "))
        self.assertTrue(lines[1].startswith("pk2: "))
        self.assertIn('answers to "pk2".', lines[1])

    def test_clash_how_wording(self):
        for how, words in (("pkg:t", "install t"), ("extra:contrib:t", "install t from contrib"),
                           ("-", "not packaged"), ("vendor", "from its vendor's repository")):
            data = dict(self.data, table={"t": {"a-1": "clash:" + how, "b-2": "y", "c-3": "y"}}, clash={})
            ln = A.line(["t"], data)
            self.assertEqual(ln, f't: Alpha: a different program answers to "t". Get the intended tool: {words}')

    def test_identical_rows_merge_and_fine_names_are_silent(self):
        lines = A.card_lines(card("pqr", ["p", "q -x", "r", "p sub"]), self.data)
        self.assertEqual(lines, ["p, q: Not installed on Beta, Gamma (install p)"])
        self.assertNotIn("On every system checked ✓", lines)
        # a card mixing fine and exception names: never also "On every system checked"
        lines = A.card_lines(card("mix", ["r", "r1"]), self.data)
        self.assertEqual(len(lines), 1)
        self.assertTrue(lines[0].startswith("r1: "))

    def test_all_fine_card_and_unprobed_card(self):
        self.assertEqual(A.card_lines(card("f", ["r", "fine2", "ss"]), self.data), ["On every system checked ✓"])
        self.assertEqual(A.card_lines(card("u", ["unk", "nosuchname"]), self.data), [])
        self.assertEqual(A.card_lines(card("e", []), self.data), [])
        # a fine name next to an unprobed one does not claim "every system"
        self.assertEqual(A.card_lines(card("fu", ["r", "unk"]), self.data), [])
        self.assertEqual(A.card_kind(card("u", ["unk", "nosuchname"]), self.data), "")

    def test_card_names(self):
        self.assertEqual(A.card_names(card("d", ["docker compose", "docker", "dockerd", "docker ps"])),
                         ["docker", "dockerd"])
        self.assertEqual(A.card_names(card("e", [])), [])

    def test_card_kind(self):
        self.assertEqual(A.card_kind(card("k1", ["r", "nmap", "lsx"]), self.data), "differ")
        self.assertEqual(A.card_kind(card("k2", ["r", "nmap"]), self.data), "install")
        self.assertEqual(A.card_kind(card("k3", ["r", "r1"]), self.data), "")
        self.assertEqual(A.card_kind(card("k4", ["nmap"], file=P.EXCLUDED_FAMILIES[0]), self.data), "")

    def test_short_labels_fall_back_on_clash(self):
        self.assertEqual(A.short_labels(["Rocky Linux 9.9", "Fedora Linux 45"]), ["Rocky", "Fedora"])
        self.assertEqual(A.short_labels(["Ubuntu 24.04 LTS", "Ubuntu 22.04 LTS", "Alpine Linux 3"]),
                         ["Ubuntu 24.04 LTS", "Ubuntu 22.04 LTS", "Alpine"])
        with tempfile.TemporaryDirectory() as d:
            make_tree(d, labels={"a-1": "Same One", "b-2": "Same Two", "c-3": "Other 3"})
            self.assertEqual([s["short"] for s in A.load(d)["systems"]], ["Same One", "Same Two", "Other"])

    def test_windows_macos_cards_get_nothing_synthetic(self):
        self.assertEqual(A.card_lines(card("w", ["nmap"], file=P.EXCLUDED_FAMILIES[0]), self.data), [])

    def test_command_badge_and_wrapper(self):
        cards = [card(n, [n]) for n in ("ss", "nmap", "lsx", "r", "grep")]
        index, sub = cd.key_index(cards)
        badge = lambda c: A.command_badge(c, index, sub, self.data)  # noqa: E731
        self.assertEqual(badge("sudo ss -ltnp"), ("n", "sudo"))
        self.assertEqual(badge("nmap -sV x"), ("i", ""))
        self.assertEqual(badge("ss -ltnp"), ("", ""))
        # a word that is "differ" beats a wrapper that is "install"
        self.assertEqual(badge("timeout 5 lsx -l"), ("n", ""))
        # a word that is "install" beats a wrapper that is "differ"
        self.assertEqual(badge("sudo nmap x"), ("i", ""))
        # a fine word: the wrapper decides; between wrappers "differ" beats "install"
        self.assertEqual(badge("timeout 5 ss"), ("i", "timeout"))
        self.assertEqual(badge("timeout 5 sudo ss"), ("n", "sudo"))
        self.assertEqual(badge("sudo timeout 5 ss"), ("n", "sudo"))
        # a word with no row, or no command word at all: the wrapper decides
        self.assertEqual(badge("sudo nosuch x"), ("n", "sudo"))
        self.assertEqual(badge("sudo -i"), ("n", "sudo"))
        self.assertEqual(badge("nosuch x"), ("", ""))
        # a word that is only "note" (root only) has no badge of its own: the wrapper decides
        self.assertEqual(badge("sudo r1"), ("n", "sudo"))
        self.assertEqual(badge("r1"), ("", ""))
        # only the effective word counts, not the rest of the pipeline
        self.assertEqual(badge("ss -ltn | grep nmap | nmap"), ("", ""))
        # a helper card's command (grep) leaves the badge to the main command, as the Decode link does
        self.assertEqual(badge("grep x f | nmap -sV"), ("i", ""))

    def test_no_system_name_in_source(self):
        with open(os.path.join(ROOT, "avail_site.py"), encoding="utf-8") as f:
            src = f.read().lower()
        # every system the TSV names (first word of its label) and every extra repository, so a new one is covered
        systems, _ = P.parse_tsv(Path(ROOT, "availability.tsv").read_text(encoding="utf-8"))
        words = {s["label"].split()[0].lower() for s in systems}
        js = json.loads(Path(ROOT, "labs", "vm", "systems.json").read_text(encoding="utf-8"))
        words |= {s["extra_repo"]["id"].lower() for s in js["systems"] if s.get("extra_repo")}
        self.assertGreaterEqual(len(words), 7)
        words |= {"ubuntu", "debian", "rocky", "fedora", "alpine", "epel", "contrib"}
        for word in sorted(words):
            self.assertNotIn(word, src, word)

    def test_clash_reason_with_the_split_words_is_refused(self):
        for bad in ("see it · elsewhere", "Get the intended tool: here"):
            with self.subTest(reason=bad), tempfile.TemporaryDirectory() as d:
                make_tree(d, overrides=f"packer\ta-1\tclash:vendor\t{bad}\n")
                with self.assertRaisesRegex(ValueError, "packer"):
                    A.load(d)
        with tempfile.TemporaryDirectory() as d:                  # the same words in a non-clash row are fine
            make_tree(d, overrides="r3\t*\tother\tsee it · elsewhere\n")
            A.load(d)

    def test_payload_synthetic(self):
        here = self.tmp.name
        # payload(here) reads the cards and roadmap from `here`: give it a tiny decoder and roadmap
        os.makedirs(os.path.join(here, "commands"), exist_ok=True)
        Path(here, "commands", "net.md").write_text(
            "# Net\n\n### ss — sockets\nMatch: ss\n\nbody\n\n### packer — images\nMatch: packer\n\nbody\n\n"
            "### pqr — names\nMatch: p, q, r\n\nbody\n\n### unk — not probed\nMatch: unk\n\nbody\n\n"
            "### q — not probed either\nMatch: nosuch\n\nbody\n", encoding="utf-8")
        Path(here, "commands", P.EXCLUDED_FAMILIES[0]).write_text(
            "# Other\n\n### nmapw — win\nMatch: nmap\n\nbody\n\n### sudo — runas\nMatch: runas\n\nbody\n",
            encoding="utf-8")
        Path(here, "roadmap.json").write_text(json.dumps({"nodes": [{"id": "t", "commands": ["sudo ss -ltnp"]}]}),
                                              encoding="utf-8")
        pl = A.payload(here)
        self.assertEqual(sorted(pl), ["a", "m", "n", "r", "s", "t", "x"])
        self.assertEqual(pl["a"], {})                      # no availability_alt.tsv in this tree
        self.assertEqual(pl["t"], {})                      # nor availability_tips.tsv
        self.assertEqual(pl["s"], [["Alpha", "Alpha Linux 1", "pm-a-1 install {pkg}", ""],
                                   ["Beta", "Beta 2", "pm-b-2 install {pkg}", ""],
                                   ["Gamma", "Gamma 3", "pm-c-3 install {pkg}", "enable-contrib-now"]])
        data = A.load(here)
        self.assertEqual(pl["r"], [["y pkg:p pkg:p", "Not installed on Beta, Gamma (install p)", "n"],
                                   ["clash:vendor vendor vendor", A.sentence("packer", data), "i"],
                                   ["y sh y", "", ""], ["y y y", "", ""],
                                   ["y y pkg:sudo", "Not installed on Gamma (install sudo)", "n"],
                                   ["? ? ?", "", ""]])
        # card names, key commands' effective words and wrappers (sudo); nmap is only on an excluded card
        self.assertEqual(pl["n"], {"p": 0, "packer": 1, "q": 0, "r": 2, "ss": 3, "sudo": 4, "unk": 5})
        self.assertIn('cracklib <owns> /usr/sbin/packer & "more"[31m.', pl["r"][1][1])
        # ss and packer are their own single name: no "m" entry, the page falls back to [id]
        self.assertEqual(pl["m"], {"pqr": "p q r"})
        # an excluded card whose id is a shipped name, and a Linux card with nothing to show whose id is one
        self.assertEqual(sorted(pl["x"]), ["q", "sudo"])
        for c in cd.load_cards(here)[1]:
            cid = c["id"][len("cmd-"):]
            with self.subTest(card=cid):
                self.assertEqual(rebuild_lines(pl, cid), A.card_lines(c, data))
                self.assertEqual(rebuild_kind(pl, cid), A.card_kind(c, data))
        self.assertEqual(rebuild_lines(pl, "pqr"), ["p, q: Not installed on Beta, Gamma (install p)"])
        self.assertEqual(rebuild_lines(pl, "sudo"), [])
        self.assertEqual(rebuild_kind(pl, "packer"), "install")
        # the JSON is safe inside a script element: no "<" at all, and it still parses to the payload
        with tempfile.TemporaryDirectory() as d:
            make_tree(d, overrides="packer\ta-1\tclash:vendor\tx <!--<script></script> y\n")
            os.makedirs(os.path.join(d, "commands"))
            Path(d, "commands", "net.md").write_text("# Net\n\n### packer — images\nMatch: packer\n\nbody\n",
                                                     encoding="utf-8")
            Path(d, "roadmap.json").write_text('{"nodes": []}', encoding="utf-8")
            js = A.data_json(d)
            self.assertIn("\\u003c!--\\u003cscript>\\u003c/script>", js)
            self.assertNotIn("<", js)
            self.assertEqual(json.loads(js), A.payload(d))
        json.dumps(pl)


class Alternatives(unittest.TestCase):
    """Part 3: payload()["a"] holds a works-everywhere alternative only when its proof is ok on every system in
    availability.tsv and the proof ran exactly substitute(alternative, values); "-" rows always."""

    def payload(self, **kw):
        with tempfile.TemporaryDirectory() as d:
            make_alt_tree(d, **kw)
            return A.payload(d)

    def test_alternative_shown_only_when_proven_everywhere(self):
        a = self.payload()["a"]
        self.assertEqual(a["p"], ["ss -a", ALT_NOTE_P])
        self.assertEqual(a["r"], ["ss -e", "fine everywhere"])
        for name in ("q", "lsx", "nmap", "r1"):            # a fail, a "?", drift, no proof row
            self.assertNotIn(name, a)
        self.assertEqual(sorted(a), ["p", "r", "sudo"])
        # the same drifted row, proven with exactly the substituted command, is shipped: the match decides
        proof = dict(ALT_PROOF, nmap=("ss localhost", ["ok", "ok", "ok"]))
        self.assertEqual(self.payload(proof=proof_text(proof))["a"]["nmap"], ["ss HOST", "drift"])
        # the reader sees the alternative as written, placeholders in capitals, never the proof's command
        self.assertNotIn("ss localhost", json.dumps(self.payload(proof=proof_text(proof))))

    def test_dash_row_shown_with_reason(self):
        want = ["-", "Gamma uses another tool: other-tool COMMAND"]
        self.assertEqual(self.payload()["a"]["sudo"], want)
        # regardless of the proof: none at all, or one that knows nothing of the row
        self.assertEqual(self.payload(proof=False)["a"]["sudo"], want)
        self.assertEqual(self.payload(proof=proof_text({}))["a"]["sudo"], want)

    def test_missing_proof_file_ships_no_alternative(self):
        self.assertEqual(self.payload(proof=False)["a"], {"sudo": ["-", "Gamma uses another tool: other-tool COMMAND"]})

    def test_a_system_missing_from_the_proof_ships_no_alternative(self):
        proof = {n: (c, st[:2]) for n, (c, st) in ALT_PROOF.items()}      # proven on a-1 and b-2 only, all ok
        proof["p"] = ("ss -a", ["ok", "ok"])
        a = self.payload(proof=proof_text(proof, ids=SYS[:2]))["a"]
        self.assertEqual(sorted(a), ["sudo"])
        # a system that the proof names but never proved ("?") hides every alternative too
        systems = [{"id": i, "date": "2026-01-01", "sha256": "0" * 64} for i in SYS[:2]] + [
            {"id": "c-3", "date": "?", "sha256": "?"}]
        text = P.render_proof(systems, {"p": {"command": "ss -a", "status": {"a-1": "ok", "b-2": "ok", "c-3": "?"}}})
        self.assertEqual(sorted(self.payload(proof=text)["a"]), ["sudo"])

    def test_only_shipped_names(self):
        # a proven row whose word is on no card and in no key command is not shipped (the page has nowhere to draw it)
        rows = ALT_ROWS + (("timeout", "ss -f", "", "on no card"),)
        proof = dict(ALT_PROOF, timeout=("ss -f", ["ok", "ok", "ok"]))
        self.assertNotIn("timeout", self.payload(alt=alt_text(rows), proof=proof_text(proof))["a"])

    def test_a_broken_row_fails_the_build_with_its_line(self):
        with self.assertRaisesRegex(ValueError, "line 3"):
            self.payload(alt=alt_text(ALT_ROWS[:1] + (("p", "ss -z", "", "duplicate"),)))
        with self.assertRaisesRegex(ValueError, "line 2"):
            self.payload(alt=alt_text((("nosuchname", "ss", "", "no row"),)))

    def test_exact_wording(self):
        self.assertEqual(A.ALT_YES, "Works everywhere: ")
        self.assertEqual(A.ALT_NO, "No single command works everywhere: ")
        self.assertEqual(A.alt_parts(["getent hosts HOST", "addresses only"]),
                         [["t", "Works everywhere: "], ["c", "getent hosts HOST"], ["t", " (addresses only)"]])
        self.assertEqual(A.alt_parts(["-", "Gamma uses another tool"]),
                         [["t", "No single command works everywhere: Gamma uses another tool"]])
        self.assertEqual(A.alt_text(["getent hosts HOST", "addresses only"]),
                         "Works everywhere: getent hosts HOST (addresses only)")
        self.assertEqual(A.alt_text(["-", "why"]), "No single command works everywhere: why")

    def test_markup_in_a_row_stays_text_in_the_json(self):
        alt = "ss -o '<a&b> `q`' \"x\""
        with tempfile.TemporaryDirectory() as d:
            make_alt_tree(d, alt=alt_text((("p", alt, "", ALT_NOTE_P),)),
                          proof=proof_text({"p": (alt, ["ok", "ok", "ok"])}))
            js = A.data_json(d)
            self.assertNotIn("<", js)
            self.assertEqual(json.loads(js)["a"]["p"], [alt, ALT_NOTE_P])


# Task 4: the per-system commands (availability_tips.tsv) and install rows drawn under a "-" word's line
REAL_INPUTS = ("availability.tsv", os.path.join("labs", "vm", "systems.json"), "availability_overrides.tsv",
               "availability_alt.tsv", "availability_alt_proof.tsv", "roadmap.json")
CURL_TIP = ("curl", "alpine", "wget -qO- URL", "fetch a page (BusyBox wget)", "URL=http://192.0.2.10/", "command -v wget")
MTR_TIP = ("mtr", "fedora,rocky-9", "tracepath -n ADDR", "the hops to a host", "ADDR=192.0.2.10", "command -v tracepath")


def tips_text(rows):
    return "# test tips\n" + "".join("\t".join(r) + "\n" for r in rows)


def tips_proof_text(rows, ids, never=()):
    """availability_tips_proof.tsv for `ids`: rows {tip id: {"command", "status": {id: st}}}; a system in `never`
    was never proven (date and sha256 "?"), and a status missing from a row is "?"."""
    systems = [{"id": i, "date": "?" if i in never else "2026-12-16", "sha256": "?" if i in never else "0" * 64}
               for i in ids]
    rows = {k: {"command": r["command"], "status": {i: r["status"].get(i, "?") for i in ids}} for k, r in rows.items()}
    return P.render_proof(systems, rows, head=P.TIPS_PROOF_HEAD)


def real_tree(d, tips=None, proof=None, cards=False):
    """The committed availability inputs copied into `d`, with availability_tips.tsv (the committed one, or the
    text `tips`, or none when tips is False) and availability_tips_proof.tsv when `proof` is text; with cards,
    the committed command cards too (payload() needs them)."""
    for f in REAL_INPUTS:
        os.makedirs(os.path.dirname(os.path.join(d, f)), exist_ok=True)
        shutil.copyfile(os.path.join(ROOT, f), os.path.join(d, f))
    if cards:
        shutil.copytree(os.path.join(ROOT, cd.CARD_DIR), os.path.join(d, cd.CARD_DIR))
    if tips is not False:
        text = Path(ROOT, P.TIPS_FILE).read_text(encoding="utf-8") if tips is None else tips
        Path(d, P.TIPS_FILE).write_text(text, encoding="utf-8")
    if proof is not None:
        Path(d, A.TIPS_PROOF_FILE).write_text(proof, encoding="utf-8")


def every_tip_ok(here):
    """A tips proof for `here` that ran every tip's current check, ok on each system it lists."""
    data = A.load(here)
    ids = [s["id"] for s in data["systems"]]
    alt_rows = P.parse_alt(Path(here, A.ALT_FILE).read_text(encoding="utf-8"), data["table"])
    tips = P.parse_tips(Path(here, P.TIPS_FILE).read_text(encoding="utf-8"), data["table"], alt_rows, ids)
    return tips_proof_text({t["id"]: {"command": t["check"], "status": {i: "ok" for i in t["systems"]}}
                            for t in tips}, ids), len(tips)


class Tips(unittest.TestCase):
    """payload()["t"]: a tip of availability_tips.tsv is shipped only when availability_tips_proof.tsv ran its
    current check and says ok on every system it lists; tip_parts(): the lines drawn under a word's line."""

    @classmethod
    def setUpClass(cls):
        cls.data = A.load(ROOT)
        cls.ids = [s["id"] for s in cls.data["systems"]]
        cls.alts = A.alternatives(ROOT, cls.data)

    def tips_of(self, proof, rows=(CURL_TIP, MTR_TIP)):
        with tempfile.TemporaryDirectory() as d:
            real_tree(d, tips=tips_text(rows), proof=proof)
            return A.tips(d, A.load(d))

    def proof(self, curl=None, mtr=None, ids=None, never=()):
        ids = ids or self.ids
        rows = {"curl.1": {"command": "command -v wget", "status": {"alpine": "ok"}},
                "mtr.1": {"command": "command -v tracepath", "status": {"rocky-9": "ok", "fedora": "ok"}}}
        for key, change in (("curl.1", curl), ("mtr.1", mtr)):
            if change is False:
                del rows[key]
            elif change:
                rows[key] = dict(rows[key], **change)
        return tips_proof_text(rows, ids, never)

    def test_tip_shown_only_when_proven_on_its_systems(self):
        at = self.ids.index
        want_curl = [[[at("alpine")], "wget -qO- URL", "fetch a page (BusyBox wget)"]]
        # systems are shipped as indexes into "s", in system order whatever the order in the file
        self.assertEqual(self.tips_of(self.proof()), {
            "curl": want_curl, "mtr": [[[at("rocky-9"), at("fedora")], "tracepath -n ADDR", "the hops to a host"]]})
        for st in ("?", "fail"):
            with self.subTest(alpine=st):
                self.assertEqual(sorted(self.tips_of(self.proof(curl={"status": {"alpine": st}}))), ["mtr"])
        # ok on one of its two systems only: hidden
        self.assertEqual(sorted(self.tips_of(self.proof(mtr={"status": {"fedora": "ok"}}))), ["curl"])
        # the proof ran another check than the current one (the row was edited since): hidden until re-proven
        self.assertEqual(sorted(self.tips_of(self.proof(curl={"command": "command -v curl"}))), ["mtr"])
        # no proof row; the system never proven; the system missing from the proof: hidden
        self.assertEqual(sorted(self.tips_of(self.proof(curl=False))), ["mtr"])
        self.assertEqual(sorted(self.tips_of(self.proof(curl={"status": {}}, never=("alpine",)))), ["mtr"])
        without = [i for i in self.ids if i != "alpine"]
        self.assertEqual(sorted(self.tips_of(self.proof(curl={"status": {}}, ids=without))), ["mtr"])
        # a tips proof holding only its header: no tips, no error
        self.assertEqual(self.tips_of(tips_proof_text({}, self.ids)), {})

    def test_no_tips_file_ships_no_tips(self):
        with tempfile.TemporaryDirectory() as d:          # the synthetic tree has no availability_tips.tsv
            make_alt_tree(d)
            pl = A.payload(d)
        self.assertEqual(pl["t"], {})
        self.assertEqual(pl["a"]["sudo"], ["-", "Gamma uses another tool: other-tool COMMAND"])
        with tempfile.TemporaryDirectory() as d:          # no tips file, even with a proof
            real_tree(d, tips=False, proof=self.proof())
            self.assertEqual(A.tips(d, A.load(d)), {})
        with tempfile.TemporaryDirectory() as d:          # the committed tips, no proof file
            real_tree(d, cards=True)
            pl = A.payload(d)
        self.assertEqual(pl["t"], {})
        self.assertEqual(pl["a"]["curl"], self.alts["curl"])
        self.assertEqual(A.tip_parts("curl", self.data, pl["t"], pl["a"])[0], A.alt_parts(self.alts["curl"]))

    def test_a_broken_tips_row_fails_the_build_with_its_line(self):
        with self.assertRaisesRegex(ValueError, "availability_tips.tsv line 2"):
            self.tips_of(self.proof(), rows=(CURL_TIP[:5] + ("sudo id",),))

    def test_exact_wording(self):
        self.assertEqual(A.TIPS_HEAD, "No single command works everywhere. On these systems:")
        self.assertEqual(A.TIPS_OR_INSTALL, "Or install it:")
        self.assertEqual(A.TIPS_INSTALL, "Install it:")

    def test_tip_parts_tips_then_install(self):
        self.assertEqual(self.data["table"]["curl"]["alpine"], "pkg:curl")
        tips = {"curl": [[[self.ids.index("alpine")], "wget -qO- URL", "fetch a page (BusyBox wget)"]]}
        self.assertEqual(A.tip_parts("curl", self.data, tips, self.alts), [
            [["t", "No single command works everywhere. On these systems:"]],
            [["t", "Alpine:"], ["c", "wget -qO- URL"], ["t", "fetch a page (BusyBox wget)"]],
            [["t", "Or install it:"]],
            [["t", "Alpine:"], ["c", "doas apk add curl"]]])
        # several systems: their short labels in system order, joined by ", "
        two = {"curl": [[[self.ids.index("rocky-9"), self.ids.index("fedora")], "x URL", "y"]]}
        self.assertEqual(A.tip_parts("curl", self.data, two, self.alts)[1][0], ["t", "Rocky, Fedora:"])

    def test_tip_parts_install_only_keeps_note(self):
        note = self.alts["ufw"]
        self.assertEqual(note[0], "-")
        parts = A.tip_parts("ufw", self.data, {}, self.alts)
        self.assertEqual(parts[0], [["t", "No single command works everywhere: " + note[1]]])
        self.assertEqual(parts[1], [["t", "Install it:"]])
        self.assertEqual([p[0] for p in parts[2:]], [["t", "Debian:"], ["t", "Rocky:"], ["t", "Fedora:"], ["t", "Alpine:"]])
        self.assertEqual(parts[2], [["t", "Debian:"], ["c", "sudo apt install ufw"]])
        self.assertEqual(parts[5], [["t", "Alpine:"], ["c", "doas apk add ufw"]])
        # tips but no pkg: or extra: cell: the tips block alone
        self.assertFalse(any(c.startswith(("pkg:", "extra:")) for c in self.data["table"]["systemctl"].values()))
        sc = A.tip_parts("systemctl", self.data, {"systemctl": [[[4], "rc-status -a", "every service"]]}, self.alts)
        self.assertEqual(sc, [[["t", A.TIPS_HEAD]], [["t", "Alpine:"], ["c", "rc-status -a"], ["t", "every service"]]])
        # neither: the note line alone; a works-everywhere alternative: its one line; no entry: nothing
        self.assertEqual(A.tip_parts("systemctl", self.data, {}, self.alts), [A.alt_parts(self.alts["systemctl"])])
        works = next(n for n, e in self.alts.items() if e[0] != "-")
        self.assertEqual(A.tip_parts(works, self.data, {}, self.alts), [A.alt_parts(self.alts[works])])
        self.assertEqual(A.tip_parts("nosuchword", self.data, {}, self.alts), [])

    def test_tip_parts_extra_repo(self):
        self.assertEqual(self.data["table"]["ufw"]["rocky-9"], "extra:epel:ufw")
        enable = next(s["enable"] for s in self.data["systems"] if s["id"] == "rocky-9")
        self.assertTrue(enable)
        rocky = A.tip_parts("ufw", self.data, {}, self.alts)[3]
        self.assertEqual(rocky, [["t", "Rocky:"], ["e", "on the fresh cloud image:"], ["c", enable], ["t", "then"],
                                 ["c", "sudo dnf install ufw"]])

    def test_payload_fits_the_budget_with_every_tip_proven(self):
        """With every committed tip proven ok, the whole JSON stays within AVAIL_JSON_MAX, and part 2's asset
        measure (test_assets_fit_part_2_budget, which keeps "t") within PAGE_GROWTH_MAX."""
        with tempfile.TemporaryDirectory() as d:
            real_tree(d, cards=True)
            text, count = every_tip_ok(d)
            Path(d, A.TIPS_PROOF_FILE).write_text(text, encoding="utf-8")
            blob = A.data_json(d).encode()
            pl = A.payload(d)
        self.assertEqual(count, 30)
        self.assertEqual(sum(len(v) for v in pl["t"].values()), count)
        print(f"\n  payload with all {count} tips proven: {len(blob)} bytes (at most {A.AVAIL_JSON_MAX})")
        self.assertLessEqual(len(blob), A.AVAIL_JSON_MAX)
        del pl["a"]
        data = json.dumps(pl, separators=(",", ":"), ensure_ascii=False).replace("<", "\\u003c")
        size = sum(len(t.encode()) for t in (data, A.avail_script(alt=False), A.avail_css(alt=False)))
        self.assertLessEqual(size, PAGE_GROWTH_MAX, size)


class CommittedData(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = A.load(ROOT)
        _, cls.cards = cd.load_cards(ROOT)

    def test_windows_macos_cards_get_nothing(self):
        mac = [c for c in self.cards if c["file"] in P.EXCLUDED_FAMILIES]
        self.assertGreater(len(mac), 0)
        for c in mac:
            self.assertEqual(A.card_lines(c, self.data), [], c["id"])
            self.assertEqual(A.card_kind(c, self.data), "", c["id"])
        pl = A.payload(ROOT)
        for c in mac:
            cid = c["id"][len("cmd-"):]
            self.assertNotIn(cid, pl["m"])
            self.assertEqual(rebuild_lines(pl, cid), [])
            self.assertEqual(rebuild_kind(pl, cid), "")

    def test_systems_come_from_the_tsv_header(self):
        with open(os.path.join(ROOT, "availability.tsv"), encoding="utf-8") as f:
            systems, _ = P.parse_tsv(f.read())
        self.assertEqual([s["id"] for s in self.data["systems"]], [s["id"] for s in systems])
        self.assertEqual([s["label"] for s in self.data["systems"]], [s["label"] for s in systems])

    def test_every_clash_cell_has_its_reason(self):
        cells = [(n, i) for n, row in self.data["table"].items() for i, c in row.items() if c.startswith("clash:")]
        self.assertGreater(len(cells), 0)
        for key in cells:
            self.assertIn(key, self.data["clash"])

    def test_page_rebuilds_every_card_line_and_kind_from_the_payload(self):
        pl = A.payload(ROOT)
        for c in self.cards:
            cid = c["id"][len("cmd-"):]
            with self.subTest(card=c["id"]):
                self.assertEqual(rebuild_lines(pl, cid), A.card_lines(c, self.data))
                self.assertEqual(rebuild_kind(pl, cid), A.card_kind(c, self.data))
        # every wrapper a key command uses has a row, so the popover has a line
        self.assertIn("sudo", pl["n"])
        self.assertTrue(pl["r"][pl["n"]["sudo"]][1])

    def test_the_fallback_to_the_card_id_never_gives_a_card_a_line_it_should_not_have(self):
        pl = A.payload(ROOT)
        for c in self.cards:
            cid = c["id"][len("cmd-"):]
            if cid in pl["m"] or cid in pl["x"] or cid not in pl["n"]:
                continue
            with self.subTest(card=c["id"]):
                self.assertNotIn(c["file"], P.EXCLUDED_FAMILIES)
                self.assertEqual(A.card_names(c), [cid])
        for c in self.cards:
            if c["file"] in P.EXCLUDED_FAMILIES:
                cid = c["id"][len("cmd-"):]
                self.assertTrue(cid in pl["x"] or cid not in pl["n"], cid)

    def test_every_badge_has_something_to_open(self):
        pl = A.payload(ROOT)
        index, sub = cd.key_index(self.cards)
        cmds = A._key_commands(ROOT)
        badged = 0
        for cmd in cmds:
            kind, wrapper = A.command_badge(cmd, index, sub, self.data)
            if not kind:
                continue
            badged += 1
            word = wrapper or A.effective_word(cmd, index, sub)
            with self.subTest(cmd=cmd):
                self.assertIn(word, pl["n"])
                self.assertEqual(pl["r"][pl["n"][word]][2], kind)
                self.assertTrue(pl["r"][pl["n"][word]][1])
        self.assertGreater(badged, 300)
        for cmd in ("pvesm status", "yamllint .gitlab-ci.yml"):
            self.assertIn(cmd, cmds)
            self.assertIn(A.effective_word(cmd, index, sub), pl["n"])

    def test_badge_counts_match_the_rule(self):
        """Every cmdx row's badge (row[3]) is the design 5.2/5.4 rule recomputed here from availability.tsv with
        kind(): the effective word decides when it is install or differ, else its wrappers, "n" over "i"."""
        import keycmd_site as kc
        with open(os.path.join(ROOT, "availability.tsv"), encoding="utf-8") as f:
            _, table = P.parse_tsv(f.read())
        with open(os.path.join(ROOT, "roadmap.json"), encoding="utf-8-sig") as f:
            roadmap = json.load(f)
        kc.annotate(roadmap, ROOT)
        index, sub = cd.key_index(self.cards)
        badge = lambda n: {"install": "i", "differ": "n"}.get(A.kind(table.get(n)), "")  # noqa: E731
        count = {"i": 0, "n": 0, "": 0}
        for node in roadmap["nodes"]:
            for cmd, row in zip(node.get("commands") or [], node.get("cmdx") or []):
                want = badge(A.effective_word(cmd, index, sub))
                if not want:
                    ws = [badge(w) for w in P.wrappers_used(cmd)]
                    want = "n" if "n" in ws else "i" if "i" in ws else ""
                with self.subTest(cmd=cmd):
                    self.assertEqual(row[3], want)
                    self.assertEqual(row[3], A.command_badge(cmd, index, sub, self.data)[0])
                count[row[3]] += 1
        self.assertGreater(count["i"], 0)
        self.assertGreater(count["n"], 0)
        print(f"\n  badges: {count['i']} install first, {count['n']} not on every system, {count['']} none")

    def test_wrapper_decides_when_the_word_is_only_a_note(self):
        index, sub = cd.key_index(self.cards)
        cmd = "sudo du -xah /var | sort -h | tail -5"
        self.assertEqual(A.effective_word(cmd, index, sub), "du")
        self.assertEqual(A.kind(self.data["table"]["du"]), "note")
        self.assertEqual(A.kind(self.data["table"]["sudo"]), "differ")
        self.assertEqual(A.command_badge(cmd, index, sub, self.data), ("n", "sudo"))

    def test_payload_fits_the_budget(self):
        blob = A.data_json(ROOT).encode()
        self.assertLessEqual(len(blob), A.AVAIL_JSON_MAX)

    def test_committed_alternatives_are_all_shipped(self):
        """Every row of availability_alt.tsv is shipped: each alternative is ok on every system in the committed
        proof, with exactly its substituted command; the reader sees the alternative as written."""
        rows = P.parse_alt(Path(ROOT, "availability_alt.tsv").read_text(encoding="utf-8"), self.data["table"])
        _, proof = P.parse_proof(Path(ROOT, "availability_alt_proof.tsv").read_text(encoding="utf-8"))
        a = A.payload(ROOT)["a"]
        self.assertEqual(sorted(a), sorted(r["name"] for r in rows))
        for r in rows:
            with self.subTest(name=r["name"]):
                self.assertEqual(a[r["name"]], [r["alternative"], r["note"]])
                if r["alternative"] != "-":
                    self.assertEqual(proof[r["name"]]["command"], P.substitute(r["alternative"], r["values"]))
                    self.assertEqual(set(proof[r["name"]]["status"].values()), {"ok"})
        alts = [n for n, v in a.items() if v[0] != "-"]
        print(f"\n  alternatives shipped: {len(alts)} works everywhere, {len(a) - len(alts)} no single command")
        self.assertGreater(len(alts), 0)
        self.assertGreater(len(a) - len(alts), 0)

    def test_part3_assets_budget(self):
        """Design 2: part 3 adds at most 20 KB to the availability assets (data, script, CSS), measured against
        the same assets built without the alternatives."""
        # The baseline is the payload without "a" plus avail_script(alt=False) and avail_css(alt=False), which
        # equal part 2's script and CSS byte for byte. So the difference counts the "a" map, the spliced script
        # code (alt(), the drawing loop, the names lines() now returns) and the .av-alt rules. It does not count
        # anything outside avail_site.py (no other module changed for part 3) or the page's gzip size.
        pl = A.payload(ROOT)
        without = dict(pl)
        del without["a"]
        dumps = lambda o: json.dumps(o, separators=(",", ":"), ensure_ascii=False).replace("<", "\\u003c")  # noqa: E731
        self.assertEqual(dumps(pl), A.data_json(ROOT))
        full = sum(len(t.encode()) for t in (A.data_json(ROOT), A.AVAIL_SCRIPT, A.AVAIL_CSS))
        base = sum(len(t.encode()) for t in (dumps(without), A.avail_script(alt=False), A.avail_css(alt=False)))
        self.assertEqual(A.avail_script(), A.AVAIL_SCRIPT)
        self.assertEqual(A.avail_css(), A.AVAIL_CSS)
        self.assertNotIn("Works everywhere", A.avail_script(alt=False))
        self.assertGreater(full, base)
        print(f"\n  part 3 adds {full - base} bytes to the availability assets (at most {PART3_GROWTH_MAX})")
        self.assertLessEqual(full - base, PART3_GROWTH_MAX)


PAGE_LIMIT = 15_950_000                 # the hard page cap every module's tests keep
PAGE_GROWTH_MAX = 81_920                # design 2: at most 80 KB added by part 2
PART3_GROWTH_MAX = 20_480               # part 3 design 2: at most 20 KB added by the alternatives
AVAIL_DATA_RE = r'<script type="application/json" id="avail-data">(.*?)</script>'

# a tiny DOM-free sandbox: the page script runs in node with a document that has only the data element,
# and the runner asks window.__avail for lines, kinds, table rows and box suffixes
NODE_RUNNER = r"""
const fs = require('fs'), vm = require('vm');
const [, , scriptPath, dataPath, queryPath] = process.argv;
const json = fs.readFileSync(dataPath, 'utf8'), q = JSON.parse(fs.readFileSync(queryPath, 'utf8'));
const doc = { readyState: 'complete', getElementById: id => (id === 'avail-data' ? { textContent: json } : null),
              querySelectorAll: () => [], addEventListener() {} };
const ctx = { document: doc, setTimeout: () => 0 };
ctx.window = ctx;
vm.createContext(ctx);
vm.runInContext(fs.readFileSync(scriptPath, 'utf8'), ctx);
const A = ctx.__avail, out = { lines: {}, kinds: {}, groups: {}, rows: {}, suffix: {} };
for (const id of q.cards) {
  const ns = A.names(id);
  out.lines[id] = A.lines(ns).map(l => (l[0] ? l[0] + ' ' + l[1] : l[1]));
  out.kinds[id] = A.kind(ns);
  out.groups[id] = A.groups(ns);
}
for (const n of q.rows) out.rows[n] = A.rows(n);
for (const k of Object.keys(q.boxes)) out.suffix[k] = A.suffix(q.boxes[k]);
out.alt = {};
for (const n of Object.keys(A.data.a || {})) out.alt[n] = A.alt(n);
out.hook = typeof A.draw === 'function' && 'popover' in A;
out.systems = A.data.s.length;
process.stdout.write(JSON.stringify(out));
"""


def script_body():
    return A.AVAIL_SCRIPT[len("<script>"):-len("</script>")]


def run_script(json_text, cards, rows=(), boxes=None):
    """The page script's answers for `cards`, `rows` and `boxes` ({key: [card id, ...]}), from node."""
    with tempfile.TemporaryDirectory() as d:
        paths = {}
        for name, text in (("avail.js", script_body()), ("data.json", json_text), ("run.js", NODE_RUNNER),
                           ("q.json", json.dumps({"cards": list(cards), "rows": list(rows), "boxes": boxes or {}}))):
            paths[name] = os.path.join(d, name)
            Path(paths[name]).write_text(text, encoding="utf-8")
        r = subprocess.run(["node", paths["run.js"], paths["avail.js"], paths["data.json"], paths["q.json"]],
                           capture_output=True, text=True, timeout=120)
        if r.returncode:
            raise AssertionError(r.stderr)
        return json.loads(r.stdout)


def expected_suffix(kinds):
    """Design 5.3: count the box's cards, a card once; "not on every system" wins when both kinds apply."""
    parts = []
    if kinds.count("install"):
        parts.append(f"{kinds.count('install')} install first")
    if kinds.count("differ"):
        parts.append(f"{kinds.count('differ')} not on every system")
    return "".join(" · " + p for p in parts)


KIND_WORD = {"n": "differ", "i": "install", "": ""}
JS_ROWS = dict(ROWS, ex2=["extra:contrib:z", "y", "y"], combo1=["pkg:t", "pkg:t", "pkg:t"],
               cl1=["clash:vendor", "vendor", "vendor"], cl2=["clash:vendor", "vendor", "vendor"])
JS_CARDS = ("# Net\n\n" + "".join(f"### {n} — t\nMatch: {n}\n\nbody\n\n" for n in
                                  ("r1", "r2", "r3", "packer", "fine2", "ex2", "nmap", "lsx", "ss", "unk"))
            + "### pqr — names\nMatch: p, q, r\n\nbody\n\n### combo — both kinds\nMatch: combo1, sudo\n\nbody\n\n"
            "### allfine — fine\nMatch: r, fine2, ss\n\nbody\n\n### shared — one row, three names\nMatch: p, q, r1, r\n\nbody\n\n"
            "### clc — two clash names, same cells\nMatch: cl1, cl2\n\nbody\n")


@unittest.skipUnless(shutil.which("node"), "node not installed")
class PageScript(unittest.TestCase):
    """The page script (AVAIL_SCRIPT) run in node against a payload: its lines and kinds are card_lines() and
    card_kind(), its table rows follow the controller's wording, its box suffix counts cards."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        d = cls.tmp.name
        make_tree(d, rows=JS_ROWS)
        os.makedirs(os.path.join(d, "commands"))
        Path(d, "commands", "net.md").write_text(JS_CARDS, encoding="utf-8")
        Path(d, "commands", P.EXCLUDED_FAMILIES[0]).write_text("# Other\n\n### sudo — runas\nMatch: runas\n\nbody\n",
                                                               encoding="utf-8")
        Path(d, "roadmap.json").write_text('{"nodes": []}', encoding="utf-8")
        cls.data = A.load(d)
        cls.cards = cd.load_cards(d)[1]
        cls.out = run_script(A.data_json(d), [c["id"][4:] for c in cls.cards] + ["nosuch"],
                             rows=["r1", "r2", "r3", "packer", "fine2", "ex2", "unk", "constructor"],
                             boxes={"b1": ["pqr", "packer", "r", "nosuch"], "b2": ["r1"], "b3": ["nmap", "lsx", "nmap"],
                                    "b4": ["combo"], "b5": ["allfine", "unk", "sudo"], "b6": [], "b7": ["nmap", "r2"]})

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_lines_and_kinds_match_card_lines(self):
        for c in self.cards:
            cid = c["id"][4:]
            with self.subTest(card=cid):
                self.assertEqual(self.out["lines"][cid], A.card_lines(c, self.data))
                self.assertEqual(KIND_WORD[self.out["kinds"][cid]], A.card_kind(c, self.data))
        self.assertEqual(self.out["lines"]["sudo"], [])       # an excluded card ("x") gets nothing
        self.assertEqual(self.out["lines"]["nosuch"], [])
        self.assertEqual(self.out["lines"]["allfine"], ["On every system checked ✓"])
        self.assertEqual(self.out["lines"]["pqr"], ["p, q: Not installed on Beta, Gamma (install p)"])
        self.assertEqual(self.out["systems"], 3)
        self.assertTrue(self.out["hook"])                     # draw() and the popover hook for Task 3

    def test_table_rows_wording(self):
        rows = self.out["rows"]
        self.assertEqual(rows["r1"], [["Alpha Linux 1", [["t", "yes, as root only"]]],
                                      ["Beta 2", [["t", "BusyBox version"]]],
                                      ["Gamma 3", [["t", "bash builtin (this system's shell is not bash)"]]]])
        self.assertEqual(rows["r2"], [["Alpha Linux 1", [["c", "pm-a-1 install x"]]],
                                      ["Beta 2", [["c", "pm-b-2 install x"]]],
                                      ["Gamma 3", [["e", "on the fresh cloud image:"], ["c", "enable-contrib-now"],
                                                   ["t", "then"], ["c", "pm-c-3 install x"]]]])
        self.assertEqual(rows["r3"], [["Alpha Linux 1", [["t", "from its vendor's repository"]]],
                                      ["Beta 2", [["t", "another family's tool"]]],
                                      ["Gamma 3", [["t", "not packaged"]]]])
        # the clash row shows the whole clash part of the sentence, reason verbatim; the others their own words
        self.assertEqual(rows["packer"], [
            ["Alpha Linux 1", [["t", 'a different program answers to "packer". cracklib <owns> /usr/sbin/packer'
                                     ' & "more"[31m. Get the intended tool: from its vendor\'s repository']]],
            ["Beta 2", [["t", "from its vendor's repository"]]], ["Gamma 3", [["t", "from its vendor's repository"]]]])
        # "?" leaves the row out; y and sh read yes / shell builtin
        self.assertEqual(rows["fine2"], [["Alpha Linux 1", [["t", "yes"]]], ["Beta 2", [["t", "yes"]]]])
        self.assertEqual(rows["unk"], [])
        # an extra: cell on a system with no enable command: no "fresh cloud image" label, the repository in words
        self.assertEqual(rows["ex2"][0], ["Alpha Linux 1", [["c", "pm-a-1 install z"], ["t", "from contrib"]]])
        self.assertEqual(rows["ex2"][1:], [["Beta 2", [["t", "yes"]]], ["Gamma 3", [["t", "yes"]]]])
        # a prototype name is not a row
        self.assertEqual(rows["constructor"], [])

    def test_names_sharing_a_row_share_one_table(self):
        g = self.out["groups"]
        self.assertEqual(g["pqr"], [["p", "q"]])                          # r is fine: no block
        self.assertEqual(g["shared"], [["p", "q"], ["r1"]])               # one table for p and q, one for r1
        self.assertEqual(g["clc"], [["cl1"], ["cl2"]])                    # a clash name is always alone
        self.assertEqual(g["allfine"], [])
        self.assertEqual(g["sudo"], [])
        # the groups are exactly the card's lines, in the same order
        for c in self.cards:
            cid = c["id"][4:]
            lines = [ln for ln in A.card_lines(c, self.data) if ln != A.ALL_FINE]
            with self.subTest(card=cid):
                self.assertEqual([", ".join(ns) + ": " for ns in g[cid]], [ln[:ln.index(": ") + 2] for ln in lines])

    def test_enable_command_only_on_its_own_extra_cell(self):
        for name, rws in self.out["rows"].items():
            for label, parts in rws:
                if ["c", "enable-contrib-now"] in parts:
                    self.assertEqual((name, label), ("r2", "Gamma 3"))

    def test_box_suffix_counts_cards(self):
        s = self.out["suffix"]
        self.assertEqual(s["b1"], " · 1 install first · 1 not on every system")
        self.assertEqual(s["b2"], "")
        self.assertEqual(s["b3"], " · 1 install first · 1 not on every system")   # nmap counted once
        self.assertEqual(s["b4"], " · 1 not on every system")                     # both kinds: counts as "not on every"
        self.assertEqual(s["b5"], "")
        self.assertEqual(s["b6"], "")
        self.assertEqual(s["b7"], " · 2 install first")                         # r2 is nowhere present
        self.assertEqual(expected_suffix(["install", "differ", ""]), " · 1 install first · 1 not on every system")


# a tiny fake DOM for the popover: elements with children, attributes, listeners on window, a fixed box size
POPOVER_RUNNER = r"""
const fs = require('fs'), vm = require('vm');
const [, , scriptPath, dataPath] = process.argv;
const json = fs.readFileSync(dataPath, 'utf8'), made = [], removedWith = [];
class El {
  constructor(tag, fake) { this.tagName = tag.toUpperCase(); this.children = []; this.parentNode = null; this.attrs = {};
    this.style = {}; this.className = ''; this._t = null; this.ls = {}; if (!fake) made.push(this); }
  set textContent(t) { this._t = String(t); this.children = []; }
  get textContent() { return this._t != null ? this._t : this.children.map(c => c.textContent).join(''); }
  appendChild(c) { if (c.parentNode && c.remove) c.remove(); c.parentNode = this; this.children.push(c); return c; }
  remove() { const p = this.parentNode;   // a browser fires focusout, synchronously, when the focused element goes
    if (p && this.contains(doc.activeElement)) { const a = doc.activeElement; doc.activeElement = null;
      if (this.attrs.role === 'dialog') removedWith.push(Object.values(ls).reduce((n, l) => n + l.length, 0));
      fire('focusout', { target: a, relatedTarget: null }); }
    if (p) { p.children = p.children.filter(x => x !== this); this.parentNode = null; } }
  contains(n) { for (; n; n = n.parentNode) if (n === this) return true; return false; }
  get isConnected() { return doc.body.contains(this); }
  setAttribute(k, v) { this.attrs[k] = String(v); }
  getAttribute(k) { return k in this.attrs ? this.attrs[k] : null; }
  addEventListener(t, f) { (this.ls[t] = this.ls[t] || []).push(f); }
  querySelector() { return null; }
  querySelectorAll() { return []; }
  closest() { return null; }
  prepend(c) { c.parentNode = this; this.children.unshift(c); return c; }
  focus() { doc.activeElement = this; }
  getBoundingClientRect() { return this.rect || { left: 0, top: 0, right: 0, bottom: 0, width: 0, height: 0 }; }
  get offsetWidth() { return 300; }
  get offsetHeight() { return 200; }
}
const doc = { readyState: 'complete', activeElement: null, body: new El('body', 1),
  getElementById: id => (id === 'avail-data' ? { textContent: json } : null), querySelectorAll: () => [],
  addEventListener() {}, createElement: t => new El(t), createTextNode: t => ({ textContent: String(t), nodeType: 3 }) };
const ls = {};
const timers = [], ctx = { document: doc, setTimeout: f => timers.push(f), innerWidth: 800, innerHeight: 600,
  addEventListener: (t, f) => { (ls[t] = ls[t] || []).push(f); },
  removeEventListener: (t, f) => { ls[t] = (ls[t] || []).filter(x => x !== f); } };
ctx.window = ctx;
vm.createContext(ctx);
vm.runInContext(fs.readFileSync(scriptPath, 'utf8'), ctx);
const fire = (t, ev) => (ls[t] || []).slice().forEach(f => f(ev));
const btn = rect => { const b = new El('button', 1); b.rect = rect; doc.body.appendChild(b); return b; };
const A = ctx.__avail, body = doc.body, out = {};
const at = btn({ left: 700, top: 500, right: 760, bottom: 518, width: 60, height: 18 });
const at2 = btn({ left: 10, top: 40, right: 70, bottom: 58, width: 60, height: 18 });
const p1 = A.popover('sudo', at);
out.open = { body: p1.parentNode === body, role: p1.getAttribute('role'), label: p1.getAttribute('aria-label'),
  text: p1.textContent, focus: doc.activeElement === p1, expanded: at.getAttribute('aria-expanded'),
  left: parseFloat(p1.style.left), top: parseFloat(p1.style.top) };
out.noIndex = made.every(e => / ?no-index( |$)/.test(e.className) && e.className.startsWith('no-index'));
out.made = made.length;
const p2 = A.popover('nmap', at2);
out.single = !p1.parentNode && p2.parentNode === body && at.getAttribute('aria-expanded') === 'false';
out.p2 = { left: parseFloat(p2.style.left), top: parseFloat(p2.style.top) };
const k = { key: 'a', preventDefault() { this.d = 1; }, stopPropagation() { this.s = 1; } };
fire('keydown', k);
out.otherKey = !!p2.parentNode && !k.s;
const esc = { key: 'Escape', preventDefault() { this.d = 1; }, stopPropagation() { this.s = 1; } };
fire('keydown', esc);
out.escape = { closed: !p2.parentNode, focus: doc.activeElement === at2, stopped: !!esc.s && !!esc.d };
const p3 = A.popover('sudo', at);
fire('pointerdown', { target: p3.children[0] });
out.insideKeeps = !!p3.parentNode;
fire('pointerdown', { target: at });
out.anchorKeeps = !!p3.parentNode;
doc.activeElement = null;
fire('pointerdown', { target: body });
out.outside = { closed: !p3.parentNode, focus: doc.activeElement === at };
const p4 = A.popover('sudo', at);
doc.activeElement = p4;
const again = A.popover('sudo', at);
out.toggle = { closed: !p4.parentNode, ret: again, focus: doc.activeElement === at };
const p5 = A.popover('sudo', at), x5 = p5.children[p5.children.length - 1], other = btn({});
fire('focusout', { target: x5, relatedTarget: p5.children[0] });
fire('focusout', { target: x5, relatedTarget: at });
out.focusKeeps = !!p5.parentNode;
doc.activeElement = x5;
fire('focusout', { target: x5, relatedTarget: other });
out.focusDeferred = doc.activeElement !== at;                   // the move finishes first
timers.splice(0).forEach(f => f());
out.focusLeaves = { closed: !p5.parentNode, focus: doc.activeElement === at, expanded: at.getAttribute('aria-expanded') };
const p7 = A.popover('sudo', at);
doc.activeElement = null;
fire('focusout', { target: p7, relatedTarget: null });          // Tab past the last control leaves the page
timers.splice(0).forEach(f => f());
out.focusOffPage = { closed: !p7.parentNode, focus: doc.activeElement === at };
const key = (target, shiftKey) => ({ key: 'Tab', target, shiftKey, preventDefault() { this.d = 1; }, stopPropagation() {} });
const p8 = A.popover('sudo', at), x8 = p8.children[p8.children.length - 1];
const tabIn = key(p8, false);                                   // Tab from the box itself: on to its first control
fire('keydown', tabIn);
doc.activeElement = x8;
const tabX = key(x8, false);                                    // Tab past ×: closed before the browser moves focus
fire('keydown', tabX);
out.tabPast = { keepsFirst: !tabIn.d, closed: !p8.parentNode, prevented: !!tabX.d, focus: doc.activeElement === at,
  timers: timers.length };
const p9 = A.popover('sudo', at), x9 = p9.children[p9.children.length - 1];
doc.activeElement = x9;                                         // × is the first control here (the fake finds no other)
const back = key(x9, true);
fire('keydown', back);
const p10 = A.popover('sudo', at), backBox = key(p10, true);    // Shift+Tab from the box itself
fire('keydown', backBox);
out.shiftTab = { closed: !p9.parentNode && !p10.parentNode, prevented: !!back.d && !!backBox.d,
  focus: doc.activeElement === at, timers: timers.length };
const p11 = A.popover('sudo', at), x11 = p11.children[p11.children.length - 1];
doc.activeElement = x11;
fire('resize', {});                                             // shut(0) with focus inside: no focus sent anywhere
timers.splice(0).forEach(f => f());
out.shutNoFocus = { closed: !p11.parentNode, focus: doc.activeElement };
out.removedWith = removedWith;
other.remove();
const p6 = A.popover('sudo', at2);
at2.remove();
doc.activeElement = p6;
fire('keydown', { key: 'a', preventDefault() {}, stopPropagation() {} });
out.detached = { closed: !p6.parentNode, focus: doc.activeElement === at2 };
body.appendChild(at2);
out.listeners = Object.values(ls).reduce((n, a) => n + a.length, 0);
out.unknown = A.popover('nosuch', at);
/* part 3: the alternative's line in a popover and on cards, as a tree; and the text a search index would see */
const dump = e => (e.nodeType === 3 ? ['#', e.textContent]
  : [e.tagName.toLowerCase(), e.className, e._t != null ? e._t : e.children.map(dump)]);
const indexed = e => (e.nodeType === 3 ? e.textContent : /(^| )no-index( |$)/.test(e.className) ? ''
  : e._t != null ? e._t : e.children.map(indexed).join(''));
const pa = A.popover('lsx', at);
out.altPop = dump(pa);
A.popover('lsx', at);
out.altPopClosed = !pa.parentNode;
out.cards = {}; out.indexed = {};
for (const id of ['pqr', 'lsx', 'allfine', 'r1']) {
  const c = new El('div', 1), b = new El('p', 1);
  c.id = 'cmd-' + id; b.textContent = 'card body'; c.appendChild(b);
  A.draw(c);
  out.cards[id] = dump(c); out.indexed[id] = indexed(c);
}
out.left = Object.values(ls).reduce((n, a) => n + a.length, 0) + body.children.length;
process.stdout.write(JSON.stringify(out));
"""


POP_ALT = "ss -o '<a&b> `q`' \"x\""          # markup, quotes and backticks: they must reach the page as text
POP_DASH_NOTE = 'Gamma <b>uses</b> & "other" `x`'
POP_ALT_ROWS = (("sudo", "-", "-", POP_DASH_NOTE), ("lsx", POP_ALT, "", ALT_NOTE_P),
                ("p", "ss -p", "", "p note"), ("r", "ss -r", "", "r is fine everywhere"))


def av_alt(n, entry, prefix=False):
    """The tree of one alternative's line, as the page must draw it: avail_site.alt_parts() placed with mk()."""
    kids = ([["b", "no-index", n + ":"], ["#", " "]] if prefix else []) + [
        ["code", "no-index", t] if k == "c" else ["#", t] for k, t in A.alt_parts(entry)]
    return ["p", "no-index av-alt", kids]


@unittest.skipUnless(shutil.which("node"), "node not installed")
class Popover(unittest.TestCase):
    """window.__avail.popover(name, button), run in node with a tiny fake DOM: the name's card line and the
    all-systems table in a role="dialog" box, one at a time, kept in the viewport, closed by Escape, an outside
    click or a second click on its button, focus back on the button."""

    @classmethod
    def setUpClass(cls):
        with tempfile.TemporaryDirectory() as d:
            make_tree(d, rows=JS_ROWS)
            os.makedirs(os.path.join(d, "commands"))
            Path(d, "commands", "net.md").write_text(JS_CARDS, encoding="utf-8")
            Path(d, "roadmap.json").write_text(json.dumps({"nodes": [{"id": "t", "commands": ["sudo ss -ltn"]}]}),
                                               encoding="utf-8")
            Path(d, "availability_alt.tsv").write_text(alt_text(POP_ALT_ROWS), encoding="utf-8")
            Path(d, "availability_alt_proof.tsv").write_text(proof_text(
                {n: (alt, ["ok"] * 3) for n, alt, _, _ in POP_ALT_ROWS if alt != "-"}), encoding="utf-8")
            cls.data = A.load(d)
            paths = {}
            for name, text in (("avail.js", script_body()), ("data.json", A.data_json(d)), ("run.js", POPOVER_RUNNER)):
                paths[name] = os.path.join(d, name)
                Path(paths[name]).write_text(text, encoding="utf-8")
            r = subprocess.run(["node", paths["run.js"], paths["avail.js"], paths["data.json"]],
                               capture_output=True, text=True, timeout=120)
            if r.returncode:
                raise AssertionError(r.stderr)
            cls.out = json.loads(r.stdout)

    def test_content_is_the_card_line_and_the_table(self):
        o = self.out["open"]
        self.assertTrue(o["body"])
        self.assertEqual(o["role"], "dialog")
        self.assertIn("sudo", o["label"])
        self.assertIn("sudo: " + A.sentence("sudo", self.data), o["text"])
        self.assertEqual(A.sentence("sudo", self.data), "Not installed on Gamma (install sudo)")
        for label in LABELS.values():                       # the all-systems table: every probed system, full label
            self.assertIn(label, o["text"])
        self.assertIn("pm-c-3 install sudo", o["text"])
        self.assertTrue(o["focus"])
        self.assertEqual(o["expanded"], "true")
        self.assertTrue(self.out["noIndex"])
        self.assertGreater(self.out["made"], 5)

    def test_kept_inside_the_viewport(self):
        o, p2 = self.out["open"], self.out["p2"]
        self.assertGreaterEqual(o["left"], 8)
        self.assertLessEqual(o["left"] + 300, 800 - 8)
        self.assertGreaterEqual(o["top"], 8)
        self.assertLessEqual(o["top"] + 200, 600 - 8)
        self.assertLess(o["top"], 500)                      # no room below the button: above it
        self.assertEqual((p2["left"], p2["top"]), (10, 58 + 6))  # room below: under the button, aligned to it

    def test_one_at_a_time_and_how_it_closes(self):
        o = self.out
        self.assertTrue(o["single"])
        self.assertTrue(o["otherKey"])
        self.assertEqual(o["escape"], {"closed": True, "focus": True, "stopped": True})
        self.assertTrue(o["insideKeeps"])
        self.assertTrue(o["anchorKeeps"])
        self.assertEqual(o["outside"], {"closed": True, "focus": True})
        self.assertEqual(o["toggle"], {"closed": True, "ret": None, "focus": True})
        self.assertTrue(o["focusKeeps"])                     # focus moving inside the box or to its button
        self.assertEqual(o["focusLeaves"], {"closed": True, "focus": True, "expanded": "false"})
        self.assertEqual(o["focusOffPage"], {"closed": True, "focus": True})
        self.assertTrue(o["focusDeferred"])
        # Tab past × and Shift+Tab before the first control: the move is cancelled and focus goes straight back
        self.assertEqual(o["tabPast"], {"keepsFirst": True, "closed": True, "prevented": True, "focus": True, "timers": 0})
        self.assertEqual(o["shiftTab"], {"closed": True, "prevented": True, "focus": True, "timers": 0})
        self.assertEqual(o["shutNoFocus"], {"closed": True, "focus": None})   # shut(0) returns no focus
        self.assertTrue(o["removedWith"])                    # every box removed while holding focus ...
        self.assertEqual(set(o["removedWith"]), {0})         # ... had its window listeners removed first
        self.assertEqual(o["detached"], {"closed": True, "focus": False})   # its button gone: closed, focus not sent there
        self.assertEqual(o["listeners"], 0)                 # every window listener removed on close
        self.assertIsNone(o["unknown"])
        self.assertEqual(o["left"], 2)                      # only the two buttons are left in the body

    def test_popover_line_sits_under_the_words_line(self):
        sudo = self.out["open"]["text"]
        line = "sudo: " + A.sentence("sudo", self.data)
        self.assertIn(line + A.ALT_NO + POP_DASH_NOTE, sudo)    # the next element after the word's line
        kids = self.out["altPop"][2]
        self.assertEqual(kids[0][1], "no-index av-line")
        self.assertEqual(kids[1], av_alt("lsx", [POP_ALT, ALT_NOTE_P]))
        self.assertEqual(kids[1][2], [["#", "Works everywhere: "], ["code", "no-index", POP_ALT],
                                      ["#", " (" + ALT_NOTE_P + ")"]])   # markup, quotes, backtick: text only
        self.assertEqual(kids[2][1], "no-index av-tables")
        self.assertTrue(self.out["altPopClosed"])

    def test_card_line_sits_under_the_words_line(self):
        cards = self.out["cards"]
        box = cards["pqr"][2][0]                               # no heading in the fake card: put first
        self.assertEqual(box[1], "no-index cmd-avail")
        lines = box[2]
        self.assertEqual(lines[0][2][0], ["b", "no-index", "p, q:"])
        # a line shared by several names says which name the alternative is for
        self.assertEqual(lines[1], av_alt("p", ["ss -p", "p note"], prefix=True))
        self.assertEqual(lines[2][1], "no-index av-all")
        self.assertEqual(len(lines), 3)                        # q has no row: nothing for it
        self.assertEqual(cards["lsx"][2][0][2][1], av_alt("lsx", [POP_ALT, ALT_NOTE_P]))
        # r has a proven alternative but no exception line: the all-fine card shows only its own line
        allfine = cards["allfine"][2][0][2]
        self.assertEqual([k[1] for k in allfine], ["no-index av-line"])
        # r1 has an exception line but no alternative row: nothing added
        self.assertNotIn("av-alt", json.dumps(cards["r1"]))

    def test_search_never_sees_the_alternatives(self):
        for cid, text in self.out["indexed"].items():
            with self.subTest(card=cid):
                self.assertEqual(text, "card body")
        self.assertIn("Works everywhere", json.dumps(self.out["cards"]))   # it is drawn, inside no-index elements only


# Task 4: draw cards and popovers in the fake DOM and read back every line drawn under a word's line
TIPS_RUNNER = POPOVER_RUNNER[:POPOVER_RUNNER.index("const p1 = ")] + r"""
const q = JSON.parse(fs.readFileSync(process.argv[4], 'utf8'));
const dump = e => (e.nodeType === 3 ? ['#', e.textContent]
  : [e.tagName.toLowerCase(), e.className, e._t != null ? e._t : e.children.map(dump)]);
const indexed = e => (e.nodeType === 3 ? e.textContent : /(^| )no-index( |$)/.test(e.className) ? ''
  : e._t != null ? e._t : e.children.map(indexed).join(''));
out.cards = {}; out.indexed = {}; out.pops = {};
for (const id of q.cards) {
  const c = new El('div', 1), b = new El('p', 1);
  c.id = 'cmd-' + id; b.textContent = 'card body'; c.appendChild(b);
  A.draw(c);
  out.cards[id] = dump(c); out.indexed[id] = indexed(c);
}
for (const n of q.pops) {
  const p = A.popover(n, at);
  out.pops[n] = p ? dump(p) : null;
  A.popover(n, at);
}
out.noIndex = made.every(e => /(^| )no-index( |$)/.test(e.className) && e.className.startsWith('no-index'));
out.made = made.length;
process.stdout.write(JSON.stringify(out));
"""


def run_tips(json_text, cards, pops):
    with tempfile.TemporaryDirectory() as d:
        paths = {}
        for name, text in (("avail.js", script_body()), ("data.json", json_text), ("run.js", TIPS_RUNNER),
                           ("q.json", json.dumps({"cards": list(cards), "pops": list(pops)}))):
            paths[name] = os.path.join(d, name)
            Path(paths[name]).write_text(text, encoding="utf-8")
        r = subprocess.run(["node", paths["run.js"], paths["avail.js"], paths["data.json"], paths["q.json"]],
                           capture_output=True, text=True, timeout=300)
        if r.returncode:
            raise AssertionError(r.stderr)
        return json.loads(r.stdout)


def drawn_lines(box):
    """[[names of a word's line, [[class, name prefix or None, parts], ...]], ...] from a dumped .cmd-avail box:
    each .av-line, then the .av-alt / .av-tip lines drawn under it, read back as [kind, text] parts ("t" a text
    node, "c" code, "e" the .av-e span). A row's (.av-tip) one-space separators are checked and dropped."""
    out = []
    for tag, cls, kids in box[2]:
        if cls == "no-index av-line":
            out.append([kids[0][2][:-1].split(", ") if kids and kids[0][0] == "b" else [], []])
        elif cls in ("no-index av-alt", "no-index av-tip"):
            pre = None
            if kids and kids[0][0] == "b":
                assert kids[0][1] == "no-index" and kids[1] == ["#", " "], kids
                pre, kids = kids[0][2], kids[2:]
            parts = [["t", k[1]] if k[0] == "#" else ["c" if k[0] == "code" else "e", k[2]] for k in kids]
            for k in kids:
                assert k[0] == "#" or k[1] == ("no-index av-e" if k[0] == "span" else "no-index"), k
            if cls.endswith("av-tip"):
                assert all(p == ["t", " "] for p in parts[1::2]), parts
                parts = parts[::2]
            out[-1][1].append([cls[len("no-index "):], pre, parts])
    return out


def want_lines(names, data, t, a):
    """What the page must draw under the line of `names`: tip_parts() of each name, in order; the first line of
    a name is headed by it when the line has several names; a later line of more than one part is a row."""
    out = []
    for n in names:
        for j, parts in enumerate(A.tip_parts(n, data, t, a)):
            out.append(["av-tip" if j and len(parts) > 1 else "av-alt", n + ":" if not j and len(names) > 1 else None,
                        parts])
    return out


SYN_TIP_ALT = (("p", "-", "-", "p note"), ("q", "-", "-", "q note"), ("sudo", "-", "-", "sudo note"))
SYN_TIPS = (("p", "c-3,b-2", "pp FILE", "p's own tool", "FILE=/etc/passwd", "="),
            ("q", "c-3", "qq", "q's own tool", "", "="), ("q", "a-1", "qa -x", "another", "", "="))


@unittest.skipUnless(shutil.which("node"), "node not installed")
class TipsPage(unittest.TestCase):
    """The page script draws, under each word's line on every card and in every popover, exactly tip_parts():
    the committed data with every tip proven, and a synthetic card whose two words share a line."""

    @classmethod
    def setUpClass(cls):
        cls.runs = {}
        with tempfile.TemporaryDirectory() as d:
            real_tree(d, cards=True)
            Path(d, A.TIPS_PROOF_FILE).write_text(every_tip_ok(d)[0], encoding="utf-8")
            cls.runs["real"] = cls.run_tree(d)
        with tempfile.TemporaryDirectory() as d:
            make_alt_tree(d, alt=alt_text(SYN_TIP_ALT), proof=False)
            Path(d, P.TIPS_FILE).write_text(tips_text(SYN_TIPS), encoding="utf-8")
            Path(d, A.TIPS_PROOF_FILE).write_text(tips_proof_text(
                {f"{r[0]}.{k}": {"command": P.substitute(r[2], dict(v.split("=") for v in r[4].split())),
                                 "status": {i: "ok" for i in r[1].split(",")}}
                 for k, r in ((1, SYN_TIPS[0]), (1, SYN_TIPS[1]), (2, SYN_TIPS[2]))}, SYS), encoding="utf-8")
            cls.runs["synthetic"] = cls.run_tree(d)

    @staticmethod
    def run_tree(d):
        data, pl = A.load(d), json.loads(A.data_json(d))
        words = set(pl["t"]) | set(pl["a"])
        cards = [c["id"][4:] for c in cd.load_cards(d)[1] if words & set(_page_names(pl, c["id"][4:]))]
        return data, pl, cards, sorted(words & set(pl["n"])), run_tips(json.dumps(pl), cards, sorted(words & set(pl["n"])))

    def test_page_draws_tip_parts_for_every_card(self):
        seen = set()
        for which, (data, pl, cards, pops, out) in self.runs.items():
            boxes = [("card " + c, out["cards"][c][2][0]) for c in cards if len(out["cards"][c][2]) > 1]
            boxes += [("popover " + n, out["pops"][n]) for n in pops if out["pops"][n]]
            self.assertGreater(len(boxes), 2, which)
            for where, box in boxes:
                for names, got in drawn_lines(box):
                    with self.subTest(tree=which, at=where, names=names):
                        self.assertEqual(got, want_lines(names, data, pl["t"], pl["a"]))
                    seen.update(p[1] for _, _, parts in got for p in parts)
        # every kind of line was drawn somewhere: headers, a tip row, an install row with its enable command
        for text in (A.TIPS_HEAD, A.TIPS_OR_INSTALL, A.TIPS_INSTALL, "wget -qO- URL", "doas apk add curl",
                     "on the fresh cloud image:", "Works everywhere: ", "Rocky, Fedora:", "Beta, Gamma:"):
            self.assertIn(text, seen)

    def test_tips_of_two_words_on_one_line_are_headed_by_each_word(self):
        data, pl, cards, pops, out = self.runs["synthetic"]
        [(names, got)] = drawn_lines(out["cards"]["pq"][2][0])
        self.assertEqual(names, ["p", "q"])
        self.assertEqual([(g[0], g[1]) for g in got if g[1]], [("av-alt", "p:"), ("av-alt", "q:")])
        self.assertEqual(got[0][2], [["t", A.TIPS_HEAD]])
        self.assertEqual(got[1][2], [["t", "Beta, Gamma:"], ["c", "pp FILE"], ["t", "p's own tool"]])
        # q's rows in file order; its install rows from the same row as p's
        q = [g[2] for g in got[got.index(next(g for g in got if g[1] == "q:")):]]
        self.assertEqual(q[1:3], [[["t", "Gamma:"], ["c", "qq"], ["t", "q's own tool"]],
                                  [["t", "Alpha:"], ["c", "qa -x"], ["t", "another"]]])
        self.assertEqual(q[3:], [[["t", "Or install it:"]], [["t", "Beta:"], ["c", "pm-b-2 install p"]],
                                 [["t", "Gamma:"], ["c", "pm-c-3 install p"]]])
        # the popover of sudo (a key command's wrapper, no tips): its note, then Install it: and Gamma's row
        sudo = drawn_lines(out["pops"]["sudo"])
        self.assertEqual(sudo, [[["sudo"], [["av-alt", None, [["t", A.ALT_NO + "sudo note"]]],
                                            ["av-alt", None, [["t", "Install it:"]]],
                                            ["av-tip", None, [["t", "Gamma:"], ["c", "pm-c-3 install sudo"]]]]]])

    def test_tips_not_indexed(self):
        for which, (data, pl, cards, pops, out) in self.runs.items():
            with self.subTest(tree=which):
                self.assertTrue(out["noIndex"])
                self.assertGreater(out["made"], 10)
                for cid, text in out["indexed"].items():
                    self.assertEqual(text, "card body", cid)
                self.assertIn(A.TIPS_HEAD, json.dumps(out["cards"]))     # drawn, inside no-index elements only


class Page(unittest.TestCase):
    """The built index.html (run python3 build_site.py first)."""

    @classmethod
    def setUpClass(cls):
        cls.page = Path(ROOT, "index.html").read_text(encoding="utf-8")

    def test_page_carries_the_data_and_script_once(self):
        for name in ("index.html", "artifact.html"):
            page = Path(ROOT, name).read_text(encoding="utf-8")
            with self.subTest(page=name):
                self.assertEqual(page.count('id="avail-data"'), 1)
                self.assertEqual(page.count(A.AVAIL_SCRIPT), 1)
                self.assertIn(A.AVAIL_CSS, page)
                self.assertIn("window.__avail", page)
                # the data comes after the decoder script (whose box-filling listener must run first)
                self.assertLess(page.index(cd.DECODER_SCRIPT), page.index('id="avail-data"'))
                self.assertLess(page.index('id="avail-data"'), page.index(A.AVAIL_SCRIPT))
                blob = re.search(AVAIL_DATA_RE, page, re.S).group(1)
                self.assertEqual(json.loads(blob), A.payload(ROOT))
                self.assertNotIn("<", blob)

    def test_no_slots_in_the_decoder_markdown(self):
        self.assertNotIn("cmd-avail", cd.decoder_markdown(ROOT))

    def test_availability_text_is_not_in_the_page_source(self):
        rest = re.sub(AVAIL_DATA_RE, "", self.page, flags=re.S).replace(A.AVAIL_SCRIPT, "")
        # only the drawn sentences: the badge words ("install first", ...) may appear in other scripts (Task 3)
        for text in ("Not installed on", "(not packaged)", "not on a normal user's PATH", "a different program answers to",
                     "On every system checked", "BusyBox version (fewer options)", "this system's shell is not bash",
                     "from its vendor's repository", "another family's tool", "on the fresh cloud image",
                     "Works everywhere", "No single command works everywhere"):
            self.assertFalse(text in rest, text)

    def test_script_and_css_rules(self):
        js, css = A.AVAIL_SCRIPT, A.AVAIL_CSS
        self.assertNotIn("innerHTML", js)                    # data strings go in with textContent only
        self.assertNotIn("insertAdjacentHTML", js)
        self.assertEqual(js, page_slim.minify_script(js))    # minified as the project does
        self.assertEqual(css, page_slim.minify_css(css))
        self.assertIn("no-index", js)
        self.assertEqual(js.count("createElement"), 1)       # mk() is the only way an element is made: always no-index
        self.assertIn('e.className = cls ? "no-index " + cls : "no-index";', js)
        self.assertIn('getElementById("avail-data")', js)
        allowed = {"--fg", "--fg-dim", "--border", "--accent", "--accent2", "--danger", "--mark", "--bg2", "--bg3"}
        self.assertTrue(set(re.findall(r"var\((--[\w-]+)", css)) <= allowed, css)
        self.assertNotRegex(css, r"#[0-9a-fA-F]{3,8}\b|rgba?\(|hsla?\(")
        print(f"\n  AVAIL_SCRIPT {len(js.encode())} bytes, AVAIL_CSS {len(css.encode())} bytes, "
              f"data {len(A.data_script(ROOT).encode())} bytes")

    def test_size_budget(self):
        size = os.path.getsize(os.path.join(ROOT, "index.html"))
        self.assertLessEqual(size, PAGE_LIMIT)
        self.assertLess(os.path.getsize(os.path.join(ROOT, "artifact.html")), PAGE_LIMIT)

    def test_assets_fit_part_2_budget(self):
        """Design 2: what part 2 adds to the page (the data, the script, the CSS) stays within 80 KB. Part 2 alone:
        the payload without part 3's "a" and the script and CSS built with alt=False (part 3 has its own budget,
        test_part3_assets_budget). The page as a whole is held only to PAGE_LIMIT, so unrelated growth elsewhere
        does not fail this module."""
        pl = A.payload(ROOT)
        del pl["a"]
        data = json.dumps(pl, separators=(",", ":"), ensure_ascii=False).replace("<", "\\u003c")
        size = sum(len(t.encode()) for t in (data, A.avail_script(alt=False), A.avail_css(alt=False)))
        self.assertLessEqual(size, PAGE_GROWTH_MAX, size)

    @unittest.skipUnless(shutil.which("node"), "node not installed")
    def test_committed_cards_and_boxes_from_the_page_script(self):
        data = A.load(ROOT)
        cards = cd.load_cards(ROOT)[1]
        by_id = {c["id"][4:]: c for c in cards}
        boxes = {}
        for i, ids in enumerate(re.findall(r'<details class="cmd-sec no-index" data-cmds="([^"]*)"', self.page)):
            boxes[str(i)] = ids.split(" ")
        self.assertGreater(len(boxes), 300)
        blob = re.search(AVAIL_DATA_RE, self.page, re.S).group(1)
        out = run_script(blob, list(by_id), boxes=boxes)
        for cid, c in by_id.items():
            with self.subTest(card=cid):
                self.assertEqual(out["lines"][cid], A.card_lines(c, data))
                self.assertEqual(KIND_WORD[out["kinds"][cid]], A.card_kind(c, data))
        for cid, c in by_id.items():
            lines = [ln for ln in A.card_lines(c, data) if ln != A.ALL_FINE]
            with self.subTest(groups=cid):
                self.assertEqual([", ".join(ns) + ": " for ns in out["groups"][cid]],
                                 [ln[:len(", ".join(ns)) + 2] for ln, ns in zip(lines, out["groups"][cid])])
                self.assertEqual(len(out["groups"][cid]), len(lines))
        alts = json.loads(blob)["a"]
        self.assertGreater(len(alts), 0)
        self.assertEqual(out["alt"], {n: A.alt_parts(e) for n, e in alts.items()})
        for k, ids in boxes.items():
            kinds = [A.card_kind(by_id[i], data) if i in by_id else "" for i in dict.fromkeys(ids)]
            with self.subTest(box=k):
                self.assertEqual(out["suffix"][k], expected_suffix(kinds))
        self.assertTrue(any(out["suffix"].values()))


if __name__ == "__main__":
    unittest.main()
