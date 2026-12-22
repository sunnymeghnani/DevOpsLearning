/* Runs the page's own pieces script on the stand-in document of dom.js. Used by test_command_pieces.py:
   stdin {script, cards: [{name, cmd, rows: [[codes], meaning]}]}, stdout what a reader would see and do. */
"use strict";
const input = JSON.parse(require("fs").readFileSync(0, "utf8"));
const { el, fire, page, near, run } = require("./dom.js");

const cards = input.cards.map(c => {
  const body = el("tbody", "", ...c.rows.map(([codes, meaning]) => el("tr", "", el("td", "", ...codes.map(t => el("code", "", t))), el("td", "", meaning))));
  const card = el("div", "cmd-card", el("h3", "", c.name + " \u2014 what it is for"), el("p", "", "In one line: what " + c.name + " does."),
    el("p", "", "Read the command: ", el("code", "", c.cmd)), el("table", "", body), el("p", "", "What the output tells you:"));
  page.append(card);
  return card;
});
run(input.script);

const count = () => page.querySelectorAll(".cp").length, out = { atLoad: count() };
near(page); out.pageNear = count();
near(cards[0]); out.first = [cards[0].querySelectorAll(".cp").length > 0, cards.slice(1).every(c => !c.querySelector(".cp"))];
cards.forEach(near);
const lit = card => ({ rows: card.querySelector("tbody").rows.map((r, i) => (r.classList.contains("cp-on") ? i : -1)).filter(i => i >= 0),
  line: card.children[1].classList.contains("cp-on"), pieces: card.querySelectorAll(".cp").filter(p => p.classList.contains("on")).map(p => p.textContent) });
out.cards = cards.map(card => {
  const code = card.querySelector("code"), all = card.querySelectorAll(".cp"), rows = card.querySelector("tbody").rows, key = card.querySelector(".cp-key");
  const got = { text: code.textContent, stops: all.filter(p => p.tabIndex === 0).length, key: key.querySelectorAll(".cq").map(k => k.textContent),
    words: card.querySelectorAll(".cp-w").map(w => w.textContent),
    pieces: all.map(p => ({ t: p.textContent, k: p.getAttribute("data-k"), r: p.getAttribute("data-r"), label: p.getAttribute("aria-label"), title: p.title, role: p.getAttribute("role") })) };
  got.hover = all.map(p => { fire("pointerover", { target: p }); return lit(card); });
  got.fromRow = rows.map(r => { fire("pointerover", { target: r.cells[1] }); return lit(card).pieces; });
  fire("pointerover", { target: page }); got.off = lit(card);
  const press = k => { let stopped = 0; fire("keydown", { key: k, target: document.activeElement, preventDefault() { stopped++; }, stopPropagation() {} }); return [all.indexOf(document.activeElement), stopped]; };
  all[0].focus(); got.keys = ["ArrowRight", "ArrowDown", "ArrowLeft", "End", "ArrowRight", "Home", "ArrowUp"].map(press);
  got.stopsAfter = all.filter(p => p.tabIndex === 0).length; 
  all.filter(p => p.getAttribute("data-r")).pop().focus(); got.focusLit = lit(card);
  fire("focusout", { target: document.activeElement }); document.activeElement = null; got.leftLit = lit(card);
  return got;
});
console.log(JSON.stringify(out));
