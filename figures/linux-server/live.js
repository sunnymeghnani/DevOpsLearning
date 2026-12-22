const $ = (sel, root = document) => root.querySelector(sel);
const $$ = (sel, root = document) => [...root.querySelectorAll(sel)];
const body = document.body;
const svg = $(".iso-svg");
const buttons = $$(".cmds button");
const ids = buttons.map((b) => b.dataset.id);
const still = matchMedia("(prefers-reduced-motion: reduce)");
const live = $("#live");
const say = $("#say");
const box = $("#typed");

// ---- theme: first load follows the system, the button switches it
const themeButton = $("#theme");
const system = matchMedia("(prefers-color-scheme: light)");
let chosen = false;
const setTheme = (name) => { body.dataset.theme = name; themeButton.textContent = name === "light" ? "Dark theme" : "Light theme"; };
setTheme(system.matches ? "light" : "dark");
system.addEventListener("change", () => { if (!chosen) setTheme(system.matches ? "light" : "dark"); });
themeButton.addEventListener("click", () => { chosen = true; setTheme(body.dataset.theme === "light" ? "dark" : "light"); });

// ---- the moving parts: x runs from 0 (at rest) to 1 (picked)
const part = Object.fromEntries(ids.map((id) => [id, { x: 0, v: 0, to: 0, drawn: -1 }]));
const items = Object.fromEntries(ids.map((id) => [id, $$(`[data-p="${id}"]`, svg)]));
const moving = (name) => $(`[data-m="${name}"]`, svg);
const [sleds, modules] = [[0, 1].map((i) => moving(`sled${i}`)), items.free];
const [bladeEl, needleEl, arcEl, paperEl] = ["blades", "needle", "arc", "paper"].map(moving);
const shift = (els, by, x) => { const [dx, dy] = offset(M, by); const t = `translate(${(dx * x).toFixed(2)} ${(dy * x).toFixed(2)})`; els.forEach((el) => el.setAttribute("transform", t)); };
const turnTo = (el, hinge, angle) => {
  const faces = tilted(M, hinge, angle);
  const paths = el.children;
  faces.forEach(([d, tone], i) => { paths[i].setAttribute("d", d); paths[i].dataset.shade = tone; });
  paths[faces.length].setAttribute("d", faces.map((f) => f[2]).join(""));
};
const draw = {
  df: (x) => shift(sleds, [0, DATA.out, 0], x),
  free: (x) => shift(modules, [0, 0, DATA.lift], x),
  top: (x) => { needleEl.setAttribute("d", needle(M, { ...DATA.dial, r: DATA.dial.r - 3 }, 37.3 * x)); arcEl.setAttribute("d", dialArc(M, { ...DATA.dial, r: DATA.dial.r + 4 }, 37.3 * x, 4)); },
  ss: (x) => DATA.doors.forEach(({ hinge, open }, i) => open && turnTo(moving(`door${i}`), hinge, 90 * x)),
  units: (x) => DATA.levers.forEach(({ hinge, up, drop }, i) => up !== drop && turnTo(moving(`lever${i}`), hinge, up + (drop - up) * x)),
  log: (x) => shift([paperEl], [0, -DATA.feed, 0], 1 - x),
};
let picked = "";
let spin = 0;
let spun = 9;
let frame = 0;
let last = 0;
function tick(now) {
  const dt = last ? Math.min((now - last) / 1000, 1 / 30) : 1 / 60;
  last = now;
  let busy = false;
  for (const id of ids) {
    const s = part[id];
    if (still.matches) { s.x = s.to; s.v = 0; }
    else for (let i = 0; i < 4; i++) { s.v += ((s.to - s.x) * 42 - s.v * 13) * (dt / 4); s.x += s.v * (dt / 4); }
    if (Math.abs(s.to - s.x) < 5e-4 && Math.abs(s.v) < 5e-3) { s.x = s.to; s.v = 0; } else busy = true;
    if (s.x !== s.drawn) { draw[id](s.x); s.drawn = s.x; }
  }
  if (spun < 4 && !still.matches) {
    spun += dt;
    spin += dt * 5 * Math.min(1, spun / 0.5) * Math.min(1, Math.max(0, (4 - spun) / 1.6));
    bladeEl.setAttribute("d", blades(M, DATA.fan, 0.3 + spin));
    busy = true;
  }
  frame = busy ? requestAnimationFrame(tick) : 0;
}
const run = () => { if (!frame) { last = 0; frame = requestAnimationFrame(tick); } };
still.addEventListener("change", run);

function showTelling(section) {
  const term = $(".term", section);
  const cell = $("mark", term);
  term.scrollLeft = 0;
  if (cell && term.scrollWidth > term.clientWidth + 1) {
    const right = cell.getBoundingClientRect().right - term.getBoundingClientRect().left;
    if (right > term.clientWidth - 8) term.scrollLeft = right - term.clientWidth + 12;
  }
}
function pick(id, { quiet = false } = {}) {
  const again = picked === id;
  picked = id;
  buttons.forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.id === id)));
  $$("[data-for]").forEach((el) => { el.hidden = el.dataset.for !== id; });
  ids.forEach((other) => { items[other].forEach((el) => el.classList.toggle("on", other === id)); part[other].to = other === id ? 1 : 0; });
  const section = $(`.panel [data-for="${id}"]`);
  showTelling(section);
  if (quiet) { part[id].x = 1; }
  else {
    if (again) { part[id].x = 0; part[id].v = 0; }
    live.textContent = "";
    requestAnimationFrame(() => { live.textContent = $("h2", section).textContent; });
    if (id === "top") spun = 0;
  }
  run();
}
buttons.forEach((b) => b.addEventListener("click", () => { say.replaceChildren(); say.removeAttribute("data-kind"); pick(b.dataset.id); }));
svg.addEventListener("click", (event) => { const hit = event.target.closest("[data-p]"); if (hit) { say.replaceChildren(); say.removeAttribute("data-kind"); pick(hit.dataset.p); } });
document.addEventListener("keydown", (event) => {
  if (event.key !== "ArrowLeft" && event.key !== "ArrowRight") return;
  if (event.altKey || event.ctrlKey || event.metaKey || event.shiftKey || event.target.closest("input,.term")) return;
  event.preventDefault();
  const next = (ids.indexOf(picked) + (event.key === "ArrowRight" ? 1 : ids.length - 1)) % ids.length;
  const inGroup = document.activeElement?.closest?.(".cmds");
  say.replaceChildren();
  say.removeAttribute("data-kind");
  pick(ids[next]);
  if (inGroup) buttons[next].focus();
});

// ---- the typing box: reads text, runs nothing, writes only with textContent
function split(text) {
  const out = [];
  let word = "";
  let quote = "";
  let open = false;
  for (const c of text) {
    if (quote) { if (c === quote) quote = ""; else word += c; }
    else if (c === "'" || c === '"') { quote = c; open = true; }
    else if (/\s/.test(c)) { if (word || open) out.push(word); word = ""; open = false; }
    else word += c;
  }
  if (word || open) out.push(word);
  return quote ? null : out;
}
function read(text) {
  const words = split(text);
  if (!words) return { no: ["This line has a quote that is not closed."] };
  if (words[0] === "sudo") words.shift();
  if (!words.length) return { no: ["Type one of the six commands, for example ", { code: "df -h" }, "."] };
  let name = words.shift();
  if (name === "systemctl") {
    if (words[0] !== "list-units") return { no: [{ code: words[0] ? `systemctl ${words[0]}` : "systemctl" }, " is not explained here. This page explains ", { code: "systemctl list-units --type=service" }, "."] };
    name += ` ${words.shift()}`;
  }
  const rule = Object.hasOwn(DATA.grammar, name) ? DATA.grammar[name] : null;
  if (!rule) return { no: [{ code: name }, " is not explained here. This page explains only the six commands on the buttons."] };
  const id = rule.id ?? name;
  const seen = new Set();
  const refuse = (what) => ({ no: [{ code: what }, " is not explained here for ", { code: name }, ". This page explains ", { code: DATA.commands[id] }, "."] });
  while (words.length) {
    const word = words.shift();
    if (rule.words?.includes(word)) { seen.add(word); continue; }
    const eq = word.startsWith("--") && word.includes("=") ? word.indexOf("=") : -1;
    const key = eq > 0 ? word.slice(0, eq) : word;
    if (rule.id === "units" && word === "--type" && words[0] === "service") { words.shift(); seen.add("--type=service"); continue; }
    if (rule.takes?.includes(key)) {
      const value = eq > 0 ? word.slice(eq + 1) : words.shift();
      if (!value) return { no: [{ code: key }, " needs a value after it."] };
      if (rule.values?.[key] && !rule.values[key].includes(value)) return refuse(`${key} ${value}`);
      seen.add(key);
      continue;
    }
    if (/^-[A-Za-z]+$/.test(word)) {
      const odd = [...word.slice(1)].find((c) => !(rule.flags ?? "").includes(c));
      if (odd) return refuse(`-${odd}`);
      [...word.slice(1)].forEach((c) => seen.add(c));
      continue;
    }
    return refuse(word);
  }
  if (rule.need && !seen.has(rule.need)) return { no: [rule.needNote, " This page explains ", { code: DATA.commands[id] }, "."] };
  return { id };
}
function write(kind, parts) {
  say.dataset.kind = kind;
  say.replaceChildren(...parts.map((p) => { if (typeof p === "string") return document.createTextNode(p); const el = document.createElement("code"); el.textContent = p.code; return el; }));
}
$("#type").addEventListener("submit", (event) => {
  event.preventDefault();
  const found = read(box.value.slice(0, 200));
  if (found.no) return write("no", ["\u2715 ", ...found.no, " Nothing was run."]);
  write("yes", ["\u2713 ", `${buttons[ids.indexOf(found.id)].querySelector("b").textContent}: lit in the drawing. Nothing was run.`]);
  pick(found.id);
});
addEventListener("resize", () => { const s = $(`.panel [data-for="${picked}"]`); if (s) showTelling(s); });
Object.values(draw).forEach((f) => f(0));
// linux-server.html#ss opens with that command picked
const asked = () => (ids.includes(location.hash.slice(1)) ? location.hash.slice(1) : "");
pick(asked() || "df", { quiet: true });
addEventListener("hashchange", () => { if (asked()) pick(asked()); });
