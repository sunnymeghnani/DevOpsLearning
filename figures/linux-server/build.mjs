// Builds ../linux-server.html (figures/linux-server.html): one file, nothing loaded from anywhere.
//   node build.mjs           write the page
//   node build.mjs --audit   write it, then prove the geometry
import { readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { ISO_CSS, figureSvg } from "./kit/iso-kit.mjs";
import * as A from "./kit/audit.mjs";
import { COMMANDS, GRAMMAR } from "./content.mjs";
import { WIDTH, HEIGHT, P, M, R, OUT, LIFT, FEED, FAN, DIAL, DOORS, LEVERS, STATES, SHADOW, settle } from "./scene.mjs";

const HERE = dirname(fileURLToPath(import.meta.url));
const file = (name) => readFileSync(join(HERE, name), "utf8");
const esc = (t) => t.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
const code = (t) => `<code>${esc(t)}</code>`;
const words = (t) => `<code>${t.split(" ").map((w) => `<span>${esc(w)}</span>`).join(" ")}</code>`;

// Same drawing, fewer bytes: absolute line paths become relative ones, in whole tenths so nothing drifts.
const compact = (markup) => markup.replace(/ d="([MLZ0-9. -]+)"/g, (_, d) => {
  let [px, py] = [0, 0];
  const n = (v) => String(v / 10).replace(/^(-?)0\./, "$1.");
  const pair = (a, b) => n(a) + (b < 0 ? "" : " ") + n(b);
  let [sx, sy] = [0, 0];
  const out = d.replace(/([MLZ])([^MLZ]*)/g, (_all, c, rest) => {
    if (c === "Z") { [px, py] = [sx, sy]; return "z"; }
    const [x, y] = rest.trim().split(/[ ,]+/).map((v) => Math.round(Number(v) * 10));
    const move = [x - px, y - py];
    [px, py] = [x, y];
    if (c === "M") { [sx, sy] = [x, y]; return `M${pair(x, y)}`; }
    return move[0] || move[1] ? `l${pair(...move)}` : "";
  });
  return ` d="${out.replace(/(l[^lMz]+)((?:l[^lMz]+)+)/g, (_a, first, more) => first + more.replace(/l/g, (_l, i) => (more[i + 1] === "-" ? "" : " ")))}"`;
});

const items = settle();
const svg = figureSvg({
  width: WIDTH, height: HEIGHT, className: "pick",
  label: "A rack server with its lid off, on a workbench. Two drive sleds and three small port doors are in its front. Inside are a row of fans, the processor cooler with a fan and a dial, and four memory modules. Beside it stand a box with three switches and a paper strip printer.",
  body: [SHADOW, ...items.map((i) => i.svg)].map(compact),
});

const SIGN = {
  ok: '<path d="M3 10l4.5 4.5L16 5"/>',
  bad: '<path d="M10 2.5 18 17H2Z"/><path d="M10 8v4M10 14.6v.1"/>',
  shut: '<rect x="4" y="9" width="12" height="8" rx="1.5"/><path d="M6.5 9V6.5a3.5 3.5 0 0 1 7 0V9"/>',
  ring: '<circle cx="10" cy="10" r="6"/>',
};
const WORD = { ok: "", bad: "Needs a look: ", shut: "Closed to others: ", ring: "" };
const reading = ([kind, name, value]) => `<li data-kind="${kind}"><svg viewBox="0 0 20 20" aria-hidden="true">${SIGN[kind]}</svg><span>${WORD[kind] ? `<span class="sr">${WORD[kind]}</span>` : ""}<b>${esc(name)}</b>${esc(value)}</span></li>`;
const ORDER = { df: "On the server, left to right:", free: "On the bar of the front module:", top: "From the dial and the sample:", ss: "On the server, left to right:", units: "On the switch box, left to right:", log: "On the paper strip:" };

const line = (c, text, i) => {
  if (text.startsWith("$ ")) return `<span class="ln cmd"><span class="sg"></span>${esc(text)}</span>`;
  if (i !== c.tell) return `<span class="ln"><span class="sg"></span>${esc(text)}</span>`;
  const [a, b] = text.split(c.cell);
  return `<span class="ln tell"><span class="sg" aria-hidden="true">▶</span><span class="sr">The line that matters: </span>${esc(a)}<mark>${esc(c.cell)}</mark>${esc(b)}</span>`;
};
const panel = (c) => `<section data-for="${c.id}" aria-labelledby="t-${c.id}">
<div><h2 id="t-${c.id}">${esc(c.title)}</h2><dl class="pieces">${c.pieces.map(([p, m]) => `<dt>${code(p)}</dt><dd>${esc(m)}</dd>`).join("")}</dl></div>
<div class="term${c.id === "ss" || c.id === "log" ? " wraps" : ""}" tabindex="0" role="region" aria-label="Sample output"><span class="in"><span class="ln cmd"><span class="sg"></span><span class="stay">$ ${esc(c.ran)}</span></span>${c.lines.map((t, i) => line(c, t, i)).join("")}</span></div>
<p class="note">Sample from the handbook's ${esc(c.card.name)} card.${c.ranNote ? ` ${esc(c.ranNote)}` : ""}</p>
<div><h3>What it means</h3><p>${esc(c.means)}</p></div>
<div><h3>In the picture</h3><p>${esc(c.look)}</p></div>
<div class="next"><h3>Do this next</h3><p>${code(c.next[0])}</p><p>${esc(c.next[1])}</p></div>
</section>`;

const data = { out: OUT, lift: LIFT, feed: FEED, fan: FAN, dial: DIAL, doors: DOORS.map(({ hinge, open }) => ({ hinge, open })), levers: LEVERS, grammar: GRAMMAR, commands: Object.fromEntries(COMMANDS.map((c) => [c.id, c.command])) };
const script = `(()=>{"use strict";const M=${JSON.stringify(M)};const DATA=${JSON.stringify(data)};\n${file("moving.mjs").replace(/^export /gm, "").replace(/^\/\/.*\n/gm, "")}\n${file("live.js")}})();`.replace(/<\/(script)/gi, "<\\/$1");

const html = `<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<!--
The drawing on this page is made with the "anatomy" figure kit (iso-kit, lathe, tube), whose styles and
drawing output are included here. The kit's licence:

${file("kit/LICENSE").trim()}
-->
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Inside a Linux server: six commands</title>
<style>${ISO_CSS.trim()}
${file("page.css")}</style>
</head>
<body class="iso" data-theme="light">
<div class="wrap">
<header><div><h1>Inside a Linux server: what each command looks at</h1><a class="back" href="../index.html#cmd-df">Back to the handbook</a></div><button id="theme" type="button">Dark theme</button></header>
<div class="controls">
<form class="typing" id="type" autocomplete="off"><label for="typed">Type a command</label><input id="typed" type="text" placeholder="df -h" maxlength="200" spellcheck="false" autocapitalize="none" autocorrect="off" aria-describedby="say"><button type="submit">Show</button><p class="say" id="say" role="status">Or press a button. Left and Right keys move between them.</p></form>
<div class="cmds" role="group" aria-label="Commands">${COMMANDS.map((c, i) => `<button type="button" data-id="${c.id}" aria-pressed="${!i}"><b>${esc(c.part)}</b>${words(c.command)}</button>`).join("")}</div>
</div>
<main class="stage">
<div class="iso-plate">${svg}
${COMMANDS.map((c) => `<div data-for="${c.id}"><p class="order">${ORDER[c.id]}</p><ul class="readings">${c.readings.map(reading).join("")}</ul></div>`).join("\n")}
</div>
<article class="panel">
${COMMANDS.map(panel).join("\n")}
</article>
</main>
<p class="caption"><b>Only a picture:</b> a real server has no switches for its services, no paper printer for its log and no doors for its ports. A port number is not a socket on the case. The level bars and the dial are drawn too. <b>Simulation:</b> all numbers are the sample output on the handbook's cards. This page runs nothing and sends nothing.</p>
<p class="sr" role="status" id="live"></p>
</div>
<script>${script}</script>
</body>
</html>
`;
writeFileSync(join(HERE, "..", "linux-server.html"), html);
console.log(`linux-server.html ${Buffer.byteLength(html)} bytes · drawing ${Buffer.byteLength(svg)} · ${R.solids.length} solids · ${R.tubes.length} cables · ${R.items.length} drawn items`);
A.auditOrExit(R, P, { frames: STATES.slice(1) });
