"""Cards of the built page as small trees ([tag, class, child, ...], text as strings) for card_dom.js, which runs the page's scripts on them."""
import html
import json
import re
import subprocess
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VOID = {"br", "img", "hr", "input", "wbr"}


class Tree(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.top = ["root", ""]
        self.open = [self.top]

    def handle_starttag(self, tag, attrs):
        node = [tag, dict(attrs).get("class") or ""]
        self.open[-1].append(node)
        if tag not in VOID:
            self.open.append(node)

    def handle_endtag(self, tag):
        if any(n[0] == tag for n in self.open[1:]):
            while self.open.pop()[0] != tag:
                pass

    def handle_data(self, data):
        self.open[-1].append(data)


def text(node):
    return node if isinstance(node, str) else "".join(text(k) for k in node[2:])


def page_cards(titles):
    """{title: tree} for these cards, as they stand in index.html."""
    page, out = (ROOT / "index.html").read_text(encoding="utf-8"), {}
    for m in re.finditer(r'<div class="cmd-card" id="cmd-[^"]+"[^>]*>.*?(?=<div class="cmd-card" id=|</section>)', page, re.S):
        name = html.unescape(re.sub(r"<[^>]+>", "", re.search(r"<h3[^>]*>(.*?)</h3>", m[0], re.S)[1])).split(" \u2014 ")[0]
        if name in titles:
            tree = Tree()
            tree.feed(m[0])
            out[name] = tree.top[2]
    return out


def run(**job):
    """card_dom.js over a job: {scripts, cards: [tree], ...} -> what it saw."""
    res = subprocess.run(["node", str(ROOT / "tests" / "card_dom.js")], input=json.dumps(job), capture_output=True, text=True, timeout=120)
    if res.returncode:
        raise AssertionError(res.stderr)
    return json.loads(res.stdout)
