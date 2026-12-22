"""Pack the moving scenes of the command cards: python3 scenes/build.py (needs node). build_site.py reads only the result.

player.js, player.css and scenes.js are the source. Written here and committed:
  packed.js, packed.css  what goes into index.html (comments and spaces gone, local names shortened, repeated text packed by pack.cjs)
  shown.json             the lines of each card's sample output that its scene shows and marks; tests/test_scenes.py compares
                         them with the cards, so after a changed sample look at the scene, correct its line numbers, build again.

check.cjs drives every step in Chrome on the built index.html."""
import json, pathlib, re, subprocess
HERE = pathlib.Path(__file__).resolve().parent
CARDS = {"mtr": "mtr", "tracepath": "traceroute / tracepath", "ping": "ping", "ss": "ss", "nc": "nc", "tcpdump": "tcpdump", "dig": "dig",
         "resolvectl": "resolvectl query", "ufw": "ufw allow / deny / insert / delete", "nft": "nft", "openssl": "openssl s_client", "curl": "curl",
         "ssh": "ssh", "kubectl": "kubectl rollout", "kill": "kill / killall", "systemctl": "systemctl restart / start / stop"}

def sample(title, folder=HERE.parent / "commands"):
    """The first output block under "What the output tells you" of one card, without the line end; "" when it has none."""
    for f in sorted(folder.glob("*.md")):
        m = re.search(rf"^### {re.escape(title)} — .*?(?=^### |\Z)", f.read_text("utf-8"), re.S | re.M)
        if m:
            block = re.search(r"\*\*What the output tells you:\*\*.*?^```\n(.*?)^```", m[0].split("**Why it is effective")[0], re.S | re.M)
            return block[1].rstrip() if block else ""
    raise SystemExit("no card: " + title)

def mini(t, js):
    """Drop comments, line ends after punctuation and spaces around operators; strings, templates and regexes stay as they are."""
    if not js:
        t = re.sub(r"/\*.*?\*/", "", t, flags=re.S)
        return re.sub(r"\s*([{};,>])\s*", r"\1", t).replace(";}", "}").strip()
    keep = r'"(?:[^"\\\n]|\\.)*"|\'(?:[^\'\\\n]|\\.)*\'|`(?:[^`\\]|\\.)*`|(?<=[(=,&|!?:] )/(?![*/ ])(?:[^/\\\n\[]|\\.|\[(?:[^\]\\]|\\.)*\])+/[gim]*|(?<=[(!])/(?![*/ ])(?:[^/\\\n\[]|\\.|\[(?:[^\]\\]|\\.)*\])+/[gim]*'
    out, pos = [], 0
    def squeeze(c):
        c = re.sub(r"/\*.*?\*/", "", c, flags=re.S)
        c = re.sub(r"[ \t]*\n\s*", "\n", c)
        c = re.sub(r" ?(=>|[-+*/%=<>&|?:,;{}()\[\]!]) ?", r"\1", re.sub(r"  +", " ", c))
        return re.sub(r";}", "}", re.sub(r"([;{,])\n", r"\1", c))       # the source has no empty loop, so ";}" is only an end
    for m in re.finditer(r"/\*.*?\*/|" + keep, t, re.S):
        out.append(squeeze(t[pos:m.start()]))
        if not m[0].startswith("/*"):
            out.append(m[0])
        pos = m.end()
    t = "".join(out) + squeeze(t[pos:])
    return re.sub(r"\n+", "\n", t).strip()

def pack():
    """-> {file name: text} of the three written files."""
    src = {n: (HERE / n).read_text("utf-8") for n in ("player.js", "player.css", "scenes.js")}
    run = subprocess.run(["node", str(HERE / "pack.cjs")], input=json.dumps({"js": mini(src["player.js"], True), "scenes": src["scenes.js"]}),
                         capture_output=True, text=True, check=True)
    got = json.loads(run.stdout)
    assert [p["id"] for p in got["plays"]] == list(CARDS), "CARDS lists the scenes in the order of scenes.js"
    shown = {}
    for play in got["plays"]:
        lines, steps = sample(CARDS[play["id"]]).split("\n"), []
        line = lambda i: None if i is None or i < 0 else lines[i]
        for q in play["steps"]:
            first, last, good, bad = ((q.get("r") or []) + [None] * 4)[:4]
            steps.append({"quoted": q["x"]} if q.get("x") else {} if first is None else
                         {"from": first, "lines": lines[first:last + 1], "good": line(good), "bad": line(bad)})
        shown[play["id"]] = {"card": CARDS[play["id"]], "steps": steps}
    return {"packed.js": got["js"].replace("CV_CARDS", "|".join(CARDS.values())) + "\n" + got["scenes"] + "\n",
            "packed.css": mini(src["player.css"], False) + "\n",
            "shown.json": json.dumps(shown, ensure_ascii=False, indent=1) + "\n"}

if __name__ == "__main__":
    for name, text in pack().items():
        (HERE / name).write_text(text, "utf-8", newline="\n")
        print(f"{name:<11} {len(text.encode()):>6} bytes")
