// What a cold plunge does to your brain in 30 seconds - the picture for every second (vertical Short).
// 3D: BodyParts3D meshes (CC BY-SA 2.1 Japan) in three.js. The ice water, the arteries over the brain, the nerve
// signals, the CO2 and every chart are drawn here and marked ILLUSTRATION on screen where they could be taken for data.
import * as THREE from 'three';
import { RoomEnvironment } from '/three/three/examples/jsm/environments/RoomEnvironment.js';
import * as K from '/kit/kit.js';
import * as B from '/kit/body.js';
import { pool } from '/kit/water.js';
import { arteries } from '/kit/vessels.js';

const TL = window.TL, L = TL.lines, TOTAL = TL.total;
const { W, H, C, mix, ramp, clamp, lerp, win, ease } = K;
const CY = '#7fe3ff', ICE = '#cfeeff';

// ---------------------------------------------------------------- when things are said
const clean = s => String(s).toLowerCase().replace(/[^a-z']/g, '');
const at = (i, word, nth = 0) => { const w = clean(word); let n = 0; for (const x of L[i].words) if (clean(x.w) === w && n++ === nth) return x.t; for (const x of L[i].words) if (clean(x.w).startsWith(w)) return x.t; throw new Error('word not said: ' + word); };
const CUT = L.map((l, i) => i ? l.start - .07 : 0); CUT.push(TOTAL + 1);
const sceneOf = t => { let k = 0; while (k + 1 < L.length && t >= CUT[k + 1]) k++; return k; };
// area under a line through [[t, value], ...]: turns a changing rate into a position, so beats and breaths never jump
function integ(keys, t) {
  let s = 0; for (let i = 0; i < keys.length; i++) {
    const [ta, va] = keys[i], nx = keys[i + 1]; if (t <= ta) break; if (!nx) { s += va * (t - ta); break; }
    const [tb, vb] = nx, e = Math.min(t, tb), ve = va + (vb - va) * (e - ta) / (tb - ta); s += (va + ve) / 2 * (e - ta); if (t <= tb) break;
  } return s;
}
const val = (keys, t) => { if (t <= keys[0][0]) return keys[0][1]; for (let i = 0; i + 1 < keys.length; i++) if (t <= keys[i + 1][0]) return lerp(keys[i][1], keys[i + 1][1], (t - keys[i][0]) / (keys[i + 1][0] - keys[i][0])); return keys[keys.length - 1][1]; };

// ---------------------------------------------------------------- the body
const CORTEX = ['FMA72653', 'FMA72654', 'FMA72655', 'FMA72656', 'FMA72661', 'FMA72662', 'FMA72665', 'FMA72666', 'FMA72667', 'FMA72668', 'FMA72669', 'FMA72670', 'FMA72685', 'FMA72686', 'FMA72687', 'FMA72688', 'FMA72717', 'FMA72718', 'FMA72800', 'FMA72801', 'FMA72804', 'FMA72805', 'FMA72975', 'FMA72976', 'FMA72977', 'FMA72978', 'BP51', 'FILL'];   // FILL: cortex rebuilt on the white matter where the atlas has no inferior frontal gyrus
const CEREB = ['FMA67944'], STEM = ['FMA61993nsn', 'FMA67943', 'FMA62004'];       // cerebellum; midbrain, pons, medulla
const LUNG = ['FMA7333', 'FMA7383', 'FMA7337', 'FMA7370', 'FMA7371'];
const GREAT = ['FMA3736', 'FMA3768', 'FMA3784', 'FMA3932nsn', 'FMA3941', 'FMA4058', 'FMA4694', 'FMA3953'];
const RIBS = ['FMA7857', 'FMA7882', 'FMA7909', 'FMA7957', 'FMA8066', 'FMA8175', 'FMA8229', 'FMA8283', 'FMA8364', 'FMA8445', 'FMA8531', 'FMA8533', 'FMA7987', 'FMA8012', 'FMA8039', 'FMA8148', 'FMA8093', 'FMA8202', 'FMA8256', 'FMA8310', 'FMA8391', 'FMA8472', 'FMA8532', 'FMA8534', 'FMA7486', 'FMA7487', 'FMA13322', 'FMA13323', 'FMA7875', 'FMA7886', 'FMA7913', 'FMA7976', 'FMA8070', 'FMA8194', 'FMA8248', 'BP28', 'FMA8005', 'FMA8031', 'FMA8058', 'FMA8167', 'FMA8112', 'FMA8221', 'FMA8275', 'BP24'];
const SPINE = ['FMA12519', 'FMA12520', 'FMA12521', 'FMA12522', 'FMA12523', 'FMA12524', 'FMA12525', 'FMA9165', 'FMA9187', 'FMA9209', 'FMA9248', 'FMA9922', 'FMA9945', 'FMA9968', 'FMA9991', 'FMA10014', 'FMA10037', 'FMA10059', 'FMA10081', 'FMA13072', 'FMA13073', 'FMA13074', 'FMA13075', 'FMA13076'];

function merge(geos) {                                  // many static bones -> one mesh
  let nv = 0, ni = 0; geos.forEach(g => { nv += g.attributes.position.count; ni += g.index.count; });
  const p = new Float32Array(nv * 3), x = new Uint32Array(ni); let a = 0, b = 0;
  geos.forEach(g => { p.set(g.attributes.position.array, a * 3); const s = g.index.array; for (let i = 0; i < s.length; i++) x[b + i] = s[i] + a; a += g.attributes.position.count; b += s.length; });
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(p, 3)); g.setIndex(new THREE.BufferAttribute(x, 1)); g.computeVertexNormals(); return g;
}
const wet = (color, o = {}) => new THREE.MeshPhysicalMaterial({ color, roughness: o.rough ?? .42, metalness: 0, clearcoat: o.coat ?? .5, clearcoatRoughness: .3, side: THREE.DoubleSide, transparent: true, opacity: 1, emissive: o.em || '#000000', emissiveIntensity: o.ei ?? 0 });

let stemAt, scene, body, R = {}, art, artR, P, crowd, crowdMat = [], sig, co2, mist, night;
export async function ready() {
  const g = await B.load([...CORTEX, ...CEREB, ...STEM, ...LUNG, ...GREAT, ...RIBS, ...SPINE, 'FMA7394', 'FMA7274', 'FMA4720', 'PULM', 'SKIN', 'SHORTS', 'BUST']);
  scene = new THREE.Scene(); B.lights(scene);
  const pm = new THREE.PMREMGenerator(window.renderer); scene.environment = pm.fromScene(new RoomEnvironment(), .04).texture; scene.environmentIntensity = .42;
  body = new THREE.Group(); scene.add(body);
  const put = (name, geo, m, pivot) => { const me = new THREE.Mesh(geo, m); if (pivot) { const gr = new THREE.Group(); gr.position.copy(pivot); me.position.copy(pivot).negate(); gr.add(me); body.add(gr); R[name] = { m: me, g: gr }; } else { body.add(me); R[name] = { m: me, g: me }; } return me; };
  R.skin = { m: B.glass(g.SKIN, { a0: .085, a1: .92, pw: 2.1 }) }; R.skin.g = R.skin.m; body.add(R.skin.m);
  put('shorts', g.SHORTS, B.mat('#1c4a9c', { side: THREE.DoubleSide, rough: .85 }));
  put('lungs', merge(LUNG.map(k => g[k])), wet('#e79f9f', { rough: .5 }), new THREE.Vector3(0, 13.1, .85));
  put('trachea', g.FMA7394, wet('#e8c3b4', { rough: .5 }));
  put('heart', g.FMA7274, wet('#c8313f', { rough: .33, coat: .8 }), B.centre(g.FMA7274));
  put('great', merge(GREAT.map(k => g[k])), wet('#d83648', { rough: .35 }));
  put('svc', merge([g.FMA4720, g.PULM]), wet('#4f78c8', { rough: .4 }));                     // the vessels that carry oxygen-poor blood: upper vena cava, pulmonary trunk
  put('ribs', merge(RIBS.map(k => g[k])), B.mat('#efe6d2', { opacity: .42, rough: .7 }), new THREE.Vector3(0, 13.2, .35)); R.ribs.m.material.depthWrite = true; R.ribs.m.renderOrder = 2;
  put('spine', merge(SPINE.map(k => g[k])), B.mat('#d9d3c4', { opacity: .5, rough: .8 })); R.spine.m.material.depthWrite = true;
  put('brain', merge(CORTEX.map(k => g[k])), wet('#e3a49f', { rough: .55, coat: .35 }));
  put('cereb', merge(CEREB.map(k => g[k])), wet('#cf9a9c', { rough: .6, coat: .3 })); put('stem', merge(STEM.map(k => g[k])), wet('#cf9a9c', { rough: .6, coat: .3 }));
  stemAt = B.centre(merge(STEM.slice(1).map(k => g[k])));
  const neck = { '1': new THREE.Vector3(.16, 13.84, 1.04), '-1': new THREE.Vector3(-.15, 13.84, 1.12) };
  art = arteries(CORTEX.map(k => g[k]), { neck, fat: .62 }); body.add(art.mesh); R.art = { m: art.mesh, g: art.mesh };
  P = pool({ level: 13.78 }); scene.add(P.group);
  makeSignals(SPINE.map(k => B.centre(g[k]))); makeCO2(); makeMist();
  crowd = new THREE.Group(); scene.add(crowd);
  for (let i = 0; i < 13; i++) { const m = B.glass(g.BUST, { a0: .16, a1: 1, pw: 1.7 }); m.material.uniforms.waterY.value = P.level; m.material.uniforms.cold.value = 1; crowd.add(m); crowdMat.push(m); }
  crowd.visible = false;
}

// nerve signals: from the skin to the spinal cord, then up to the brainstem
function makeSignals(vert) {
  const cord = vert.map(v => new THREE.Vector3(0, v.y, v.z - .20)); cord.unshift(new THREE.Vector3(0, 14.98, .80));
  const from = [[2.35, 10.7, 1.0, 13.75], [-2.35, 10.7, 1.0, 13.75], [1.98, 12.2, .55, 13.8], [-1.98, 12.2, .55, 13.8], [1.55, 13.45, .55, 13.9], [-1.55, 13.45, .55, 13.9], [.85, 12.9, 2.02, 13.2], [-.85, 12.9, 2.02, 13.2], [.75, 11.3, 2.1, 12.1], [-.75, 11.3, 2.1, 12.1], [1.15, 5.8, 1.2, 11.2], [-1.15, 5.8, 1.2, 11.2], [1.4, 10.4, 1.2, 11.7], [-1.4, 10.4, 1.2, 11.7]];
  const near = y => cord.reduce((a, b) => Math.abs(b.y - y) < Math.abs(a.y - y) ? b : a);
  const G = new THREE.Group(); body.add(G); sig = { g: G, paths: [] };
  const line = new THREE.MeshBasicMaterial({ color: '#9fe9ff', transparent: true, opacity: .34, depthTest: false }); sig.line = line;
  from.forEach(([x, y, z, ys]) => {
    const e = near(ys), i = cord.indexOf(e), up = cord.slice(0, i).reverse();
    const c = new THREE.CatmullRomCurve3([new THREE.Vector3(x, y, z), new THREE.Vector3(x * .62, (y + e.y) / 2 + .15, (z + e.z) / 2 + .1), e, ...up.filter((_, k) => k % 3 === 2 || k === up.length - 1)]);
    const m = new THREE.Mesh(new THREE.TubeGeometry(c, 60, .016, 6), line); m.renderOrder = 5; G.add(m); sig.paths.push(c);
  });
  sig.n = from.length * 5; sig.dots = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 10, 8), new THREE.MeshBasicMaterial({ color: '#f4fdff', transparent: true, opacity: .96, depthTest: false }), sig.n); sig.dots.renderOrder = 7; sig.dots.frustumCulled = false; G.add(sig.dots);
  const spot = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 14, 10), new THREE.MeshBasicMaterial({ color: '#7fe3ff', transparent: true, opacity: .55, depthTest: false }), from.length); spot.renderOrder = 6; spot.frustumCulled = false; G.add(spot); sig.spot = spot; sig.from = from;
  G.visible = false;
}
const X = new THREE.Matrix4(), Q = new THREE.Quaternion(), V = new THREE.Vector3(), S3 = new THREE.Vector3();
function signals(t, a) {
  sig.g.visible = a > .02; if (!sig.g.visible) return;
  sig.line.opacity = .34 * a;
  sig.paths.forEach((c, i) => {
    for (let k = 0; k < 5; k++) { const u = (t * .62 + k / 5 + i * .137) % 1, p = c.getPoint(u), r = (.055 + .02 * Math.sin(u * 9)) * a; X.makeScale(r, r, r); X.setPosition(p); sig.dots.setMatrixAt(i * 5 + k, X); }
    const [x, y, z] = sig.from[i], r = (.10 + .07 * (.5 + .5 * Math.sin(t * 9 + i))) * a; X.makeScale(r, r, r); X.setPosition(x, y, z); sig.spot.setMatrixAt(i, X);
  });
  sig.dots.instanceMatrix.needsUpdate = true; sig.spot.instanceMatrix.needsUpdate = true;
}

// carbon dioxide leaving the lungs: one grey carbon, two red oxygens
function makeCO2() {
  const n = 64, gC = new THREE.SphereGeometry(.052, 14, 10), gO = new THREE.SphereGeometry(.046, 14, 10);
  const mC = new THREE.MeshStandardMaterial({ color: '#5c6474', roughness: .4, emissive: '#2a3140', emissiveIntensity: .6 }), mO = new THREE.MeshStandardMaterial({ color: '#ff4f5e', roughness: .35, emissive: '#7a1420', emissiveIntensity: .6 });
  const c = new THREE.InstancedMesh(gC, mC, n), o = new THREE.InstancedMesh(gO, mO, n * 2); [c, o].forEach(m => { m.frustumCulled = false; m.renderOrder = 5; body.add(m); });
  let s = 4321; const r = () => (s = (s * 16807) % 2147483647) / 2147483647;
  co2 = { n, c, o, q: [...Array(n)].map((_, i) => ({ side: i % 2 ? 1 : -1, x: .35 + r() * .5, y: 11.9 + r() * 1.0, z: .6 + r() * .7, ph: i / n, a: r() * 6.28, b: r() * 6.28, sx: (r() - .5) * 1.3, sy: (r() - .3) * 1.5, w: .7 + r() * .8 })) };
}
const MOUTH = [14.80, 1.92];
function carbon(t, a) {
  co2.c.visible = co2.o.visible = a > .02; if (a <= .02) return;
  co2.q.forEach((m, i) => {
    const u = (t * .42 + m.ph) % 1, P0 = [m.side * m.x, m.y, m.z], P1 = [m.side * .14, 13.0, .92], P2 = [0, 13.55, .98], P3 = [0, 14.42, 1.02], P4 = [0, MOUTH[0], MOUTH[1]], P5 = [m.sx, 14.95 + m.sy, 4.3];
    const pts = [P0, P1, P2, P3, P4, P5], ks = [0, .22, .34, .56, .68, 1]; let k = 0; while (k < 4 && u > ks[k + 1]) k++;
    const f = (u - ks[k]) / (ks[k + 1] - ks[k]), p = pts[k].map((v, j) => lerp(v, pts[k + 1][j], f));
    const sc = a * Math.min(1, u * 9, (1 - u) * 5);
    Q.setFromEuler(new THREE.Euler(m.a + t * m.w, m.b + t * m.w * 1.3, 0)); V.set(...p); S3.setScalar(Math.max(sc, .0001));
    X.compose(V, Q, S3); co2.c.setMatrixAt(i, X);
    for (const d of [0, 1]) { const off = new THREE.Vector3(d ? .085 : -.085, 0, 0).multiplyScalar(sc).applyQuaternion(Q); X.compose(V.clone().add(off), Q, S3); co2.o.setMatrixAt(i * 2 + d, X); }
  });
  co2.c.instanceMatrix.needsUpdate = co2.o.instanceMatrix.needsUpdate = true;
}
function makeMist() {
  const cv = document.createElement('canvas'); cv.width = cv.height = 128; const c = cv.getContext('2d'), g = c.createRadialGradient(64, 64, 2, 64, 64, 62); g.addColorStop(0, 'rgba(235,246,255,.55)'); g.addColorStop(.5, 'rgba(215,235,255,.20)'); g.addColorStop(1, 'rgba(200,225,255,0)'); c.fillStyle = g; c.fillRect(0, 0, 128, 128);
  const tex = new THREE.CanvasTexture(cv); mist = [...Array(34)].map((_, i) => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, transparent: true, depthWrite: false, opacity: 0 })); s.renderOrder = 10; s.visible = false; scene.add(s); return { s, i, a: (i * 2.399) % 6.28, r: ((i * 37) % 17) / 17 }; });
}
function breathMist(t, vol, a) {                       // puffs leave the mouth while the lungs empty
  mist.forEach(m => {
    const life = 2.6, born = Math.floor((t - m.i / mist.length * life) / life) * life + m.i / mist.length * life, u = (t - born) / life, out = vol(born - .06) > vol(born + .06) ? 1 : 0;
    const o = a * out * (1 - u) * (1 - u) * Math.min(1, u * 8) * .30; m.s.visible = o > .01; if (!m.s.visible) return;
    m.s.material.opacity = o; const d = .25 + 2.1 * (1 - Math.pow(1 - u, 2)); m.s.position.set(Math.cos(m.a) * .8 * u * (.4 + m.r), 14.86 + body.position.y - .25 * u + u * u * (.5 + m.r * .6) + Math.sin(m.a) * .25 * u, 1.85 + d); m.s.scale.setScalar(.22 + 1.25 * u);
  });
}

// ---------------------------------------------------------------- breathing, heart, flow
// air in the lungs in litres above empty rest, from a phase (breaths) and a breath size
const shape = ph => { const f = ph - Math.floor(ph), u = f < .42 ? f / .42 : 1 - (f - .42) / .58; return .5 - .5 * Math.cos(Math.PI * u); };
const REST = 2.6;                                      // litres at rest, only used to scale the drawing
function lungsTo(v) {                                  // v = litres above rest -> size of lungs, ribs and chest
  const s = Math.cbrt((REST + v) / REST);
  R.lungs.g.scale.set(1 + (s - 1) * .36, 1 + (s - 1) * .95, 1 + (s - 1) * .5);
  R.ribs.g.scale.set(1 + (s - 1) * .36, 1 - (s - 1) * .02, 1 + (s - 1) * .5);
  R.skin.m.material.uniforms.chest.value = v * .055;
}
const beat = ph => { const f = ph - Math.floor(ph); return Math.exp(-Math.pow((f - .10) / .055, 2)) + .45 * Math.exp(-Math.pow((f - .30) / .07, 2)); };
const heartTo = ph => { const b = beat(ph); R.heart.g.scale.set(1 - .075 * b, 1 - .055 * b, 1 - .075 * b); R.heart.m.material.emissive.set('#ff3040'); R.heart.m.material.emissiveIntensity = .10 + .42 * b; };
const PINK = new THREE.Color('#e3a49f'), DULL = new THREE.Color('#7d86ad');
const flowTo = (f, dist, tight = 0) => { const u = clamp((1 - f) / .43); for (const k of ['brain', 'cereb', 'stem']) { R[k].m.material.color.copy(PINK).lerp(DULL, u * .85); } art.U.uD.value = dist; art.U.uK.value = tight; art.U.uGlow.value = .55 + .45 * f; };

// what is visible: name -> opacity
const BASE = { skin: 1, shorts: 1, lungs: 1, trachea: 1, heart: 1, great: 1, svc: 1, ribs: 0, spine: 0, brain: 1, cereb: 1, stem: 1, art: 1 };
function show(o = {}) {
  body.visible = true; crowd.visible = false; body.position.set(0, 0, 0); body.rotation.set(0, 0, 0); mist.forEach(m => (m.s.visible = false)); sig.g.visible = false; co2.c.visible = co2.o.visible = false;
  for (const k in BASE) {
    const a = o[k] ?? BASE[k], q = R[k]; q.g.visible = a > .02; if (k === 'skin') { q.m.material.uniforms.fade.value = a; continue; }
    const top = k === 'ribs' || k === 'spine' ? .5 : 1; q.m.material.transparent = a * top < .995; q.m.material.opacity = a * top; q.m.material.depthWrite = a > .5;
  }
  const u = R.skin.m.material.uniforms; u.waterY.value = o.cold === false ? -100 : P.level - 0; u.cold.value = o.cold === false ? 0 : 1; u.pulse.value = -1; u.chest.value = 0;
  P.group.visible = !!o.water; P.group.position.y = P.level; if (o.water) P.update(o.water.t, o.water);
}
const cam = (t, keys, up = 0) => { const c = K.camPath(t, keys); window.draw3(scene, c[0], c[1], c[2], up); };

// ---------------------------------------------------------------- 2D furniture
function sky(top, mid, bot, m = .5) { const g = K.ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, top); g.addColorStop(m, mid); g.addColorStop(1, bot); K.ctx.fillStyle = g; K.ctx.fillRect(0, 0, W, H); }
const deepBlue = t => {                               // under water: light from above, slow shafts, drifting specks
  sky('#0f5d86', '#083456', '#030c1d', .45); const c = K.ctx; c.save(); c.globalCompositeOperation = 'lighter';
  for (let i = 0; i < 6; i++) { const x = 90 + i * 190 + 50 * Math.sin(t * .22 + i * 1.7), w = 60 + 40 * Math.sin(i * 2.1 + t * .17), g = c.createLinearGradient(0, 0, 0, 1250); g.addColorStop(0, 'rgba(120,215,255,.13)'); g.addColorStop(1, 'rgba(120,215,255,0)'); c.fillStyle = g; c.beginPath(); c.moveTo(x - w, 0); c.lineTo(x + w, 0); c.lineTo(x + w * 2.2 - 90, 1250); c.lineTo(x - w * 2.0 - 90, 1250); c.fill(); }
  for (let i = 0; i < 46; i++) { const x = (i * 263 + 30 * Math.sin(t * .4 + i)) % W, y = H - ((i * 397 + t * (26 + i % 7 * 9)) % H), r = 1.5 + i % 4 * 1.1; c.fillStyle = `rgba(190,235,255,${.10 + .05 * (i % 4)})`; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); }
  c.restore();
};
const vignette = () => { const c = K.ctx, g = c.createRadialGradient(W / 2, H * .44, H * .28, W / 2, H * .46, H * .66); g.addColorStop(0, 'rgba(2,6,16,0)'); g.addColorStop(1, 'rgba(2,6,16,.62)'); c.fillStyle = g; c.fillRect(0, 0, W, H); K.shade(0, 420, .62, 0); K.shade(H, 1180, .80, 0); };

function caption(t) {
  for (const l of L) if (l.chunks) for (const [i, ch] of l.chunks.entries()) {
    const a0 = ch.t - .06, a1 = i + 1 < l.chunks.length ? l.chunks[i + 1].t - .06 : ch.e; if (t < a0 || t >= a1) continue;
    const parts = []; ch.s.replace(/\*([^*]+)\*|([^*]+)/g, (_, k, p) => parts.push([k ?? p, !!k])); const plain = parts.map(p => p[0]).join('');
    let size = 74; while (K.widthOf(plain, size) > 890) size -= 2;
    const k = .86 + .14 * K.out(ramp(t, a0, a0 + .10)), y = 1392, fs = size * k; let x = 495 - K.widthOf(plain, fs) / 2; const c = K.ctx;
    if (K.LOG.on) { K.text(plain, 495, y, size, '#fff', { g: 'cap' }); return; }
    c.save(); c.font = `400 ${Math.round(fs)}px ${K.HEAD}`; c.textAlign = 'left'; c.textBaseline = 'middle'; c.lineJoin = 'round';
    for (const pass of [0, 1]) { let q = x; for (const [s, hot] of parts) { if (!pass) { c.lineWidth = 16; c.strokeStyle = 'rgba(2,6,18,.94)'; c.strokeText(s, q, y); } else { c.fillStyle = hot ? C.gold : '#ffffff'; c.fillText(s, q, y); } q += c.measureText(s).width; } }
    c.restore(); return;
  }
}
// the chain of causes along the top: dots 1-4, with the step that is on now written out
const STEPS = ['', 'COLD HITS THE SKIN', 'BREATHING SURGES', 'CO2 GETS FLUSHED OUT', 'BRAIN ARTERIES TIGHTEN'];
function chain(t, k, a = 1) {
  const y = 158, x0 = 285, dx = 140;
  for (let i = 1; i < 4; i++) K.line2([x0 + (i - 1) * dx + 30, y], [x0 + i * dx - 30, y], i < k ? C.gold : 'rgba(255,255,255,.28)', 6, a);
  for (let i = 1; i <= 4; i++) { const on = i === k, x = x0 + (i - 1) * dx, r = on ? 33 : 25; K.box(x - r, y - r, r * 2, r * 2, r, i <= k ? C.gold : 'rgba(12,22,48,.9)', i <= k ? null : 'rgba(255,255,255,.4)', 3, a); K.text(i, x, y + 2, on ? 40 : 29, i <= k ? C.dark : '#cfd9f2', { a, g: 'chain' }); }
}
function head(s, a, y = 242, size = 56, col = '#ffffff') { sub(s, 495, y, size, col, { a, st: 12, g: 'head' }); }
// text with a real subscript 2 in CO2
function sub(s, x, y, size, col, o = {}) {
  if (!s.includes('CO2') || K.LOG.on) return K.text(s, x, y, size, col, o);
  const [p, q] = s.split('CO2'), w1 = K.widthOf(p + 'CO', size), w2 = K.widthOf('2', size * .62), w = w1 + w2 + K.widthOf(q, size), l = o.al === 'l' ? x : x - w / 2;
  K.text(p + 'CO', l, y, size, col, { ...o, al: 'l' }); K.text('2', l + w1, y + size * .22, size * .62, col, { ...o, al: 'l' }); K.text(q, l + w1 + w2, y, size, col, { ...o, al: 'l' });
}
const tagIllus = (s, a, y = 1300) => K.text(s, 495, y, 27, '#b9d3ea', { a, f: 'in', wt: 700, st: 6, g: 'illus' });
const num = (s, x, y, size, col, a, o = {}) => K.text(s, x, y, size, col, { a, st: size * .12, g: 'num', ...o });

// a "before -> in ice water" pair of big numbers
function pair(lab, v0, v1, unit, x, y, a, u, col, w = 880) {
  K.box(x - w / 2, y - 104, w, 212, 26, 'rgba(6,14,34,.82)', 'rgba(160,215,255,.28)', 2.5, a);
  sub(lab, x, y - 62, 34, '#cfe4f7', { a, g: 'pair' });
  K.text(v0, x - w * .27, y + 12, 92, u > .5 ? '#9fb4cc' : '#ffffff', { a, g: 'pv0' + lab });
  K.arrow([x - w * .10, y + 12], [x + w * .045, y + 12], u > .02 ? col : 'rgba(255,255,255,.25)', 9, a);
  if (u > .02) K.text(v1, x + w * .255, y + 12, 92 * (1 + .22 * Math.sin(Math.PI * clamp(u))), col, { a: a * clamp(u * 3), g: 'pv1' + lab });
  if (unit) K.text(unit, x, y + 80, 27, '#b9d0e6', { a, f: 'in', wt: 700, g: 'pu' + lab });
}

// ---------------------------------------------------------------- the scenes
const entry = .52, HOT = at(0, 'forty-three'), FALL = [[0, 1], [entry, 1], [entry + 1.1, .57], [99, .57]];   // the study: an instant drop on immersion
const dropY = t => t < entry ? 3.0 * (1 - Math.pow(t / entry, 1.6)) : -.42 * Math.exp(-(t - entry) * 1.7) * Math.sin((t - entry) * 5.2);
const gaspVol = t => { const g = at(2, 'gasp'); return t < g - .1 ? .45 + .43 * shape(t * 16 / 60) : lerp(.6, 2.5, ease(ramp(t, g - .1, g + .55))); };

function minus43(t, a0, a1) {                         // the result, held over the first two sentences
  const a = win(t, a0, a1, .22, .2); if (a <= .01) return;
  const n = Math.round(43 * K.out(ramp(t, HOT - .5, HOT + .35)));
  K.text('BLOOD FLOW TO THE BRAIN', 495, 172, 52, '#ffffff', { a, st: 12, g: 'hero' });
  if (n) num('−' + n + '%', 495, 300, 176, '#ff5f7a', a * clamp(n / 6), { g: n === 43 ? 'hero' : 'count' });
  K.text('AVERAGE OF 13 MEN · 0 °C (32 °F) WATER', 495, 412, 32, ICE, { a, st: 8, g: 'hero' });
}

function s0(t) {
  sky('#0a1636', '#10264f', '#04101f', .4); stars(t, 1);
  show({ water: { t, entry } }); body.position.y = dropY(t); lungsTo(.5 + 1.8 * ease(ramp(t, entry + .1, entry + .8)) * (.55 + .45 * shape((t - 1.3) * .63 + .42)));
  heartTo(t * 1.75); flowTo(val(FALL, t), 1.5 * integ(FALL, t));
  cam(t, [[0, [3.4, 17.0, 19.6], [0, 16.0, 1], 35], [.75, [3.3, 16.2, 18.4], [0, 14.1, 1], 35], [1.5, [3.4, 15.8, 16.4], [0, 13.75, 1], 35], [3.3, [4.6, 16.0, 8.6], [0, 15.05, 1], 34], [6, [5.6, 15.9, 6.6], [0, 15.18, .95], 34]], 0);
  vignette();
  const a = 1 - mix(t, 3.02, 3.2);
  K.text('WHAT DOES ICE WATER', 495, 196, 68, '#ffffff', { a, st: 16, g: 'ttl' }); K.text('DO TO YOUR BRAIN?', 495, 282, 74, C.gold, { a, st: 16, g: 'ttl' });
  minus43(t, 3.08, CUT[1] + 2.0);
  clock(t);
}
function clock(t) {                                   // the 30 seconds, sped up to fit the sentence
  const a = win(t, .35, 3.25, .2, .18), n = Math.round(30 * ramp(t, entry, 2.72)), x = 830, y = 1190, r = 78; if (a <= .01) return; const c = K.ctx;
  c.save(); c.globalAlpha = a; c.fillStyle = 'rgba(6,14,34,.78)'; c.beginPath(); c.arc(x, y, r + 12, 0, 7); c.fill(); c.lineWidth = 11; c.strokeStyle = 'rgba(255,255,255,.16)'; c.beginPath(); c.arc(x, y, r, 0, 7); c.stroke();
  c.strokeStyle = CY; c.lineCap = 'round'; c.beginPath(); c.arc(x, y, r, -Math.PI / 2, -Math.PI / 2 + Math.max(.02, n / 30) * Math.PI * 2); c.stroke(); c.restore();
  K.text(n, x, y - 8, 66, '#ffffff', { a, g: 'clock' }); K.text(n === 1 ? 'second' : 'seconds', x, y + 38, 25, ICE, { a, f: 'in', wt: 700, g: 'clock' });
}
function stars(t, a) { const c = K.ctx; c.save(); for (let i = 0; i < 70; i++) { const x = (i * 197.3) % W, y = (i * 113.7) % 760, q = .25 + .35 * (.5 + .5 * Math.sin(t * 1.7 + i * 2.3)); c.fillStyle = `rgba(210,228,255,${q * a})`; c.beginPath(); c.arc(x, y, 1.1 + i % 3 * .6, 0, 7); c.fill(); } c.restore(); }

function s1(t) {
  const q = at(1, 'the'), u = ease(ramp(t, q - .1, q + 1.1));
  sky('#0a1636', '#10264f', '#04101f', .4); stars(t, 1);
  show({ water: { t, entry, fade: 1 - .55 * u } }); lungsTo(.5 + 1.8 * shape((t - 1.3) * .63 + .42)); heartTo(t * 1.75); flowTo(.57, 1.5 * integ(FALL, t));
  R.lungs.m.material.emissive.set('#ff9a8a'); R.lungs.m.material.emissiveIntensity = .28 * u * (.6 + .4 * Math.sin(t * 6));
  cam(t, [[CUT[1], [1.6, 15.2, 16.8], [-1.05, 14.05, 1], 35], [q + .2, [1.2, 14.9, 16.2], [-1.05, 13.98, 1], 35], [q + 1.6, [.2, 13.4, 11.4], [-.95, 13.0, 1], 35], [CUT[2], [0, 13.3, 10.8], [-.9, 12.95, 1], 35]], 0);
  vignette(); minus43(t, 3.08, CUT[1] + 2.0);
  const a = win(t, CUT[1] + .05, CUT[2] - .35, .2, .25);           // the thermometer
  if (a > .01) {
    const x = 116, y0 = 640, y1 = 960, c = K.ctx; K.box(48, 560, 424, 520, 28, 'rgba(6,14,34,.78)', 'rgba(160,215,255,.25)', 2.5, a);
    c.save(); c.globalAlpha = a; c.lineCap = 'round'; c.strokeStyle = 'rgba(255,255,255,.30)'; c.lineWidth = 34; c.beginPath(); c.moveTo(x, y0); c.lineTo(x, y1); c.stroke(); c.strokeStyle = '#ff5f6d'; c.lineWidth = 19; c.beginPath(); c.moveTo(x, y0 + 52); c.lineTo(x, y1); c.stroke(); c.fillStyle = '#ff5f6d'; c.beginPath(); c.arc(x, y1 + 34, 37, 0, 7); c.fill(); c.restore();
    K.text('37 °C', 316, 640, 76, '#ffffff', { a, g: 'th' }); K.text('98.6 °F', 316, 704, 38, ICE, { a, g: 'th' });
    K.text('DEEP BODY TEMPERATURE', 316, 806, 33, '#ffffff', { a, max: 280, g: 'th' }); K.text('BARELY CHANGES IN 30 SECONDS', 316, 960, 40, C.gold, { a, max: 280, g: 'th' });
  }
  const m = window.proj(.0, 12.75, 1.9), b = win(t, at(1, 'cause') - .1, CUT[2] + .3, .2, .1), k = 1 + .06 * Math.sin(t * 7);
  K.text('?', m[0], Math.min(m[1], 1110), 330 * k, C.gold, { a: b, st: 26, g: 'q' });
}

function s2(t) {
  const cs = CUT[2], g = at(2, 'gasp'); deepBlue(t);
  show({ spine: .9, ribs: 0, heart: .55, great: .5, svc: 0, art: 0, lungs: .92, shorts: 1 }); lungsTo(gaspVol(t)); heartTo(t * 1.6); flowTo(1, t);
  R.skin.m.material.uniforms.waterY.value = lerp(8, 13.78, ease(ramp(t, cs, cs + 1.0))); R.stem.m.material.color.set('#e3a49f').lerp(new THREE.Color('#8feaff'), .5 + .5 * Math.sin(t * 10)); R.stem.m.material.emissive.set('#6fe0ff'); R.stem.m.material.emissiveIntensity = .7 * ramp(t, cs + 1.4, cs + 2);
  signals(t, ramp(t, cs + .35, cs + .9)); R.brain.m.material.transparent = true; R.brain.m.material.opacity = .42; R.brain.m.material.depthWrite = false;
  cam(t, [[cs, [5.6, 13.0, 18.6], [0, 12.7, 1], 35], [cs + 2.6, [3.6, 13.5, 16.6], [0, 13.05, 1], 35], [at(2, 'gasp') - .2, [2.2, 13.5, 15.9], [0, 13.1, 1], 35], [CUT[3], [1.6, 13.5, 14.9], [0, 13.28, 1], 35]], 0);
  R.stem.m.material.emissiveIntensity = 0; vignette(); chain(t, 1); head(STEPS[1], win(t, cs, CUT[3], .15, .01));
  const p = window.proj(1.55, 13.45, .55), q = window.proj(stemAt.x, stemAt.y, stemAt.z), a = win(t, cs + .3, cs + 3.6, .2, .2), b = win(t, cs + 1.6, CUT[3], .2, .01);
  K.label('COLD SENSORS IN THE SKIN', 618, 690, 34, CY, p[0], p[1], { a, max: 300, al: 'l', g: 'lab1' }); K.label('BRAINSTEM', 60, 420, 36, CY, q[0], q[1], { a: b, g: 'lab2' });
  tagIllus('ILLUSTRATION: NERVE SIGNALS DRAWN', win(t, cs + .1, CUT[3], .2, .01));
}

const SW = at(3, 'thirty-eight') - .15, RATE = [[0, 16 / 60], [SW, 16 / 60], [SW + .25, 38 / 60], [99, 38 / 60]], brPh = t => integ(RATE, t) - integ(RATE, SW) + .98;
const VOL = t => lerp(.883, 2.292, ease(ramp(t, SW - .1, SW + .35))) * shape(brPh(t));
function s3(t) {
  const cs = CUT[3]; deepBlue(t); show({ ribs: 1, heart: 1, spine: .5, great: .8, brain: .9, art: .9 }); lungsTo(VOL(t)); heartTo(t * 1.6); flowTo(.9, t);
  cam(t, [[cs, [1.6, 12.2, 13.9], [0, 11.10, 1], 35], [SW, [.8, 12.1, 13.5], [0, 11.10, 1], 35], [CUT[4], [-1.4, 12.1, 13.1], [0, 11.10, 1], 35]], 0);
  vignette(); chain(t, 2); head(STEPS[2], win(t, cs, CUT[4], .15, .01));
  // the breath trace: volume against time, at real speed
  const x0 = 60, x1 = 930, y0 = 1062, h = 104, wn = 9, c = K.ctx, a = win(t, cs, CUT[4], .15, .01); K.box(40, 926, 910, 158, 24, 'rgba(6,14,34,.72)', 'rgba(160,215,255,.25)', 2.5, a);
  c.save(); c.globalAlpha = a; c.beginPath(); for (let i = 0; i <= 260; i++) { const tt = t - wn * (1 - i / 260) * .94, x = x0 + (x1 - x0) * i / 260 * .96, y = y0 - VOL(tt) / 2.4 * h; i ? c.lineTo(x, y) : c.moveTo(x, y); } c.strokeStyle = CY; c.lineWidth = 7; c.lineJoin = 'round'; c.stroke(); const xe = x0 + (x1 - x0) * .96, ye = y0 - VOL(t) / 2.4 * h; c.fillStyle = '#ffffff'; c.beginPath(); c.arc(xe, ye, 13, 0, 7); c.fill(); c.restore();
  K.text('AIR IN THE LUNGS, REAL SPEED', 62, 950, 24, '#a9c3dc', { a, al: 'l', f: 'in', wt: 700, g: 'tr' });
  const w = at(3, 'each'), v = win(t, cs, CUT[4], .15, .01); two('BREATHS A MINUTE', '16', '38', 268, 1190, v, ramp(t, SW + .15, SW + .55)); two('LITERS PER BREATH', '0.9', '2.3', 722, 1190, v, ramp(t, at(3, 'more') - .1, at(3, 'more') + .3));
}
function two(lab, v0, v1, x, y, a, u) {                // small before/after box
  K.box(x - 220, y - 92, 440, 176, 24, 'rgba(6,14,34,.80)', 'rgba(160,215,255,.28)', 2.5, a); K.text(lab, x, y - 54, 29, '#cfe4f7', { a, g: 'l' + lab });
  K.text(v0, x - 118, y + 24, 78, u > .5 ? '#93a9c4' : '#ffffff', { a, g: 'a' + lab }); K.arrow([x - 42, y + 24], [x + 18, y + 24], u > .02 ? C.gold : 'rgba(255,255,255,.25)', 7, a);
  if (u > .02) K.text(v1, x + 118, y + 24, 86 * (1 + .25 * Math.sin(Math.PI * clamp(u))), C.gold, { a: a * clamp(u * 3), g: 'b' + lab });
}

const T4 = at(4, 'low'), TIGHT = [at(4, 'arteries'), at(4, 'tighten') + .75], F4 = [[0, 1], [TIGHT[0], 1], [TIGHT[1], .57], [99, .57]];
function s4(t) {
  const cs = CUT[4];
  if (t < T4 - .05) {
    deepBlue(t); show({ ribs: 0, spine: 0, art: .85, heart: .8, lungs: .62, brain: .8 }); lungsTo(2.29 * shape(t * 38 / 60)); heartTo(t * 1.6); flowTo(1, 1.5 * t); carbon(t, ramp(t, cs, cs + .3));
    cam(t, [[cs, [10.2, 13.9, 7.2], [0, 13.5, 1.5], 35], [T4, [11.6, 14.1, 3.4], [0, 13.75, 1.75], 35]], -.05);
    vignette(); chain(t, 3); const a = win(t, cs, T4 - .05, .15, .01); head(STEPS[3], a);
    pair('CO2 PRESSURE IN EACH BREATH OUT', '38', '26', 'mmHg, average of the 13 men', 495, 1186, a, ramp(t, at(4, 'flushes'), at(4, 'flushes') + .45), C.gold);
  } else {
    sky('#0b1838', '#0c1f42', '#040b1a', .5); show({ skin: .85, lungs: 0, trachea: 0, shorts: 0, cold: false }); heartTo(t * 1.7);
    const k = mix(t, TIGHT[0], TIGHT[1]); flowTo(val(F4, t), 1.5 * integ(F4, t), k);
    cam(t, [[T4, [6.6, 15.9, 3.9], [0, 15.45, .95], 32], [CUT[5], [5.6, 15.8, 2.6], [0, 15.5, .95], 32]], -.035);
    vignette(); chain(t, 4); head(STEPS[4], win(t, T4 - .05, CUT[5], .15, .01));
    zoomIn(t, k, 495, win(t, T4 + .1, CUT[5] + .1, .25, .01)); tagIllus('ILLUSTRATION: ARTERIES DRAWN, NOT TO SCALE', win(t, T4 - .05, CUT[5], .15, .01));
  }
}
// one small artery, cut open: the walls close in and fewer red cells get past
function zoomIn(t, k, x, a, dim = 0) {
  if (a <= .01) return; const c = K.ctx, y = 422, w = 300, h = 118, r = lerp(86, 64, k), d = 900 * integ(F4, t);
  c.save(); c.globalAlpha = a; K.roundRect(x - w, y - h, w * 2, h * 2, 34); c.fillStyle = 'rgba(8,16,38,.88)'; c.fill(); c.save(); c.clip();
  const g = c.createLinearGradient(0, y - r, 0, y + r); g.addColorStop(0, '#6d0f1d'); g.addColorStop(.5, '#a81d30'); g.addColorStop(1, '#6d0f1d'); c.fillStyle = g; c.fillRect(x - w, y - r, w * 2, r * 2);
  for (let i = 0; i < 30; i++) { const sp = w * 2 + 80, px = x - w - 40 + ((i * .618034 + d / sp) % 1) * sp + 7 * Math.sin(t * 2.1 + i * 1.7), lane = ((i * 7) % 15) / 14 * 2 - 1, py = y + lane * (r - 17); c.save(); c.globalAlpha = a * (i % 3 === 0 ? 1 - ramp(k, .25, .75) : 1); c.translate(px, py); c.rotate(.5 * Math.sin(i * 2.3 + t * 1.5)); c.fillStyle = '#ff5563'; c.beginPath(); c.ellipse(0, 0, 19, 12, 0, 0, 7); c.fill(); c.fillStyle = 'rgba(120,10,30,.55)'; c.beginPath(); c.ellipse(0, 0, 9, 5, 0, 0, 7); c.fill(); c.restore(); }
  for (const s of [-1, 1]) { const y0 = y + s * r, th = 26 + 10 * k; c.fillStyle = '#e89aa0'; c.fillRect(x - w, s < 0 ? y0 - th : y0, w * 2, th); c.fillStyle = 'rgba(255,230,230,.5)'; c.fillRect(x - w, s < 0 ? y0 - 5 : y0, w * 2, 5); }
  if (dim) { c.fillStyle = `rgba(6,12,30,${.55 * dim})`; c.fillRect(x - w, y - h, w * 2, h * 2); }
  c.restore(); K.roundRect(x - w, y - h, w * 2, h * 2, 34); c.lineWidth = 4; c.strokeStyle = 'rgba(160,215,255,.55)'; c.stroke(); c.restore();
  if (k > .03 && dim < .5) for (const q of [-150, 0, 150]) for (const s of [-1, 1]) K.arrow([x + q, y + s * 112], [x + q, y + s * (r + 12)], CY, 8, a * Math.min(1, k * 3) * (r < 70 ? 1 : .5));
}
const T5 = at(5, 'when'), HR5 = [[0, 74 / 60], [at(5, 'seventy-four') + .3, 74 / 60], [at(5, 'became') + .25, 107 / 60], [99, 107 / 60]];
const ecg = ph => { const f = ph - Math.floor(ph), g = (m, s, a) => a * Math.exp(-Math.pow((f - m) / s, 2)); return g(.10, .028, .14) - g(.185, .010, .16) + g(.205, .011, 1) - g(.228, .012, .26) + g(.42, .05, .25); };
function s5(t) {
  const cs = CUT[5];
  if (t < T5 - .05) {
    sky('#0b1838', '#0c1f42', '#040b1a', .5); show({ skin: .85, lungs: 0, trachea: 0, shorts: 0, cold: false }); heartTo(t * 1.7); flowTo(.57, 1.5 * integ(F4, t), 1);
    cam(t, [[cs, [5.6, 15.8, 2.6], [0, 15.5, .95], 32], [T5, [5.0, 15.6, 4.6], [0, 15.5, .95], 32]], -.035); vignette(); chain(t, 4); head(STEPS[4], 1);
    const d = mix(t, cs, cs + .16); zoomIn(t, 1, 495, 1, d); K.text('BLOOD FLOW', 495, 346, 46, '#ffffff', { a: d, st: 12, g: 'num' }); num('−43%', 495, 450, 138, '#ff6f86', d, { st: 18 });
    tagIllus('ILLUSTRATION: ARTERIES DRAWN, NOT TO SCALE', 1);
  } else {
    deepBlue(t); show({ skin: .8, ribs: .42, lungs: 0, brain: .9, art: .9, spine: .5 }); lungsTo(2.29 * shape(t * 38 / 60) * .7); const ph = integ(HR5, t); heartTo(ph); flowTo(.57, 1.5 * integ(F4, t), 1);
    cam(t, [[T5, [2.4, 12.6, 9.6], [.15, 11.85, 1.2], 35], [CUT[6], [-.9, 12.6, 7.6], [.15, 11.98, 1.2], 35]], 0);
    vignette(); const a = win(t, T5 - .05, CUT[6], .15, .01); head('AT THE SAME MOMENT,', a, 176, 50); head('THE HEART RACES', a, 246, 66, '#ff8a96');
    const x0 = 60, x1 = 930, y0 = 1010, c = K.ctx; K.box(40, 902, 910, 150, 24, 'rgba(6,14,34,.72)', 'rgba(160,215,255,.25)', 2.5, a);
    c.save(); c.globalAlpha = a; c.beginPath(); for (let i = 0; i <= 520; i++) { const tt = t - 4.4 * (1 - i / 520), x = x0 + (x1 - x0) * i / 520, y = y0 - ecg(integ(HR5, tt) - .0) * 84; i ? c.lineTo(x, y) : c.moveTo(x, y); } c.strokeStyle = '#ff6a7c'; c.lineWidth = 6; c.lineJoin = 'round'; c.stroke(); c.restore();
    pair('HEARTBEATS A MINUTE', '74', '107', 'average of the 13 men', 495, 1186, a, ramp(t, at(5, 'became') + .1, at(5, 'became') + .5), C.gold);
  }
}

// thirteen people in the tank; two of them (7 and 11) are the ones who nearly fainted
const rows = (n, dx, dz, z0) => n.flatMap((k, r) => [...Array(k)].map((_, i) => [(i - (k - 1) / 2) * dx, z0 - r * dz]));
const SEATS = rows([3, 2, 3, 2, 3], 3.9, 2.75, -.4);
function people(t, n, seats, bad, k) {
  body.visible = false; crowd.visible = true;
  crowdMat.forEach((m, i) => {
    m.visible = i < n; if (!m.visible) return; const [x, z] = seats[i], b = bad.includes(i) ? k : 0, u = m.material.uniforms;
    m.rotation.set(.10 * b, .12 * Math.sin(i * 3.1), (i % 2 ? 1 : -1) * b * (.075 + .045 * Math.sin(t * 2.6 + i))); V.set(0, 12.4, .5); S3.copy(V).applyEuler(m.rotation); m.position.set(x, .06 * Math.sin(t * 1.3 + i * 1.7) - .06 * b, z - 1).add(V).sub(S3);   // sways, does not fall over: nobody lost consciousness
    u.rim.value.set('#cfe6ff').lerp(new THREE.Color('#ff5a4a'), b); u.inner.value.set('#7fb2e8').lerp(new THREE.Color('#ff7a5a'), b); u.coldRim.value.set('#5fe0ff').lerp(new THREE.Color('#ff7a5a'), b * .8); u.a0.value = .20 + .40 * b; m.renderOrder = bad.includes(i) ? 5 : 4; u.waterY.value = P.level; u.deep.value = 2.4;
  });
}
function s6(t) {
  const cs = CUT[6], k = mix(t, cs + .25, cs + .95); sky('#0a1636', '#123058', '#04101f', .36); show({ water: { t } }); people(t, 13, SEATS, [4, 5], k);
  P.ice.forEach(b => (b.m.visible = false)); cam(t, [[cs, [1.2, 47, 25.4], [0, 13.6, -5.4], 26], [CUT[7], [-.8, 45.4, 24], [0, 13.6, -5.4], 26]], -.028); P.ice.forEach(b => (b.m.visible = true)); vignette();
  const a = win(t, cs, CUT[7], .1, .01); num('2 OF 13', 495, 216, 132, '#ff6f5e', a); K.text('DROWSY, BLURRED VISION,', 495, 338, 42, '#ffffff', { a, st: 10, g: 'sx' }); K.text('LOSING RESPONSIVENESS', 495, 392, 42, '#ffffff', { a, st: 10, g: 'sx' }); tagIllus('ILLUSTRATION', a);
}

function s7(t) {
  const cs = CUT[7], c1 = at(7, 'cold'), hy = at(7, 'hypothermia'); sky('#050b1f', '#0d2147', '#020813', .42); stars(t, 1.1);
  show({ water: { t }, lungs: .95 }); lungsTo(2.0 * shape(t * .62)); heartTo(t * 1.78); flowTo(.57, t); P.glassy.visible = false;
  cam(t, [[cs, [1.2, 16.0, 13.2], [0, 14.9, 1], 36], [CUT[8], [3.5, 17.6, 24], [0, 14.3, 1], 36]], 0); P.glassy.visible = true; vignette();
  const a = win(t, cs, CUT[8], .15, .01), x0 = 70, x1 = 920, y = 372, k = ramp(t, cs + .3, cs + 1.5);
  K.box(40, 150, 910, 400, 28, 'rgba(5,12,30,.80)', 'rgba(160,215,255,.25)', 2.5, a);
  K.text('THE FIRST MINUTE', 60, 208, 48, '#ff6f5e', { a, al: 'l', g: 'm1' }); K.text('cold shock peaks here', 62, 262, 34, '#ffffff', { a, al: 'l', f: 'in', wt: 700, g: 'm1' });
  K.box(x0, y - 21, x1 - x0, 42, 21, 'rgba(120,170,215,.28)', null, 0, a); K.box(x0, y - 21, 46 + 74 * k, 42, 21, '#ff5a4a', null, 0, a);
  K.line2([x0 + 60, 288], [x0 + 60, y - 26], '#ff6f5e', 5, a); const b = win(t, hy - 1.55, CUT[8], .3, .01); K.box(610, y - 21, 310, 42, 21, 'rgba(110,190,255,.85)', null, 0, b);
  const cx = K.ctx; cx.save(); cx.globalAlpha = a; cx.fillStyle = 'rgb(6,13,31)'; cx.beginPath(); cx.moveTo(480, y - 27); cx.lineTo(514, y - 27); cx.lineTo(494, y + 27); cx.lineTo(460, y + 27); cx.closePath(); cx.fill(); cx.restore();   // break in the time line
  K.line2([480, y - 31], [460, y + 31], '#cfe6ff', 5, a); K.line2([514, y - 31], [494, y + 31], '#cfe6ff', 5, a); K.text('time, not to scale', 62, 446, 29, '#cfe6ff', { a, al: 'l', f: 'in', wt: 700, g: 'm3' });
  K.text('HYPOTHERMIA', 918, 446, 44, CY, { a: b, al: 'r', g: 'm2' }); K.text('usually 30 minutes or more', 918, 498, 31, '#ffffff', { a: b, al: 'r', f: 'in', wt: 700, g: 'm2' });
}

const NINE = rows([3, 3, 3], 3.9, 4.4, -1.2);
const CALM = t => 1.99 * shape((t - at(8, 'nine')) * 21 / 60 + .04);                    // 21 breaths a minute, 1.99 liters: what the coached group did in the water
function s8(t) {
  const cs = CUT[8], q = at(8, 'nine') + .04;
  if (t < q) {
    sky('#0a1636', '#123058', '#04101f', .36); show({ water: { t } }); people(t, 9, NINE, [], 0); P.ice.forEach(b => (b.m.visible = false)); cam(t, [[cs, [1.0, 46.4, 25], [0, 13.6, -5.4], 26], [q, [-.4, 44, 23], [0, 13.6, -5.4], 26]], -.006); P.ice.forEach(b => (b.m.visible = true)); vignette();
  } else {
    sky('#0a1636', '#10264f', '#04101f', .4); show({ water: { t }, ribs: .35 }); lungsTo(CALM(t)); heartTo(t * 1.55); flowTo(1, 1.5 * t); R.skin.m.material.uniforms.waterY.value = P.level;
    cam(t, [[q, [1.2, 15.2, 18.9], [0, 13.24, 1], 35], [CUT[9], [.4, 14.8, 18.2], [0, 13.30, 1], 35]], 0); vignette();
    two('BREATHS A MINUTE', '12', '21', 495, 1192, win(t, q, CUT[9], .15, .01), ramp(t, q + .3, q + .7));
  }
  const a = win(t, cs, CUT[9], .15, .01); K.text('SECOND STUDY', 495, 196, 72, '#8dffcf', { a, st: 14, g: 'ss' }); K.text('9 PEOPLE, INSTRUCTED TO', 495, 284, 46, '#ffffff', { a, st: 10, g: 'ss' }); K.text('CONTROL THEIR BREATHING', 495, 340, 46, '#ffffff', { a, st: 10, g: 'ss' });
  tagIllus('ILLUSTRATION', a);
}

// half of the picture at a time: the same head with two different flows
function half(t, side, flow, keys, tight, bpm) {
  const c = K.ctx, x0 = side < 0 ? 0 : 495, w = side < 0 ? 495 : 585; show({ skin: .95, lungs: 0, trachea: 0, shorts: 0, cold: false }); flowTo(flow, 1.5 * integ(keys, t), tight); heartTo(t * bpm / 60);
  const a = window.camera, k = K.camPath(t, [[CUT[9], [6.7, 15.5, 9.5], [0, 14.72, .86], 36], [CUT[10], [7.4, 15.5, 8.2], [0, 14.75, .86], 36]]); a.position.set(...k[0]); a.lookAt(...k[1]); a.fov = k[2]; a.setViewOffset(W, H, 0, -80, W, H); a.updateProjectionMatrix(); a.updateMatrixWorld(true);
  if (window.LOG_ONLY) return; window.renderer.render(scene, a); c.save(); c.beginPath(); c.rect(x0, 0, w, H); c.clip(); c.drawImage(window.renderer.domElement, x0 + w / 2 - W / 2, 0); c.restore();
}
const FL = [[0, 1], [CUT[9] + .4, 1], [CUT[9] + 1.6, .57], [99, .57]], FR = [[0, 1], [CUT[9] + .4, 1], [CUT[9] + 1.6, .93], [99, .93]];
function s9(t) {
  const cs = CUT[9], sv = at(9, 'fell') - .05, he = at(9, 'hearts') - .2; sky('#0b1838', '#0d2246', '#040b1a', .5);
  const kf = ramp(t, cs + .4, cs + 1.6); half(t, -1, val(FL, t), FL, kf, 107); half(t, 1, val(FR, t), FR, kf * .15, 126); vignette(); K.line2([495, 150], [495, 1320], 'rgba(255,255,255,.30)', 4);
  const a = win(t, cs, CUT[10], .15, .01), b = ramp(t, sv, sv + .4);
  K.text('FIRST STUDY', 262, 176, 48, '#ff8a7a', { a, st: 10, g: 'c1' }); K.text('13 men · 30 seconds', 262, 230, 32, '#ffffff', { a, st: 8, f: 'in', wt: 700, g: 'c1' });
  K.text('COACHED', 727, 176, 48, '#8dffcf', { a, st: 10, g: 'c2' }); K.text('9 people · 60 seconds', 727, 230, 32, '#ffffff', { a, st: 8, f: 'in', wt: 700, g: 'c2' });
  num('−43%', 262, 330, 120, '#ff5f7a', a, { g: 'n1' }); num('−7%', 727, 330, 120 * (1 + .10 * Math.sin(Math.PI * b)), '#8dffcf', a * clamp(b * 3), { g: 'n2' });
  K.text('brain blood flow, average', 262, 408, 30, ICE, { a, st: 8, f: 'in', wt: 700, g: 'n1' }); K.text('brain blood flow, average', 727, 408, 30, ICE, { a, st: 8, f: 'in', wt: 700, g: 'n2' });
  const h = win(t, he, CUT[10], .2, .01); [[262, '74 → 107'], [727, '95 → 126']].forEach(([x, s], i) => { K.box(x - 205, 1092, 410, 108, 22, 'rgba(6,14,34,.82)', 'rgba(255,120,135,.55)', 2.5, h); K.text(s, x, 1134, 52, '#ffffff', { a: h, g: 'h' + i }); K.text('heartbeats a minute', x, 1178, 26, '#ffb3bd', { a: h, f: 'in', wt: 700, g: 'h' + i }); });
  K.text('Flow = blood speed in one main brain artery.', 495, 1244, 30, '#e2eefb', { a, st: 8, f: 'in', wt: 700, g: 'fn' }); K.text('Two small studies. Coached group: brief low of −21%.', 495, 1286, 30, '#e2eefb', { a, st: 8, f: 'in', wt: 700, g: 'fn' });
}

function fireworks(t, a) {
  const c = K.ctx; c.save(); c.globalCompositeOperation = 'lighter'; c.lineCap = 'round';
  [[190, 600, 0, '255,184,77'], [880, 520, .8, '127,214,255'], [330, 470, 1.7, '255,127,168'], [760, 700, 2.4, '141,255,207'], [130, 820, 3.1, '169,139,255']].forEach(([x, y, d, col], j) => {
    const q = ((t - CUT[10]) + 3.9 - d) % 3.6; if (q < 0 || q > 1.9) return; const u = q / 1.9, R0 = 215, P0 = v => { const r = R0 * (1 - Math.pow(1 - v, 3)); return [r, 95 * v * v]; };
    if (u < .08) { const g = c.createRadialGradient(x, y, 2, x, y, 150); g.addColorStop(0, `rgba(255,250,235,${a * (1 - u / .08) * .42})`); g.addColorStop(.35, `rgba(255,250,235,${a * (1 - u / .08) * .10})`); g.addColorStop(1, 'rgba(255,250,235,0)'); c.fillStyle = g; c.fillRect(x - 160, y - 160, 320, 320); }
    for (let i = 0; i < 44; i++) { const g = i * 2.39996 + j, k = Math.sqrt((i + .5) / 44) * (.86 + .14 * ((i * 13) % 7) / 6), [r1, f1] = P0(u), [r0, f0] = P0(Math.max(0, u - .09)), al = a * Math.pow(1 - u, 1.3) * (.65 + .35 * Math.sin(t * 24 + i * 5));
      c.strokeStyle = `rgba(${col},${al * .75})`; c.lineWidth = 4.2 * (1 - u) + 1.2; c.beginPath(); c.moveTo(x + Math.cos(g) * r0 * k, y + Math.sin(g) * r0 * k + f0); c.lineTo(x + Math.cos(g) * r1 * k, y + Math.sin(g) * r1 * k + f1); c.stroke();
      c.fillStyle = `rgba(255,248,230,${al})`; c.beginPath(); c.arc(x + Math.cos(g) * r1 * k, y + Math.sin(g) * r1 * k + f1, 3.4 * (1 - u) + 1, 0, 7); c.fill(); }
  }); c.restore();
}
const ENDV = t => 1.6 * shape((t - CUT[10]) * 15 / 60 + .30);
function s10(t) {
  const cs = CUT[10], o = at(10, 'with', 1) - .1, last = t >= CUT[11]; sky('#070d26', '#142a55', '#04101f', .42); stars(t, 1); fireworks(t, .9);
  show({ water: { t } }); lungsTo(ENDV(t)); heartTo(t * 1.5); flowTo(.93, 1.5 * t); breathMist(t, ENDV, 1); const u = ease(ramp(t, o - .2, o + 1)); R.lungs.m.material.emissive.set('#ff9a8a'); R.lungs.m.material.emissiveIntensity = .25 * u;
  cam(t, [[cs, [3.8, 16.4, 15.4], [0, 14.35, 1], 35], [o, [1.8, 16.1, 13.9], [0, 14.5, 1], 35], [TOTAL, [0, 15.9, 13.0], [0, 14.6, 1], 35]], 0); vignette();
  const a = win(t, cs + .25, TOTAL + 1, .25, .01); K.text("NEW YEAR'S DAY PLUNGE:", 495, 190, 58, '#ffffff', { a, st: 13, g: 'ask' }); K.text('IN OR OUT?', 495, 296, 116, C.gold, { a, st: 18, g: 'ask' }); K.text('one word in the comments', 495, 386, 38, ICE, { a, st: 9, f: 'in', wt: 700, g: 'ask' });
  if (last) { const b = mix(t, CUT[11], CUT[11] + .3); K.box(155, 1168, 680, 128, 64, C.gold, null, 0, b); K.text('FOLLOW BODYSCOPE', 495, 1234, 50, C.dark, { a: b, g: 'fol' }); }
}

const SC = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s10];
export function frame(t) {
  R.lungs.m.material.emissiveIntensity = 0; R.stem.m.material.emissiveIntensity = 0; P.glassy.visible = true;
  SC[sceneOf(t)](t); caption(t);
  K.text('BODYSCOPE', 495, 1464, 24, 'rgba(255,255,255,.42)', { g: 'brand' });
}
export function thumb() {                              // the cover, 1080x1920
  const t = 2.35; K.useCtx(window.ctx); sky('#0a1a40', '#17407a', '#04101f', .5); stars(t, 1.2);
  show({ water: { t: t + 6 } }); lungsTo(1.6); heartTo(.1); flowTo(.62, .35); art.U.uGlow.value = 1.2;
  cam(t, [[0, [4.4, 16.6, 8.9], [0, 15.50, 1], 35], [9, [4.4, 16.6, 8.9], [0, 15.50, 1], 35]], 0); vignette();
  const o = { st: 26 }; K.text('WHAT ICE WATER', 540, 196, 104, '#ffffff', o); K.text('DOES TO YOUR', 540, 312, 104, '#ffffff', o); K.text('BRAIN', 540, 482, 236, C.gold, { st: 34 });
  K.box(150, 1452, 780, 164, 82, '#ff4f62', null, 0, 1); K.text('IN 30 SECONDS', 540, 1538, 84, '#ffffff', { st: 0 });
  return window.canvas.toDataURL('image/jpeg', .93).split(',')[1];
}
