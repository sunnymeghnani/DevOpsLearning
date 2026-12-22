/* One player for every moving scene, plus the typing box. A scene is data only (scenes.js).
   cvAdd(card, tab) puts the button on a command card (site_ui.py calls it when the card nears the screen); a click unpacks
   the scenes and builds the player, a second click takes it away.
   mount(host, play, rows, out): play = one entry of CV_PLAYS, rows = [[partCell, meaningCell], ...] from the card's own table,
   out = the text of the card's own sample output.
   Typed text reaches the page through textContent only. Nothing is run, stored or sent. */
(function () {
"use strict";
const NS = "http://www.w3.org/2000/svg", U = 205, LEG = 560, GAP = 250, MAX = 5000;
const iso = (x, y, z = 0) => [(x - y) * .866, (x + y) * .5 - z];
const h = (t, c, x, p) => { const e = document.createElement(t); if (c) e.className = c; if (x != null) e.textContent = x; if (p) p.append(e); return e; };
const s = (t, a, p) => { const e = document.createElementNS(NS, t); for (const k in a) e.setAttribute(k, a[k]); p.append(e); return e; };
const mix = (a, b, t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t];
const still = matchMedia("(prefers-reduced-motion: reduce)");

/* ---------- drawing ---------- */
const poly = (g, pts, fill, w = 2.2) => s("polygon", { points: pts.map(q => q.map(v => v.toFixed(1)).join()).join(" "), fill, stroke: "var(--fg)", "stroke-width": w, "stroke-linejoin": "round" }, g);
const line = (g, a, b, c = "var(--fg)", w = 2.2) => s("line", { x1: a[0], y1: a[1], x2: b[0], y2: b[1], stroke: c, "stroke-width": w, "stroke-linecap": "round" }, g);
const lamp = (g, p) => s("circle", { cx: p[0], cy: p[1], r: 3, fill: "var(--g)", stroke: "var(--fg)", "stroke-width": 1.2 }, g);
function box(g, x, y, z, w, d, t, c) {
  const P = (a, b, e) => iso(x + a * w / 2, y + b * d / 2, z + e);
  poly(g, [P(-1, 1, 0), P(1, 1, 0), P(1, 1, t), P(-1, 1, t)], `var(--${c})`).style.filter = "brightness(.88)";
  poly(g, [P(1, -1, 0), P(1, 1, 0), P(1, 1, t), P(1, -1, t)], `var(--${c})`).style.filter = "brightness(.76)";
  poly(g, [P(-1, -1, t), P(1, -1, t), P(1, 1, t), P(-1, 1, t)], `var(--${c})`);
}
/* machine kinds: pc, rt (router), sv (server), fw (rule or wall), bx (program or pod) */
const KIND = {
  pc(g, x, y) {
    box(g, x + 8, y, 9, 50, 66, 5, "y");
    const q = (b, e) => iso(x - 20 - e * .22, y + b, 14 + e);
    poly(g, [q(-33, 0), q(33, 0), q(33, 48), q(-33, 48)], "var(--term-bar)");
    poly(g, [q(-28, 5), q(28, 5), q(28, 43), q(-28, 43)], "var(--term-bg)", 1);
    line(g, q(22, 34), q(-2, 34), "var(--term-prompt)"); line(g, q(22, 24), q(-14, 24), "var(--term-fg)"); line(g, q(22, 14), q(2, 14), "var(--term-fg)");
  },
  rt(g, x, y, c) {
    box(g, x, y, 9, 66, 66, 26, c);
    const t = (a, b) => iso(x + a, y + b, 35);
    for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
      line(g, t(0, 0), t(20 * a, 20 * b));
      line(g, t(20 * a, 20 * b), t(12 * a + 7 * b, 12 * b + 7 * a)); line(g, t(20 * a, 20 * b), t(12 * a - 7 * b, 12 * b - 7 * a));
    }
    for (const a of [-18, -6, 6]) lamp(g, iso(x + a, y + 33, 20));
  },
  sv(g, x, y, c) {
    for (const z of [9, 34, 59]) { box(g, x, y, z, 62, 62, 22, c); line(g, iso(x - 22, y + 31, z + 11), iso(x + 6, y + 31, z + 11)); lamp(g, iso(x + 19, y + 31, z + 11)); }
  },
  fw(g, x, y, c) {
    box(g, x, y, 9, 24, 80, 58, c);
    for (const z of [23, 38, 53]) line(g, iso(x + 12, y - 40, z), iso(x + 12, y + 40, z), "var(--fg)", 1.4);
    for (const [b, z] of [[-14, 9], [14, 9], [0, 23], [-14, 38], [14, 38], [0, 53]]) line(g, iso(x + 12, y + b, z), iso(x + 12, y + b, z + 14), "var(--fg)", 1.4);
  },
  bx(g, x, y, c) { box(g, x, y, 9, 62, 62, 44, c); line(g, iso(x - 20, y + 31, 36), iso(x + 18, y + 31, 36)); line(g, iso(x - 20, y + 31, 24), iso(x + 4, y + 31, 24)); }
};
/* dot kinds: colour, shape and word together, so colour is never alone */
const DOT = { a: ["a", "request"], g: ["g", "answer"], x: ["r", "stopped here"], l: ["r", "lost on the way"] };
function dot(g, p, k) {
  const [x, y] = [p[0], p[1] - 8], o = { fill: `var(--${DOT[k][0]})`, stroke: "var(--fg)", "stroke-width": 2.2 };
  if (k === "g") s("rect", { x: x - 9, y: y - 9, width: 18, height: 18, rx: 3, ...o }, g);
  else s("circle", { cx: x, cy: y, r: k === "a" ? 9 : 12, ...o }, g);
  if (DOT[k][0] === "r") { line(g, [x - 5, y - 5], [x + 5, y + 5], "var(--fg)", 3); line(g, [x - 5, y + 5], [x + 5, y - 5], "var(--fg)", 3); }
}

/* ---------- reading a command line ---------- */
const split = t => (t.match(/(?:'[^']*'?|"[^"]*"?|[^\s'"|;]|\|(?!\s))+|[|;]/g) || []);
const bare = t => t.replace(/^['"]|['"]$/g, "");
const isVal = t => /[\d.:@\/=]|^[A-Z]{2,}$|^['"]/.test(t);
/* The card's rows become a dictionary: key -> {row, val: takes a value}. */
function learn(rows, prog, names) {
  const d = new Map(), put = (k, row, val) => { if (!d.has(k)) d.set(k, { row, val }); else if (val) d.get(k).val = true; };
  const codes = c => [...c.querySelectorAll("code")].map(e => e.textContent);
  rows.forEach(([part, mean], row) => {
    for (const c of codes(part)) {
      let t = split(c);
      if (t[0] === "sudo") t.shift();
      if (names.includes(t[0])) { if (t[0] !== prog) continue; put(t.shift(), row); }
      t.forEach((w, i) => {
        const n = t[i + 1];
        if (/^[-+]/.test(w)) put(w.split("=")[0], row, w[0] === "-" && !w.includes("=") && n != null && !/^[-+<>|]/.test(n));
        else if (/^[a-z][\w-]*$/.test(w)) put(w, row, n != null && isVal(n));
        else put(w, row);
      });
    }
  });
  rows.forEach(([, mean], row) => { for (const c of codes(mean)) if (/^([-+][\w-]+|[A-Za-z]+)$/.test(c)) put(c, row); });
  return d;
}
const WORD = { unknown: "not in this card", root: "run as root", shell: "shell part" };
/* -> {ok, prog, bits: [{t: text, k: program|option|value|target|action|unknown, row}], unknown: [], args: [], opts: Map} */
function read(text, play, rows) {
  const w = split(text.trim()), out = { bits: [], unknown: [], args: [], opts: new Map() };
  if (w[0] === "sudo") out.bits.push({ t: w.shift(), k: "root" });
  const names = play.names || [play.id], head = play.head ? play.head.split(" ") : [];
  out.prog = w[0] || "";
  if (!names.includes(out.prog)) return out;
  out.ok = true;
  const d = learn(rows, out.prog, names), hit = (t, k, key) => out.bits.push({ t, k, row: (d.get(key) || {}).row });
  const no = t => { out.bits.push({ t, k: "unknown" }); out.unknown.push(t); };
  hit(w.shift(), "program", out.prog);
  let want = null;
  for (let i = 0; i < w.length; i++) {
    const t = w[i], key = t.split("=")[0], e = d.get(t) || d.get(key);
    if (want && want[0] !== "-" && play.args && !out.args.length) { out.args.push(bare(t)); hit(t, "target", want); want = null; continue; }
    if (want) { out.opts.set(want, bare(t)); hit(t, "value", want); want = null; continue; }
    if (/^([|;&]|\d?[<>])/.test(t)) {
      const rest = t === "|" ? w.slice(i).join(" ") : t, f = t === "|" ? rows.findIndex(r => r[0].textContent.includes(w.slice(i, i + 3).join(" "))) : (d.get(t) || { row: -1 }).row;
      if (f >= 0 && i + 1 < w.length + (t !== "|")) out.bits.push({ t: rest, k: "shell", row: f }); else no(rest);
      if (t === "|") break;
      continue;
    }
    if (/^[-+]./.test(t)) {
      if (e) { hit(t, "option", d.has(t) ? t : key); out.opts.set(key, t.slice(key.length + 1)); if (e.val && !t.includes("=")) want = key; continue; }
      if (/^-[A-Za-z]/.test(t) && d.has(t.slice(0, 2))) {          /* -rwbc 100, -c100 */
        for (let j = 1; j < t.length; j++) {
          const o = "-" + t[j], m = d.get(o), rest = t.slice(j + 1);
          if (!m) { no(o); continue; }
          hit(o, "option", o); out.opts.set(o, "");
          if (m.val) { if (rest) { out.opts.set(o, rest); hit(rest, "value", o); } else want = o; break; }
        }
      } else no(t);
      continue;
    }
    if (head.includes(t) && !e) { out.bits.push({ t, k: "action" }); continue; }
    if (e && /^[a-z]/.test(t) && !isVal(t)) { hit(t, !play.kind ? "action" : ["action", "option"].find(x => (play.kind[x] || "").split(" ").includes(t)) || "value", t); out.opts.set(t, ""); if (e.val) want = t; continue; }
    if (out.args.length < (play.args || []).length && (!play.strict || isVal(t)) && (t.includes("://") || !/[=<>()$`]/.test(t))) { out.args.push(bare(t)); hit(t, "target", t); continue; }
    if (e) hit(t, "value", t); else no(t);
  }
  return out;
}
/* The words a scene shows for {T} (target) and {P} (port), taken from the typed line. */
function names(play, r) {
  const v = { ...play.def };
  let t = play.from && r.opts.get(play.from) || r.args[0];
  if (t && !play.raw) {
    const m = t.replace(/^[a-z]+:\/\//, "").replace(/^[^@]*@/, "").split("/")[0].match(/^(\[.*\]|[^:]*:[^:]*:.*|[^:]*)(?::(\d+))?$/);
    if (m) { t = m[1]; if (m[2]) v.P = m[2]; }
  }
  if (t) v.T = t;
  if (play.args && play.args[1] === "port" && r.args[1]) v.P = r.args[1];
  for (const k in play.vars || {}) if (r.opts.get(play.vars[k])) v[k] = r.opts.get(play.vars[k]);
  return v;
}

/* ---------- the player ---------- */
function mount(host, play, rows, out) {
  let vars = { ...play.def }, typed = "", cur = 0, clock = 0, last = 0, run = false, raf = 0, parts = [];
  const fill = t => t.replace(/\{(\w)(?::(\d+))?\}/g, (_, k, n) => (vars[k] || "").padEnd(+n || 0));
  const rich = (p, t) => { p.replaceChildren(); t.split("`").forEach((x, i) => i % 2 ? h("code", 0, fill(x), p) : p.append(fill(x))); return p; };
  const btn = (x, f, p, c) => { const b = h("button", c, x, p); b.type = "button"; b.onclick = f; return b; };
  const root = h("div", "vz", null, host);

  /* typing box */
  const wrap = h("div", "cv-box", null, root), form = h("form", 0, null, wrap), id = "cv" + Math.random();
  const lab = h("label", 0, "Type the command (simulation, example numbers: nothing is run or sent)", wrap), inp = h("input", 0, null, form);
  lab.htmlFor = inp.id = id; wrap.prepend(lab);
  Object.assign(inp, { value: fill(play.line), maxLength: 200, autocomplete: "off", spellcheck: false, autocapitalize: "off" });
  h("button", 0, "Play it", form);
  const say = h("div", 0, null, wrap); say.setAttribute("role", "status");

  /* scene */
  const main = h("div", 0, null, root), cmd = h("div", "cv-cmd", null, main), stage = h("div", "cv-st", null, main);
  stage.tabIndex = 0; stage.setAttribute("role", "group"); stage.setAttribute("aria-label", "Scene. Arrow keys: step. R: replay. Space: pause.");
  const pts = play.nodes.map(n => iso(n[0] * U, n[1] * U)), xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
  let x0 = Math.min(...xs) - 95, W = Math.max(...xs) + 95 - x0; const y0 = Math.min(...ys) - (host.clientWidth <= 640 ? 195 : 150), H = Math.max(...ys) + 150 - y0;
  if (W < 760) { x0 -= (760 - W) / 2; W = 760; }
  const svg = s("svg", { viewBox: `${x0} ${y0} ${W} ${H}`, "aria-hidden": "true" }, stage), grid = s("g", {}, svg);
  for (let i = -30; i <= 40; i++) { line(grid, iso(i * 48, -1500), iso(i * 48, 1900), "var(--border)", 1); line(grid, iso(-1500, i * 48), iso(1900, i * 48), "var(--border)", 1); }
  const wires = play.links.map(([a, b]) => line(svg, pts[a], pts[b], "var(--fg-dim)", 4));
  const order = play.nodes.map((n, i) => i).sort((a, b) => ys[a] - ys[b]), gs = [];
  for (const i of order) { const [x, y, k, c = "y"] = play.nodes[i], g = gs[i] = s("g", {}, svg); box(g, x * U, y * U, 0, 96, 96, 9, "y"); KIND[k](g, x * U, y * U, c); }
  const air = s("g", {}, svg), at = (e, p) => { e.style.left = (p[0] - x0) / W * 100 + "%"; e.style.top = (p[1] - y0) / H * 100 + "%"; };
  const tags = pts.map(p => { const e = h("div", "cv-tag", null, stage); at(e, [p[0], p[1] + 54]); return e; });
  const lbs = h("div", 0, null, stage), key = h("ol", "cv-key", null, main), mv = h("ol", "cv-mv", null, main);
  lbs.setAttribute("aria-hidden", "true");
  const ctl = h("div", "cv-nav", null, main), pause = (btn("Replay", () => start(), ctl), btn("Pause", () => toggle(), ctl));
  const pre = h("pre", 0, null, main); pre.tabIndex = 0; pre.setAttribute("aria-label", "Example output");
  const dots = h("div", "cv-dots", null, main);
  play.steps.forEach((q, i) => btn(i + 1, () => show(i), dots).setAttribute("aria-label", `Step ${i + 1}: ${q.h}`));

  /* text */
  const side = h("div", "cv-side", null, root), body = h("div", 0, null, side), n = h("small", 0, null, body), ttl = h("p", "cv-h", null, body), txt = h("div", 0, null, body);
  body.setAttribute("aria-live", "polite");
  const note = (c, t) => { const b = h("div", c, null, body); h("b", 0, t, b); return [b, h("span", 0, null, b)]; };
  const [, idea] = note("cv-idea", "Key idea"), [dob, todo] = note("cv-do", "Do this next");
  const nav = h("div", "cv-nav", null, side), back = btn("Back", () => go(-1), nav), next = btn("", () => go(1), nav, "go");

  const name = i => { const q = play.steps[cur].m, v = q && q[i] || play.nodes[i].slice(4); return v.map(x => fill(x || "")); };
  /* a flight: [path, kind, label, words]; kinds a/g/x/l, path "012" = node indexes */
  const flights = () => play.steps[cur].f || [];
  const where = (f, u) => { const p = f[0], end = p.length - (f[1] === "l" ? 1.5 : 1), v = Math.min(u, end), i = Math.min(Math.floor(v), p.length - 2); return [mix(pts[p[i]], pts[p[i + 1]], v - i), v >= end, i]; };
  const label = (f, i, done) => { const m = /^TTL (\d)$/.exec(f[2]); return done && f[3] ? f[3] : m ? "TTL " + (m[1] - i) : f[2]; };
  function put(f, u, seen) {
    const [p, done, i] = where(f, u), bad = "xl".includes(f[1]);
    dot(air, p, bad && !done ? "a" : f[1]);
    const t = fill(label(f, i, done));
    if (!t) return;
    const k = p.map(Math.round).join(), e = seen[k] = seen[k] || h("div", "cv-lb", null, lbs), old = e.textContent;
    if (!old.split(", ").includes(t)) e.textContent = old && (old + t).length < 12 ? old + ", " + t : t;   /* the list below has them all */
    at(e, [p[0], p[1] - (done && f[1] !== "l" ? 86 : 24)]);
    const w = stage.clientWidth, x = (p[0] - x0) / W * w, half = e.offsetWidth / 2 + 4; e.style.left = Math.max(half, Math.min(w - half, x)) + "px";
  }
  const span = f => (f[0].length - (f[1] === "l" ? 1.5 : 1)) * LEG + GAP;
  function draw(end) {
    air.replaceChildren(); lbs.replaceChildren();
    const F = flights(), tot = F.reduce((a, f) => a + span(f), 0), rate = Math.max(1, tot / MAX), seen = {};
    let t = end ? tot : clock * rate, now = -1;
    if (t >= tot) { run = false; F.forEach(f => put(f, 99, seen)); }
    else { now = 0; while (now < F.length - 1 && t >= span(F[now])) t -= span(F[now++]); put(F[now], t / LEG, seen); }
    [...mv.children].forEach((e, i) => e.className = i === now ? "now" : "");
    pause.disabled = !run && now < 0; pause.textContent = run || now < 0 ? "Pause" : "Play";
  }
  function tick(t) { if (!run || !root.isConnected) return; clock += Math.max(0, Math.min(t - last, 60)); last = t; draw(); if (run) raf = requestAnimationFrame(tick); }
  function play_() { cancelAnimationFrame(raf); run = true; last = performance.now(); raf = requestAnimationFrame(tick); draw(); }
  function start() { clock = 0; if (still.matches || !flights().length) { cancelAnimationFrame(raf); draw(true); } else play_(); }
  function toggle() { if (pause.disabled) return; if (run) { run = false; cancelAnimationFrame(raf); draw(); } else play_(); }
  const go = d => { if (cur + d >= 0) show((cur + d) % play.steps.length); };

  function pieces(q) {
    const mine = typed && (!q.l || q.o && parts.opts.has(q.o)), r = mine ? parts : read(fill(q.l || play.line), play, rows);
    cmd.replaceChildren();
    for (const b of r.bits) { const e = h("span", b.k + (WORD[b.k] ? "" : " on"), null, cmd); e.setAttribute("data-k", b.k); h("b", 0, b.t, e); h("small", 0, WORD[b.k] || b.k, e); }
    rows.forEach(([c], i) => c.parentNode.classList.toggle("cv-hit", r.bits.some(b => b.row === i)));
  }
  const sub = l => play.sw ? l.replace(new RegExp(play.sw.replace(/\./g, "\\.") + "( *)", "g"), (m, sp) => sp.length > 1 ? vars.T.padEnd(m.length - 1) + " " : vars.T + sp) : l;
  function show(i) {
    cur = i; const q = play.steps[i], N = play.steps.length;
    pieces(q);
    n.textContent = `Step ${i + 1} of ${N}`; ttl.textContent = fill(q.h);
    txt.replaceChildren(...q.t.map(t => rich(h("p"), t))); rich(idea, q.k); dob.hidden = !q.d; rich(todo, q.d || "");
    key.replaceChildren();
    tags.forEach((e, j) => {
      const [a, b] = name(j), off = (q.dim || "").includes(j); e.replaceChildren();
      e.className = "cv-tag" + (off ? " dim" : ""); gs[j].setAttribute("class", off ? "dim" : "");
      const abc = "ABCDEF"[j]; e.append(abc); h("b", 0, a, e); if (b) h("i", 0, b, e);
      h("li", 0, abc + " " + a + (b ? ": " + b : "") + (off ? " (not in this step)" : ""), key);
    });
    wires.forEach((w, j) => w.setAttribute("class", play.links[j].some(k => (q.dim || "").includes(k)) ? "dim" : ""));
    mv.replaceChildren(...flights().map(f => h("li", 0, `${DOT[f[1]][1]}: ${[...f[0]].map(j => name(j)[0]).join(" → ")}${f[2] ? ", " + fill(f[2]) : ""}${f[3] ? ". " + fill(f[3]) : ""}`)));
    /* r: [first line, last line, marked good line, marked bad line, cut at column] of the card's sample output; x: one line from its text */
    pre.replaceChildren(); pre.hidden = !q.r && !q.x;
    const [a, b, hi, bad, cut] = q.r || [0, 0, 0];
    pre.className = play.grid ? "grid" : "";
    let ls = (q.x ? [q.x] : out.split("\n").slice(a, b + 1)).map(sub);
    if (host.clientWidth <= 640) {                                     /* narrow: drop the columns that are blank in every row, so the rows stay lined up */
      const T = ls.filter(l => l && l[0] !== "$"), gap = i => T.every(l => !l[i] || l[i] === " ");
      if (T.length > 1) ls = ls.map(l => T.includes(l) ? [...l].filter((_, i) => !(gap(i) && gap(i + 1))).join("") : l);
    }
    ls.forEach((l, j) => {
      j += a; const c = j === hi ? "hi" : j === bad ? "bad" : "";
      h("span", c, (c === "hi" ? "> " : c ? "! " : "  ") + l.slice(0, cut || 999), pre);
    });
    [...dots.children].forEach((b, j) => j === i ? b.setAttribute("aria-current", "step") : b.removeAttribute("aria-current"));
    back.disabled = !i; next.textContent = i === N - 1 ? "Start again" : "Next: " + fill(play.steps[i + 1].h);
    start();
  }
  form.onsubmit = e => {
    e.preventDefault(); say.replaceChildren();
    const r = read(inp.value, play, rows);
    if (!r.ok) { h("p", "cv-no", r.prog ? `This card does not explain ${r.prog}. It explains ${(play.names || [play.id]).join(", ")}.` : "Type a command first.", say); return; }
    typed = inp.value; parts = r; vars = names(play, r);
    const ul = h("ul");
    r.bits.forEach((b, i) => {
      if (b.k === "unknown" || b.k === "value" && b.row === r.bits[i - 1].row || b.row == null && b.k !== "target") return;
      const li = h("li", 0, null, ul), v = r.bits[i + 1]; h("code", 0, b.t + (v && v.k === "value" && v.row === b.row ? " " + v.t : ""), li);
      li.append(" " + (b.row == null ? "the target" : rows[b.row][1].textContent));
    });
    r.unknown.forEach(u => { const li = h("li", "cv-no", "this card does not explain ", ul); h("code", 0, u, li); li.append(" in its table"); });
    say.append(ul);
    const k = play.steps.findIndex(q => q.o && r.opts.has(q.o)); show(k < 0 ? 0 : k);
  };
  root.addEventListener("keydown", e => {
    if (e.ctrlKey || e.altKey || e.metaKey || e.target === inp || e.target === pre) return;
    const k = e.key;
    if (k === "ArrowRight") go(1); else if (k === "ArrowLeft") go(-1); else if (k === "r" || k === "R") start(); else if (k === " " && e.target === stage) toggle(); else return;
    e.preventDefault();
  });
  show(0);
  return { show, read: t => read(t, play, rows) };
}

/* ---------- the button on a card ---------- */
const CARDS = "CV_CARDS".split("|");      /* card names in the order of the scenes, filled in by build.py */
window.cvAdd = (card, tab) => {
  const i = CARDS.indexOf(card.querySelector("h3,h4").textContent.split(" \u2014 ")[0]), rows = [...tab.tBodies[0].rows];
  if (i < 0 || card.querySelector(".cv-go")) return;
  const b = h("button", "cv-go"), name = on => { b.textContent = on ? "Hide the scene" : "Show it move"; rows.forEach(r => r.classList.remove("cv-hit")); };
  b.type = "button"; name(); tab.before(b);
  b.onclick = () => {
    const old = b.nextElementSibling;
    if (old !== tab) { old.remove(); name(); return; }
    let out = [...card.children].find(e => e.tagName === "P" && /^What the output/.test(e.textContent));
    while (out && out.tagName !== "PRE") out = out.nextElementSibling;
    const host = h("div", "cv-host"); b.after(host); name(1);
    host.cv = mount(host, window.cvPlays()[i], rows.map(r => [...r.cells]), out ? out.querySelector("code").textContent.trimEnd() : "");
  };
};
})();
