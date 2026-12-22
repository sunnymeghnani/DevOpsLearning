/* Runs the page's own pieces script on a small stand-in for the browser's document. Used by test_command_pieces.py:
   stdin {script, cards: [{name, cmd, rows: [[codes], meaning]}]}, stdout what a reader would see and do. Only what the script calls exists here. */
"use strict";
const input = JSON.parse(require("fs").readFileSync(0, "utf8"));
class Node_ {
  constructor(tag, text) { this.tag = tag; this.data = text; this.kids = []; this.attrs = {}; this.parentNode = null; }
  get tagName() { return this.tag.toUpperCase(); }
  get children() { return this.kids.filter(k => k.tag !== "#text"); }
  get textContent() { return this.tag === "#text" ? this.data : this.kids.map(k => k.textContent).join(""); }
  set textContent(t) { this.kids = []; if (t) this.append(t); }
  put(at, n) {
    const add = n instanceof Node_ ? (n.tag === "#fragment" ? n.kids.splice(0) : [n]) : [new Node_("#text", String(n))];
    add.forEach(k => { if (k.parentNode && k.parentNode !== n) k.parentNode.kids = k.parentNode.kids.filter(x => x !== k); k.parentNode = this; });
    this.kids.splice(at, 0, ...add);
  }
  append(...ns) { ns.forEach(n => this.put(this.kids.length, n)); }
  after(n) { this.parentNode.put(this.parentNode.kids.indexOf(this) + 1, n); }
  get nextElementSibling() { const k = this.parentNode.children; return k[k.indexOf(this) + 1] || null; }
  setAttribute(k, v) { this.attrs[k] = String(v); }
  getAttribute(k) { return k in this.attrs ? this.attrs[k] : null; }
  get className() { return this.attrs.class || ""; } set className(v) { this.attrs.class = v; }
  get title() { return this.attrs.title || ""; } set title(v) { this.attrs.title = v; }
  get tabIndex() { return Number(this.attrs.tabindex); } set tabIndex(v) { this.attrs.tabindex = String(v); }
  get classList() {
    const all = () => this.className.split(" ").filter(Boolean);
    return { contains: c => all().includes(c), toggle: (c, on) => { this.className = [...all().filter(x => x !== c), ...(on ? [c] : [])].join(" "); } };
  }
  is(sel) { return sel.split(",").some(s => (s = s.trim())[0] === "." ? this.classList.contains(s.slice(1)) : s[0] === "[" ? s.slice(1, -1) in this.attrs : s === this.tag); }
  closest(sel) { for (let n = this; n; n = n.parentNode) if (n.is(sel)) return n; return null; }
  querySelectorAll(sel) { return this.children.flatMap(k => [...(k.is(sel) ? [k] : []), ...k.querySelectorAll(sel)]); }
  querySelector(sel) { return this.querySelectorAll(sel)[0] || null; }
  get tBodies() { return this.children.filter(k => k.tag === "tbody"); }
  get rows() { return this.children.filter(k => k.tag === "tr"); }
  get cells() { return this.tag !== "tr" ? undefined : this.children.filter(k => k.tag === "td"); }
  focus() { document.activeElement = this; fire("focusin", { target: this }); }
}
const el = (tag, cls, ...kids) => { const n = new Node_(tag); if (cls) n.className = cls; n.append(...kids); return n; };
const hear = {}, fire = (type, e) => (hear[type] || []).forEach(f => f(e));
const page = el("section", "mod-section");
global.window = global;
global.document = { activeElement: null, getElementById: id => (id === "m-command-decoder" ? page : null), createElement: t => new Node_(t),
  createDocumentFragment: () => new Node_("#fragment"), addEventListener: (t, f) => (hear[t] = hear[t] || []).push(f) };
const eyes = [];
global.IntersectionObserver = class { constructor(f) { this.f = f; this.on = new Set(); eyes.push(this); } observe(n) { this.on.add(n); } unobserve(n) { this.on.delete(n); } disconnect() { this.on.clear(); } };
const near = n => eyes.slice().forEach(o => { if (o.on.has(n)) o.f([{ target: n, isIntersecting: true }], o); });

const cards = input.cards.map(c => {
  const body = el("tbody", "", ...c.rows.map(([codes, meaning]) => el("tr", "", el("td", "", ...codes.map(t => el("code", "", t))), el("td", "", meaning))));
  const card = el("div", "cmd-card", el("h3", "", c.name + " \u2014 what it is for"), el("p", "", "In one line: what " + c.name + " does."),
    el("p", "", "Read the command: ", el("code", "", c.cmd)), el("table", "", body), el("p", "", "What the output tells you:"));
  page.append(card);
  return card;
});
(0, eval)(input.script);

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
  got.stopsAfter = all.filter(p => p.tabIndex === 0).length; got.focusLit = lit(card);
  fire("focusout", { target: document.activeElement }); document.activeElement = null;
  return got;
});
console.log(JSON.stringify(out));
