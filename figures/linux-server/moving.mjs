// Shapes that change while the figure moves. The build draws them once, the page redraws them:
// both use this file, so the still picture and the motion cannot drift apart.
// M is the camera: { ox, oy, xs, ys, xe, ye, ze } (screen px per world unit).

export const cameraFrom = (P) => {
  const a = (P.azimuth * Math.PI) / 180;
  const e = (P.elevation * Math.PI) / 180;
  const k = P.scale * Math.sqrt(1.6);
  return { ox: P.origin[0], oy: P.origin[1], sinA: Math.sin(a), cosA: Math.cos(a), sinE: Math.sin(e), cosE: Math.cos(e), k };
};
const at = (M, [x, y, z]) => [M.ox + (x * M.sinA - y * M.cosA) * M.k, M.oy + ((x * M.cosA + y * M.sinA) * M.sinE - z * M.cosE) * M.k];
const n1 = (v) => Math.round(v * 10) / 10;
const path = (M, points, closed = true) => points.map((p, i) => { const [x, y] = at(M, p); return `${i ? "L" : "M"}${n1(x)} ${n1(y)}`; }).join("") + (closed ? "Z" : "");
export const offset = (M, [x, y, z]) => [(x * M.sinA - y * M.cosA) * M.k, ((x * M.cosA + y * M.sinA) * M.sinE - z * M.cosE) * M.k];

// A thin box that turns about a line along x: a port door, a switch lever.
// turn 0 stands up, turn 90 lies flat towards the reader. Returns [face, tone, inset] for each visible face.
export function tilted(M, { x0, x1, y, z, long, thick, inset = 0, back = 0 }, turn) {
  const t = (turn * Math.PI) / 180;
  const u = [Math.sin(t), Math.cos(t)];
  const n = [Math.cos(t), -Math.sin(t)];
  const p = (x, a, b) => [x, y + u[0] * a + n[0] * b, z + u[1] * a + n[1] * b];
  const b0 = -back;
  const b1 = thick - back;
  const V = [M.cosA * M.cosE, M.sinA * M.cosE, M.sinE];
  const faces = [
    [[0, n[0], n[1]], (i) => [p(x0 + i, i, b1), p(x1 - i, i, b1), p(x1 - i, long - i, b1), p(x0 + i, long - i, b1)]],
    [[0, -n[0], -n[1]], (i) => [p(x0 + i, i, b0), p(x1 - i, i, b0), p(x1 - i, long - i, b0), p(x0 + i, long - i, b0)]],
    [[0, u[0], u[1]], () => [p(x0, long, b0), p(x1, long, b0), p(x1, long, b1), p(x0, long, b1)]],
    [[0, -u[0], -u[1]], () => [p(x0, 0, b0), p(x1, 0, b0), p(x1, 0, b1), p(x0, 0, b1)]],
    [[1, 0, 0], () => [p(x1, 0, b0), p(x1, long, b0), p(x1, long, b1), p(x1, 0, b1)]],
  ];
  const seen = faces.filter(([m]) => m[0] * V[0] + m[1] * V[1] + m[2] * V[2] > 1e-4);
  const out = seen.map(([m, q], i) => [path(M, q(0)), m[0] ? "0" : m[2] > 0.6 ? "top" : m[1] > 0.6 ? "3" : "2", inset && q.length ? path(M, q(inset)) : ""]);
  while (out.length < 3) out.push(["", "0", ""]);
  return out;
}
export const tiltedSvg = (faces) =>
  faces.map(([d, tone]) => `<path class="mv" data-shade="${tone}" d="${d}"/>`).join("") + `<path class="iso-line" data-tone="mid" d="${faces.map(([, , i]) => i).join("")}"/>`;

const ringPoints = (cx, cy, z, r, a0, a1, steps) => Array.from({ length: steps + 1 }, (_, i) => { const a = a0 + ((a1 - a0) * i) / steps; return [cx + r * Math.cos(a), cy + r * Math.sin(a), z]; });

// Seven swept fan blades on the plane z, turned by `turn` radians.
export function blades(M, { x, y, z, r0, r1, count = 7 }, turn) {
  let d = "";
  for (let i = 0; i < count; i++) {
    const a = turn + (i / count) * Math.PI * 2;
    const w = ((Math.PI * 2) / count) * 0.66;
    const sweep = 0.42;
    const lead = Array.from({ length: 6 }, (_, j) => { const s = j / 5; const r = r0 + (r1 - r0) * s; return [x + r * Math.cos(a + sweep * s * s), y + r * Math.sin(a + sweep * s * s), z]; });
    const rim = ringPoints(x, y, z, r1, a + sweep, a + sweep + w, 5).slice(1);
    const trail = Array.from({ length: 6 }, (_, j) => { const s = 1 - j / 5; const r = r0 + (r1 - r0) * s; return [x + r * Math.cos(a + w + sweep * s * s), y + r * Math.sin(a + w + sweep * s * s), z]; }).slice(1);
    d += path(M, [...lead, ...rim, ...trail]);
  }
  return d;
}

// The dial reads 0 to 100 over 270 degrees, clockwise as the reader sees it.
export const dialAngle = (M, value) => Math.atan2(-M.sinA, -M.cosA) + ((-135 + 2.7 * value) * Math.PI) / 180;
export function needle(M, { x, y, z, r }, value) {
  const a = dialAngle(M, value);
  const c = Math.cos(a);
  const s = Math.sin(a);
  const w = 1.7;
  return path(M, [[x + c * r, y + s * r, z], [x - s * w, y + c * w, z], [x - c * r * 0.22, y - s * r * 0.22, z], [x + s * w, y - c * w, z]]);
}
export function dialArc(M, { x, y, z, r }, value, width) {
  if (value <= 0.05) return "";
  const a0 = dialAngle(M, 0);
  const a1 = dialAngle(M, value);
  const steps = Math.max(2, Math.ceil(value / 2.5));
  return path(M, [...ringPoints(x, y, z, r, a0, a1, steps), ...ringPoints(x, y, z, r - width, a1, a0, steps)]);
}
