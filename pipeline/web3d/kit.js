// BodyScope 2D layer: captions, chapter cards, labels with pointers, panels and the drawn charts.
// Everything is drawn on one canvas over the 3D view: 1920x1080, or 1080x1920 for Shorts (setSize). Text is logged for the dwell check.
export let W = 1920, H = 1080;
export const setSize = (w, h) => { W = w; H = h; };
export const SAFE = { l: 40, r: 950, t: 110, b: 1490 };        // Shorts: the app's buttons and title cover the rest
export const C = {
  bg: '#060b1c', panel: 'rgba(9,16,38,.90)', line: 'rgba(255,255,255,.14)',
  white: '#f2f6ff', mute: '#9fb0d9', gold: '#ffd54a', red: '#ff5f7a', green: '#39d98a',
  blue: '#5aa9ff', pink: '#ff8fc0', dark: '#06101f', amber: '#ffa23e', violet: '#b48cff',
};
export const HEAD = '"Archivo Black", "Inter", "DejaVu Sans", sans-serif';   // headlines, labels, numbers
export const BODY = '"Inter", "DejaVu Sans", sans-serif';                     // notes, sources, captions
export let ctx = null, LOG = { on: false, items: [] };
export const useCtx = c => (ctx = c);
export const clamp = (v, a = 0, b = 1) => v < a ? a : v > b ? b : v;
export const lerp = (a, b, u) => a + (b - a) * u;
export const ease = u => u < .5 ? 2 * u * u : 1 - 2 * (1 - u) * (1 - u);
export const ramp = (t, a, b) => clamp((t - a) / Math.max(1e-6, b - a));
export const mix = (t, a, b) => ease(ramp(t, a, b));
export const out = u => 1 - (1 - u) * (1 - u);
export const pop = u => u <= 0 ? 0 : u >= 1 ? 1 : Math.sin(u * Math.PI * .5) * (1 + .18 * Math.sin(u * Math.PI * 3) * (1 - u));
export const win = (t, a, b, fi = .25, fo = .25) => Math.min(mix(t, a, a + fi), 1 - mix(t, b - fo, b));
export const hop = (t, t0, h = 1, d = .45) => { const u = ramp(t, t0, t0 + d); return u <= 0 || u >= 1 ? 0 : Math.sin(u * Math.PI) * h * .25; };

// ---------------------------------------------------------------- text
// opts: a (alpha), al (l|c|r), wt, f ('in' = italic-ish light), st (stroke px), g (group id for the dwell check),
//       glow, k (scale), max (wrap width), lh (line height)
export function text(s, x, y, size, col, o = {}) {
  s = String(s); const a = o.a === undefined ? 1 : clamp(o.a);
  if (!ctx) return;
  const k = o.k === undefined ? 1 : o.k, fs = size * k;
  ctx.save(); ctx.globalAlpha = a;
  ctx.font = o.f === 'in' ? `${o.wt || 400} ${Math.round(fs)}px ${BODY}` : `400 ${Math.round(fs)}px ${HEAD}`;
  ctx.textAlign = o.al === 'l' ? 'left' : o.al === 'r' ? 'right' : 'center';
  ctx.textBaseline = 'middle';
  const lines = o.max ? wrap(s, o.max) : [s], lh = o.lh || fs * 1.16, y0 = y - (lines.length - 1) * lh / 2;
  if (LOG.on && a > .02) {                       // the dwell check needs the real drawn box
    const wd = Math.max(...lines.map(l => ctx.measureText(l).width));
    LOG.items.push({ s, x, y, size: fs, a: +a.toFixed(3), g: o.g || '', al: o.al || 'c', w: Math.round(wd), h: Math.round(lines.length * lh) });
  }
  if (a <= .004) { ctx.restore(); return; }
  if (o.glow) { ctx.shadowColor = o.glow; ctx.shadowBlur = fs * .7; }
  lines.forEach((ln, i) => {
    if (o.st) { ctx.lineWidth = o.st; ctx.strokeStyle = 'rgba(2,6,18,.92)'; ctx.lineJoin = 'round'; ctx.strokeText(ln, x, y0 + i * lh); }
    ctx.fillStyle = col; ctx.fillText(ln, x, y0 + i * lh);
  });
  ctx.restore();
}
export function wrap(s, max) {
  const ws = String(s).split(' '), lines = []; let cur = '';
  for (const w of ws) { const t = cur ? cur + ' ' + w : w; if (ctx.measureText(t).width > max && cur) { lines.push(cur); cur = w; } else cur = t; }
  if (cur) lines.push(cur); return lines;
}
export const widthOf = (s, size, wt = 0) => { ctx.save(); ctx.font = wt ? `${wt} ${Math.round(size)}px ${BODY}` : `400 ${Math.round(size)}px ${HEAD}`; const w = ctx.measureText(String(s)).width; ctx.restore(); return w; };

// ---------------------------------------------------------------- shapes
export function roundRect(x, y, w, h, r) { ctx.beginPath(); ctx.moveTo(x + r, y); ctx.arcTo(x + w, y, x + w, y + h, r); ctx.arcTo(x + w, y + h, x, y + h, r); ctx.arcTo(x, y + h, x, y, r); ctx.arcTo(x, y, x + w, y, r); ctx.closePath(); }
export function box(x, y, w, h, r, fill, stroke, lw = 2, a = 1) {
  if (a <= .004) return; ctx.save(); ctx.globalAlpha = a; roundRect(x, y, w, h, r);
  if (fill) { ctx.fillStyle = fill; ctx.fill(); } if (stroke) { ctx.lineWidth = lw; ctx.strokeStyle = stroke; ctx.stroke(); } ctx.restore();
}
export function chip(s, x, y, size, bg, fg, o = {}) {
  const a = o.a === undefined ? 1 : clamp(o.a); if (a <= .004) return;
  const k = o.k || 1, w = widthOf(s, size * k) + size * 1.5, h = size * 1.9 * k;
  box(x - w / 2, y - h / 2, w, h, h / 2, bg, null, 0, a); text(s, x, y, size, fg, { a, k, g: o.g, wt: 800 });
}
export function line2(a, b, col, lw = 3, al = 1, dash = null) {
  if (al <= .004) return; ctx.save(); ctx.globalAlpha = al; ctx.strokeStyle = col; ctx.lineWidth = lw; ctx.lineCap = 'round';
  if (dash) ctx.setLineDash(dash); ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.stroke(); ctx.restore();
}
export function arrow(a, b, col, lw = 4, al = 1) {
  line2(a, b, col, lw, al); const g = Math.atan2(b[1] - a[1], b[0] - a[0]), h = lw * 3.4;
  for (const s of [-1, 1]) line2(b, [b[0] - h * Math.cos(g + s * .55), b[1] - h * Math.sin(g + s * .55)], col, lw, al);
}
export function shade(y0, y1, a0 = .7, a1 = 0) {
  if (!ctx) return; const g = ctx.createLinearGradient(0, y0, 0, y1);
  g.addColorStop(0, `rgba(4,8,22,${a0})`); g.addColorStop(1, `rgba(4,8,22,${a1})`);
  ctx.fillStyle = g; ctx.fillRect(0, Math.min(y0, y1), W, Math.abs(y1 - y0));
}
// a label with a pointer that ends inside the structure it names
export function label(s, x, y, size, col, px, py, o = {}) {
  const a = o.a === undefined ? 1 : clamp(o.a); if (a <= .004) return;
  const max = o.max || 420, lines = (() => { ctx.save(); ctx.font = `400 ${Math.round(size)}px ${HEAD}`; const l = wrap(s, max); ctx.restore(); return l; })();
  const w = Math.max(...lines.map(l => widthOf(l, size))) + 34, h = lines.length * size * 1.2 + 22;
  const bx = o.al === 'r' ? x - w : o.al === 'c' ? x - w / 2 : x;
  box(bx, y - h / 2, w, h, 12, 'rgba(7,13,32,.86)', col, 2, a);
  text(s, bx + w / 2, y, size, col, { a, max, g: o.g, lh: size * 1.2 });
  const over = px > bx && px < bx + w, ex = px, ey = py, sx = over ? px : px <= bx ? bx : bx + w, sy = over ? (py < y ? y - h / 2 : y + h / 2) : y;   // leaves from the edge of the box, never across its letters
  if (over && Math.abs(py - y) < h / 2) return;
  line2([sx, sy], [ex, ey], 'rgba(4,10,28,.72)', 9, a); line2([sx, sy], [ex, ey], col, 4.5, a);      // a solid line with a dark edge: readable on any organ colour
  ctx.save(); ctx.globalAlpha = a; ctx.fillStyle = col; ctx.strokeStyle = 'rgba(4,10,28,.8)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(ex, ey, 9, 0, 7); ctx.fill(); ctx.stroke(); ctx.restore();
}
// chapter card, top left
export function chapter(s, t, a0, a1, o = {}) {
  const a = win(t, a0, a1, .3, .3); if (a <= .004) return;
  chip(s, o.x || 300, o.y || 86, o.size || 30, 'rgba(90,169,255,.16)', C.blue, { a, g: 'chapter' });
}
export function source(s, a = 1) { // long-form only: a Short's bottom belongs to the app
  if (a <= .004) return; shade(H, H - 108, .82, 0); text(s, W / 2, H - 26, 21, '#c3cfee', { a: a * .95, f: 'in', wt: 600, st: 3, g: 'src' }); }
export function brand(a = .5) { text('BODYSCOPE', W - 150, 56, 30, 'rgba(255,255,255,' + a + ')', { wt: 800, g: 'brand' }); }
export function tag(s, x, y, size = 22, col = C.mute) { text(s, x, y, size, col, { f: 'in', wt: 700, g: 'tag', al: 'r' }); }

// ---------------------------------------------------------------- camera
// path(t, [[time, [camx,camy,camz], [tox,toy,toz], fov], ...]) -> [pos, target, fov]
export function camPath(t, keys) {
  if (t <= keys[0][0]) return keys[0].slice(1);
  for (let i = 0; i + 1 < keys.length; i++) {
    const [ta, pa, la, fa] = keys[i], [tb, pb, lb, fb] = keys[i + 1];
    if (t <= tb) { const u = ease(ramp(t, ta, tb)); return [pa.map((v, k) => lerp(v, pb[k], u)), la.map((v, k) => lerp(v, lb[k], u)), lerp(fa, fb, u)]; }
  }
  return keys[keys.length - 1].slice(1);
}
export const money = n => '$' + Math.round(n).toLocaleString('en-US');
