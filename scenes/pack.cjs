/* Build step: node pack.cjs < {js, scenes} JSON -> {js, scenes, plays}. Source files stay readable; only the output is packed.
   Scenes: JSON text, repeated pieces replaced by one character each, unpacked by a small loop (no eval).
   Player: long local names get two letters; names that are also a property, a key or a word in a string stay. */
const inp = JSON.parse(require("fs").readFileSync(0, "utf8")), B = s => Buffer.byteLength(s);
const plays = new Function("window", inp.scenes + ";return window.CV_PLAYS")({});
function squeeze(list) {
  let s = JSON.stringify(list), n = 0;
  const free = [..."~^#%*;?@!$&+=_|QXZJjqzKVYUHWGBxFMOE"].filter(c => !s.includes(c)), code = i => free[i] || String.fromCharCode(192 + i - free.length);
  for (;;) {
    const count = new Map(), c = B(code(n));
    for (let L = 2; L <= 60; L++) for (let i = 0; i + L <= s.length; i++) { const t = s.substr(i, L); count.set(t, (count.get(t) || 0) + 1); }
    const best = [...count].filter(e => e[1] > 1).map(([t, k]) => [k * (B(t) - c) - B(t) - c, t]).filter(e => e[0] > 0).sort((a, b) => b[0] - a[0]).slice(0, 300);
    let used = 0;
    for (const [g, t] of best) { const p = s.split(t), real = (p.length - 1) * (B(t) - c) - B(t) - c; if (real < g * .9 || real < 1) continue; const k = code(n); if (B(k) !== c) break; s = p.join(k) + k + t; n++; if (++used > 5) break; }
    if (!used) break;
  }
  const q = s.replace(/[\\']/g, "\\$&").replace(/<\//g, "<\\/");
  return `window.cvPlays=()=>{let s='${q}',f='${free.join("")}',i=${n},a;while(i--){a=s.split(f[i]||String.fromCharCode(192+i-f.length));s=a.join(a.pop())}return JSON.parse(s)};`;
}
const out = squeeze(plays), test = {}; new Function("window", out)(test);
if (JSON.stringify(test.cvPlays()) !== JSON.stringify(plays)) throw Error("scenes changed while packing");
let js = inp.js;
const lits = /"(?:[^"\\\n]|\\.)*"|'(?:[^'\\\n]|\\.)*'/g, noStr = js.replace(lits, '""');
const all = new Set(js.match(/[A-Za-z_$][\w$]*/g)), decl = new Set([...noStr.matchAll(/(?:const|let|function) ([A-Za-z_]\w{2,})|[,;] ?([A-Za-z_]\w{2,}) ?=(?![=>])/g)].map(m => m[1] || m[2]));
let k = 0; const fresh = () => { for (;;) { const t = "abcdefghijklmnopqrstuvwxyz"[k % 26] + "ABCDEFGHIJKLMNOPQRSTUVWXYZ"[k / 26 | 0]; k++; if (!all.has(t)) return t; } };
for (const w of decl) {
  const any = RegExp("\\.\\s*" + w + "\\b(?<!\\.\\.\\." + w + ")|\\b" + w + "\\s*:|[{,]\\s*" + w + "\\s*(?=[,}])");
  if (any.test(noStr)) continue;
  const t = fresh(), re = RegExp("(?<![\\w$.]|\\.\\.\\.)" + w + "(?![\\w$])|(?<=\\.\\.\\.)" + w + "(?![\\w$])", "g"); let pos = 0, r = "";
  for (const m of js.matchAll(lits)) { r += js.slice(pos, m.index).replace(re, t) + m[0]; pos = m.index + m[0].length; }
  js = r + js.slice(pos).replace(re, t);
}
/* long property names used often: e.setAttribute -> e[xX] */
const props = {}, code_ = f => { let pos = 0, r = ""; for (const m of js.matchAll(lits)) { r += f(js.slice(pos, m.index)) + m[0]; pos = m.index + m[0].length; } js = r + f(js.slice(pos)); };
code_(c => { for (const m of c.matchAll(/(?<![.?])\.([A-Za-z]{5,})\b/g)) props[m[1]] = (props[m[1]] || 0) + 1; return c; });
const alias = Object.entries(props).filter(([p, c]) => c * (p.length - 3) > p.length + 6).map(([p]) => [p, fresh()]);
code_(c => alias.reduce((c, [p, t]) => c.replace(RegExp("(?<![.?])\\." + p + "\\b", "g"), `[${t}]`), c));
js = js.replace('"use strict";', '"use strict";const ' + alias.map(([p, t]) => `${t}="${p}"`).join() + ";");
process.stdout.write(JSON.stringify({ js, scenes: out, plays }));
