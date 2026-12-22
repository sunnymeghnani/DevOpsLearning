// node check.mjs : the samples against the handbook's cards, and the rules for the built file.
import { existsSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { COMMANDS } from "./content.mjs";

const HERE = dirname(fileURLToPath(import.meta.url));
const CARDS = join(HERE, "..", "..", "commands");
let bad = 0;
const check = (ok, what) => { console.log(`${ok ? "ok  " : "FAIL"} ${what}`); if (!ok) bad += 1; };

for (const c of COMMANDS) {
  const path = join(CARDS, c.card.file);
  if (!existsSync(path)) { check(false, `${c.id}: ${c.card.file} not found`); continue; }
  const text = readFileSync(path, "utf8").split("\n").map((l) => l.trimEnd());
  const missing = c.lines.map((l) => l.replace(/^\$ /, "")).filter((l) => !text.some((t) => t === l || t === `$ ${l}`));
  check(!missing.length, `${c.id}: ${c.lines.length} sample lines are in ${c.card.file}${missing.length ? `\n       not found: ${missing.join("\n       not found: ")}` : ""}`);
  check(text.some((t) => t.includes(c.ran)), `${c.id}: the command it was run with is in the card`);
  const form = c.next[2] ?? c.next[0];
  const shape = new RegExp(`^${form.replace(/[.*+?^${}()|[\]\\]/g, "\\$&").replace(/\b(?:MOUNT|HOST|PORT|UNIT)\b/g, "\\S+")}$`);
  check(text.some((t) => t.includes(`\`${form}\``)) && shape.test(c.next[0]), `${c.id}: the next command is in ${c.card.file} (${c.next[0]}${c.next[2] ? `, there as ${form}` : ""})`);
  check(c.lines[c.tell]?.split(c.cell).length === 2, `${c.id}: the marked words are once in the marked line`);
}
const html = readFileSync(join(HERE, "..", "linux-server.html"), "utf8");
check(Buffer.byteLength(html) < 450_000, `page is ${Buffer.byteLength(html)} bytes, under 450,000`);
const licence = readFileSync(join(HERE, "kit", "LICENSE"), "utf8").trim();
check(html.includes(licence), "the whole MIT notice is in the page");
check(/<!--[\s\S]*?Permission is hereby granted[\s\S]*?-->/.test(html), "the notice is inside an HTML comment");
const urls = [...html.matchAll(/\b(?:https?:)?\/\/[a-z0-9.-]+\.[a-z]{2,}[^\s"'<>)]*/gi)].map((m) => m[0]);
check(urls.every((u) => u.includes("www.w3.org/")), `no address in the page but the SVG namespace (${[...new Set(urls)].join(", ") || "none"})`);
const BACK = 'href="../index.html#cmd-df"';
check(html.split(BACK).length === 2, "one link, back to the handbook");
check(!/\b(?:src|srcset|href)\s*=|@import|url\((?!#)|\bfetch\(|XMLHttpRequest|WebSocket|sendBeacon|import\(/i.test(html.replace(BACK, "")), "nothing that loads or sends");
check(!/innerHTML|outerHTML|insertAdjacentHTML|document\.write|\beval\(/.test(html), "no HTML is ever written by the script");
console.log(bad ? `${bad} failed` : "all passed");
process.exit(bad ? 1 : 0);
