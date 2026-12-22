// The drawing: a rack server with its lid off, on a workbench. World units, x to the right along the
// server's front, y towards the reader, z up. Every solid is drawn and recorded by the same helper,
// so the audit checks what the reader sees.
import * as k from "./kit/iso-kit.mjs";
import * as G from "./kit/lathe.mjs";
import * as A from "./kit/audit.mjs";
import { tubePieces, tubeSvg } from "./kit/tube.mjs";
import * as V from "./moving.mjs";

export const WIDTH = 720;
export const HEIGHT = 586;

const BENCH = { x: -34, y: -34, w: 520, d: 430, r: 5 };
const BOARD_H = 112;
const LEG = 74;

export const P = k.fitProjection(
  [...k.boxCorners(BENCH, -12, 0), ...k.boxCorners({ x: -34, y: -34, w: 520, d: 5 }, 0, BOARD_H + 5), ...k.boxCorners({ x: -24, y: -24, w: 500, d: 410 }, -LEG, -12)],
  WIDTH, HEIGHT, { pad: 9, azimuth: 52, elevation: 38 },
);
export const M = V.cameraFrom(P);

export const R = A.recorder(P);
const S = k.solidSvg;
const L = k.lineSvg;
const D = k.dotsSvg;
const at = (p) => k.iso(p, P);
const pts = (list) => list.map(at);
const poly = (list, closed = true) => k.pathOf(pts(list), closed);

// ---------- helpers: each one draws an item and records its true shape
let names = 0;
function put({ name = `part${names++}`, piece = "", mat = "steel", svg, shapes, move, centre, id }) {
  const markup = `<g class="it m-${mat}"${piece ? ` data-p="${piece}"` : ""}${id ? ` data-m="${id}"` : ""}>${svg}</g>`;
  return R.put({ name, piece, move, at: centre, svg: markup, shapes: shapes.map((s) => R.solid(s)) });
}
const mid = ({ x, y, w, d }, z, h) => [x + w / 2, y + d / 2, z + h / 2];
function box(name, plan, z, h, { mat, piece, tone = "mid", crease = "lo", bevel = 0, steps = 3, inner = "", extra = "", move, id } = {}) {
  const full = { r: 0.6, ...plan };
  return put({ name, piece, mat, move, id, centre: mid(full, z, h), svg: S(k.slabOf(full, z, h, P, steps, bevel), { tone, crease, inner }) + extra, shapes: [A.slab(full, z, h, { name }, steps)] });
}
function cyl(name, x, y, r, z, h, { mat, piece, tone = "mid", crease = "lo", bevel = 0, inner = "", extra = "", move } = {}) {
  return put({ name, piece, mat, move, centre: [x, y, z + h / 2], svg: S(k.cylinder(x, y, r, z, h, P, Math.max(16, Math.round(r * 3)), bevel), { tone, crease, inner }) + extra, shapes: [A.cylinder(x, y, r, z, h, { name })] });
}
const rod = (name, o, a, r, len, opts = {}) => {
  const F = G.frameAlong(o, a);
  const profile = opts.profile ?? [[0, r], [len, r]];
  return put({ name, mat: opts.mat, piece: opts.piece, centre: G.pointOf(F, len / 2, 0, 0), svg: S(G.solidOf(profile, F, P), { tone: "mid", crease: "lo", inner: opts.inner?.(F) ?? "" }), shapes: [A.solid(F, profile, { name })] });
};
const top = (plan, z, steps = 3) => k.planOutline(plan, z, P, steps);
const screws = (list, z, size = 0.9) => L(list.map(([x, y]) => k.ring(x, y, 2.1, z, P, 12)).join(""), { tone: "lo" }) + D(list.map(([x, y]) => at([x, y, z])), { size, tone: "hi" });
// a closed outline on the face that looks along +y (front) or +x (side)
const front = (x0, z0, x1, z1, y, r = 0, steps = 3) => k.pathOf(k.roundedPlan({ x: x0, y: z0, w: x1 - x0, d: z1 - z0, r }, steps).map(([x, z]) => at([x, y, z])), true);
const side = (y0, z0, y1, z1, x, r = 0, steps = 3) => k.pathOf(k.roundedPlan({ x: y0, y: z0, w: y1 - y0, d: z1 - z0, r }, steps).map(([y, z]) => at([x, y, z])), true);
const fill = (d, cls) => `<path class="${cls}" d="${d}"/>`;
const ALONG_X = { o: [0, 0, 0], a: [1, 0, 0], u: [0, 1, 0], v: [0, 0, 1] };

// ---------- workbench
const wood = [20, 98, 180, 266, 332].map((y) => k.lineOnTop([BENCH.x, y], [BENCH.x + BENCH.w, y], 0, P)).join("");
put({
  name: "stand.top", mat: "wood", centre: [226, 181, -12],
  svg: S(k.slabOf(BENCH, -12, 12, P, 4, 1.4), { tone: "mid", crease: "lo", inner: L(k.sideSeam(BENCH, -6, P, 4), { tone: "faint" }) }) + L(wood, { tone: "faint" }) + screws(k.corners(BENCH, 9), 0),
  shapes: [A.slab(BENCH, -12, 12, { name: "stand.top" }, 4)],
});
const CASE = { x: -20, y: -20, w: 492, d: 402, r: 1 };
box("stand.case", CASE, -36, 24, { mat: "wood", steps: 2 });
for (let i = 0; i < 3; i++) {
  const x = -12 + i * 160;
  const plan = { x, y: CASE.y + CASE.d, w: 154, d: 3, r: 0.6 };
  const y = plan.y + 3;
  box(`stand.drawer${i}`, plan, -34, 20, {
    mat: "wood", steps: 2,
    extra: L(front(x + 5, -30, x + 149, -18, y, 1), { tone: "faint" }) + L(front(x + 14, -28, x + 42, -20, y, 0.8), { tone: "lo" }) + L([-25.5, -23].map((z, n) => k.segment([x + 18, y, z], [x + (n ? 38 : 32), y, z], P)).join(""), { tone: "lo", free: true }) + D(pts([[x + 7.5, y, -28], [x + 146.5, y, -28], [x + 7.5, y, -20], [x + 146.5, y, -20]]), { size: 0.8 }),
  });
  for (const px of [66, 96]) box(`stand.pull${i}.${px}`, { x: x + px, y, w: 3, d: 4, r: 0.4 }, -26, 4, { steps: 2 });
  box(`stand.bar${i}`, { x: x + 60, y: y + 4, w: 45, d: 3, r: 1 }, -26.5, 5, { steps: 2 });
}
for (const [x, y] of k.corners(CASE, 11)) {
  box(`stand.leg.${x}.${y}`, { x: x - 9, y: y - 9, w: 18, d: 18, r: 1 }, -LEG + 6, LEG - 42, { mat: "wood", steps: 2 });
  cyl(`stand.foot.${x}.${y}`, x, y, 8, -LEG, 6, { mat: "dark" });
}
{
  const [a, b] = [CASE.x + 20, CASE.x + CASE.w - 20];
  const yF = CASE.y + CASE.d - 11;
  box("stand.rail.front", { x: a, y: yF - 3, w: b - a, d: 6 }, -62, 9, { mat: "wood", steps: 2 });
  box("stand.rail.side", { x: CASE.x + CASE.w - 14, y: CASE.y + 20, w: 6, d: CASE.d - 40 }, -62, 9, { mat: "wood", steps: 2 });
}

// ---------- tool board at the back
{
  const y = -29;
  const holes = [];
  for (let x = -22; x <= 476; x += 15.5) for (let z = 12; z <= 102; z += 15) holes.push(at([x, y, z]));
  box("stand.board", { x: -34, y: -34, w: 520, d: 5, r: 0.5 }, 0, BOARD_H, { mat: "peg", steps: 2, extra: D(holes, { size: 0.9, tone: "mid" }) });
  box("stand.board.rail", { x: -34, y: -35, w: 520, d: 8, r: 0.8 }, BOARD_H, 5, { mat: "wood", steps: 2, extra: D(pts([-20, 80, 180, 280, 380, 472].map((x) => [x, -31, BOARD_H + 5])), { size: 0.8 }) });
}
// the side board, so the bench stands in a corner of the workshop
{
  const x = -29;
  const holes = [];
  for (let y = -14; y <= 316; y += 15.5) for (let z = 12; z <= 102; z += 15) holes.push(at([x, y, z]));
  box("stand.side", { x: -34, y: -29, w: 5, d: 351, r: 0.3 }, 0, BOARD_H, { mat: "peg", steps: 1, extra: D(holes, { size: 0.9, tone: "mid" }) });
  box("stand.side.rail", { x: -35, y: -27, w: 8, d: 349, r: 0.5 }, BOARD_H, 5, { mat: "wood", steps: 1, extra: D(pts([40, 140, 240, 312].map((y) => [-31, y, BOARD_H + 5])), { size: 0.8 }) });
  box("stand.side.post", { x: -35, y: 322, w: 8, d: 8, r: 0.6 }, 0, BOARD_H + 5, { mat: "wood", steps: 2 });
  // spare drives on a shelf
  box("spare.shelf", { x, y: 26, w: 24, d: 104, r: 1 }, 56, 4, { steps: 2 });
  for (let i = 0; i < 4; i++) {
    const y = 31 + i * 24;
    box(`spare${i}`, { x: x + 1, y, w: 21, d: 20, r: 0.8 }, 60, i === 2 ? 14 : 22, { mat: "dark", steps: 2, extra: fill(side(y + 3, 63, y + 17, 70, -7, 0.8), "card") + L(side(y + 3, 63, y + 17, 70, -7, 0.8), { tone: "lo" }) + L(k.segment([-7, y + 14, 66.5], [-7, y + 6, 66.5], P), { tone: "mid", free: true }) });
  }
  // the check list
  box("clip.board", { x, y: 158, w: 2, d: 50, r: 0.6 }, 36, 66, { mat: "red", steps: 2 });
  box("clip.page", { x: x + 2, y: 163, w: 0.6, d: 40, r: 0 }, 41, 54, { mat: "paper", steps: 1, extra: L([86, 78, 70, 62, 54].map((z) => side(195, z - 1.6, 199, z + 1.6, x + 2.6, 0.4)).join(""), { tone: "mid" }) + L([86, 78, 70, 62, 54].map((z, i) => k.segment([x + 2.6, 191, z], [x + 2.6, [168, 174, 170, 178, 172][i], z], P)).join(""), { tone: "mid", free: true }) + L([86, 78, 70].map((z) => poly([[x + 2.6, 198, z + 0.4], [x + 2.6, 197, z - 1], [x + 2.6, 195, z + 1.6]], false)).join(""), { tone: "hi", free: true }) });
  box("clip.jaw", { x: x + 2, y: 174, w: 3, d: 18, r: 0.8 }, 95, 9, { steps: 2 });
  // a second cable on its hook
  const F = G.frameOf([x, 268, 68], [1, 0, 0], [0, 1, 0], [0, 0, 1]);
  put({
    name: "coil2", mat: "dark", centre: [x + 3, 268, 68],
    svg: S(G.ringBand(0, 6, 16, 28, F, P), { tone: "mid", crease: "none" }) + L([18, 20, 22, 24, 26].map((r) => G.circleOf(F, 6, r, P, 64)).join(""), { tone: "faint" }),
    shapes: [A.ring(F, 0, 6, 16, 28, { name: "coil2" })],
  });
  box("coil2.tie", { x: x + 6, y: 265, w: 1.6, d: 6, r: 0.4 }, 39, 14, { mat: "red", steps: 2 });
  rod("coil2.hook", [x, 268, 81.6], [1, 0, 0], 2.2, 6);
  rod("coil2.hook.tip", [x + 6, 268, 81.6], [1, 0, 0], 2.8, 5);
}
// network cable, coiled on a hook
{
  const F = G.frameOf([34, -29, 72], [0, 1, 0], [1, 0, 0], [0, 0, 1]);
  put({
    name: "coil", mat: "blue", centre: [34, -26, 72],
    svg: S(G.ringBand(0, 6, 15, 26, F, P), { tone: "mid", crease: "none" }) + L([16.8, 18.6, 20.4, 22.2, 24.1].map((r) => G.circleOf(F, 6, r, P, 64)).join(""), { tone: "lo" }),
    shapes: [A.ring(F, 0, 6, 15, 26, { name: "coil" })],
  });
  box("coil.tie", { x: 31, y: -23, w: 6, d: 1.6, r: 0.4 }, 45, 13, { mat: "dark", steps: 2 });
  rod("coil.hook", [34, -29, 84.6], [0, 1, 0], 2.2, 6);
  rod("coil.hook.tip", [34, -23, 84.6], [0, 1, 0], 2.8, 5);
}
// screwdriver rack
box("rack", { x: 92, y: -29, w: 88, d: 13, r: 1 }, 76, 4, { steps: 2, extra: screws([[96, -26], [176, -26]], 80, 0.8) });
[["red", 104, 1.6, 24], ["dark", 124, 1.3, 30], ["blue", 144, 1.6, 20], ["red", 164, 1.1, 27]].forEach(([mat, x, r, len], i) => {
  const y = -20.5;
  cyl(`driver.shaft${i}`, x, y, r, 76 - len, len);
  cyl(`driver.neck${i}`, x, y, 2.4, 80, 4);
  cyl(`driver.grip${i}`, x, y, 4.6, 84, 20, { mat, inner: L(k.knurl(x, y, 4.6, 84, 104, 14, P, 0), { tone: "faint" }), bevel: 0.8 });
});
// steel rule
{
  const marks = (len, major) => Array.from({ length: 15 }, (_, i) => i).filter((i) => (i % 5 === 0) === major).map((i) => k.segment([206, -27.4, 38 + i * 4], [206 + len, -27.4, 38 + i * 4], P)).join("");
  box("rule", { x: 206, y: -29, w: 13, d: 1.6, r: 0.3 }, 34, 72, { steps: 2, extra: L(marks(3.4, false), { tone: "lo" }) + L(marks(6.4, true), { tone: "mid" }) + L(front(210.5, 99, 214.5, 103, -27.4, 2, 5), { tone: "mid" }) });
}
// parts bins
box("shelf", { x: 318, y: -29, w: 156, d: 26, r: 1 }, 50, 4, { steps: 2 });
for (let i = 0; i < 4; i++) {
  const x = 321 + i * 38;
  const plan = { x, y: -28, w: 36, d: 23, r: 1.4 };
  box(`bin${i}`, plan, 54, 24, {
    mat: ["blue", "red", "blue", "dark"][i], steps: 3,
    extra: fill(top(k.insetPlan(plan, 2.4), 78), "well") + L(top(k.insetPlan(plan, 2.4), 78), { tone: "lo" }) + fill(front(x + 6, 58, x + 30, 68, -5, 1), "card") + L(front(x + 6, 58, x + 30, 68, -5, 1), { tone: "lo" }) + L([61.5, 64.5].map((z, n) => k.segment([x + 9, -5, z], [x + (n ? 27 : 20), -5, z], P)).join(""), { tone: "mid", free: true }) + D(Array.from({ length: 9 }, (_, n) => at([x + 8 + (n % 5) * 5, -21 + Math.floor(n / 5) * 7 + (n % 2) * 3, 78])), { size: 1, tone: "hi" }),
  });
}

// ---------- mat, tools and lid screws in front of the server
const MAT = { x: -16, y: 2, w: 352, d: 386, r: 7 };
box("mat", MAT, 0, 1.2, { mat: "mat", steps: 5, crease: "none", extra: L(top(k.insetPlan(MAT, 4), 1.2, 5), { tone: "faint" }) + L(k.ring(MAT.x + 13, MAT.y + MAT.d - 13, 3.6, 1.2, P, 18), { tone: "mid" }) + D([at([MAT.x + 13, MAT.y + MAT.d - 13, 1.2])], { size: 1.2, tone: "hi" }) });
rod("tool.grip", [44, 378, 6.2], [1, 0, 0], 5, 40, { mat: "red", profile: [[0, 3.4], [2, 5], [34, 5], [40, 3]], inner: (F) => L(G.ribsOf(F, 2, 34, 5, 14, P), { tone: "faint" }) });
rod("tool.shaft", [84, 378, 6.2], [1, 0, 0], 1.6, 62);
rod("tool.tip", [146, 378, 6.2], [1, 0, 0], 2.4, 6, { profile: [[0, 1.6], [2, 2.4], [6, 1]] });
box("tool.rest", { x: 110, y: 374, w: 5, d: 8, r: 0.5 }, 1.2, 3.4, { mat: "dark", steps: 2 });
{
  const [x, y] = [412, 368];
  cyl("dish", x, y, 21, 0, 5, { bevel: 1, extra: fill(k.ring(x, y, 17, 5, P, 40), "well") + L(k.ring(x, y, 17, 5, P, 40), { tone: "lo" }) });
  [[-7, -4], [6, -7], [1, 6], [-9, 7], [10, 4]].forEach(([dx, dy], i) => cyl(`lid.screw${i}`, x + dx, y + dy, 2.9, 5, 2.6, { extra: L(k.lineOnTop([x + dx - 2.9, y + dy], [x + dx + 2.9, y + dy], 7.6, P), { tone: "mid" }) }));
}

// ---------- the server
for (const [x, y] of [[26, 36], [294, 36], [26, 314], [294, 314]]) cyl(`srv.foot.${x}.${y}`, x, y, 8, 1.2, 2.8, { mat: "dark" });
box("srv.floor", { x: 0, y: 10, w: 320, d: 327, r: 1 }, 4, 2, { steps: 2 });
{
  const vents = Array.from({ length: 22 }, (_, i) => front(10 + i * 9.6, 44, 16 + i * 9.6, 54, 12.5, 2, 3)).join("");
  box("srv.back", { x: 0, y: 10, w: 320, d: 2.5, r: 0.4 }, 6, 54, { steps: 2, extra: fill(vents, "slot") + L(vents, { tone: "lo" }) });
  const ribs = [30, 76, 206].map((y) => side(y, 40, y + 36, 46, 2.5, 3, 5)).join("");
  const tag = side(130, 30, 178, 52, 2.5, 1.4);
  box("srv.left", { x: 0, y: 12.5, w: 2.5, d: 324.5, r: 0.4 }, 6, 54, { steps: 2, extra: L(ribs, { tone: "lo" }) + D(pts([20, 122, 188, 250].map((y) => [2.5, y, 53])), { size: 1 }) + fill(tag, "card") + L(tag, { tone: "lo" }) + L([47, 42, 37].map((z, i) => k.segment([2.5, 173, z], [2.5, [140, 152, 146][i], z], P)).join(""), { tone: "mid", free: true }) });
}
{
  const x = 320;
  const slots = Array.from({ length: 11 }, (_, i) => side(140 + i * 8, 24, 143.4 + i * 8, 46, x, 1.6, 4)).join("");
  box("srv.right", { x: 317.5, y: 12.5, w: 2.5, d: 324.5, r: 0.4 }, 6, 54, {
    steps: 2,
    extra: L(slots, { tone: "lo" }) + L([30, 110, 250, 320].map((y) => side(y - 3, 48, y + 3, 54, x, 3, 5)).join(""), { tone: "lo" }) + D(pts([30, 110, 250, 320].map((y) => [x, y, 51])), { size: 1 }) + L(side(262, 14, 306, 32, x, 1), { tone: "lo" }) + L([19, 23, 27].map((z, i) => k.segment([x, 302, z], [x, [282, 270, 276][i], z], P)).join(""), { tone: "lo", free: true }),
  });
}

// drive cage: hollow, so the sleds really sit inside
box("cage.plane", { x: 2.5, y: 264, w: 208, d: 5, r: 0.4 }, 6, 51, { mat: "pcb", steps: 2 });
for (const [i, x, w] of [[0, 2.5, 3.5], [1, 104, 4], [2, 206, 4.5]]) box(`cage.wall${i}`, { x, y: 269, w, d: 68, r: 0.3 }, 6, 51, { steps: 2 });
for (const [i, x] of [[0, 6], [1, 108]]) box(`cage.shelf${i}`, { x, y: 269, w: 98, d: 68, r: 0.3 }, 30, 3, { steps: 2 });
{
  const vents = [];
  for (let r = 0; r < 4; r++) for (let c = 0; c < 8; c++) vents.push(top({ x: 14 + c * 24.5, y: 276 + r * 13, w: 17, d: 4.4, r: 2.2 }, 60, 4));
  box("cage.top", { x: 2.5, y: 264, w: 208, d: 73, r: 0.6 }, 57, 3, { steps: 2, bevel: 0.8, extra: fill(vents.join(""), "slot") + L(vents.join(""), { tone: "lo" }) + screws([[7, 331], [206, 331], [7, 269], [206, 269]], 60) });
}
export const OUT = 34;
const BAYS = [[6, 33], [108, 33], [6, 6], [108, 6]];
BAYS.forEach(([x, z], i) => {
  const y = 341;
  const plate = { x: x + 0.1, y: 337, w: 97.8, d: 4, r: 0.6 };
  const face = S(k.slabOf(plate, z + 0.4, 23.2, P, 2, 0.6), { tone: "mid", crease: "lo" });
  if (i > 1) {
    const tray = { x: x + 1.5, y: 325, w: 95, d: 12, r: 0.4 };
    const holes = [];
    for (let r = 0; r < 4; r++) for (let c = 0; c < 17; c++) holes.push(at([x + 8 + c * 4.6 + (r % 2) * 2.3, y, z + 6 + r * 4]));
    put({ name: `bay${i}.blank`, mat: "dark", centre: [x + 49, 339, z + 12], svg: S(k.slabOf(tray, z, 21, P, 1), { tone: "mid", crease: "lo" }) + face + L(front(x + 3, z + 3, x + 88, z + 21, y, 1.4), { tone: "lo" }) + D(holes, { size: 1, tone: "hi" }) + L(front(x + 91, z + 6, x + 95, z + 18, y, 1), { tone: "mid" }), shapes: [A.slab(tray, z, 21, { name: `bay${i}.tray`, owner: `blank${i}` }, 1), A.slab(plate, z + 0.4, 23.2, { name: `bay${i}.blank`, owner: `blank${i}` }, 2)] });
    return;
  }
  const body = { x: x + 1.5, y: 270, w: 95, d: 67, r: 0.6 };
  const g = { x0: x + 5, x1: x + 73, z0: z + 6, z1: z + 18 };
  const span = g.x1 - g.x0 - 2.8;
  const level = g.x0 + 1.4 + (span * (i ? 98 : 61)) / 100;
  const ticks = Array.from({ length: 9 }, (_, n) => { const u = g.x0 + 1.4 + (span * (n + 1)) / 10; return k.segment([u, y, g.z1], [u, y, g.z1 - (n === 4 ? 4.4 : 2.6)], P); }).join("");
  const label = { x: x + 14, y: 296, w: 62, d: 32, r: 1.4 };
  put({
    name: `bay${i}.sled`, piece: "df", mat: "dark", move: [0, OUT, 0], id: `sled${i}`, centre: [x + 49, 305, z + 12],
    svg: S(k.slabOf(body, z, 22, P, 2), { tone: "mid", crease: "lo" }) + fill(top(label, z + 22), "card") + L(top(label, z + 22), { tone: "lo" }) + L([303, 309, 315, 321].map((ly, n) => k.lineOnTop([x + 19, ly], [x + [60, 70, 52, 66][n], ly], z + 22, P)).join(""), { tone: "mid", free: true }) + face
      + fill(front(g.x0, g.z0, g.x1, g.z1, y, 1.6), "gz-well") + fill(front(g.x0 + 1.4, g.z0 + 1.4, level, g.z1 - 1.4, y, 0.8), `gz-level${i ? " bad" : ""}`) + L(ticks, { tone: "hi" }) + L(front(g.x0, g.z0, g.x1, g.z1, y, 1.6), { tone: "hi" })
      + fill(front(x + 78, z + 4, x + 86, z + 20, y, 1.2), "latch") + L(front(x + 78, z + 4, x + 86, z + 20, y, 1.2), { tone: "mid" }) + fill(front(x + 89.5, z + 13, x + 94.5, z + 18, y, 2.5, 5), i ? "led bad" : "led") + L(front(x + 89.5, z + 5, x + 94.5, z + 10, y, 2.5, 5), { tone: "mid" }),
    shapes: [A.slab(body, z, 22, { name: `bay${i}.sled`, owner: `sled${i}` }, 2), A.slab(plate, z + 0.4, 23.2, { name: `bay${i}.plate`, owner: `sled${i}` }, 2)],
  });
});

// port doors
export const DOORS = [["443", 219, true], ["3306", 251, false], ["8081", 283, true]].map(([port, x, open]) => ({ port, open, hinge: { x0: x, x1: x + 27, y: 340, z: 26, long: 27, thick: 2, inset: 3 } }));
{
  const holes = Array.from({ length: 24 }, (_, n) => at([222 + (n % 12) * 4.4, 340, 11 + Math.floor(n / 12) * 4.4]));
  box("io.body", { x: 211, y: 266, w: 106, d: 71, r: 0.6 }, 6, 54, {
    steps: 2, bevel: 0.8,
    extra: L(top({ x: 220, y: 276, w: 88, d: 52, r: 3 }, 60, 4), { tone: "lo" }) + [0, 1, 2].map((n) => L(top({ x: 228, y: 284 + n * 13, w: 72, d: 5, r: 2.5 }, 60, 4), { tone: "faint" })).join("") + screws([[215.5, 270.5], [312.5, 270.5], [215.5, 332.5], [312.5, 332.5]], 60),
  });
  const wells = DOORS.map(({ hinge: h, open }, i) => {
    const id = `well${i}`;
    const d = front(h.x0 + 1, 27, h.x1 - 1, 52, 340, 1);
    const back = front(h.x0 + 1, 27, h.x1 - 1, 52, 334, 1);
    return `<clipPath id="${id}"><path d="${d}"/></clipPath>${fill(d, "well")}<g clip-path="url(#${id})">${fill(poly([[h.x0 + 1, 340, 27], [h.x1 - 1, 340, 27], [h.x1 - 1, 334, 27], [h.x0 + 1, 334, 27]]), "well-floor")}${fill(back, open ? "glow" : "well")}${L(back, { tone: "lo" })}</g>${L(d, { tone: "hi" })}`;
  }).join("");
  box("io.face", { x: 210.5, y: 337, w: 107, d: 3, r: 0.6 }, 6, 54, {
    piece: "ss", steps: 2,
    extra: wells + D(holes, { size: 1, tone: "hi" }) + L(front(219, 8, 275, 18.4, 340, 1.4), { tone: "lo" }) + L(front(281, 7.6, 292, 18.6, 340, 5.5, 6), { tone: "mid" }) + L(front(283.5, 10.1, 289.5, 16.1, 340, 3, 5), { tone: "lo" }) + D(pts([[298, 340, 15.5], [304, 340, 15.5], [310, 340, 15.5]]), { size: 1.3, tone: "hi" }) + L(front(296, 8, 312, 12, 340, 0.8), { tone: "lo" }),
  });
}
DOORS.forEach(({ hinge: h, open, port }, i) => {
  const shut = A.prism(ALONG_X, [[340, 26], [342, 26], [342, 53], [340, 53]], h.x0, h.x1, { name: `door.${port}`, owner: `door${i}` });
  const wide = A.prism(ALONG_X, [[340, 24], [367, 24], [367, 26], [340, 26]], h.x0, h.x1, { name: `door.${port}.open`, owner: `door${i}` });
  put({ name: `door.${port}`, piece: "ss", id: `door${i}`, centre: [h.x0 + 13, 341, 39], svg: V.tiltedSvg(V.tilted(M, h, 0)), shapes: open ? [shut, wide] : [shut] });
});
{
  const h = DOORS[1].hinge;
  const plan = { x: h.x0 - 2, y: 342, w: 31, d: 3, r: 0.8 };
  put({ name: "door.bar", piece: "ss", mat: "bar", centre: [h.x0 + 13, 344, 39], svg: S(k.slabOf(plan, 36.5, 6, P, 2, 0.5), { tone: "hi", crease: "lo" }) + D(pts([[h.x0 + 1.5, 345, 39.5], [h.x0 + 25.5, 345, 39.5]]), { size: 1.2, tone: "hi" }), shapes: [A.slab(plan, 36.5, 6, { name: "door.bar" }, 2)] });
}

// rack ears and handles
for (const [n, x] of [["l", -13], ["r", 320]]) {
  box(`ear.${n}`, { x, y: 333, w: 13, d: 4, r: 0.5 }, 4, 56, { steps: 2, extra: L([10, 54].map((z) => front(x + 4, z - 2, x + 9, z + 2, 337, 2, 4)).join(""), { tone: "mid" }) });
  for (const z of [17, 43]) box(`ear.${n}.post${z}`, { x: x + 4, y: 337, w: 5, d: 11, r: 0.6 }, z, 4, { steps: 2 });
  box(`ear.${n}.grip`, { x: x + 3.5, y: 348, w: 6, d: 4.5, r: 1.6 }, 15, 34, { mat: "dark", steps: 3 });
}

// fan row
for (let i = 0; i < 5; i++) {
  const x = 20 + i * 59.3;
  const plan = { x, y: 226, w: 58, d: 28, r: 1.4 };
  const slots = [233, 238.5].flatMap((y) => [6, 40].map((dx) => top({ x: x + dx, y, w: 12, d: 2.6, r: 1.3 }, 50, 4))).join("");
  box(`fan${i}`, plan, 6, 44, { mat: "dark", steps: 3, bevel: 0.8, extra: L(slots, { tone: "lo" }) + screws([[x + 4.5, 249.5], [x + 53.5, 249.5]], 50, 0.8) });
  box(`fan${i}.tab`, { x: x + 21, y: 233, w: 16, d: 14, r: 1.6 }, 50, 5, { mat: "blue", steps: 3, extra: L([237, 240, 243].map((y) => k.lineOnTop([x + 21, y], [x + 37, y], 55, P)).join(""), { tone: "lo" }) });
}

// main board, L-shaped round the power supplies
const PCB = [[6, 16], [222, 16], [222, 72], [314, 72], [314, 222], [6, 222]];
{
  const holes = [[12, 22], [216, 22], [12, 216], [308, 216], [308, 78], [106, 216]];
  const traces = [[[196, 96], [196, 88], [204, 80]], [[104, 196], [96, 204], [40, 204], [28, 192], [28, 134]], [[104, 202], [98, 210], [34, 210], [22, 198], [22, 134]], [[160, 184], [160, 212], [196, 212]], [[166, 184], [166, 207], [196, 207]]];
  put({
    name: "board", mat: "pcb", centre: [160, 119, 7],
    svg: S(k.extrude(PCB, 6, 2, P, { convex: false }), { tone: "mid", crease: "lo" }) + L(traces.map((t) => poly(t.map(([x, y]) => [x, y, 8]), false)).join(""), { tone: "lo" }) + D(pts(traces.flatMap((t) => [t[0], t[t.length - 1]]).map(([x, y]) => [x, y, 8])), { size: 1.3, tone: "hi" }) + screws(holes, 8),
    shapes: [A.extruded(PCB, 6, 2, { name: "board" })],
  });
}
const chip = (name, x, y, w, d) => box(name, { x, y, w, d, r: 0.5 }, 8, 2.4, { mat: "dark", steps: 2, extra: D([at([x + 2.4, y + 2.4, 10.4])], { size: 0.7, tone: "hi" }) });
chip("chip.bios", 164, 76, 12, 6);
chip("chip.net", 196, 40, 16, 16);
chip("chip.clock", 112, 204, 11, 9);
chip("chip.power1", 200, 212, 14, 8);
chip("chip.power2", 220, 212, 14, 8);
chip("chip.mgmt", 14, 116, 14, 14);

// expansion cards at the back
for (const [i, x, h] of [[0, 32, 40], [1, 58, 0], [2, 84, 33]]) {
  const open = top({ x: x - 0.4, y: 30, w: 3.4, d: 70, r: 0.6 }, 13);
  box(`slot${i}`, { x: x - 2.6, y: 26, w: 8, d: 78, r: 0.6 }, 8, 5, { mat: "dark", steps: 2, extra: h ? "" : fill(open, "slot") + L(open, { tone: "lo" }) });
  if (!h) continue;
  const xf = x + 2.4;
  box(`card${i}`, { x, y: 20, w: 2.4, d: 86, r: 0.3 }, 13, h, {
    mat: "pcb", steps: 2,
    extra: i ? L([0, 1, 2, 3].map((n) => side(32 + n * 16, 20, 42 + n * 16, 30, xf, 0.6)).join(""), { tone: "lo" }) + D(pts([[xf, 24, 42], [xf, 100, 42], [xf, 100, 17]]), { size: 1 }) : L(side(76, 20, 98, 34, xf, 0.8) + side(26, 20, 38, 28, xf, 0.8), { tone: "lo" }) + D(pts([[xf, 26, 49], [xf, 102, 49]]), { size: 1 }),
  });
  const [y0, z0, z1] = i ? [40, 33, 43] : [44, 22, 46];
  box(`card${i}.sink`, { x: xf, y: y0, w: 6, d: 28, r: 0.5 }, z0, z1 - z0, { steps: 2, extra: L(Array.from({ length: 6 }, (_, n) => k.segment([xf + 6, y0 + 4 + n * 4, z0], [xf + 6, y0 + 4 + n * 4, z1], P) + k.lineOnTop([xf, y0 + 4 + n * 4], [xf + 6, y0 + 4 + n * 4], z1, P)).join(""), { tone: "lo" }) });
}
// board controller under a finned heatsink
box("chipset", { x: 118, y: 36, w: 36, d: 36, r: 1 }, 8, 14, { steps: 2, extra: L(Array.from({ length: 7 }, (_, n) => { const x = 122.4 + n * 4.5; return k.segment([x, 72, 8], [x, 72, 22], P) + k.lineOnTop([x, 36], [x, 72], 22, P); }).join(""), { tone: "lo" }) });
cyl("battery", 178, 56, 9, 8, 3, { bevel: 0.8, extra: L(k.ring(178, 56, 6, 11, P, 24), { tone: "lo" }) });
[[120, 24, 26], [152, 20, 18], [178, 24, 14]].forEach(([x, w, h], i) => box(`rear${i}`, { x, y: 17, w, d: 14, r: 0.5 }, 8, h, { steps: 2, extra: L(top({ x: x + 3, y: 20, w: w - 6, d: 8, r: 1 }, 8 + h), { tone: "lo" }) }));
for (let i = 0; i < 6; i++) cyl(`cap${i}`, 116 + i * 9, 88, 3.2, 8, 9, { mat: i % 3 === 2 ? "blue" : "steel", extra: L(k.lineOnTop([112.8 + i * 9, 88], [119.2 + i * 9, 88], 17, P), { tone: "lo" }) });
box("power.plug", { x: 276, y: 128, w: 11, d: 44, r: 0.6 }, 8, 14, { mat: "dark", steps: 2, extra: L(Array.from({ length: 8 }, (_, n) => top({ x: 278.6, y: 130.4 + n * 5.2, w: 5.8, d: 3.6, r: 0.6 }, 22, 2)).join(""), { tone: "lo" }) });

// two power supplies
for (const [i, x] of [[0, 227], [1, 271.5]]) {
  const holes = k.dotGrid(x + 8, 40, 7, 5, 4.4, 54, P);
  const label = top({ x: x + 6, y: 18, w: 30, d: 12, r: 1 }, 54);
  const grille = Array.from({ length: 6 }, (_, n) => front(x + 5, 16 + n * 5.6, x + 38, 18.6 + n * 5.6, 69, 1.3, 3)).join("");
  box(`psu${i}`, { x, y: 13, w: 43, d: 56, r: 1 }, 6, 48, { steps: 2, bevel: 0.8, extra: fill(grille, "slot") + L(grille, { tone: "lo" }) + D(holes, { size: 1, tone: "hi" }) + L(top({ x: x + 4.5, y: 36.5, w: 33.6, d: 24.6, r: 2 }, 54, 3), { tone: "lo" }) + fill(label, "card") + L(label, { tone: "lo" }) + L([22, 26].map((y, n) => k.lineOnTop([x + 9, y], [x + (n ? 24 : 32), y], 54, P)).join(""), { tone: "mid", free: true }) });
}

// memory: four modules lift out of their slots
export const LIFT = 24;
for (let i = 0; i < 4; i++) {
  const x = 204 + i * 16;
  box(`dimm${i}.slot`, { x: x - 2.4, y: 82, w: 8.8, d: 122, r: 0.5 }, 8, 5, { mat: "dark", steps: 2 });
  for (const [n, y] of [["a", 76], ["b", 204]]) box(`dimm${i}.clip.${n}`, { x: x - 1.8, y, w: 7.6, d: 6, r: 1 }, 8, 17, { mat: "paper", steps: 2 });
  const xf = x + 4;
  const chips = Array.from({ length: 8 }, (_, n) => side(88 + n * 13.8, 17, 98 + n * 13.8, 27, xf, 0.6)).join("");
  let face = fill(chips, "chipface") + L(chips, { tone: "lo" });
  if (i === 3) {
    const g = { y0: 90, y1: 196, z0: 31, z1: 43 };
    const inner = g.y1 - g.y0 - 2.8;
    const level = g.y1 - 1.4 - inner * 0.9;
    const ticks = Array.from({ length: 9 }, (_, n) => { const y = g.y1 - 1.4 - (inner * (n + 1)) / 10; return k.segment([xf, y, g.z1], [xf, y, g.z1 - (n === 4 ? 4.6 : 2.8)], P); }).join("");
    face += fill(side(g.y0, g.z0, g.y1, g.z1, xf, 1.6), "gz-well") + fill(side(level, g.z0 + 1.4, g.y1 - 1.4, g.z1 - 1.4, xf, 0.8), "gz-level bad") + L(ticks, { tone: "hi" }) + L(side(g.y0, g.z0, g.y1, g.z1, xf, 1.6), { tone: "hi" });
  }
  box(`dimm${i}`, { x, y: 84, w: 4, d: 118, r: 0.3 }, 13, 34, { mat: "pcb", piece: "free", move: [0, 0, LIFT], steps: 2, extra: face });
}

// processor cooler, fan and dial
export const FAN = { x: 148, y: 140, z: 46, r0: 9, r1: 29 };
export const DIAL = { x: 56, y: 156, z: 52, r: 24 };
box("cpu.socket", { x: 108, y: 100, w: 80, d: 80, r: 1.4 }, 8, 3, { mat: "dark", steps: 2, piece: "top", extra: screws([[111.8, 103.8], [184.2, 103.8], [111.8, 176.2], [184.2, 176.2]], 11, 0.8) });
{
  const plan = { x: 114, y: 106, w: 68, d: 68, r: 1 };
  const fins = Array.from({ length: 13 }, (_, n) => k.segment([118.8 + n * 4.9, 174, 11], [118.8 + n * 4.9, 174, 35], P) + k.segment([182, 110.8 + n * 4.9, 11], [182, 110.8 + n * 4.9, 35], P)).join("");
  box("cpu.sink", plan, 11, 24, { piece: "top", steps: 2, inner: L(fins, { tone: "lo" }) });
  const frame = { x: 112, y: 104, w: 72, d: 72, r: 6 };
  const { x, y, z, r1 } = FAN;
  put({
    name: "cpu.fan", piece: "top", mat: "dark", centre: [x, y, 41],
    svg: S(k.slabOf(frame, 35, 11, P, 5, 0.9), { tone: "hi", crease: "lo" }) + fill(k.ring(x, y, r1 + 2.4, z, P, 56), "well") + L(k.ring(x, y, r1 + 2.4, z, P, 56), { tone: "hi" }) + `<path class="blade" data-m="blades" d="${V.blades(M, FAN, 0.3)}"/>` + fill(k.ring(x, y, 9.6, z, P, 28), "hub") + L(k.ring(x, y, 9.6, z, P, 28) + k.ring(x, y, 5.6, z, P, 20), { tone: "mid" }) + screws(k.corners(frame, 6), z),
    shapes: [A.slab(frame, 35, 11, { name: "cpu.fan" }, 5)],
  });
  const { x: dx, y: dy, z: dz, r } = DIAL;
  const R0 = 32;
  const seat = Math.sqrt(R0 * R0 - 16);
  cyl("dial.post", dx, dy, 7, 8, 32, { piece: "top", inner: L([14, 34].map((zz) => k.sideArc(dx, dy, 7, zz, P, 16)).join(""), { tone: "faint" }) });
  box("dial.arm", { x: dx + seat, y: dy - 4, w: 112 - dx - seat, d: 8, r: 0.4 }, 41, 4, { piece: "top", steps: 2 });
  const tick = (v, len) => { const a = V.dialAngle(M, v); return k.lineOnTop([dx + r * Math.cos(a), dy + r * Math.sin(a)], [dx + (r - len) * Math.cos(a), dy + (r - len) * Math.sin(a)], dz, P); };
  const minor = Array.from({ length: 10 }, (_, n) => tick(n * 10 + 5, 2.6)).join("");
  const major = Array.from({ length: 11 }, (_, n) => tick(n * 10, 4.8)).join("");
  put({
    name: "dial", piece: "top", mat: "paper", centre: [dx, dy, 46],
    svg: `<g class="m-dark">${S(k.cylinder(dx, dy, R0, 40, 12, P, 72, 1), { tone: "hi", crease: "lo", inner: L(k.knurl(dx, dy, R0, 40, 45, 90, P, 0) + k.sideArc(dx, dy, R0, 45, P, 40), { tone: "lo" }) })}</g>` + fill(k.ring(dx, dy, r + 4, dz, P, 64), "dialface") + `<path class="dialarc" data-m="arc" d=""/>` + L(k.ring(dx, dy, r + 4, dz, P, 64) + k.ring(dx, dy, r, dz, P, 64), { tone: "mid" }) + L(minor, { tone: "mid" }) + L(major, { tone: "hi" }) + `<path class="needle" data-m="needle" d="${V.needle(M, { ...DIAL, r: r - 3 }, 0)}"/>` + fill(k.ring(dx, dy, 3.4, dz, P, 20), "hub") + L(k.ring(dx, dy, 3.4, dz, P, 20), { tone: "hi" }),
    shapes: [A.cylinder(dx, dy, R0, 40, 12, { name: "dial" })],
  });
}

// ---------- the switch bank beside the server
export const LEVERS = [];
{
  const plan = { x: 356, y: 36, w: 116, d: 92, r: 3 };
  const z = 30;
  box("bank", plan, 0, z, { piece: "units", steps: 4, bevel: 1, extra: L(top(k.insetPlan(plan, 5), z, 4), { tone: "lo" }) + screws(k.corners(plan, 9.5), z) + L(front(364, 6, 464, 24, 128, 1.4), { tone: "lo" }) + L([0, 1, 2].map((n) => front(370 + n * 32, 10, 394 + n * 32, 20, 128, 1)).join(""), { tone: "lo" }) + L([0, 1, 2].map((n) => k.segment([373 + n * 32, 128, 15], [390 + n * 32, 128, 15], P)).join(""), { tone: "mid", free: true }) });
  [["apache2", "run"], ["ufw", "ring"], ["lab-fail", "bad"]].forEach(([name, state], i) => {
    const cx = 381 + i * 33;
    const slot = top({ x: cx - 6.5, y: 79, w: 13, d: 32, r: 1.4 }, 39);
    box(`breaker.${name}`, { x: cx - 13, y: 72, w: 26, d: 46, r: 1.6 }, z, 9, { mat: "dark", piece: "units", steps: 3, bevel: 0.7, extra: fill(slot, "slot") + L(slot, { tone: "mid" }) });
    const hinge = { x0: cx - 5.5, x1: cx + 5.5, y: 95, z: 39, long: 20, thick: 7, back: 3.5, inset: 0 };
    LEVERS.push({ hinge, up: -42, drop: state === "bad" ? 66 : -42 });
    put({ name: `lever.${name}`, piece: "units", mat: state === "bad" ? "trip" : "paper", id: `lever${i}`, centre: [cx, 95, 46], svg: V.tiltedSvg(V.tilted(M, hinge, -42)), shapes: [A.prism(ALONG_X, [[79, 39], [115, 39], [115, 57], [79, 57]], cx - 5.5, cx + 5.5, { name: `lever.${name}` })] });
    const ly = 56;
    const face = z + 5;
    const sign = state === "run" ? fill(k.ring(cx, ly, 6.6, face, P, 28), "sign") : state === "ring" ? L(k.ring(cx, ly, 6, face, P, 28), { tone: "hi", className: "sign-line" }) : L(k.lineOnTop([cx - 5.4, ly - 5.4], [cx + 5.4, ly + 5.4], face, P) + k.lineOnTop([cx + 5.4, ly - 5.4], [cx - 5.4, ly + 5.4], face, P), { tone: "hi", className: "sign-line", free: true });
    cyl(`lamp.${name}`, cx, ly, 12.5, z, 5, { mat: "paper", piece: "units", extra: fill(k.ring(cx, ly, 10.4, face, P, 36), `lamp ${state}`) + L(k.ring(cx, ly, 10.4, face, P, 36), { tone: "mid" }) + sign });
  });
}

// ---------- the log printer
export const FEED = 60;
{
  const plan = { x: 358, y: 176, w: 108, d: 82, r: 3 };
  const h = 36;
  const slot = front(370, 11, 454, 19, 258, 1.4);
  box("printer", plan, 0, h, { piece: "log", steps: 4, bevel: 1, extra: L(top({ x: 366, y: 182, w: 92, d: 44, r: 2 }, h), { tone: "lo" }) + fill(slot, "slot") + L(slot, { tone: "hi" }) + L(front(364, 23, 460, 31, 258, 1.2), { tone: "lo" }) + D(pts([[370, 258, 27], [376, 258, 27], [382, 258, 27]]), { size: 1.4, tone: "hi" }) + L(k.segment([392, 258, 27], [430, 258, 27], P), { tone: "lo", free: true }) + L(top({ x: 372, y: 240, w: 22, d: 10, r: 2 }, h) + top({ x: 398, y: 240, w: 12, d: 10, r: 2 }, h), { tone: "mid" }) + fill(k.ring(444, 245, 4, h, P, 20), "led bad") + L(k.ring(444, 245, 4, h, P, 20), { tone: "mid" }) });
  const [cy, cz] = [204, 56];
  for (const [n, x] of [["l", 367], ["r", 453]]) box(`printer.arm.${n}`, { x, y: cy - 7, w: 4, d: 14, r: 1 }, h, 27, { piece: "log", steps: 2, extra: L(side(cy - 4, cz - 4, cy + 4, cz + 4, x + 4, 4, 6), { tone: "mid" }) });
  const F = G.frameOf([371, cy, cz], [1, 0, 0], [0, 1, 0], [0, 0, 1]);
  put({ name: "printer.roll", piece: "log", mat: "paper", centre: [412, cy, cz], svg: S(G.disc(0, 82, 18, F, P), { tone: "mid", crease: "lo" }) + L([13.5, 10, 6.5].map((r) => G.circleOf(F, 82, r, P, 40)).join(""), { tone: "lo" }), shapes: [A.disc(F, 0, 82, 18, { name: "printer.roll" })] });
  box("printer.web", { x: 373, y: cy + 18, w: 78, d: 0.8, r: 0 }, h, cz - h, { piece: "log", mat: "paper", steps: 1, crease: "none" });
  box("printer.tray", { x: 368, y: 258, w: 88, d: 72, r: 2 }, 9, 3, { piece: "log", mat: "dark", steps: 3 });
  for (const x of [374, 446]) box(`printer.leg${x}`, { x, y: 318, w: 4, d: 8, r: 0.5 }, 0, 9, { piece: "log", mat: "dark", steps: 2 });
  const strip = { x: 373, y: 258, w: 78, d: 66, r: 0 };
  const z = 12.6;
  const words = (y, list) => list.map(([a, b]) => k.lineOnTop([373 + a, y], [373 + b, y], z, P)).join("");
  const art = S(k.slabOf(strip, 12, 0.6, P, 1), { tone: "mid", crease: "none" })
    + L(words(314, [[14, 26], [30, 44], [48, 70]]) + words(307, [[14, 40], [44, 62]]), { tone: "mid", free: true, className: "ink" })
    + fill(poly([[375, 298, z], [449, 298, z], [449, 270, z], [375, 270, z]]), "mark")
    + L(k.lineOnTop([379, 293], [387, 285], z, P) + k.lineOnTop([387, 293], [379, 285], z, P), { tone: "hi", className: "cross", free: true })
    + L(words(293, [[18, 32], [36, 52], [56, 72]]) + words(285, [[18, 44], [48, 60]]) + words(277, [[18, 36], [40, 68]]), { tone: "hi", free: true, className: "ink" });
  const guard = poly([[360, 258, 11.9], [464, 258, 11.9], [464, 345, 11.9], [464, 345, 14], [360, 345, 14], [360, 258, 14]]);
  put({ name: "printer.paper", piece: "log", mat: "paper", centre: [412, 291, 12.3], svg: `<clipPath id="feed"><path d="${guard}"/></clipPath><g clip-path="url(#feed)"><g data-m="paper">${art}</g></g>`, shapes: [A.slab(strip, 12, 0.6, { name: "printer.paper" }, 1)] });
}

// ---------- cables
function cable(name, points, r, { mat = "dark", bend = 7 } = {}) {
  const route = G.fillet(points, bend, 7, { P, tube: r });
  R.route(name, route, r, { limp: true });
  tubePieces(route, r, P, { maxLength: 14 }).forEach((piece, chunk) =>
    R.put({ name: `${name}:${chunk}`, at: piece.mid, route: name, chunk, svg: `<g class="it m-${mat}">${tubeSvg(piece, { tone: "mid" })}</g>`, shapes: [A.tube(piece.points, piece.radii, { name: `${name}:${chunk}`, owner: name })] }));
}
box("sas.plug", { x: 7, y: 257, w: 9, d: 7, r: 0.6 }, 30, 9, { mat: "blue", steps: 2 });
box("sas.end", { x: 29.4, y: 106, w: 7.6, d: 6, r: 0.6 }, 20, 9, { mat: "blue", steps: 2 });
cable("sas", [[11.5, 257, 34.5], [11.5, 200, 34.5], [11.5, 160, 24.5], [33.2, 136, 24.5], [33.2, 112, 24.5]], 1.9, { mat: "blue", bend: 9 });
for (const [n, y, to] of [["bank", 82, 356], ["printer", 214, 358]]) {
  box(`lead.${n}.a`, { x: 320, y: y - 5, w: 4, d: 10, r: 0.6 }, 11, 9, { mat: "dark", steps: 2 });
  box(`lead.${n}.b`, { x: to - 4, y: y + 9, w: 4, d: 10, r: 0.6 }, 11, 9, { mat: "dark", steps: 2 });
  cable(`lead.${n}`, [[324, y, 15.5], [338, y, 15.5], [338, y + 14, 15.5], [to - 4, y + 14, 15.5]], 1.8, { bend: 5 });
}

// ---------- order: one fixed back-to-front order that holds at rest and with every part out
const one = (id, share) => ({ label: `${id} ${share}`, shares: { [id]: share } });
export const STATES = [0, ...["df", "free"].flatMap((id) => [0.25, 0.5, 0.75, 1].map((s) => one(id, s))), { label: "both", shares: { df: 1, free: 1 } }];
export function settle() {
  const items = R.items;
  const overlaps = A.overlapsOf(items, P, { states: STATES, skip: A.sameRun });
  const after = items.map(() => new Set());
  for (const pair of overlaps.pairs) {
    const [a, b] = [pair.front[0].area >= overlaps.least, pair.front[1].area >= overlaps.least];
    if (a === b) continue;
    const [f, g] = a ? [pair.a, pair.b] : [pair.b, pair.a];
    after[g].add(f);
  }
  const waits = items.map(() => 0);
  after.forEach((list) => list.forEach((f) => waits[f]++));
  const free = items.map((_, i) => i).filter((i) => !waits[i]);
  const done = [];
  while (free.length) {
    free.sort((a, b) => items[a].key - items[b].key);
    const i = free.shift();
    done.push(i);
    after[i].forEach((f) => { if (!--waits[f]) free.push(f); });
  }
  const loops = items.map((_, i) => i).filter((i) => !done.includes(i));
  if (loops.length) console.log("order loop:", loops.map((i) => items[i].name).join(", "));
  [...done, ...loops].forEach((i, rank) => (items[i].key = rank * 1000));
  const solved = A.orderKeys(items, overlaps);
  R.settled = { items: items.slice(), overlaps, solved, states: STATES };
  return items.slice().sort((a, b) => a.key - b.key);
}

// The soft shadow on the floor. It is drawn before everything, or it would darken the legs.
export const SHADOW = `<path class="iso-halo" d="${k.haloOf({ x: -24, y: -24, w: 500, d: 410, r: 6 }, -LEG, 4, P)}"/>`;
