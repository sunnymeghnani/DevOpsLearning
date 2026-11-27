"""Command availability on the site (avail_site.py): the wording, grouping and classification drawn from
availability.tsv. Pure tests: no network, no Docker, nothing from the handbook is executed.

Run: python3 -m unittest tests.test_avail -v
"""
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = str(Path(__file__).resolve().parents[1])
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "labs", "vm"))
import avail_site as A  # noqa: E402
import command_decoder as cd  # noqa: E402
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


def rebuild_lines(pl, card_id):
    """A card's lines from the payload alone, the way the page script must draw them: group the card's names
    (pl["m"]) by row index (pl["n"]) in name order and write "p, q: " + the row's sentence for each group with
    a sentence; "On every system checked ✓" when every name has a probed row and none has a sentence;
    nothing when the card is not in "m" or no name is probed."""
    names = pl["m"].get(card_id) or []
    nsys = len(pl["s"])
    rows = {n: pl["r"][pl["n"][n]] for n in names if n in pl["n"]}
    probed = [n for n in names if n in rows and any(c != "?" for c in rows[n][:nsys])]
    if not probed:
        return []
    groups = {}
    for n in names:
        if n in rows and rows[n][nsys]:
            groups.setdefault(pl["n"][n], []).append(n)
    if not groups:
        return ["On every system checked \u2713"] if len(probed) == len(names) else []
    return [", ".join(ns) + ": " + pl["r"][i][nsys] for i, ns in groups.items()]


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
        for word in ("ubuntu", "debian", "rocky", "fedora", "alpine", "epel", "contrib"):
            self.assertNotIn(word, src)

    def test_payload_synthetic(self):
        here = self.tmp.name
        # payload(here) reads the cards and roadmap from `here`: give it a tiny decoder and roadmap
        os.makedirs(os.path.join(here, "commands"), exist_ok=True)
        Path(here, "commands", "net.md").write_text(
            "# Net\n\n### ss — sockets\nMatch: ss\n\nbody\n\n### packer — images\nMatch: packer\n\nbody\n\n"
            "### pqr — names\nMatch: p, q, r\n\nbody\n\n### unk — not probed\nMatch: unk\n\nbody\n", encoding="utf-8")
        Path(here, "commands", P.EXCLUDED_FAMILIES[0]).write_text(
            "# Other\n\n### nmapw — win\nMatch: nmap\n\nbody\n", encoding="utf-8")
        Path(here, "roadmap.json").write_text(json.dumps({"nodes": [{"id": "t", "commands": ["sudo ss -ltnp"]}]}),
                                              encoding="utf-8")
        pl = A.payload(here)
        self.assertEqual(sorted(pl), ["k", "m", "n", "r", "s"])
        self.assertEqual(pl["s"], [["Alpha", "Alpha Linux 1", "pm-a-1 install {pkg}", ""],
                                   ["Beta", "Beta 2", "pm-b-2 install {pkg}", ""],
                                   ["Gamma", "Gamma 3", "pm-c-3 install {pkg}", "enable-contrib-now"]])
        data = A.load(here)
        self.assertEqual(pl["r"], [["y", "pkg:p", "pkg:p", "Not installed on Beta, Gamma (install p)"],
                                   ["clash:vendor", "vendor", "vendor", A.sentence("packer", data)],
                                   ["y", "sh", "y", ""], ["y", "y", "y", ""],
                                   ["y", "y", "pkg:sudo", "Not installed on Gamma (install sudo)"],
                                   ["?", "?", "?", ""]])
        # card names and the wrappers of key commands (sudo); nmap is only on an excluded card
        self.assertEqual(pl["n"], {"p": 0, "packer": 1, "q": 0, "r": 2, "ss": 3, "sudo": 4, "unk": 5})
        self.assertIn('cracklib <owns> /usr/sbin/packer & "more"[31m.', pl["r"][1][3])
        self.assertEqual(pl["m"], {"ss": ["ss"], "packer": ["packer"], "pqr": ["p", "q", "r"]})
        self.assertEqual(pl["k"], {"packer": "i", "pqr": "n"})
        for cid, keys in (("ss", ["ss"]), ("packer", ["packer"]), ("pqr", ["p", "q", "r"]), ("unk", ["unk"])):
            self.assertEqual(rebuild_lines(pl, cid), A.card_lines(card(cid, keys), data), cid)
        # the JSON is safe inside a script element
        self.assertNotIn("</", A.data_json(here))
        json.dumps(pl)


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
            self.assertNotIn(c["id"][len("cmd-"):], pl["m"])
            self.assertNotIn(c["id"][len("cmd-"):], pl["k"])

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

    def test_page_rebuilds_every_card_line_from_the_payload(self):
        pl = A.payload(ROOT)
        for c in self.cards:
            with self.subTest(card=c["id"]):
                self.assertEqual(rebuild_lines(pl, c["id"][len("cmd-"):]), A.card_lines(c, self.data))
        self.assertEqual(sum(1 for c in self.cards if A.card_lines(c, self.data)), len(pl["m"]))
        # every wrapper a key command uses has a row, so the popover has a line
        for w in ("sudo",):
            self.assertIn(w, pl["n"])
            self.assertTrue(pl["r"][pl["n"][w]][len(pl["s"])])

    def test_wrapper_decides_when_the_word_is_only_a_note(self):
        index, sub = cd.key_index(self.cards)
        cmd = "sudo du -xah /var | sort -h | tail -5"
        self.assertEqual(A.effective_word(cmd, index, sub), "du")
        self.assertEqual(A.kind(self.data["table"]["du"]), "note")
        self.assertEqual(A.kind(self.data["table"]["sudo"]), "differ")
        self.assertEqual(A.command_badge(cmd, index, sub, self.data), ("n", "sudo"))

    def test_payload_fits_the_budget(self):
        blob = json.dumps(A.payload(ROOT), separators=(",", ":"), ensure_ascii=False).encode()
        self.assertEqual(len(A.data_json(ROOT).encode()), len(blob) + A.data_json(ROOT).count("<\\/"))
        self.assertLessEqual(len(blob), A.AVAIL_JSON_MAX)


if __name__ == "__main__":
    unittest.main()
