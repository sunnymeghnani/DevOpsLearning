/* A small stand-in for the browser's document, for the tests that run the page's own scripts in node (pieces_dom.js, card_dom.js).
   Only what those scripts call exists here; time and the screen are moved by the test: near(node), frames(milliseconds). */
"use strict";
class Style { setProperty(k, v) { this[k] = v; } }
class Node_ {
  constructor(tag, text) { this.tag = tag; this.data = text; this.kids = []; this.attrs = {}; this.parentNode = null; this.style = new Style(); this.on = {}; this.scrollLeft = 0; }
  get tagName() { return this.tag.toUpperCase(); }
  get children() { return this.kids.filter(k => k.tag !== "#text"); }
  get textContent() { return this.tag === "#text" ? this.data : this.kids.map(k => k.textContent).join(""); }
  set textContent(t) { this.kids.forEach(k => { k.parentNode = null; }); this.kids = []; if (t !== "" && t != null) this.append(t); }
  put(at, ns) {
    ns.forEach(n => {
      const add = n instanceof Node_ ? (n.tag === "#fragment" ? n.kids.slice() : [n]) : [new Node_("#text", String(n))];
      add.forEach(k => { k.remove(); k.parentNode = this; this.kids.splice(at(), 0, k); });
    });
  }
  append(...ns) { this.put(() => this.kids.length, ns); }
  prepend(...ns) { let i = 0; this.put(() => i++, ns); }
  before(...ns) { this.parentNode.put(() => this.parentNode.kids.indexOf(this), ns); }
  after(...ns) { let i = 0; this.parentNode.put(() => this.parentNode.kids.indexOf(this) + ++i, ns); }
  remove() { const p = this.parentNode; if (p) { p.kids = p.kids.filter(k => k !== this); this.parentNode = null; } }
  replaceWith(n) { this.after(n); this.remove(); }
  replaceChildren(...ns) { this.textContent = ""; this.append(...ns); }
  splitText(i) { const t = new Node_("#text", this.data.slice(i)); this.data = this.data.slice(0, i); if (this.parentNode) this.after(t); return t; }
  get isConnected() { for (let n = this; n; n = n.parentNode) if (n === document.body) return true; return false; }
  get nextElementSibling() { const k = this.parentNode.children; return k[k.indexOf(this) + 1] || null; }
  setAttribute(k, v) { this.attrs[k] = String(v); }
  getAttribute(k) { return k in this.attrs ? this.attrs[k] : null; }
  removeAttribute(k) { delete this.attrs[k]; }
  get classList() {
    const all = () => this.className.split(" ").filter(Boolean), set = l => { this.className = l.join(" "); };
    return { contains: c => all().includes(c), remove: c => set(all().filter(x => x !== c)),
      toggle: (c, on = !all().includes(c)) => set([...all().filter(x => x !== c), ...(on ? [c] : [])]) };
  }
  /* tag, .class, [attr], :last-of-type, "a b" and "a, b" */
  is(sel) {
    return sel.split(",").some(s => {
      const parts = s.trim().split(/\s+/), own = parts.pop();
      const ok = own.match(/^[\w-]+|\.[\w-]+|\[[\w-]+\]|:[\w-]+/g).every(p => p[0] === "." ? this.classList.contains(p.slice(1)) : p[0] === "[" ? p.slice(1, -1) in this.attrs :
        p === ":last-of-type" ? this.parentNode.children.filter(k => k.tag === this.tag).pop() === this : p === this.tag);
      return ok && (!parts.length || !!(this.parentNode && this.parentNode.closest(parts.join(" "))));
    });
  }
  closest(sel) { for (let n = this; n; n = n.parentNode) if (n.is(sel)) return n; return null; }
  querySelectorAll(sel) { return this.children.flatMap(k => [...(k.is(sel) ? [k] : []), ...k.querySelectorAll(sel)]); }
  querySelector(sel) { return this.querySelectorAll(sel)[0] || null; }
  get tBodies() { return this.children.filter(k => k.tag === "tbody"); }
  get rows() { return this.children.filter(k => k.tag === "tr"); }
  get cells() { return this.tag !== "tr" ? undefined : this.children.filter(k => k.tag === "td"); }
  get clientWidth() { return 900; }
  get offsetWidth() { return 60; }
  getBoundingClientRect() { return { right: this.right || 0 }; }
  addEventListener(t, f) { (this.on[t] = this.on[t] || []).push(f); }
  focus() { document.activeElement = this; fire("focusin", { target: this }); }
  click() { if (!this.disabled && this.onclick) this.onclick({ target: this }); }
}
for (const [prop, attr] of [["className", "class"], ["title", "title"], ["id", "id"], ["htmlFor", "for"]])
  Object.defineProperty(Node_.prototype, prop, { get() { return this.attrs[attr] || ""; }, set(v) { this.attrs[attr] = String(v); } });
Object.defineProperty(Node_.prototype, "tabIndex", { get() { return Number(this.attrs.tabindex); }, set(v) { this.attrs.tabindex = String(v); } });
const el = (tag, cls, ...kids) => { const n = new Node_(tag); if (cls) n.className = cls; n.append(...kids); return n; };
/* [tag, class, ...children] with text as strings -> nodes */
const grow = t => (typeof t === "string" ? new Node_("#text", t) : el(t[0], t[1], ...t.slice(2).map(grow)));
const hear = {}, fire = (type, e) => (hear[type] || []).forEach(f => f(e));
const page = el("section", "mod-section"), body = el("body", "", page);
global.window = global;
global.document = { activeElement: null, body, getElementById: id => (id === "m-command-decoder" ? page : null), createElement: t => new Node_(t),
  createElementNS: (_, t) => new Node_(t), createDocumentFragment: () => new Node_("#fragment"), addEventListener: (t, f) => (hear[t] = hear[t] || []).push(f),
  createTreeWalker(root) { const all = n => (n.tag === "#text" ? [n] : n.kids.flatMap(all)), list = all(root); return { nextNode: () => list.shift() || null }; } };
const eyes = [];
global.IntersectionObserver = class { constructor(f) { this.f = f; this.on = new Set(); eyes.push(this); } observe(n) { this.on.add(n); } unobserve(n) { this.on.delete(n); } disconnect() { this.on.clear(); } };
const near = n => eyes.slice().forEach(o => { if (o.on.has(n)) o.f([{ target: n, isIntersecting: true }], o); });
const motion = { matches: false };
global.matchMedia = () => motion;
let now = 0, asked = new Map(), ids = 0;
Object.defineProperty(global, "performance", { value: { now: () => now }, configurable: true });
global.requestAnimationFrame = f => { asked.set(++ids, f); return ids; };
global.cancelAnimationFrame = i => { asked.delete(i); };
/* let the clock run for ms, a frame every 50 ms; -> how many frames were asked for */
const frames = ms => { let n = 0; for (const end = now + ms; now < end;) { now += 50; const list = [...asked.values()]; asked.clear(); n += list.length; list.forEach(f => f(now)); } return n; };
module.exports = { Node_, el, grow, fire, page, near, motion, frames, run: script => (0, eval)(script) };
