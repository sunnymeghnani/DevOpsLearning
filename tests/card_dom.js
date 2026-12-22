/* Runs the page's scripts (pieces, scenes, explained output) on real cards in the stand-in document of dom.js.
   stdin {script, cards: [tree], typed: {card number: [lines]}, handle: card number}; stdout: what a reader would see. Used by test_scenes.py and test_explained_output.py. */
"use strict";
const { el, grow, fire, page, near, motion, frames, run } = require("./dom.js");
const job = JSON.parse(require("fs").readFileSync(0, "utf8"));
const cards = job.cards.map(grow);
page.append(...cards);
run(job.script);

const texts = l => l.map(n => n.textContent), shown = n => (n && !n.hidden ? n.textContent : "");
const lit = c => c.querySelector("tbody").rows.map((r, i) => (r.classList.contains("cv-hit") ? i : -1)).filter(i => i >= 0);
/* the scene of one card as it stands */
function see(card) {
  const v = card.querySelector(".vz"), q = s => v.querySelector(s), nav = v.querySelectorAll(".cv-nav");
  return { step: q(".cv-side").querySelector("small").textContent, title: q(".cv-h").textContent, not: shown(q(".cv-own")), cmd: texts(q(".cv-cmd").querySelectorAll("b")),
    kinds: q(".cv-cmd").children.map(e => [e.querySelector("b").textContent, e.getAttribute("data-k")]), lit: lit(card), moves: texts(q(".cv-mv").children),
    labels: texts(v.querySelectorAll(".cv-lb")), pre: q("pre").hidden ? "" : texts(q("pre").children).join("\n"), marked: texts(q("pre").querySelectorAll(".hi, .bad")),
    names: texts(v.querySelectorAll(".cv-tag")), list: texts(q("[role]").querySelectorAll("li")), said: q("[role]").textContent, body: q(".cv-side").textContent,
    pause: nav[0].children[1].textContent + "/" + nav[0].children[1].getAttribute("aria-disabled"), off: v.querySelectorAll("button").filter(b => b.disabled).length };
}
const typeIn = (card, line) => { card.querySelector("input").value = line; card.querySelector("form").onsubmit({ preventDefault() {} }); };

const out = { before: texts(cards), ready: cards.map(c => !!c.querySelector(".cv-go")) };
near(page); cards.forEach(near);
out.after = texts(cards.map(c => c.querySelectorAll("pre")[0]).filter(Boolean));
out.output = cards.map(c => ({ lines: texts(c.querySelectorAll(".ol")), words: texts(c.querySelectorAll(".ol strong")), notes: texts(c.querySelectorAll(".on-note")),
  under: c.querySelectorAll(".on-note").map(n => { const k = n.parentNode.children; return k[k.indexOf(n) - 1].tag; }), pre: texts(c.querySelectorAll("pre")) }));
if (job.wide) {                                                          /* the last telling word stands 300 past the box: the box is scrolled */
  const c = cards[job.wide.card], all = c.querySelectorAll(".ol strong"); all[all.length - 1].right = 1300; all[0].right = all.length > 1 ? 50 : 1300;
  const box = all[0].closest("code"); box.right = 1000; box.scrollLeft = 0; box.closest("pre").right = 1000;
  window.cvExplain(c); out.scrolled = [box.scrollLeft, c.querySelectorAll(".ol").length, c.querySelectorAll(".on-note").length];
}
if (job.typed) out.scenes = cards.map((card, i) => {
  const go = card.querySelector(".cv-go");
  if (!go) return null;
  const got = { go: go.textContent };
  go.click(); got.open = see(card); got.goOpen = go.textContent;
  const v = card.querySelector(".vz"), inp = v.querySelector("input");
  got.label = [v.querySelector("label").textContent, v.querySelector("label").htmlFor === inp.id]; got.live = [v.querySelectorAll("[role]").map(n => n.getAttribute("role")), v.querySelector("[aria-live]") ? v.querySelector("[aria-live]").getAttribute("aria-live") : ""];
  got.steps = v.querySelector(".cv-dots").children.map(b => { b.click(); return see(card); });
  frames(100);
  got.typed = (job.typed[i] || []).map(line => { typeIn(card, line); const now = see(card); now.moved = frames(300) > 0; return now; });
  go.click(); frames(100); got.closed = [card.querySelectorAll(".cv-host").length, go.textContent, lit(card)];
  return got;
});
if (job.handle != null) {                                                /* one scene by hand: clock, Pause, keys, closing */
  const card = cards[job.handle], go = card.querySelector(".cv-go"), h = out.handle = {};
  const spot = () => { const c = card.querySelectorAll("svg")[0].querySelectorAll("circle, rect").pop(); return c ? [c.attrs.cx || c.attrs.x, c.attrs.cy || c.attrs.y].join() : ""; };
  frames(1000); go.click();
  const v = card.querySelector(".vz"), stage = v.querySelector(".cv-st"), [replay, pause] = v.querySelectorAll(".cv-nav")[0].children, [back, next] = v.querySelectorAll(".cv-nav")[1].children;
  const press = (key, target = stage) => v.on.keydown.forEach(f => f({ key, target, preventDefault() {} }));
  const step = () => see(card).step;
  frames(100); const a = spot(); frames(400); h.moves = a !== spot();
  pause.click(); const b = spot(); frames(500); h.paused = [b === spot(), pause.textContent]; pause.click(); frames(300); h.goesOn = b !== spot();
  frames(20000); h.ended = [frames(500), see(card).pause, pause.disabled === true]; pause.click(); h.pauseAtEnd = frames(500);
  replay.click(); h.replayed = frames(300) > 0;
  back.click(); h.backAtOne = [step(), back.getAttribute("aria-disabled"), back.disabled === true];
  next.click(); h.next = step(); back.click(); h.back = step();
  h.keys = ["ArrowRight", "ArrowRight", "ArrowLeft"].map(k => { press(k); return step(); });
  press(" "); h.space = pause.textContent; press("r"); h.r = pause.textContent; press("ArrowRight", v.querySelector("input")); h.inBox = step();
  frames(100); go.click(); h.framesAfterClosing = frames(3000);
  motion.matches = true; go.click(); const still = see(card); h.still = [frames(1000), still.labels, still.pause]; go.click(); motion.matches = false;
}
if (job.moduleBox) {                                                     /* a command box of a module: its copied cards are looked at only once it is opened */
  const box = el("details", "cmd-sec", grow(job.cards[0])), late = [];
  document.body.append(box); const timer = global.setTimeout; global.setTimeout = f => late.push(f);
  const copy = box.children[0], has = () => copy.querySelectorAll(".cp").length > 0;
  near(copy); const before = has();
  box.open = true; fire("toggle", { target: box }); late.forEach(f => f()); global.setTimeout = timer; near(copy);
  out.moduleBox = [before, has()];
}
process.stdout.write(JSON.stringify(out));
