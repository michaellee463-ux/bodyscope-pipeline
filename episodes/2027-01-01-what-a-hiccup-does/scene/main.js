// Why we get hiccups - the picture for every second (vertical Short). The video itself "has the hiccups": eight times
// a "hic" sounds in a gap between two sentences, the whole frame jolts and HIC! bursts on screen.
// 3D: BodyParts3D meshes (CC BY-SA 2.1 Japan) in three.js. The vocal cords, nerves, tadpole, unborn baby, bubbles, milk
// and air are drawn here (or by make_models.py) and marked ILLUSTRATION on screen where they could be taken for data.
import * as THREE from 'three';
import { RoomEnvironment } from '/three/three/examples/jsm/environments/RoomEnvironment.js';
import * as K from '/kit/kit.js';
import * as B from '/kit/body.js';

const TL = window.TL, L = TL.lines, TOTAL = TL.total;
const { W, H, C, mix, ramp, clamp, lerp, win, ease } = K;
const CY = '#7fe3ff', ICE = '#cfeeff', HOT = '#ff8a3c', RED = '#ff4f62', TAU = Math.PI * 2;
const V3 = (x, y, z) => new THREE.Vector3(x, y, z), rnd = i => { const s = Math.sin(i * 127.1 + 11.7) * 43758.5453; return s - Math.floor(s); };

// ---------------------------------------------------------------- when things are said, and when it hiccups
const clean = s => String(s).toLowerCase().replace(/[^a-z']/g, '');
const at = (i, word, nth = 0) => { const w = clean(word); let n = 0; for (const x of L[i].words) if (clean(x.w) === w && n++ === nth) return x.t; for (const x of L[i].words) if (clean(x.w).startsWith(w)) return x.t; throw new Error('word not said: ' + word); };
const CUT = L.map((l, i) => i ? l.start - .07 : 0); CUT.push(TOTAL + 1);
const sceneOf = t => { let k = 0; while (k + 1 < L.length && t >= CUT[k + 1]) k++; return k; };
const AFTER = [1, 3, 5, 6, 8, 10, 13], HIC = [.30, ...AFTER.map(i => L[i].end + .40)];         // make_sfx.py uses the same rule
const yank = u => u <= 0 ? 0 : u < .07 ? ease(u / .07) : Math.exp(-(u - .07) * 6.5);            // the diaphragm: fast pull, slower let go
const hicPull = t => HIC.reduce((s, h) => s + yank(t - h + .06), 0);
const kick = t => { let k = 0; for (const h of HIC) { const u = t - h; if (u > 0 && u < .9) k += Math.exp(-u * 8) * Math.sin(u * 27); } return k; };
const jolt = t => { let k = 0; for (const h of HIC) { const u = t - h; if (u > 0 && u < .9) k += Math.min(1, u / .035) * Math.exp(-u * 6); } return k; };

// ---------------------------------------------------------------- the body
const CORTEX = ['FMA72653', 'FMA72654', 'FMA72655', 'FMA72656', 'FMA72661', 'FMA72662', 'FMA72665', 'FMA72666', 'FMA72667', 'FMA72668', 'FMA72669', 'FMA72670', 'FMA72685', 'FMA72686', 'FMA72687', 'FMA72688', 'FMA72717', 'FMA72718', 'FMA72800', 'FMA72801', 'FMA72804', 'FMA72805', 'FMA72975', 'FMA72976', 'FMA72977', 'FMA72978', 'BP51', 'FILL'];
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
const glow = (color, o = 1, extra = {}) => new THREE.MeshBasicMaterial({ color, transparent: true, opacity: o, depthTest: false, ...extra });
const dots = (n, r, m, seg = 10) => { const q = new THREE.InstancedMesh(new THREE.SphereGeometry(r, seg, Math.ceil(seg * .8)), m, n); q.frustumCulled = false; q.renderOrder = 7; return q; };
const X = new THREE.Matrix4(), Q = new THREE.Quaternion(), S3 = new THREE.Vector3(), T3 = new THREE.Vector3();
const setDot = (m, i, x, y, z, s) => { X.makeScale(s, s, s); X.setPosition(x, y, z); m.setMatrixAt(i, X); };

const U = { pull: { value: 0 }, swell: { value: 0 }, wR: { value: V3(9, 9, 9) }, wA: { value: V3(0, 0, 0) } };
// a full stomach grows sideways, forwards and down; the joint with the gullet stays where it is and the top hardly rises
const BULGE = `uniform float swell; vec3 bulge(vec3 p, vec3 n){ vec3 d = n * swell * smoothstep(10.68, 11.2, p.y) * smoothstep(.14, .60, distance(p, vec3(.08, 11.70, 1.01))); d.y *= d.y > 0. ? .18 : 1.; return d; }`;
let env, scene, body, R = {}, stemAt, air, nerves, beads, drink, cords, womb, pond, bottle;
export async function ready() {
  const g = await B.load([...CORTEX, ...CEREB, ...STEM, ...LUNG, ...GREAT, ...RIBS, ...SPINE, 'FMA7394', 'FMA7274', 'FMA4720', 'PULM', 'SKIN', 'SHORTS', 'FMA13295', 'FMA7148', 'FMA7131', 'FMA55099', 'FMA52749', 'FMA7409', 'FETUS', 'TADPOLE']);
  scene = new THREE.Scene(); B.lights(scene);
  env = new THREE.PMREMGenerator(window.renderer).fromScene(new RoomEnvironment(), .04).texture; scene.environment = env; scene.environmentIntensity = .42;
  body = new THREE.Group(); scene.add(body); const S = m => B.soft(m, { pull: U.pull });
  const put = (name, geo, m, pivot) => { const me = new THREE.Mesh(geo, m); if (pivot) { const gr = new THREE.Group(); gr.position.copy(pivot); me.position.copy(pivot).negate(); gr.add(me); body.add(gr); R[name] = { m: me, g: gr }; } else { body.add(me); R[name] = { m: me, g: me }; } return me; };
  R.skin = { m: B.glass(g.SKIN, { a0: .075, a1: .90, pw: 2.1 }) }; R.skin.g = R.skin.m; body.add(R.skin.m);
  put('shorts', g.SHORTS, B.mat('#1c4a9c', { side: THREE.DoubleSide, rough: .85 }));
  put('lungs', merge(LUNG.map(k => g[k])), S(wet('#e79f9f', { rough: .5 })), V3(0, 13.1, .85));
  { const pre = new THREE.Mesh(R.lungs.m.geometry, S(new THREE.MeshBasicMaterial({ colorWrite: false, transparent: true, side: THREE.DoubleSide }))); pre.position.copy(R.lungs.m.position); pre.renderOrder = 1.1; R.lungs.m.renderOrder = 1.2; R.lungs.g.add(pre); R.lungs.pre = pre; }
  put('dia', g.FMA13295, S(wet('#ff6a35', { rough: .38, coat: .7, em: '#ff3a10', ei: .22 })));
  put('trachea', g.FMA7394, wet('#e8c3b4', { rough: .5 })); put('bronchi', g.FMA7409, S(wet('#ffd9c9', { rough: .5 })));
  put('thyroid', g.FMA55099, wet('#ffe9c9', { rough: .4 })); put('hyoid', g.FMA52749, wet('#efe6d2', { rough: .6 }));
  put('heart', g.FMA7274, S(wet('#c8313f', { rough: .33, coat: .8 })), B.centre(g.FMA7274));
  put('great', merge(GREAT.map(k => g[k])), S(wet('#d83648', { rough: .35 }))); put('svc', merge([g.FMA4720, g.PULM]), S(wet('#4f78c8', { rough: .4 })));
  put('eso', g.FMA7131, S(wet('#f0b9a6', { rough: .5 }))); R.eso.m.renderOrder = 2;
  put('ribs', merge(RIBS.map(k => g[k])), B.mat('#efe6d2', { opacity: .42, rough: .7 }), V3(0, 13.2, .35)); R.ribs.m.material.depthWrite = true; R.ribs.m.renderOrder = 2;
  put('spine', merge(SPINE.map(k => g[k])), B.mat('#d9d3c4', { opacity: .5, rough: .8 })); R.spine.m.material.depthWrite = true;
  put('brain', merge(CORTEX.map(k => g[k])), waves(wet('#e3a49f', { rough: .55, coat: .35 })));
  put('cereb', merge(CEREB.map(k => g[k])), wet('#cf9a9c', { rough: .6, coat: .3 })); put('stem', merge(STEM.map(k => g[k])), wet('#ffc07a', { rough: .5, coat: .3 }));
  stemAt = B.centre(merge(STEM.slice(1).map(k => g[k])));
  const sw = { uniforms: { pull: U.pull, swell: U.swell }, head: BULGE, warp: 'q += bulge(position, normal);' };
  R.stomach = { m: B.glass(g.FMA7148, { a0: .20, a1: .98, pw: 1.5, rim: '#ffe0bd', inner: '#ff9f78', pull: true, ...sw }) }; R.stomach.g = R.stomach.m; R.stomach.m.renderOrder = 5; body.add(R.stomach.m);
  makeDrink(g.FMA7148); makeAir(); makeNerves(); makeBeads(); makeBottle(); makeCords(); makeWomb(g.FETUS); makePond(g.TADPOLE);
}
// rings of brain activity spreading over the cortex from the top of the head
function waves(m) {
  m.onBeforeCompile = sh => { sh.uniforms.wR = U.wR; sh.uniforms.wA = U.wA; sh.vertexShader = 'varying vec3 vOP;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\nvOP = position;');
    sh.fragmentShader = 'uniform vec3 wR, wA; varying vec3 vOP;\n' + sh.fragmentShader.replace('#include <opaque_fragment>', '#include <opaque_fragment>\nvec3 dq = vec3(distance(vOP, vec3(0., 16.25, .8))) - wR; vec3 rg = clamp(wA * exp(-dq * dq / .034), 0., 1.); gl_FragColor.rgb = mix(gl_FragColor.rgb, vec3(0., .34, 1.), clamp(rg.x + rg.y, 0., 1.) * .92); gl_FragColor.rgb = mix(gl_FragColor.rgb, vec3(1., .52, .04), rg.z * .9);'); };
  m.customProgramCacheKey = () => 'brainwaves'; return m;
}

// what is straight above a point inside a closed mesh: the height of the wall, and how many walls (odd = the point is inside)
function ceiling(geo, x, y, z) {
  const p = geo.attributes.position, ix = geo.index.array; let top = 99, n = 0;
  for (let i = 0; i < ix.length; i += 3) {
    const [a, b, c] = [ix[i], ix[i + 1], ix[i + 2]], ax = p.getX(a) - x, az = p.getZ(a) - z, bx = p.getX(b) - x, bz = p.getZ(b) - z, cx = p.getX(c) - x, cz = p.getZ(c) - z;
    const w0 = bx * cz - cx * bz, w1 = cx * az - ax * cz, w2 = ax * bz - bx * az, s = w0 + w1 + w2; if (!s || (w0 < 0) !== (s < 0) || (w1 < 0) !== (s < 0) || (w2 < 0) !== (s < 0)) continue;
    const h = (w0 * p.getY(a) + w1 * p.getY(b) + w2 * p.getY(c)) / s; if (h > y) { n++; top = Math.min(top, h); }
  } return [top, n];
}
// liquid in the stomach: the same mesh, a little smaller, cut off at the surface
function makeDrink(geo) {
  const m = new THREE.ShaderMaterial({
    transparent: true, side: THREE.DoubleSide, uniforms: { col: { value: new THREE.Color('#ffb52e') }, top: { value: new THREE.Color('#ffe9a8') }, level: { value: 11 }, tilt: { value: 0 }, a: { value: .9 }, time: { value: 0 }, pull: U.pull, swell: U.swell },
    vertexShader: B.PULL + BULGE + ` varying vec3 vP, vN, vV; void main(){ vec3 q = position - normal * .035; q += bulge(position, normal); q.y -= sink(position); vP = q; vec4 mv = modelViewMatrix * vec4(q, 1.); vN = normalize(normalMatrix * normal); vV = normalize(-mv.xyz); gl_Position = projectionMatrix * mv; }`,
    fragmentShader: `uniform vec3 col, top; uniform float level, tilt, a, time; varying vec3 vP, vN, vV;
      void main(){ float s = level + tilt * (vP.x - .5) + .012 * sin(vP.x * 11. + time * 5.) + .008 * sin(vP.z * 17. - time * 4.); if (vP.y > s) discard;
        vec3 c = top; if (gl_FrontFacing) { float f = pow(1. - abs(dot(normalize(vN), normalize(vV))), 2.); c = mix(col, top, f * .55) * (.62 + .5 * smoothstep(10.55, s, vP.y)); c = mix(c, top, .85 * smoothstep(s - .035, s - .004, vP.y)); }
        gl_FragColor = vec4(c, a);
        #include <colorspace_fragment>
      }` });
  const me = new THREE.Mesh(geo, m); me.renderOrder = 3; body.add(me); const p = geo.attributes.position, n = 320;
  const bub = dots(n, .021, new THREE.MeshStandardMaterial({ color: '#ffffff', transparent: true, opacity: .74, roughness: .08, emissive: '#ffffff', emissiveIntensity: .35, depthTest: false }), 12); bub.renderOrder = 4; body.add(bub);
  const gas = new THREE.Mesh(new THREE.SphereGeometry(1, 32, 24), new THREE.MeshPhysicalMaterial({ color: '#d8f4ff', transparent: true, opacity: .62, roughness: .05, clearcoat: 1, emissive: '#7fdcff', emissiveIntensity: .45 })); gas.material.depthTest = false; gas.renderOrder = 9; body.add(gas);
  drink = { me, m, bub, gas, n, q: [...Array(n)].map((_, i) => { const j = Math.floor(rnd(i) * p.count), N = geo.attributes.normal, d = .07 + .20 * rnd(i + 300), x = p.getX(j) - N.getX(j) * d, y = p.getY(j) - N.getY(j) * d, z = p.getZ(j) - N.getZ(j) * d; const [top, cross] = ceiling(geo, x, y, z); return { x, y, z, top: top - .05, ph: rnd(i + 600), s: cross % 2 ? .45 + .9 * rnd(i + 900) : 0 }; }) };
}
function drinkTo(t, o = {}) {                         // o: level, fizz 0..1, col, top, gas [x, y, z, r]
  const on = o.level !== undefined; drink.me.visible = on; drink.bub.visible = on && (o.fizz || 0) > .01; drink.gas.visible = !!o.gas && o.gas[3] > .005; if (!on) return;
  const u = drink.m.uniforms; u.level.value = o.level; u.time.value = t; u.tilt.value = o.tilt || 0; u.a.value = o.a ?? 1; u.col.value.set(o.col || '#ffb52e'); u.top.value.set(o.top || '#ffe9a8');
  if (drink.bub.visible) { drink.q.forEach((b, i) => { const v = (t * (.55 + .5 * b.s) + b.ph) % 1, y1 = Math.min(b.top, o.level - .02), y = lerp(b.y, y1, v); setDot(drink.bub, i, b.x + .012 * Math.sin(t * 6 + i), y - U.pull.value * .5, b.z, y1 - b.y > .08 ? o.fizz * b.s * Math.min(1, v * 6, (1 - v) * 12) : .0001); }); drink.bub.instanceMatrix.needsUpdate = true; }
  if (drink.gas.visible) { const [x, y, z, r, sx = 1] = o.gas; drink.gas.position.set(x, y, z); drink.gas.scale.set(r * sx, r, r * sx); }
}

// air: in through the mouth, down the windpipe, into both lungs
function makeAir() { const n = 150; air = { n, m: dots(n, .045, glow('#c9f3ff', .95)), q: [...Array(n)].map((_, i) => ({ s: i % 2 ? 1 : -1, x: .25 + .75 * rnd(i), y: 11.75 + 1.6 * rnd(i + 50), z: .45 + .95 * rnd(i + 90), ph: i / n + .3 * rnd(i + 7), sx: rnd(i + 11) - .5, sy: rnd(i + 23) - .5 })) }; body.add(air.m); }
function airTo(flow, a) {
  air.m.visible = a > .02; if (!air.m.visible) return;
  air.q.forEach((m, i) => {
    const u = (flow + m.ph) % 1, P = [[m.sx * 1.5, 15.0 + m.sy * 1.3, 4.4], [0, 14.80, 1.95], [0, 14.42, 1.04], [0, 13.55, .98], [m.s * .14, 13.0, .92], [m.s * m.x, m.y - U.pull.value * .5, m.z]], ks = [0, .22, .34, .56, .70, 1]; let k = 0; while (k < 4 && u > ks[k + 1]) k++;
    const f = (u - ks[k]) / (ks[k + 1] - ks[k]), p = P[k].map((v, j) => lerp(v, P[k + 1][j], f)); setDot(air.m, i, p[0] + .03 * m.sx, p[1], p[2] + .05 * m.sy, a * (.6 + .8 * rnd(i + 3)) * Math.min(1, u * 8, (1 - u) * 5));
  }); air.m.instanceMatrix.needsUpdate = true;
}
// drawn nerves: from the brain stem to the diaphragm (gold) and to the vocal cords (blue)
function makeNerves() {
  const G = new THREE.Group(); body.add(G); const top = V3(0, 14.98, .78), path = p => new THREE.CatmullRomCurve3(p.map(q => q.isVector3 ? q : V3(...q)));
  const ph = [1, -1].map(s => path([top, [.02 * s, 14.55, .55], [.06 * s, 14.2, .5], [.24 * s, 13.92, .72], s > 0 ? [.34, 13.3, 1.05] : [-.34, 13.3, .95], s > 0 ? [.80, 12.5, 1.35] : [-.46, 12.5, 1.2], s > 0 ? [.72, 12.02, 1.2] : [-.58, 12.05, 1.15]]));
  const rl = [1, -1].map(s => path([top, [.12 * s, 14.7, .82], [.27 * s, 14.2, .98], s > 0 ? [.26, 13.3, .95] : [-.26, 13.72, .95], s > 0 ? [.17, 13.08, .82] : [-.2, 13.55, .86], s > 0 ? [.11, 13.4, .84] : [-.12, 13.72, .84], [.11 * s, 14.12, 1.0]]));
  const mk = (c, col) => { const m = new THREE.Mesh(new THREE.TubeGeometry(c, 110, .026, 8), glow(col, .8)); m.renderOrder = 6; G.add(m); return m; }; nerves = { G, ph, rl, tubes: [...ph.map(c => mk(c, '#ffd54a')), ...rl.map(c => mk(c, CY))], d: dots(44, .075, glow('#ffffff', 1)) }; nerves.d.renderOrder = 8; G.add(nerves.d);
}
function nervesTo(t, a, b, fire) {                    // a, b: how far each pair is drawn in; fire: pulses running (0..1 along the nerve, or -1)
  nerves.G.visible = a > .01; if (!nerves.G.visible) return; nerves.tubes.forEach((m, i) => { m.geometry.setDrawRange(0, Math.floor((i < 2 ? a : b) * 110) * 8 * 6); });
  let k = 0; [...nerves.ph, ...nerves.rl].forEach((c, i) => { for (let j = 0; j < 11; j++, k++) { const u = fire - j * .035, on = fire >= 0 && u > 0 && u < 1; const p = c.getPoint(clamp(u)); setDot(nerves.d, k, p.x, p.y, p.z, on ? (1.25 - j * .09) : .0001); } }); nerves.d.instanceMatrix.needsUpdate = true;
}
// one bead for every year, 1922 to 1990, winding around the body
const YEARS = 68;
function makeBeads() {
  const G = new THREE.Group(); scene.add(G); const m = new THREE.InstancedMesh(new THREE.SphereGeometry(.13, 20, 16), new THREE.MeshStandardMaterial({ color: '#ffffff', roughness: .25, metalness: .2, emissive: '#ffffff', emissiveIntensity: .25 }), YEARS); m.frustumCulled = false; G.add(m); const P = [...Array(YEARS)].map((_, i) => { const u = i / (YEARS - 1), a = -.5 + u * TAU * 4.6; return V3(Math.sin(a) * 2.95, lerp(10.1, 16.55, u), .8 + Math.cos(a) * 2.95); });
  P.forEach((p, i) => { setDot(m, i, p.x, p.y, p.z, 1); m.setColorAt(i, new THREE.Color('#33415f')); }); const tube = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(P), 400, .022, 6), new THREE.MeshBasicMaterial({ color: '#5b79b5', transparent: true, opacity: .6 })); G.add(tube); beads = { G, m, P }; G.visible = false;
}
function beadsTo(n) { beads.G.visible = true; const on = new THREE.Color('#ffc42e'), off = new THREE.Color('#2b3a5c'); beads.P.forEach((p, i) => { const k = clamp(n - i); setDot(beads.m, i, p.x, p.y, p.z, .8 + .35 * k + (k > 0 && n - i < 1.6 ? .55 : 0)); beads.m.setColorAt(i, off.clone().lerp(on, k)); }); beads.m.instanceMatrix.needsUpdate = true; beads.m.instanceColor.needsUpdate = true; }
// a baby bottle
function makeBottle() {
  const G = new THREE.Group(), lathe = (p, m) => { const q = new THREE.Mesh(new THREE.LatheGeometry(p.map(a => new THREE.Vector2(...a)), 48), m); G.add(q); return q; };
  lathe([[0, 0], [.30, 0], [.34, .05], [.34, 1.0], [.29, 1.12]], new THREE.MeshPhysicalMaterial({ color: '#dff3ff', transparent: true, opacity: .30, roughness: .08, clearcoat: 1, side: THREE.DoubleSide })).renderOrder = 6;
  const milk = lathe([[0, .03], [.29, .03], [.31, .07], [.31, 1], [0, 1]], new THREE.MeshStandardMaterial({ color: '#fffaf0', roughness: .5, emissive: '#fff3df', emissiveIntensity: .25 }));
  lathe([[.29, 1.10], [.33, 1.12], [.33, 1.28], [.20, 1.31], [0, 1.31]], new THREE.MeshStandardMaterial({ color: '#4fb3ff', roughness: .4 })); lathe([[.19, 1.31], [.15, 1.40], [.085, 1.46], [.08, 1.58], [.05, 1.64], [0, 1.65]], new THREE.MeshPhysicalMaterial({ color: '#ffd9a8', roughness: .35, transparent: true, opacity: .92 }));
  scene.add(G); bottle = { G, milk }; G.visible = false;
}

// ---------------------------------------------------------------- the vocal cords from above (drawn)
const step = (P, v) => { let i = 0; while (i + 2 < P.length && v > P[i + 1][0]) i++; return lerp(P[i][1], P[i + 1][1], ease(clamp((v - P[i][0]) / (P[i + 1][0] - P[i][0])))); };
const SIDE = [[0, -.07], [.05, 0], [.20, .02], [.27, -.05], [.325, -.17], [.38, -.02], [.50, .17], [.68, .26], [.85, .58], [1, 1.2]], END = [[0, -.07], [.10, .03], [.40, .14], [.70, .44], [1, 1.2]];
function makeCords() {
  const sc = new THREE.Scene(); sc.environment = env; sc.environmentIntensity = .30; const key = new THREE.PointLight('#ffeada', 34, 0, 1.6); key.position.set(.9, 5.6, -.9); const side = new THREE.PointLight('#8fc7ff', 14, 0, 1.7); side.position.set(-2.6, 2.6, 1.6); sc.add(key, side, new THREE.AmbientLight('#ffb4a4', .55));
  const NT = 160, DEEP = 10, TOP = 40, rows = DEEP + TOP + 1, pos = new Float32Array(rows * NT * 3), col = new Float32Array(rows * NT * 3), idx = [], cc = new THREE.Color(), A = (a, b, u) => cc.set(a).lerp(new THREE.Color(b), clamp(u));
  for (let r = 0; r < rows - 1; r++) for (let k = 0; k < NT; k++) { const a = r * NT + k, b = r * NT + (k + 1) % NT; idx.push(a, b, a + NT, b, b + NT, a + NT); }
  for (let r = 0; r < rows; r++) for (let k = 0; k < NT; k++) {
    const th = k / NT * TAU, s = Math.pow(Math.abs(Math.sin(th)), .6) * (Math.cos(th) < 0 ? clamp((Math.abs(Math.sin(th)) - .20) / .22) : 1), v = (r - DEEP) / TOP;
    if (r < DEEP) A('#b04a50', '#3a0f18', 1 - r / DEEP); else if (v < .25) { A('#d98a86', '#efe2d4', s * 1.15); cc.multiplyScalar(.90 + .10 * Math.sin(v * 46) * s); } else if (v < .36) A('#c96a6c', '#7a2230', s); else A('#d9747a', '#b4505c', (v - .36) / .64);
    const n = .94 + .12 * rnd(r * 31 + k); col.set([cc.r * n, cc.g * n, cc.b * n], (r * NT + k) * 3);
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('color', new THREE.BufferAttribute(col, 3)); g.setIndex(idx); const me = new THREE.Mesh(g, new THREE.MeshPhysicalMaterial({ vertexColors: true, roughness: .34, clearcoat: .85, clearcoatRoughness: .22, side: THREE.DoubleSide })); me.frustumCulled = false; sc.add(me);
  const tp = [], tc = [], ti = [], M = 64, N = 120; for (let j = 0; j <= N; j++) for (let k = 0; k <= M; k++) { const y = -1.5 - j / N * 9, ring = .5 + .5 * Math.cos(y * TAU / .46), rr = .66 - .045 * ring, a = k / M * TAU; tp.push(Math.sin(a) * rr, y, Math.cos(a) * rr); A('#8f3a42', '#f0c9bd', ring); const d = 1 - .55 * j / N; tc.push(cc.r * d, cc.g * d, cc.b * d); if (j < N && k < M) { const q = j * (M + 1) + k; ti.push(q, q + 1, q + M + 1, q + 1, q + M + 2, q + M + 1); } }
  const tg = new THREE.BufferGeometry(); tg.setAttribute('position', new THREE.Float32BufferAttribute(tp, 3)); tg.setAttribute('color', new THREE.Float32BufferAttribute(tc, 3)); tg.setIndex(ti); tg.computeVertexNormals(); sc.add(new THREE.Mesh(tg, new THREE.MeshPhysicalMaterial({ vertexColors: true, roughness: .4, clearcoat: .6, side: THREE.DoubleSide })));
  const wp = [], wc = [], wi = [], WN = 40, WK = 96; for (let j = 0; j <= WN; j++) for (let k = 0; k <= WK; k++) { const q = j / WN, a = k / WK * TAU, fold = 1 + .035 * Math.sin(a * 7 + q * 5) * q + .02 * Math.sin(a * 13 - q * 9) * q; wp.push(Math.sin(a) * lerp(1.62, 3.3, Math.pow(q, .8)) * fold, lerp(1.2, 8.6, q), Math.cos(a) * lerp(1.8, 3.9, Math.pow(q, .8)) * fold); A('#b4505c', '#4a1622', Math.pow(q, .55)); wc.push(cc.r, cc.g, cc.b); if (j < WN && k < WK) { const u = j * (WK + 1) + k; wi.push(u, u + 1, u + WK + 1, u + 1, u + WK + 2, u + WK + 1); } }
  const wg = new THREE.BufferGeometry(); wg.setAttribute('position', new THREE.Float32BufferAttribute(wp, 3)); wg.setAttribute('color', new THREE.Float32BufferAttribute(wc, 3)); wg.setIndex(wi); wg.computeVertexNormals(); sc.add(new THREE.Mesh(wg, new THREE.MeshPhysicalMaterial({ vertexColors: true, roughness: .42, clearcoat: .7, clearcoatRoughness: .3, side: THREE.DoubleSide })));
  const ep = [], ei = []; for (let j = 0; j <= 20; j++) for (let k = 0; k <= 30; k++) { const q = j / 20, s = k / 15 - 1, w = .72 * Math.sin(Math.PI * (.28 + .58 * q)); ep.push(w * s, .75 + 1.25 * q, 1.62 + .10 * q - .34 * s * s * (1 - .3 * q)); if (j < 20 && k < 30) { const a = j * 31 + k; ei.push(a, a + 1, a + 31, a + 1, a + 32, a + 31); } }
  const eg = new THREE.BufferGeometry(); eg.setAttribute('position', new THREE.Float32BufferAttribute(ep, 3)); eg.setIndex(ei); eg.computeVertexNormals(); sc.add(new THREE.Mesh(eg, wet('#c9716c', { rough: .4, coat: .7 })));
  const n = 150, d = dots(n, .03, glow('#d6f6ff', .95, { depthTest: true })); sc.add(d); cords = { sc, g, pos, NT, DEEP, TOP, rows, d, n };
}
function cordsTo(open, t) {
  if (window.LOG_ONLY) return; const { pos, NT, DEEP, TOP, rows } = cords; let j = 0;
  for (let r = 0; r < rows; r++) for (let k = 0; k < NT; k++, j += 3) {
    const th = k / NT * TAU, sn = Math.sin(th), cs = Math.cos(th), s = Math.pow(Math.abs(sn), .6), gx = (open * .52 * (1 - cs) / 1.3 + .006) * sn, gz = .98 * cs - .05;
    if (r < DEEP) { const w = 1 - r / DEEP, e = ease(w); pos[j] = lerp(gx, .66 * sn, e); pos[j + 1] = -.07 - 1.45 * w; pos[j + 2] = lerp(gz, .66 * cs, e); }
    else { const v = (r - DEEP) / TOP; pos[j] = lerp(gx, 1.62 * sn, v); pos[j + 1] = lerp(step(END, v), step(SIDE, v), s); pos[j + 2] = lerp(gz, 1.8 * cs, v); }
  } cords.g.attributes.position.needsUpdate = true; cords.g.computeVertexNormals();
}
function cordsAir(t, a, shut) {                       // air falls through the gap; from the moment `shut` nothing passes any more
  cords.d.visible = a > .02; if (!cords.d.visible || window.LOG_ONLY) return;
  for (let i = 0; i < cords.n; i++) {
    const v = 5.2 + 2.2 * rnd(i), span = 10.5, ts = Math.min(t, shut), y0 = 4.2 - ((ts * v + rnd(i + 40) * span) % span), th = rnd(i + 80) * TAU, r = Math.sqrt(rnd(i + 120)), past = t - shut;
    let y = y0, sp = clamp(y0 / 3.4, 0, 1), x = Math.sin(th) * r * lerp(.26, 1.0, sp), z = -.22 + Math.cos(th) * r * lerp(.52, 1.1, sp), s = a * (.6 + .9 * rnd(i + 5));
    if (past > 0) { if (y0 > .12) { const y1 = y0 - v * past, fl = .16 + .55 * rnd(i + 200); if (y1 < fl) { const q = (fl - y1) / v, b = 1 - Math.exp(-q * 5); y = fl + .5 * b * rnd(i + 260); x *= 1 + 1.3 * b; z *= 1 + .5 * b; } else y = y1; s *= 1 - ramp(past, .9, 1.5); } else { y = y0 - v * past; if (y < -7) s = .0001; } }
    setDot(cords.d, i, x, y, z, Math.max(s, .0001));
  } cords.d.instanceMatrix.needsUpdate = true;
}
const DOWN = (t, keys) => { const c = K.camPath(t, keys); window.camera.up.set(0, 0, 1); window.draw3(cords.sc, c[0], c[1], c[2], .02); window.camera.up.set(0, 1, 0); };

// ---------------------------------------------------------------- an unborn baby at week nine (drawn)
const WALL = V3(-.84, .02, -.54).normalize().multiplyScalar(1.78);
const IN = WALL.clone().normalize().negate();
function cordNow() {
  if (window.LOG_ONLY) return; womb.G.updateMatrixWorld(true); const g = (x, y, z) => womb.G.localToWorld(V3(x, y, z)), sw = womb.sway;
  const cv = new THREE.CatmullRomCurve3([g(.22, -.20, 0), g(.40, -.235, 0), g(.58, -.30, .03), V3(.98, -.66 + sw, .30), V3(.74, -1.20 + sw, .24), V3(.02, -1.37 + sw, -.08), V3(-.74, -1.06 + sw, -.42), V3(-1.16, -.44 + sw * .5, -.56), WALL.clone().multiplyScalar(.955).addScaledVector(IN, .34), WALL.clone().multiplyScalar(.955).addScaledVector(IN, .10)], false, 'centripetal');
  const N = 190, P = [[], [], [], []], up = V3(0, 0, 1), SPIN = [[0, 0], [0, .054], [2.3, .056], [3.7, .056]]; cv.arcLengthDivisions = 400;
  for (let i = 0; i <= N; i++) { const u = i / N, p = cv.getPointAt(u), q = cv.getTangentAt(u), n = up.clone().cross(q).normalize(), b = q.clone().cross(n); SPIN.forEach(([ph, r], k) => { const a = u * 40 + ph, R = r * (.45 + .55 * Math.min(ramp(u, .03, .09), 1 - ramp(u, .955, .99))); P[k].push(p.clone().addScaledVector(n, Math.cos(a) * R).addScaledVector(b, Math.sin(a) * R)); }); }
  const A = g(.40, -.232, 0), D = g(.58, -.30, .03).sub(A).normalize(); womb.collar.position.copy(A).addScaledVector(D, .055); womb.collar.quaternion.setFromUnitVectors(V3(0, 1, 0), D);
  womb.cord.children.forEach((m, k) => { m.geometry.dispose(); const c = new THREE.CatmullRomCurve3(P[k]); c.arcLengthDivisions = N * 2; m.geometry = new THREE.TubeGeometry(c, 380, [.058, .032, .021, .021][k], 10); });
}
function makeWomb(geo) {
  const sc = new THREE.Scene(); sc.environment = env; sc.environmentIntensity = .28; sc.add(new THREE.AmbientLight('#ff9c86', .5)); const k = new THREE.DirectionalLight('#ffe3d2', 1.9); k.position.set(3, 5, 6); const b = new THREE.PointLight('#ff4a36', 70, 0, 1.8); b.position.set(-2.6, .8, -3.4); const b2 = new THREE.PointLight('#ffb27a', 34, 0, 1.8); b2.position.set(2.8, 2.4, -3); sc.add(k, b, b2);
  const G = new THREE.Group(); sc.add(G); const m = new THREE.Mesh(geo, new THREE.MeshPhysicalMaterial({ color: '#f6bda9', roughness: .46, clearcoat: .35, clearcoatRoughness: .4, emissive: '#e0452e', emissiveIntensity: .17, sheen: .8, sheenColor: new THREE.Color('#ff9a7c'), sheenRoughness: .4 })); G.add(m);
  for (const s of [1, -1]) { const e = new THREE.Mesh(new THREE.SphereGeometry(1, 28, 20), new THREE.MeshPhysicalMaterial({ color: '#8a4a4c', roughness: .42, clearcoat: .5 })); e.position.set(.440, .50, .296 * s); e.scale.set(.046, .032, .026); e.rotation.y = -.45 * s; G.add(e); }
  G.scale.setScalar(1.22); const sac = B.glass(new THREE.SphereGeometry(1.78, 72, 54), { rim: '#ffd0bf', inner: '#ff8d78', a0: .05, a1: .85, pw: 2.8 }); sc.add(sac);
  // the cord is rebuilt for every frame: it starts inside the belly, turns with the baby, and ends on the placenta at the wall
  const cord = new THREE.Group(); sc.add(cord); for (const [col, o] of [['#f4c9bf', { rough: .35 }], ['#d2303f', { rough: .3 }], ['#4f78d0', { rough: .3 }], ['#4f78d0', { rough: .3 }]]) { const q = new THREE.Mesh(new THREE.BufferGeometry(), wet(col, o)); q.frustumCulled = false; cord.add(q); }
  // the side of the placenta that faces the baby: smooth, with vessels spreading from where the cord goes in
  const PR = .62, PH = .15, ph = r => PH * Math.sqrt(Math.max(0, 1 - (r / PR) ** 2)), pg = new THREE.SphereGeometry(1, 72, 54), pp = pg.attributes.position;
  for (let i = 0; i < pp.count; i++) { const x = pp.getX(i), y = pp.getY(i), z = pp.getZ(i), b = 1 + .035 * Math.sin(x * 7 + 1) * Math.sin(y * 6 + 2); pp.setXYZ(i, x * PR * b, y * PR * b, z * PH * (1 + .10 * Math.sin(x * 9) * Math.sin(y * 8))); } pg.computeVertexNormals();
  const plac = new THREE.Group(), pm = wet('#a83444', { rough: .42, coat: .6 }); plac.add(new THREE.Mesh(pg, pm)); const mound = new THREE.Mesh(new THREE.CylinderGeometry(.095, .25, .13, 36, 4, true), pm); mound.rotation.x = Math.PI / 2; mound.position.z = PH + .045; plac.add(mound);
  const top = r => Math.max(ph(r), r < .25 ? PH + .11 - .13 * Math.max(0, r - .095) / .155 : 0), vessel = (a0, r0, r1, turn, w, col) => { const P = []; for (let j = 0; j <= 16; j++) { const f = j / 16, r = lerp(r0, r1, f), q = a0 + turn * f + .05 * Math.sin(f * 9 + a0 * 3); P.push(V3(r * Math.cos(q), r * Math.sin(q), top(r) + .010 - .05 * Math.pow(f, 6))); } plac.add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(P), 56, w, 8), wet(col, { rough: .3 }))); return P; };
  for (let k = 0; k < 8; k++) { const a = k / 8 * TAU + .15, col = k % 2 ? '#4f78d0' : '#d2303f', sg = k % 4 < 2 ? 1 : -1; vessel(a, .07, .54, .45 * sg, k % 2 ? .015 : .020, col); vessel(a + .24 * sg, .31, .56, -.38 * sg, k % 2 ? .010 : .013, col); }
  plac.position.copy(WALL).multiplyScalar(.955); plac.quaternion.setFromUnitVectors(V3(0, 0, 1), WALL.clone().normalize().negate()); sc.add(plac);
  const collar = new THREE.Mesh(new THREE.LatheGeometry([[.070, .088], [.084, .094], [.093, .087], [.096, .070], [.099, .048], [.104, .024], [.112, .0], [.121, -.04], [.126, -.10]].map(q => new THREE.Vector2(...q)), 44), m.material); collar.material.side = THREE.DoubleSide; sc.add(collar);
  const d = dots(60, .014, glow('#ffe2d6', .7, { depthTest: true })); sc.add(d); womb = { sc, G, cord, d, sac, collar, sway: 0 };
}
// ---------------------------------------------------------------- a tadpole: water over the gills, the valve to the lungs shut (drawn)
function makePond(geo) {
  const sc = new THREE.Scene(); sc.environment = env; sc.environmentIntensity = .45; B.lights(sc); const wt = { value: 0 }, G = new THREE.Group(); sc.add(G);
  const warp = v => `float kt = 1. - smoothstep(-2., -.05, position.x); ${v}.z += kt * .40 * sin(position.x * 2.7 + wt);`;
  const core = new THREE.Mesh(geo, B.soft(new THREE.MeshPhysicalMaterial({ color: '#4c7a3a', roughness: .5, clearcoat: .5, transparent: true, opacity: .20, depthWrite: false, side: THREE.DoubleSide }), { wt }, warp('transformed'), 'uniform float wt;')); core.renderOrder = 1;
  const skin = B.glass(geo, { rim: '#e6ffd2', inner: '#7fc96a', a0: .12, a1: .96, pw: 1.7, head: 'uniform float wt;', warp: warp('q'), uniforms: { wt } }); G.add(core, skin);
  const ball = (x, y, z, a, b, c, m) => { const q = new THREE.Mesh(new THREE.SphereGeometry(1, 32, 24), m); q.position.set(x, y, z); q.scale.set(a, b, c); G.add(q); return q; }, lung = wet('#ff9aa2', { rough: .4, em: '#ff5a6a', ei: .25 }), eye = new THREE.MeshPhysicalMaterial({ color: '#0d120c', roughness: .12, clearcoat: 1 });
  const lungs = [1, -1].map(s => ball(-.20, .13, .15 * s, .36, .115, .105, lung)); [1, -1].forEach(s => { ball(.47, .185, .283 * s, .060, .060, .030, eye); });
  const gm = wet('#ff3d52', { rough: .35, em: '#ff2038', ei: .35 }), gills = []; for (const s of [1, -1]) for (let i = 0; i < 4; i++) { const q = new THREE.Mesh(new THREE.TorusGeometry(.14, .020, 10, 40, Math.PI * 1.15), gm); q.position.set(.27 - i * .075, -.10, .20 * s); q.rotation.set(0, Math.PI / 2, -.2); G.add(q); gills.push(q); }
  const pipe = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([V3(.312, .0282, 0), V3(.22, .07, 0), V3(.08, .12, 0)]), 20, .034, 10), wet('#ffb8a8')); G.add(pipe);
  const gate = [1, -1].map(s => { const q = new THREE.Mesh(new THREE.BoxGeometry(.030, .085, .15), new THREE.MeshStandardMaterial({ color: '#ffd54a', emissive: '#ffb800', emissiveIntensity: .9, roughness: .3 })); G.add(q); return q; });
  const n = 130, d = dots(n, .019, glow('#9fe6ff', .95)); G.add(d); pond = { sc, G, wt, gate, d, n, lungs, gills };
}
const GATE = [.334, .018, Math.sin(.42), Math.cos(.42)];   // the middle of the valve and the direction its two flaps slide in
function pondTo(t, flow, shut) {
  pond.wt.value = t * 7.5; pond.G.position.y = .05 * Math.sin(t * 2.1); pond.gate.forEach((q, i) => { const s = i ? -1 : 1, d = s * (.0415 + .11 * (1 - shut)); q.position.set(GATE[0] + GATE[2] * d, GATE[1] + GATE[3] * d, 0); q.rotation.z = -.42 + s * .6 * (1 - shut); });
  for (let i = 0; i < pond.n; i++) { const u = (flow + rnd(i) + i / pond.n) % 1, s = i % 2 ? 1 : -1, j = rnd(i + 30) - .5, P = [[1.75, -.05 + j * .7, j * .5], [.76, -.06 + j * .06, j * .12], [.46, -.07 + j * .08, .10 * s], [.20, -.12 + j * .10, .28 * s], [.0, -.17 + j * .12, .56 * s], [-.85, -.30 + j * .3, .85 * s]], ks = [0, .26, .40, .58, .72, 1]; let k = 0; while (k < 4 && u > ks[k + 1]) k++; const f = (u - ks[k]) / (ks[k + 1] - ks[k]), p = P[k].map((v, q) => lerp(v, P[k + 1][q], f)); setDot(pond.d, i, ...p, (.6 + .9 * rnd(i + 9)) * Math.min(1, u * 9, (1 - u) * 6)); } pond.d.instanceMatrix.needsUpdate = true;
}

// ---------------------------------------------------------------- breathing, heart
const shape = ph => { const f = ph - Math.floor(ph), u = f < .42 ? f / .42 : 1 - (f - .42) / .58; return .5 - .5 * Math.cos(Math.PI * u); };
const REST = 2.6;
function lungsTo(v) { const s = Math.cbrt((REST + v) / REST); R.lungs.g.scale.set(1 + (s - 1) * .36, 1 + (s - 1) * .5, 1 + (s - 1) * .5); R.ribs.g.scale.set(1 + (s - 1) * .36, 1, 1 + (s - 1) * .5); R.skin.m.material.uniforms.chest.value = v * .055; }
const beat = ph => { const f = ph - Math.floor(ph); return Math.exp(-Math.pow((f - .10) / .055, 2)) + .45 * Math.exp(-Math.pow((f - .30) / .07, 2)); };
const heartTo = ph => { const b = beat(ph); R.heart.g.scale.set(1 - .06 * b, 1 - .05 * b, 1 - .06 * b); };
const BASE = { skin: 1, shorts: 1, lungs: 1, dia: 1, trachea: 1, bronchi: 0, thyroid: 0, hyoid: 0, heart: .9, great: .6, svc: .6, eso: 0, ribs: .30, spine: 0, brain: 0, cereb: 0, stem: 0, stomach: 1 };
function show(t, o = {}) {
  body.visible = true; body.position.set(0, .11 * kick(t), 0); body.rotation.set(-.022 * kick(t), 0, 0); nerves.G.visible = false; air.m.visible = false; beads.G.visible = false; bottle.G.visible = false; drinkTo(t, {}); U.swell.value = 0; U.wA.value.set(0, 0, 0);
  for (const k in BASE) {
    const a = o[k] ?? BASE[k], q = R[k]; q.g.visible = a > .02; if (k === 'skin' || k === 'stomach') { q.m.material.uniforms.fade.value = a; continue; }
    if (q.pre) q.pre.visible = a > .5;
    const top = k === 'ribs' || k === 'spine' ? .5 : 1; q.m.material.transparent = a * top < .995; q.m.material.opacity = a * top; q.m.material.depthWrite = a > .5;
  }
  U.pull.value = .46 * hicPull(t) + (o.pull || 0); lungsTo(.35 + .35 * shape(t * .24) + .9 * hicPull(t) + (o.air || 0)); heartTo(t * 1.25);
}
const cam = (t, keys, up = 0) => { const c = K.camPath(t, keys); window.draw3(scene, c[0], c[1], c[2], up); };

// ---------------------------------------------------------------- 2D furniture
function sky(top, mid, bot, m = .5) { const g = K.ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, top); g.addColorStop(m, mid); g.addColorStop(1, bot); K.ctx.fillStyle = g; K.ctx.fillRect(-60, -60, W + 120, H + 120); }
function halo(x, y, r, col) { const c = K.ctx, g = c.createRadialGradient(x, y, 10, x, y, r); g.addColorStop(0, col); g.addColorStop(1, 'rgba(0,0,0,0)'); c.save(); c.globalCompositeOperation = 'lighter'; c.fillStyle = g; c.fillRect(x - r, y - r, r * 2, r * 2); c.restore(); }
const night = t => { sky('#0b1a44', '#132c63', '#040c1e', .42); halo(W / 2, 900, 760, 'rgba(70,120,255,.22)'); specks(t, '190,215,255', .5); };
function specks(t, rgb, a = 1, n = 46, v = 22) { const c = K.ctx; c.save(); for (let i = 0; i < n; i++) { const x = (i * 263 + 26 * Math.sin(t * .4 + i)) % W, y = H - ((i * 397 + t * (v + i % 7 * 8)) % H), r = 1.4 + i % 4 * 1.0; c.fillStyle = `rgba(${rgb},${(.10 + .06 * (i % 4)) * a})`; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); } c.restore(); }
const vignette = () => { const c = K.ctx, g = c.createRadialGradient(W / 2, H * .44, H * .28, W / 2, H * .46, H * .66); g.addColorStop(0, 'rgba(2,6,16,0)'); g.addColorStop(1, 'rgba(2,6,16,.60)'); c.fillStyle = g; c.fillRect(-60, -60, W + 120, H + 120); K.shade(0, 420, .58, 0); K.shade(H, 1180, .80, 0); };
function caption(t) {
  for (const l of L) if (l.chunks) for (const [i, ch] of l.chunks.entries()) {
    const a0 = ch.t - .06, a1 = i + 1 < l.chunks.length ? l.chunks[i + 1].t - .06 : ch.e; if (t < a0 || t >= a1) continue;
    const parts = []; ch.s.replace(/\*([^*]+)\*|([^*]+)/g, (_, k, p) => parts.push([k ?? p, !!k])); const plain = parts.map(p => p[0]).join('');
    let size = 76; while (K.widthOf(plain, size) > 890) size -= 2;
    const k = .86 + .14 * K.out(ramp(t, a0, a0 + .10)), y = 1392, fs = size * k, x = 495 - K.widthOf(plain, fs) / 2, c = K.ctx;
    if (K.LOG.on) { K.text(plain, 495, y, size, '#fff', { g: 'cap' }); return; }
    c.save(); c.font = `400 ${Math.round(fs)}px ${K.HEAD}`; c.textAlign = 'left'; c.textBaseline = 'middle'; c.lineJoin = 'round';
    for (const pass of [0, 1]) { let q = x; for (const [s, hot] of parts) { if (!pass) { c.lineWidth = 16; c.strokeStyle = 'rgba(2,6,18,.94)'; c.strokeText(s, q, y); } else { c.fillStyle = hot ? C.gold : '#ffffff'; c.fillText(s, q, y); } q += c.measureText(s).width; } }
    c.restore(); return;
  }
}
const head = (s, a, y = 262, size = 64, col = '#ffffff', o = {}) => K.text(s, 495, y, size, col, { a, st: size * .2, g: 'head', ...o });
const tagIllus = (s, a, y = 1296) => { K.ctx.save(); K.ctx.font = '700 27px Inter'; const w = K.ctx.measureText(s).width + 44; K.ctx.restore(); K.box(495 - w / 2, y - 24, w, 46, 23, 'rgba(6,12,30,.66)', null, 0, a); K.text(s, 495, y, 27, '#dcebfa', { a, f: 'in', wt: 700, st: 0, g: 'illus' }); };
// the game: the chip that stays on screen and never gives the number away
function counter(t, a = 1) { const e = jolt(t), y = 158, w = 372, k = 1 + .12 * e, c = K.ctx; if (a < .02) return; c.save(); c.translate(495, y); c.rotate(.05 * kick(t)); c.scale(k, k); c.translate(-495, -y); K.box(495 - w / 2, y - 36, w, 72, 36, e > .25 ? RED : 'rgba(8,16,40,.86)', e > .25 ? '#ffffff' : 'rgba(255,213,74,.75)', 3, a); K.text('HICCUPS:', 458, y + 2, 38, '#ffffff', { a, g: 'chip' }); K.text('?', 618, y + 2, 50, C.gold, { a, g: 'chip' }); c.restore(); }
// HIC! in a comic burst, at a different place each time
const SPOT = [[735, 640, .10], [742, 560, .12], [735, 560, -.10], [330, 800, -.12], [735, 790, .10], [752, 820, .10], [330, 620, -.12], [735, 660, .12]];
function burst(t) {
  HIC.forEach((h, i) => {
    const u = t - h; if (u < 0 || u > .80) return; const [x, y, r] = SPOT[i], k = u < .09 ? 1.2 * K.out(u / .09) : 1.2 - .2 * ease(ramp(u, .09, .2)), a = 1 - ramp(u, .62, .80), c = K.ctx; if (K.LOG.on) { K.text('HIC!', x, y, 148, '#fff', { g: 'count', a }); return; }
    c.save(); c.globalAlpha = a; c.translate(x, y); c.rotate(r + .10 * Math.sin(u * 42) * Math.exp(-u * 7)); c.scale(k, k); const star = (R0, R1, col, lw) => { c.beginPath(); for (let j = 0; j < 26; j++) { const q = j / 26 * TAU, rr = (j % 2 ? R1 : R0 * (.92 + .16 * rnd(j + i * 7))); c.lineTo(Math.cos(q) * rr * 1.18, Math.sin(q) * rr * .92); } c.closePath(); c.fillStyle = col; c.fill(); if (lw) { c.lineWidth = lw; c.strokeStyle = '#ffffff'; c.lineJoin = 'round'; c.stroke(); } };
    c.shadowColor = 'rgba(0,0,0,.5)'; c.shadowBlur = 30; star(252, 176, '#ff2f4b', 12); c.shadowBlur = 0; star(205, 150, '#ff6a3c', 0); c.font = `400 148px ${K.HEAD}`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineJoin = 'round'; c.lineWidth = 24; c.strokeStyle = 'rgba(40,2,12,.95)'; c.strokeText('HIC!', 0, 6); c.fillStyle = '#ffffff'; c.fillText('HIC!', 0, 6); c.restore();
  });
}

// ---------------------------------------------------------------- the scenes
function s0(t) {
  night(t); show(t); cam(t, [[0, [2.7, 14.1, 17.0], [0, 13.45, .9], 35], [CUT[1] + .6, [1.9, 13.9, 15.2], [0, 13.25, .9], 35], [99, [1.9, 13.9, 15.2], [0, 13.25, .9], 35]]); vignette();
  const c1 = at(0, 'count') - .1, a = 1 - mix(t, c1, c1 + .15), b = mix(t, c1 + .05, c1 + .22), big = 'HICCUPS'; K.text('THIS VIDEO HAS THE', 495, 186, 70, '#ffffff', { a, st: 16, g: 'ttl' });
  if (a > .01) { if (K.LOG.on) K.text(big, 495, 312, 168, C.gold, { a, g: 'ttl' }); else { let x = 495 - K.widthOf(big, 168) / 2; [...big].forEach((q, i) => { const w = K.widthOf(q, 168), u = t - HIC[0] - i * .035; K.text(q, x + w / 2, 312 - (u > 0 ? 62 * Math.exp(-u * 5) * Math.abs(Math.sin(u * 13)) : 0), 168, C.gold, { a, st: 26 }); x += w; }); } }
  K.text('COUNT THEM', 495, 250, 116, C.gold, { a: b, st: 24, g: 'ttl2', k: .9 + .1 * K.pop(ramp(t, c1, c1 + .3)) });
}
function s1(t) {
  const cs = CUT[1], q = at(1, 'question') - .1, u = ease(ramp(t, q, q + .5)); night(t); show(t, { ribs: .22 }); R.dia.m.material.emissiveIntensity = .22 + .25 * (.5 + .5 * Math.sin(t * 6)) * ramp(t, at(1, 'inside'), at(1, 'inside') + .4);
  cam(t, [[cs, [1.9, 13.9, 15.2], [0, 13.25, .9], 35], [at(1, 'inside') + .5, [1.5, 12.7, 9.6], [0, 12.35, .9], 35], [CUT[2], [-1.2, 12.5, 8.8], [0, 12.25, .9], 35]]); vignette(); counter(t, mix(t, cs + .6, cs + .85));
  if (t < cs + .9) { const a = 1 - mix(t, cs + .5, cs + .7); K.text('COUNT THEM', 495, 250, 116, C.gold, { a, st: 24, g: 'ttl2' }); }
  head('INSIDE YOU', win(t, Math.max(cs + .7, at(1, 'inside') - .9), q + .1, .2, .2), 300, 96); const k = 1 + .05 * Math.sin(t * 7) + .25 * jolt(t); K.text('?', 285, 690, 540 * k, C.gold, { a: u * .96, st: 44, g: 'q' });
}
// slow motion: the pull starts on "suddenly" and is held while the air rushes in
const P2 = at(2, 'suddenly') + .18, slowPull = t => .62 * (1 - Math.pow(1 - ramp(t, P2, P2 + .75), 3)) * (1 - .25 * mix(t, CUT[3], CUT[3] + 1.6)), FL2 = at(2, 'and') - .1;
function s2(t) {
  const cs = CUT[2]; night(t); show(t, { ribs: .16, lungs: .62, heart: .5, great: .25, svc: .25, stomach: .5, pull: slowPull(t), air: 1.5 * ramp(t, FL2, CUT[3]) }); airTo(.5 * (t - FL2), ramp(t, FL2 - .1, FL2 + .25));
  R.dia.m.material.emissiveIntensity = .28 + .5 * win(t, P2, P2 + 1.3, .2, .6); cam(t, [[cs, [1.9, 11.2, 7.2], [0, 11.75, 1], 35], [P2 + .1, [1.0, 11.15, 6.8], [0, 11.75, 1], 35], [P2 + 1.2, [.6, 11.9, 8.6], [0, 12.1, 1], 35], [CUT[3], [1.3, 13.2, 11.6], [0, 13.0, 1], 35]]); vignette(); counter(t);
  const d = window.proj(.22, 11.80 - U.pull.value * .97, 1.94), l = window.proj(-.72, 12.30, 1.5), a = win(t, cs + .05, FL2 + .2, .2, .2); K.label('DIAPHRAGM', 560, 372, 52, '#ff9a5c', d[0], d[1], { a, max: 460, g: 'lab1' }); K.label('LUNGS', 70, 520, 44, '#ffb8b8', l[0], l[1], { a: win(t, at(2, 'lungs') - .2, FL2 + .9, .2, .2), g: 'lab2' });
  const ar = win(t, P2, P2 + 1.5, .12, .3), y0 = 11.95; for (const x of [-.62, .62]) { const p = window.proj(x, y0 + .25, 1.6), e = 190 * ramp(t, P2, P2 + .6); K.arrow([p[0], p[1]], [p[0], p[1] + 30 + e], '#ffffff', 17, ar); }
  K.text('SLOW MOTION', 495, 262, 44, CY, { a: win(t, P2 - .25, CUT[3], .2, .01), st: 10, g: 'slow' }); K.label('AIR', 690, 470, 52, CY, ...window.proj(0, 13.6, 1.0), { a: win(t, at(2, 'and') - .1, CUT[3] + .01, .15, .01), g: 'lab3' });
}
const T3v = at(3, 'your') - .08, SLAM = at(3, 'slam') + .05, H3 = HIC[2], cordOpen = t => { const wob = .04 * Math.sin(t * 5); if (t < SLAM) return .92 + wob; if (t < SLAM + .10) return lerp(.92, 0, ease(ramp(t, SLAM, SLAM + .10))); const re = .5 * mix(t, SLAM + 1.35, SLAM + 1.9), sh = mix(t, H3 - .05, H3 + .01); return re * (1 - sh) + .5 * mix(t, H3 + .45, H3 + .8); };
function s3(t) {
  const cs = CUT[3], n = Math.min(35, Math.round(35 * ramp(t, cs + .1, SLAM + .04)));
  if (t < T3v) {
    night(t); show(t, { ribs: 0, lungs: .7, heart: .3, great: .2, svc: .2, thyroid: 1, hyoid: 1, trachea: .9, stomach: .5, pull: slowPull(t), air: 1.5 }); airTo(.5 * (t - FL2), lerp(1, .42, ramp(t, cs, T3v - .5))); R.thyroid.m.material.emissive.set('#ffb640'); R.thyroid.m.material.emissiveIntensity = .5 + .3 * Math.sin(t * 9);
    cam(t, [[cs, [1.3, 13.2, 11.6], [0, 13.0, 1], 35], [T3v - .25, [1.5, 15.1, 4.7], [0, 14.12, 1.05], 35], [T3v, [.5, 16.6, 2.2], [0, 14.1, 1.05], 35]]); vignette(); const p = window.proj(.1, 14.2, 1.28); K.label('VOICE BOX', 590, 700, 46, '#ffcf7a', p[0], p[1], { a: win(t, cs + .1, T3v - .05, .15, .1), g: 'lab1' });
  } else {
    sky('#3a0f1a', '#5a1a26', '#12040a', .5); cordsTo(cordOpen(t), t); cordsAir(t, 1, SLAM + .03); const e = Math.exp(-Math.max(0, t - SLAM) * 7) * (t > SLAM ? 1 : 0), sh = .05 * e * Math.sin((t - SLAM) * 60);
    DOWN(t, [[T3v, [.25, 10.2, -1.9], [0, 0, .1], 35], [SLAM - .1, [.10, 7.3, -1.3], [0, 0, .04], 35], [CUT[4], [-.12, 6.5, -1.0], [0, 0, .02], 35]]); if (sh && !K.LOG.on) halo(495 + 200 * sh, 900, 620, `rgba(255,240,220,${.55 * e})`); vignette();
    const sl = t - SLAM; if (sl > 0) for (const d of [0, .14, .28]) { const u = (sl - d) / .9; if (u > 0 && u < 1) { const c = K.ctx; c.save(); c.globalAlpha = .75 * (1 - u); c.strokeStyle = '#ffffff'; c.lineWidth = 12 * (1 - u) + 2; c.beginPath(); c.ellipse(540, 900, 120 + 520 * u, 150 + 560 * u, 0, 0, 7); c.stroke(); c.restore(); } }
    K.label('VOCAL CORDS', 90, 520, 50, '#ffffff', 455, 710, { a: win(t, T3v + .1, at(3, 'makes'), .15, .2), g: 'lab2' }); tagIllus('ILLUSTRATION: VOCAL CORDS SEEN FROM ABOVE', win(t, T3v, CUT[4], .15, .01));
  }
  counter(t); const a = win(t, cs + .05, H3 - .1, .15, .12), x0 = 130, x1 = 860, y = 398; K.text(n, 400, 284, 130, n === 35 ? C.gold : '#ffffff', { a, st: 20, al: 'r', g: 'count' }); K.text('ms', 424, 300, 84, n === 35 ? C.gold : '#ffffff', { a, st: 16, al: 'l', g: 'ms' });
  K.box(x0, y - 12, x1 - x0, 24, 12, 'rgba(255,255,255,.22)', null, 0, a); K.box(x0, y - 12, Math.max(24, (x1 - x0) * n / 35), 24, 12, C.gold, null, 0, a); K.text('PULL', x0, y + 42, 30, '#ffb38a', { a, al: 'l', st: 7, g: 'ms' }); K.text('SLAM', x1, y + 42, 30, n === 35 ? C.gold : '#ffffff', { a, al: 'r', st: 7, g: 'ms' });
}
function s4(t) {
  const cs = CUT[4], br = at(4, 'brain') - .25, fi = at(4, 'fires') - .05, run = t < fi ? -1 : (t - fi) / .62; night(t); show(t, { ribs: 0, lungs: .42, heart: .45, great: .3, svc: .2, brain: .30 + .30 * (1 - ramp(t, br - .3, br)), cereb: .5, stem: 1, spine: .55, stomach: .25, trachea: .5, thyroid: .9, pull: .40 * yank(t - fi - .58) });
  R.stem.m.material.emissive.set('#ffb000'); R.stem.m.material.emissiveIntensity = ramp(t, br, br + .2) * (.75 + .35 * Math.sin(t * 11)); nervesTo(t, mix(t, br + .1, br + .7), mix(t, br + .2, br + .8), run);
  cam(t, [[cs, [8.4, 15.0, 10.6], [0, 13.55, .9], 35], [br, [8.6, 14.5, 9.2], [0, 13.36, .9], 35], [CUT[5], [7.6, 14.1, 10.2], [0, 13.28, .95], 35]]); vignette(); counter(t);
  head('NOT YOUR CHOICE:', win(t, cs, CUT[5], .15, .01), 262, 60); head('A REFLEX', mix(t, at(4, 'reflex') - .15, at(4, 'reflex') + .1), 356, 104, C.gold);
  const p = window.proj(stemAt.x, stemAt.y - .1, stemAt.z), q = window.proj(-.74, 11.98, 1.55), r = window.proj(.1, 14.1, 1.05); K.label('BRAIN STEM', 60, 600, 46, C.gold, p[0], p[1], { a: win(t, br, CUT[5], .2, .01), g: 'lab1' }); K.label('DIAPHRAGM', 60, 1090, 40, '#ff9a5c', q[0], q[1], { a: win(t, br + .5, CUT[5], .2, .01), g: 'lab2' }); K.label('VOCAL CORDS', 610, 800, 38, CY, r[0], r[1], { a: win(t, br + .6, CUT[5], .2, .01), g: 'lab3' }); tagIllus('ILLUSTRATION: NERVES DRAWN', win(t, cs, CUT[5], .15, .01), 452);
}
function s5(t) {
  const cs = CUT[5], al = at(5, 'alcohol') - .1, fu = at(5, 'very') - .1, st = mix(t, fu, fu + .7), u2 = mix(t, al, al + .3), lv = lerp(lerp(10.98, 11.28, mix(t, cs, cs + .7)), 11.60, st); night(t); show(t, { ribs: .10, lungs: .30, heart: .25, great: .12, svc: .12, eso: .9, skin: .8, dia: .40, pull: -.10 * st }); U.swell.value = .15 * st + .02 * Math.sin(t * 7) * st;
  const col = new THREE.Color('#c9702a').lerp(new THREE.Color('#ffc93c'), u2), fz = 1 - .55 * u2; drinkTo(t, { level: lv - U.pull.value * .9, fizz: fz * (1 - .5 * st), col: '#' + col.getHexString(), top: '#fff0c4' });
  cam(t, [[cs, [2.3, 11.9, 6.5], [.28, 11.16, 1.15], 35], [CUT[6], [-.4, 11.7, 5.9], [.30, 11.13, 1.15], 35]]); vignette(); counter(t);
  [['FIZZY DRINKS', cs + .02, '#ffd9a0'], ['ALCOHOL', al, '#ffd54a'], ['A VERY FULL STOMACH', fu, '#ffb38a']].forEach(([s, a0, c], i) => { const a = mix(t, a0, a0 + .15), k = .8 + .2 * K.pop(ramp(t, a0, a0 + .3)), y = 268 + i * 88; K.box(495 - 330 * k, y - 38, 660 * k, 76, 38, 'rgba(8,16,40,.86)', c, 3, a); K.text(s, 495, y + 2, 44, c, { a, k, g: 'tr' + i }); });
  const p = window.proj(-.34, 11.22, 1.86), q = window.proj(.30, 11.0, 1.75); K.label('DIAPHRAGM', 50, 640, 38, '#ff9a5c', p[0], p[1], { a: win(t, cs + .3, HIC[3] - .1, .2, .1), g: 'lab1' }); K.label('STOMACH', 60, 1200, 42, '#ffd9a0', q[0], q[1], { a: win(t, cs + .3, CUT[6], .2, .01), g: 'lab2' }); tagIllus('ILLUSTRATION: DRINK AND BUBBLES DRAWN', win(t, cs, CUT[6], .15, .01));
}
function s6(t) {
  const cs = CUT[6], b = at(6, 'but') - .1, y1 = at(6, 'sixtyeight') - .05, n = YEARS * ease(ramp(t, b + .15, y1 - .10)), sm = Math.exp(-((t * 2.2) % 1) * 7) * Math.sin(((t * 2.2) % 1) * 26) * ramp(t, b, b + .3) * (1 - ramp(t, L[6].end, L[6].end + .1)); night(t); show(t, { ribs: .2, lungs: .9, pull: .25 * Math.max(0, sm) }); body.position.y += .07 * sm; beadsTo(t < b ? 0 : n); beads.G.visible = t > b - .1; beads.G.rotation.y = 0;
  const g = ramp(t, b - .1, b + .4); cam(t, [[cs, [1.6, 13.9, 13.4], [0, 13.25, .9], 35], [b, [1.2, 14.0, 14.0], [0, 13.3, .9], 35], [b + 1.2, [-.8, 15.4, 19.2], [0, 13.25, .9], 35], [CUT[7], [-2.0, 15.6, 19.0], [0, 13.25, .9], 35]]); vignette(); counter(t);
  head('USUALLY: MINUTES', win(t, cs, b + .1, .15, .15), 300, 82); const a = win(t, b, CUT[7], .2, .01), yr = 1922 + Math.round(n), done = t > y1; if (!done) K.text(yr, 495, 320, 170, '#ffffff', { a, st: 24, g: 'count' }); else { const k = .8 + .2 * K.pop(ramp(t, y1, y1 + .3)); K.text('68 YEARS', 495, 300, 150, C.gold, { st: 24, k, g: 'yrs' }); K.text('1922-1990', 495, 424, 60, '#ffffff', { a: mix(t, y1 + .05, y1 + .2), st: 12, g: 'yrs2' }); }
  const nm = win(t, b + .1, CUT[7], .2, .01); K.text('CHARLES OSBORNE, USA', 495, 1244, 46, '#ffffff', { a: nm, st: 10, g: 'who' }); K.text('Guinness World Records', 495, 1298, 34, ICE, { a: nm, f: 'in', wt: 700, st: 8, g: 'who' });
}
function s7(t) {
  const cs = CUT[7], wk = at(7, 'week') - .1, tw = [at(7, 'born'), wk + .5, at(7, 'first') + .2].map(h => { const u = t - h; return u > 0 && u < .9 ? Math.min(1, u / .05) * Math.exp(-u * 6) * Math.cos(u * 15) : 0; }).reduce((a, b) => a + b, 0);
  sky('#3b0f1c', '#7a2530', '#1a060e', .45); halo(540, 800, 900, 'rgba(255,120,90,.34)'); specks(t, '255,205,185', .8, 40, 14);
  womb.G.rotation.set(.05 * Math.sin(t * .9) + .05 * tw, -.50 + .16 * (t - cs) * .5 + .05 * Math.sin(t * .7), .06 * Math.sin(t * 1.1) + .13 * tw); womb.G.position.set(-.10, .06 * Math.sin(t * 1.0) + .07 * tw, 0); womb.sway = .035 * Math.sin(t * 1.1) + .03 * tw; cordNow(); for (let i = 0; i < 60; i++) { const a = rnd(i) * TAU + t * .1, r = .5 + 1.15 * rnd(i + 60); setDot(womb.d, i, Math.cos(a) * r, 1.5 * (rnd(i + 120) - .5) * 2 * .9, Math.sin(a) * r, .6 + rnd(i + 9)); } womb.d.instanceMatrix.needsUpdate = true;
  const c = K.camPath(t, [[cs, [.9, .5, 8.6], [0, .05, 0], 35], [wk, [.3, .25, 7.2], [0, .0, 0], 35], [CUT[8], [-.5, .15, 6.7], [0, -.02, 0], 35]]); window.draw3(womb.sc, c[0], c[1], c[2], .035); vignette(); counter(t);
  head('BEFORE YOU WERE BORN', win(t, cs, wk - .05, .15, .12), 300, 62); const a = win(t, wk, CUT[8], .15, .01), k = .85 + .15 * K.pop(ramp(t, wk, wk + .3)); K.text('WEEK 9', 495, 286, 132, C.gold, { a, k, st: 22, g: 'wk' }); K.text('OF PREGNANCY', 495, 380, 54, '#ffffff', { a, st: 11, g: 'wk' }); tagIllus('ILLUSTRATION', win(t, cs, CUT[8], .15, .01));
}
function s8(t) {
  const cs = CUT[8], nb = at(8, 'nobody') - .1, a = win(t, cs, CUT[9], .15, .01), k = 1 + .04 * Math.sin(t * 6) + .22 * jolt(t); night(t); show(t, { ribs: .25 }); cam(t, [[cs, [-1.6, 13.6, 14.4], [0, 13.05, .9], 35], [CUT[9], [1.2, 13.3, 12.6], [0, 12.9, .9], 35]]); vignette(); counter(t);
  head('WHAT ARE HICCUPS FOR?', a, 262, 60); head('NOBODY KNOWS', mix(t, nb, nb + .15), 362, 94, C.gold, { k: .88 + .12 * K.out(ramp(t, nb, nb + .25)) }); K.text('?', 285, 850, 600 * k, C.gold, { a: .95 * mix(t, cs + .2, cs + .5), st: 46, g: 'q' });
}
// the three ideas share one header: number, name, NOT PROVEN
function idea(t, n, name, a) { K.text(`IDEA ${n} OF 3`, 290, 252, 40, CY, { a, st: 9, g: 'id' }); K.box(478, 222, 342, 60, 30, '#c9243c', null, 0, a); K.text('NOT PROVEN', 649, 254, 38, '#ffffff', { a, g: 'id' }); K.text(name, 495, 344, name.length > 18 ? 66 : 84, '#ffffff', { a, st: 16, g: 'idn' }); }
function s9(t) {
  const cs = CUT[9], tp = at(9, 'tadpole') - .25, va = at(9, 'valve') - .1, sh = mix(t, va - .55, va - .35), a = win(t, cs, CUT[10], .15, .01);
  sky('#0f5a5f', '#0a3c48', '#031318', .45); const c = K.ctx; c.save(); c.globalCompositeOperation = 'lighter'; for (let i = 0; i < 6; i++) { const x = 90 + i * 190 + 50 * Math.sin(t * .22 + i * 1.7), w = 60 + 40 * Math.sin(i * 2.1 + t * .17), g = c.createLinearGradient(0, 0, 0, 1300); g.addColorStop(0, 'rgba(170,255,220,.13)'); g.addColorStop(1, 'rgba(120,255,215,0)'); c.fillStyle = g; c.beginPath(); c.moveTo(x - w, -60); c.lineTo(x + w, -60); c.lineTo(x + w * 2.2 - 90, 1300); c.lineTo(x - w * 2 - 90, 1300); c.fill(); } c.restore(); specks(t, '200,255,225', .9, 54, 18);
  pondTo(t, .42 * (t - cs), sh); pond.G.rotation.set(0, 0, .05 * Math.sin(t * 1.3)); const k = K.camPath(t, [[cs, [1.2, 1.2, 7.6], [-.34, .02, 0], 35], [tp, [1.25, 1.0, 6.9], [-.28, .02, 0], 35], [va - .3, [1.25, .75, 4.4], [.10, .01, 0], 35], [CUT[10], [.95, .62, 4.0], [.08, .01, 0], 35]]); window.draw3(pond.sc, k[0], k[1], k[2], .01); vignette(); counter(t); idea(t, 1, 'LEFTOVER FROM GILLS', a);
  const g = window.proj(.2, -.16, .34), v = window.proj(.345, .042, .075), l = window.proj(-.30, .14, .2), f = win(t, va - .35, CUT[10], .2, .01); K.label('GILLS', 640, 1150, 46, '#ff8a96', g[0], g[1] - 65, { a: win(t, at(9, 'gills') - .15, CUT[10], .2, .01), g: 'lab1' }); K.label('VALVE SHUT', 590, 560, 46, C.gold, v[0], v[1], { a: f, g: 'lab2' }); K.label('LUNGS', 90, 600, 46, '#ffb8b8', l[0], l[1], { a: f, g: 'lab3' }); tagIllus('ILLUSTRATION: A TADPOLE, BLUE DOTS ARE WATER', win(t, cs + .3, CUT[10], .2, .01));
}
function s10(t) {
  const cs = CUT[10], bu = at(10, 'burp') - .05, mo = at(10, 'room') - .1, up = ease(ramp(t, bu, bu + 1.1)), a = win(t, cs, CUT[11], .15, .01), lv = lerp(11.16, 11.52, mix(t, mo, mo + .8)); night(t); show(t, { ribs: .08, lungs: .26, heart: .14, great: .08, svc: .08, eso: .48, trachea: .18, skin: .8, dia: .34, pull: .30 * yank(t - bu) });
  const P = [[.62, 11.60, 1.08], [.28, 11.62, 1.02], [.12, 11.95, .92], [.06, 12.8, .80], [.0, 13.6, .82], [0, 14.3, .98], [0, 14.58, 1.35], [0, 14.63, 2.02]], f = up * (P.length - 1.001), i = Math.floor(f), p = P[i].map((v, j) => lerp(v, P[i + 1][j], f - i)), r = (i < 1 ? .19 : .125) * (1 - ramp(t, bu + 1.0, bu + 1.15)) * ramp(t, cs, cs + .25); drinkTo(t, { level: lv - U.pull.value * .9, fizz: 0, col: '#f6ead6', top: '#ffffff', gas: [p[0], p[1] - (i < 1 ? U.pull.value * .8 : 0), p[2], r, 1] });
  bottle.G.visible = true; bottle.G.position.set(-.60, 10.74 + .03 * Math.sin(t * 2), 2.0); bottle.G.rotation.set(.1, .3, .14 + .05 * Math.sin(t * 1.7)); bottle.G.scale.setScalar(.56); bottle.milk.scale.y = lerp(.8, .45, mix(t, mo, mo + .8));
  cam(t, [[cs, [.9, 11.7, 7.3], [.06, 11.1, 1.1], 35], [bu - .15, [.9, 11.8, 7.5], [.06, 11.16, 1.1], 35], [bu + .5, [1.0, 13.6, 12.6], [0, 12.95, 1.1], 35], [bu + 1.1, [.8, 13.2, 12.0], [0, 12.75, 1.1], 35], [bu + 1.75, [.5, 11.7, 7.4], [.06, 11.12, 1.1], 35], [CUT[11], [.3, 11.6, 7.0], [.08, 11.1, 1.1], 35]]); vignette(); counter(t); idea(t, 2, 'A BUILT-IN BURP', a);
  const q = window.proj(p[0], p[1], p[2]), m = window.proj(.45, 11.05, 1.75); K.label('SWALLOWED AIR', 60, 500, 42, CY, q[0], q[1], { a: win(t, cs, bu + 1.12, .1, .1), g: 'lab1' }); K.label('MILK', 740, 1210, 46, '#ffffff', m[0], m[1], { a: win(t, mo + .5, CUT[11], .2, .01), g: 'lab2' }); tagIllus('ILLUSTRATION: ADULT BODY, MILK AND AIR DRAWN', win(t, cs, CUT[11], .2, .01));
}
function s11(t) {
  const cs = CUT[11], nb = at(11, 'newborns') - .15, w0 = at(11, 'set') - .2, a = win(t, cs, CUT[12], .15, .01), per = 1.75, loop = t < w0 ? t - (w0 - per) : (t - w0) % per, go = t > w0 - per + .2; night(t); show(t, { skin: .55, shorts: 0, ribs: 0, lungs: 0, dia: 0, heart: 0, great: 0, svc: 0, stomach: 0, trachea: 0, brain: 1, cereb: 1, stem: 1 }); R.stem.m.material.emissiveIntensity = 0;
  const rr = d => Math.max(0, (loop - d)) * 1.75, aa = (d, h) => go && loop > d ? h * Math.exp(-(loop - d) * 1.1) : 0; U.wR.value.set(rr(.12), rr(.42), rr(.78)); U.wA.value.set(aa(.12, 1.25), aa(.42, 1.35), aa(.78, 1.6));
  cam(t, [[cs, [5.4, 17.1, 6.6], [0, 15.35, .8], 32], [CUT[12], [3.2, 17.6, 7.6], [0, 15.35, .8], 32]], -.005); vignette(); counter(t); idea(t, 3, 'BRAIN TRAINING', a);
  const b = win(t, nb, CUT[12], .2, .01), x0 = 70, x1 = 920, y = 1158, c = K.ctx; K.box(40, 1046, 910, 206, 24, 'rgba(6,14,34,.80)', 'rgba(160,215,255,.28)', 2.5, b); K.text('BRAIN WAVES OF NEWBORNS', 64, 1078, 27, '#bcd3ea', { a: b, al: 'l', f: 'in', wt: 700, g: 'tr' });
  if (b > .01 && !K.LOG.on) { const ev = tt => { if (tt < w0 - per) return 0; const q = tt < w0 ? tt - (w0 - per) : (tt - w0) % per, gs = (m, s, h) => h * Math.exp(-Math.pow((q - m) / s, 2)); return gs(.20, .055, .55) + gs(.50, .07, .75) - gs(.88, .10, 1); }; c.save(); c.globalAlpha = b; c.beginPath(); for (let i = 0; i <= 420; i++) { const tt = t - 3.4 * (1 - i / 420), x = x0 + (x1 - x0) * i / 420, yy = y + 8 + ev(tt) * 62 + 3.5 * Math.sin(tt * 31) + 2.5 * Math.sin(tt * 47 + 1); i ? c.lineTo(x, yy) : c.moveTo(x, yy); } c.strokeStyle = CY; c.lineWidth = 6; c.lineJoin = 'round'; c.stroke(); for (let m = w0 - per; m < t; m += per) { const x = x1 - (t - m) / 3.4 * (x1 - x0); if (x > x0 + 4) { c.strokeStyle = '#ff8a5c'; c.lineWidth = 5; c.setLineDash([10, 8]); c.beginPath(); c.moveTo(x, 1098); c.lineTo(x, 1236); c.stroke(); } } c.restore(); }
  K.text('dashed = hiccup in the study', 926, 1078, 27, '#ffb38a', { a: b, al: 'r', f: 'in', wt: 700, g: 'tr' }); tagIllus('ILLUSTRATION (ADULT BRAIN). STUDY: 13 NEWBORNS', win(t, cs + .4, CUT[12], .2, .01));
}
const CARDS = [['1', 'GILLS', '#8dffcf'], ['2', 'BURP', '#ffe0a0'], ['3', 'BRAIN', CY]];
function cards(t, t0, t1) {
  const stamp = at(12, 'proven') - .12; CARDS.forEach(([n, s, col], i) => { const a = win(t, t0 + i * .08, t1, .15, .15), y = 470 + i * 220, x = 495 + 60 * (1 - K.out(ramp(t, t0 + i * .08, t0 + .3 + i * .08))); K.box(x - 420, y - 92, 840, 184, 30, 'rgba(8,16,40,.90)', col, 4, a); K.text(n, x - 340, y + 4, 118, col, { a, g: 'cn' + i }); K.text(s, x - 250, y + 4, 96, '#ffffff', { a, al: 'l', g: 'c' + i });
    const u = t - stamp - i * .1, k = 1 + (u > 0 ? .45 * Math.exp(-u * 6) * Math.cos(u * 16) : 0), c = K.ctx, bx = x + 318; if (a > .01) { c.save(); c.translate(bx, y); c.scale(k, k); c.translate(-bx, -y); K.box(bx - 62, y - 62, 124, 124, 62, u > 0 ? '#e02b48' : 'rgba(120,140,180,.55)', '#ffffff', 5, a); K.text('?', bx, y + 6, 92, '#ffffff', { a, g: 'st' + i }); c.restore(); } });
}
function s12(t) { const cs = CUT[12]; night(t); show(t, { ribs: .2, lungs: .6 }); cam(t, [[cs, [1.6, 13.4, 13.4], [0, 13.0, .9], 35], [CUT[13] + 1, [1.0, 13.5, 14.2], [0, 13.05, .9], 35]]); vignette(); K.shade(0, H, .35, .35); counter(t); head('NONE PROVEN YET', mix(t, cs, cs + .08), 282, 82, C.gold); cards(t, cs - .1, CUT[13] + .25); }
function s13(t) {                                     // the question, the last hiccup, follow; ends on the first picture again
  const cs = CUT[13], co = at(13, 'comment') - .1, last = CUT[14], fo = CUT[15], h = HIC[7]; night(t); show(t, {}); cam(t, [[cs, [1.0, 13.5, 14.2], [0, 13.05, .9], 35], [h, [-.6, 13.8, 15.4], [0, 13.3, .9], 35], [TOTAL - .15, [2.7, 14.1, 17.0], [0, 13.45, .9], 35]]); vignette();
  if (t < cs + .3) { K.shade(0, H, .35 * (1 - ramp(t, cs, cs + .25)), .35 * (1 - ramp(t, cs, cs + .25))); cards(t, CUT[12] - .1, cs + .25); head('NONE PROVEN YET', 1 - mix(t, cs + .06, cs + .16), 282, 82, C.gold); }
  const a = win(t, cs + .16, last, .15, .1), b = win(t, last - .02, fo + .0, .12, .15), f = mix(t, fo - .02, fo + .2); K.text('HOW MANY', 495, 196, 104, '#ffffff', { a, st: 20, g: 'end' }); K.text('DID YOU COUNT?', 495, 308, 84, C.gold, { a, st: 18, g: 'end' });
  { const k = mix(t, co, co + .2) * (1 - mix(t, fo - .15, fo)); K.box(95, 1148, 800, 118, 59, C.gold, null, 0, k); K.text('COMMENT YOUR NUMBER', 495, 1209, 52, C.dark, { a: k, g: 'com' }); }
  K.text('THE LAST ONE', 495, 206, 92, '#ffffff', { a: b, st: 18, g: 'end2' }); K.text('COUNTS TOO', 495, 318, 112, C.gold, { a: b, st: 20, g: 'end2' });
  K.text('HOW MANY', 495, 196, 104, '#ffffff', { a: f, st: 20, g: 'end3' }); K.text('DID YOU COUNT?', 495, 308, 84, C.gold, { a: f, st: 18, g: 'end3' }); K.box(155, 1150, 680, 116, 58, C.gold, null, 0, f); K.text('FOLLOW BODYSCOPE', 495, 1210, 52, C.dark, { a: f, g: 'fol' });
}
const SC = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s13, s13];
export function frame(t) {
  const c = K.ctx, e = jolt(t), k = kick(t); R.dia.m.material.emissiveIntensity = .22; R.thyroid.m.material.emissiveIntensity = 0; R.stem.m.material.emissiveIntensity = 0;
  c.save(); if (e > .004 && !K.LOG.on) { c.translate(W / 2, H / 2 - 30 * k); c.rotate(.010 * k); c.scale(1 + .055 * e, 1 + .055 * e); c.translate(-W / 2, -H / 2); }
  SC[sceneOf(t)](t); caption(t); K.text('BODYSCOPE', 495, 1464, 24, 'rgba(255,255,255,.42)', { g: 'brand' }); burst(t); c.restore();
}
export function thumb() {                              // the cover, 1080x1920
  const t = HIC[0] + .02; K.useCtx(window.ctx); night(t); show(t); cam(t, [[0, [2.4, 13.6, 13.2], [0, 13.0, .9], 35], [9, [2.4, 13.6, 13.2], [0, 13.0, .9], 35]]); vignette();
  K.text('WHY DO WE', 540, 250, 150, '#ffffff', { st: 30 }); K.text('HICCUP?', 540, 430, 206, C.gold, { st: 36 }); K.box(170, 1452, 740, 160, 80, '#ff3b54', null, 0, 1); K.text('COUNT THEM', 540, 1536, 92, '#ffffff', { st: 0 });
  SPOT[0] = [770, 800, .10]; burst(t + .28); return window.canvas.toDataURL('image/jpeg', .93).split(',')[1];
}
