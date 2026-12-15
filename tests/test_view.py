"""The module view (site_view.py): one module shown at a time.

Core runs the view's DOM-free decisions (window.__viewCore) in node, so it runs on the host.
BuiltPage reads the built index.html and artifact.html; it imports build_site, which needs the
markdown library, so it runs in the Docker gate.
"""
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIX = ROOT / "tests" / "fixtures"
PAGES = ("index.html", "artifact.html")
sys.path.insert(0, str(ROOT))

import site_view  # noqa: E402

build_site = focus_site = backnav_site = None   # imported in BuiltPage.setUpClass (build_site needs markdown)

# one node process answers every call: a JSON line [name, args] in, a JSON line out
NODE_RUNNER = r"""
const core = require(process.argv[2]);
const hist = { throws: { pushState() { throw new Error("blocked"); } }, missing: {}, ok: { pushState() {} } };
require("readline").createInterface({ input: process.stdin }).on("line", line => {
  let out;
  try {
    const [name, args] = JSON.parse(line);
    out = { v: name === "pushWith" ? core.push(hist[args[0]], "#m01") : core[name](...args) };
  } catch (e) { out = { error: String(e && e.stack || e) }; }
  process.stdout.write(JSON.stringify(out.v === undefined && !out.error ? { v: null } : out) + "\n");
});
"""


class NodeCore:
    """Mixin: self.run_core(name, *args) calls window.__viewCore[name](...args) in node."""
    node = None

    @classmethod
    def start_node(cls):
        if not shutil.which("node"):
            return
        cls.tmp = tempfile.TemporaryDirectory()
        d = Path(cls.tmp.name)
        (d / "core.js").write_text(site_view.VIEW_CORE_JS, encoding="utf-8")
        (d / "run.js").write_text(NODE_RUNNER, encoding="utf-8")
        cls.node = subprocess.Popen(["node", str(d / "run.js"), str(d / "core.js")], cwd=d, text=True,
                                    stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

    @classmethod
    def tearDownClass(cls):
        if cls.node:
            cls.node.stdin.close()
            cls.node.wait(timeout=30)
            cls.node.stdout.close()
            cls.node.stderr.close()
            cls.node = None
            cls.tmp.cleanup()

    def run_core(self, name, *args):
        if not self.node:
            self.skipTest("node not installed")
        self.node.stdin.write(json.dumps([name, list(args)]) + "\n")
        self.node.stdin.flush()
        line = self.node.stdout.readline()
        if not line:
            raise AssertionError("node exited: " + self.node.stderr.read())
        out = json.loads(line)
        if "error" in out:
            raise AssertionError(out["error"])
        return out["v"]


@unittest.skipUnless(shutil.which("node"), "node not installed")
class Core(NodeCore, unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.start_node()

    def test_parse(self):
        legacy = {"3": "m03"}
        self.assertEqual(self.run_core("parse", "", legacy), {"kind": "home", "id": ""})
        self.assertEqual(self.run_core("parse", "#%E0%A4%A", legacy)["kind"], "home")
        self.assertEqual(self.run_core("parse", "#m08-dig", legacy), {"kind": "id", "id": "m08-dig"})
        self.assertEqual(self.run_core("parse", "#mod3", legacy), {"kind": "id", "id": "m03"})
        self.assertEqual(self.run_core("parse", "#read.dns.m08-dig", legacy)["kind"], "read")
        for h in ("#map", "#map.dns", "#map/dns", "#drill.x", "#lab.x"):
            self.assertEqual(self.run_core("parse", h, legacy)["kind"], "overlay", h)

    def test_pick(self):                      # Review Focus 1
        P = lambda kind, id="": {"kind": kind, "id": id}  # noqa: E731
        pick = lambda *a: self.run_core("pick", *a)        # noqa: E731
        self.assertEqual(pick(P("id", "m08-dig"), "m08", False, "m-readme"), "m08")
        self.assertEqual(pick(P("id", "main"), None, False, "m-readme"), None)      # skip link: stay
        self.assertEqual(pick(P("id", "gone"), None, True, "m-readme"), "m-readme")  # on load: Home
        self.assertEqual(pick(P("home"), None, False, "m-readme"), "m-readme")
        for kind in ("read", "overlay"):
            self.assertEqual(pick(P(kind), None, False, "m-readme"), None)
            self.assertEqual(pick(P(kind), None, True, "m-readme"), "m-readme")

    def test_target_hash_first_then_saved_spot(self):     # fix round 1: a saved spot can be stale
        spot, none = {"bnY": 402, "bnA": "m03-x"}, {}
        tgt = lambda p, owner, state: self.run_core("target", p, owner, state)  # noqa: E731
        parse = lambda h: self.run_core("parse", h, {"3": "m03"})                # noqa: E731
        # the hash names an element in a module: it wins over the saved spot (backnav still restores: saved)
        self.assertEqual(tgt(parse("#m08-dig"), "m08", spot), {"kind": "id", "id": "m08-dig", "saved": True})
        self.assertEqual(tgt(parse("#mod3"), "m03", spot)["id"], "m03")
        # the hash names nothing in a module: the saved spot decides
        for h in ("", "#read.dns.m08-dig", "#map.dns", "#drill.x", "#lab.x", "#main", "#gone"):
            self.assertEqual(tgt(parse(h), None, spot), {"kind": "id", "id": "m03-x", "saved": True}, h)
        # no spot (or an empty one): the hash as parsed, and no usable hash gives Home
        self.assertEqual(tgt(parse(""), None, {"bnY": 0, "bnA": ""}), {"kind": "home", "id": "", "saved": True})
        for state in (none, None, {"bn": "1.1"}):
            t = tgt(parse(""), None, state)
            self.assertEqual(t, {"kind": "home", "id": "", "saved": False}, state)
            self.assertEqual(self.run_core("pick", t, None, False, "m-readme"), "m-readme")
        t = tgt(parse("#gone"), None, none)
        self.assertEqual(self.run_core("pick", t, None, True, "m-readme"), "m-readme")      # on load: Home
        self.assertEqual(self.run_core("pick", t, None, False, "m-readme"), None)          # after: stay
        # the reviewer's path: leaving focus mode writes #a (module B) on an entry whose saved spot is in module A
        t = tgt(parse("#m14-b-section"), "m14", spot)
        self.assertEqual(self.run_core("pick", t, "m14", False, "m-readme"), "m14")

    def test_sidebar_click_cross_reference_back_shows_module_left(self):   # Review Focus 2; Task 1 review item 1
        parse = lambda h: self.run_core("parse", h, {"3": "m03"})                                  # noqa: E731
        decide = lambda h, owner, state: self.run_core("pick", self.run_core("target", parse(h), owner, state), owner, False, "m-readme")  # noqa: E731
        # the origin entry after a cross-reference out of m14: backnav saved a spot in m14 on it
        spot = {"bnK": "1.1", "bnY": 900, "bnA": "m14-sec", "bnO": 12}
        # sidebar click or Next module: the view pushed "#m14" (open), so the entry names the module left
        self.assertEqual(decide("#m14", "m14", spot), "m14")
        # a search hit without an id: the view pushed its anchor (anchorFor), a heading in the hit's module
        self.assertEqual(decide("#m14-sec", "m14", spot), "m14")
        # why the push is needed: an entry still naming an earlier module would win over the spot (hash first)
        self.assertEqual(decide("#m08-dig", "m08", spot), "m08")

    def test_back_onto_the_load_entry_shows_home(self):       # spec 7.3; Task 1 review item 2; label fixed (M11)
        tgt = lambda state: self.run_core("target", self.run_core("parse", "", {}), None, state)   # noqa: E731
        # the load entry (state null) or one the view pushed ({}): Home, and backnav saved nothing on it
        for state in (None, {}):
            t = tgt(state)
            self.assertEqual(t, {"kind": "home", "id": "", "saved": False}, state)
            self.assertEqual(self.run_core("pick", t, None, False, "m-readme"), "m-readme")
        # left by a sidebar click: the view's own spot (vwY) is on it, so Back returns where the reader was (I4)
        t = tgt({"vwY": 1500})
        self.assertEqual(self.run_core("pick", t, None, False, "m-readme"), "m-readme")
        self.assertEqual(self.run_core("spot", {"vwY": 1500}), 1500)
        # a cross-reference left from it: the spot's module, and backnav restores the scroll
        t = tgt({"bnK": "1.1", "bnY": 640, "bnA": "m-readme-start", "bnO": 0})
        self.assertEqual(t, {"kind": "id", "id": "m-readme-start", "saved": True})
        self.assertEqual(self.run_core("pick", t, "m-readme", False, "m-readme"), "m-readme")

    def test_switch_saves_the_spot_it_leaves(self):           # I4: Back after a sidebar click returns where the reader was
        bn = {"bnK": "1.1", "bnY": 900, "bnA": "m14-sec", "bnO": 12, "bn": "0.9", "bo": {"t": "Kubernetes"}}
        # merged into what is there: backnav's keys are never dropped
        self.assertEqual(self.run_core("mark", bn, 3000), dict(bn, vwY=3000))
        self.assertEqual(self.run_core("mark", None, 3000), {"vwY": 3000})
        self.assertEqual(self.run_core("mark", {"vwY": 10}, 0), {"vwY": 0})
        # what Back restores: a number saved by the view, else nothing (the browser's own restore, backnav's hold)
        self.assertEqual(self.run_core("spot", {"vwY": 3000, "bnY": 4}), 3000)
        self.assertEqual(self.run_core("spot", {"vwY": 0}), 0)
        for state in (None, {}, {"bnY": 900}, {"vwY": "3000"}, {"vwY": None}):
            self.assertIsNone(self.run_core("spot", state), state)

    def test_hidden_next_prev(self):
        order = ["a", "b", "c"]
        self.assertEqual(self.run_core("hidden", order, "b"), ["a", "c"])
        self.assertEqual([self.run_core("next", order, x) for x in order], ["b", "c", None])
        self.assertEqual([self.run_core("prev", order, x) for x in order], [None, "a", "b"])

    def test_push_never_throws(self):
        # run.js builds the two history objects itself; functions cannot cross the JSON boundary
        self.assertEqual(self.run_core("pushWith", "throws"), False)
        self.assertEqual(self.run_core("pushWith", "missing"), False)
        self.assertEqual(self.run_core("pushWith", "ok"), True)

    def test_boot_and_parse_agree_on_overlays(self):
        # VIEW_BOOT_JS repeats parse's overlay rule (it runs in the head, before the core exists): the two must not drift
        rx = re.search(r"!/(\^#\(.*\))/\.test\(h\)", site_view.VIEW_BOOT_JS).group(1)
        for h in ("#m08-dig", "#mod3", "#read.dns.m08-dig", "#map", "#map.dns", "#map/dns", "#mapping", "#drill.x", "#lab.x", "#labs"):
            self.assertEqual(bool(re.search(rx, h)), self.run_core("parse", h, {"3": "m03"})["kind"] == "overlay", h)


class Script(unittest.TestCase):                    # host-runnable: reads site_view only
    def body(self, name):
        return site_view.VIEW_SCRIPT.split("function " + name + "(")[1].split("\nfunction ")[0]

    def test_open_keeps_focus_when_asked(self):                    # I3
        o = self.body("open")
        self.assertTrue(o.startswith("id, keep)"), o[:30])
        self.assertIn("if (!keep) head(id);", o)

    def test_open_saves_the_spot_before_it_pushes(self):           # I4
        o = self.body("open")
        save = re.search(r"try \{ H\.replaceState\(core\.mark\(st\(\), W\.scrollY\), \"\"\); \} catch", o)
        self.assertIsNotNone(save, o)
        self.assertLess(save.start(), o.index("core.push(H,"))      # on the entry being left, before the new one
        self.assertNotIn("history", o)                              # M11: H, as everywhere else in the view

    def test_back_restores_the_saved_spot(self):                   # I4
        s = self.body("sync")
        self.assertIn("y = core.spot(st())", s)
        self.assertIn("if (!initial && y != null) { W.scrollTo(0, y); raf(function () { W.scrollTo(0, y); }); }", s)
        self.assertLess(s.index("show(id)"), s.index("W.scrollTo(0, y)"))   # the module first, then its spot
        self.assertLess(s.index("y != null"), s.index("W.__handbookJump(t.el)"))   # the spot beats the module's top

    def test_docstring_says_back_restores(self):                   # I4: the words match what ships
        doc = site_view.__doc__
        self.assertIn("vwY", doc)
        self.assertNotIn("It saves no spot", doc)


# --------------------------------------------------------------------------- built pages
def main_html(t):
    return t[t.index('<main id="main"'):t.index("</main>")]


def main_ids(t):
    """Every id inside #main, read the way tests/fixtures/main_ids_baseline.txt was written."""
    return set(re.findall(r'\sid="([^"]+)"', main_html(t)))


class _Owners(HTMLParser):
    """id -> the id of the #main > .mod-section it sits in (modules follow each other, never nest)."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.sec, self.owner = None, {}

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "section" and "mod-section" in (a.get("class") or "").split():
            self.sec = a.get("id")
        if a.get("id") and self.sec:
            self.owner.setdefault(a["id"], self.sec)

    handle_startendtag = handle_starttag


def owner_map(t):
    p = _Owners()
    p.feed(main_html(t))
    p.close()
    return p.owner


def legacy_map(t):
    return json.loads(re.search(r"const LEGACY = (\{[^}]*\});", t).group(1))


def scripts(page):
    return re.findall(r"<script>(.*?)</script>", page, re.S)


class BuiltPage(NodeCore, unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        global build_site, focus_site, backnav_site
        import backnav_site  # noqa: F811
        import build_site  # noqa: F811
        import focus_site  # noqa: F811
        cls.pages = {n: (ROOT / n).read_text(encoding="utf-8") for n in PAGES}
        cls.start_node()

    def test_carried_once_and_in_order(self):
        for name, t in self.pages.items():
            self.assertEqual(t.count(site_view.VIEW_SCRIPT), 1, name)
            self.assertIn(site_view.VIEW_CSS, t, name)
            self.assertIn("[data-fx-off]{display:none !important}", t, name)
            self.assertLess(t.index(site_view.VIEW_SCRIPT), t.index(focus_site.FOCUS_SCRIPT), name)
            self.assertLess(t.index(site_view.VIEW_SCRIPT), t.index(backnav_site.BACKNAV_SCRIPT), name)
            self.assertIn("if (window.__view) window.__view.reveal(el);", t, name)

    def test_three_owners(self):
        self.assertIn('"m"', site_view.VIEW_SCRIPT)
        self.assertNotRegex(site_view.VIEW_SCRIPT, r'OFF, "[fl]"\)')
        for owner in ('"f"', '"l"'):
            self.assertIn(owner, focus_site.FOCUS_SCRIPT)
        self.assertIn("W.__view.suspend()", focus_site.FOCUS_SCRIPT)
        self.assertIn("W.__view.resume(a)", focus_site.FOCUS_SCRIPT)

    def test_history_and_hash_calls_are_guarded(self):
        js = site_view.VIEW_SCRIPT
        for line in js.splitlines():
            if "pushState(" in line or "replaceState(" in line:
                self.assertRegex(line, r"try \{[^\n]*(push|replace)State\(", line)
        self.assertNotRegex(js, r"location\.hash\s*=[^=]")

    def test_first_paint_is_script_set(self):
        idx = self.pages["index.html"]
        head = idx[:idx.index("</head>")]
        self.assertIn(site_view.VIEW_BOOT_JS, head)
        self.assertIn('addEventListener("load"', site_view.VIEW_BOOT_JS)        # failsafe: content never stays hidden
        self.assertNotRegex(idx, r"<html[^>]*class=")                           # no CSS-only hiding

    def test_every_module_alone_and_in_handbook_order(self):                  # spec 11.2 #6
        for name, t in self.pages.items():                                     # both pages
            order = re.findall(r'<section class="mod-section" id="([^"]+)"', t)
            self.assertEqual(order, [build_site.section_id(f) for f, *_ in build_site.MODULES], name)
            for i, mid in enumerate(order):
                self.assertEqual(len(self.run_core("hidden", order, mid)), len(order) - 1)
                self.assertEqual(self.run_core("next", order, mid), order[i + 1] if i + 1 < len(order) else None)

    def test_deep_links(self):                                                 # spec 11.2 #7
        for name, t in self.pages.items():                                     # both pages
            owner, legacy = owner_map(t), legacy_map(t)
            for mid in dict.fromkeys(owner.values()):
                first = next((i for i, m in owner.items() if m == mid and i != mid), mid)
                for target in (mid, first):
                    p = self.run_core("parse", "#" + target, legacy)
                    self.assertEqual(self.run_core("pick", p, owner.get(p["id"]), False, "m-readme"), mid, name)
            self.assertEqual(self.run_core("parse", "#mod1", legacy)["id"], "m01", name)

    def test_old_anchor_ids_still_exist(self):                                 # spec 11.2 #8; constitution rule 6
        base = set((FIX / "main_ids_baseline.txt").read_text(encoding="utf-8").split("\n")) - {""}
        for name, t in self.pages.items():
            self.assertLessEqual(base, main_ids(t), name)

    def test_end_card_strings_and_single_card(self):
        js = site_view.VIEW_SCRIPT
        for needle in ('"Next module: "', '"‹ Previous: "', '"Back to top"', '"End of the handbook"', '"Home ›"',
                       '"aria-label", "Module navigation"', "vw-end no-index", "textContent"):
            self.assertIn(needle, js, needle)
        self.assertNotIn("innerHTML", js)
        self.assertEqual(js.count('"vw-end no-index"'), 1)            # one place builds the card
        self.assertIn(".remove()", js)                                # the old card goes before a new one is added
        for name, t in self.pages.items():
            self.assertNotIn('class="vw-end', t.replace(site_view.VIEW_SCRIPT, ""), name)   # built by script only

    def test_sidebar_and_next_push_history(self):                    # Review Focus 2
        js = site_view.VIEW_SCRIPT
        open_body = js.split("function open(")[1].split("\nfunction ")[0]
        self.assertIn(".hide()", open_body)                           # the stale Back pill goes
        self.assertIn('core.push(H, "#" + id)', open_body)
        for name, t in self.pages.items():
            self.assertIn("window.__view.open(", t, name)             # the sidebar module button
            self.assertIn("V.anchorFor(d.el)", t, name)               # a search hit without an id

    def test_sidebar_keeps_focus_on_the_desktop(self):               # I3: the module button is a disclosure
        # desktop: focus stays on the sidebar button (Tab goes into its sub-links); the drawer closes, so focus
        # moves to the module's h1 there; Next, Previous and Back to top keep moving it
        for name, t in self.pages.items():
            self.assertTrue("window.__view.open(id, !isDrawer())" in t, name)
        self.assertTrue("if (go) open(go);" in site_view.VIEW_SCRIPT)            # the end card: no keep, focus moves
        self.assertTrue("else { W.scrollTo(0, 0); head(cur); }" in site_view.VIEW_SCRIPT)

    def test_back_onto_a_saved_spot_shows_its_module_first(self):    # Review Focus 2; spec 7.3 rule 4
        js = site_view.VIEW_SCRIPT
        self.assertIn("bnA", js)
        self.assertNotIn("bnA", js.split("function open(")[1].split("\nfunction ")[0])   # open() writes none of backnav's

    def test_home_scroll_line_is_in_the_page(self):                  # Task 1 review item 3: the line is carried, no more
        # it decides the scroll only for a hash change to Home that is not a history traversal (an emptied or
        # undecodable hash, a href="#" link); on Back the browser's restore wins (Task 2 fix round 1, measured)
        for name, t in self.pages.items():
            self.assertIn('else if (!initial && t.kind === "home") W.scrollTo(0, 0);', t, name)

    def test_budget_and_syntax(self):
        size = len((site_view.VIEW_CSS + site_view.VIEW_SCRIPT + site_view.VIEW_BOOT_JS).encode("utf-8"))
        self.assertLessEqual(size, 9_000)
        self.assertLessEqual(len((focus_site.FOCUS_CSS + focus_site.FOCUS_SCRIPT).encode("utf-8")), 22_000)
        if not shutil.which("node"):
            self.skipTest("node not installed")
        bodies = scripts(site_view.VIEW_SCRIPT) + [site_view.VIEW_BOOT_JS]
        with tempfile.TemporaryDirectory() as d:
            for i, body in enumerate(bodies):
                f = Path(d) / f"s{i}.js"
                f.write_text(body, encoding="utf-8")
                r = subprocess.run(["node", "--check", str(f)], capture_output=True, text=True)
                self.assertEqual(r.returncode, 0, r.stderr)


if __name__ == "__main__":
    unittest.main()
