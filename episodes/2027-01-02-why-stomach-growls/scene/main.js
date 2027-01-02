// Why your stomach growls - the picture for every second (vertical Short). A clock of the hours since the last bite runs along
// the top of the whole video; the viewer is asked to find their own place on it.
// 3D: BodyParts3D meshes (CC BY-SA 2.1 Japan) in three.js. Food, gas, bubbles, hormone dots and the see-through bowel are drawn
// here and marked ILLUSTRATION on screen where they could be taken for data. GUT_*.bin comes from make_models.py.
import * as THREE from 'three';
import { RoomEnvironment } from '/three/three/examples/jsm/environments/RoomEnvironment.js';
import * as K from '/kit/kit.js';
import * as B from '/kit/body.js';

const TL = window.TL, L = TL.lines, TOTAL = TL.total;
const { W, H, C, mix, ramp, clamp, lerp, win, ease } = K;
const CY = '#7fe3ff', ICE = '#cfeeff', PINK = '#ff8fd0', ORANGE = '#ffb060', TAU = Math.PI * 2;
const V3 = (x, y, z) => new THREE.Vector3(x, y, z), rnd = i => { const s = Math.sin(i * 127.1 + 11.7) * 43758.5453; return s - Math.floor(s); };
const X = new THREE.Matrix4(), Q = new THREE.Quaternion(), S3 = new THREE.Vector3(), T3 = new THREE.Vector3(), EU = new THREE.Euler();

// ---------------------------------------------------------------- when things are said
const clean = s => String(s).toLowerCase().replace(/[^a-z']/g, '');
const at = (i, word, nth = 0) => { const w = clean(word); let n = 0; for (const x of L[i].words) if (clean(x.w) === w && n++ === nth) return x.t; for (const x of L[i].words) if (clean(x.w).startsWith(w)) return x.t; throw new Error('word not said: ' + word); };
const CUT = L.map((l, i) => i ? l.start - .07 : 0); CUT.push(TOTAL + 1);
const sceneOf = t => { let k = 0; while (k + 1 < L.length && t >= CUT[k + 1]) k++; return k; };
const GROWL = [[.10, 1.5, 1], [CUT[12] - .02, 1.3, .55], [L[14].end + .10, 1.45, 1]];                 // make_sfx.py uses the same times
const PING = [L[7].end + .10, L[7].end + .48];                                                     // a small bubble, a big bubble
const rumble = t => GROWL.reduce((s, [a, d, g]) => { const u = (t - a) / d; return u > 0 && u < 1 ? s + g * Math.sin(Math.PI * u) ** .6 : s; }, 0);

const WV = { wR: { value: V3(9, 9, 9) }, wA: { value: V3(0, 0, 0) } };
// ---------------------------------------------------------------- shared helpers (from the Jan 1 episode)
const RIBS = ['FMA7857', 'FMA7882', 'FMA7909', 'FMA7957', 'FMA8066', 'FMA8175', 'FMA8229', 'FMA8283', 'FMA8364', 'FMA8445', 'FMA8531', 'FMA8533', 'FMA7987', 'FMA8012', 'FMA8039', 'FMA8148', 'FMA8093', 'FMA8202', 'FMA8256', 'FMA8310', 'FMA8391', 'FMA8472', 'FMA8532', 'FMA8534', 'FMA7486', 'FMA7487', 'FMA13322', 'FMA13323', 'FMA7875', 'FMA7886', 'FMA7913', 'FMA7976', 'FMA8070', 'FMA8194', 'FMA8248', 'BP28', 'FMA8005', 'FMA8031', 'FMA8058', 'FMA8167', 'FMA8112', 'FMA8221', 'FMA8275', 'BP24'];
const SPINE = ['FMA12519', 'FMA12520', 'FMA12521', 'FMA12522', 'FMA12523', 'FMA12524', 'FMA12525', 'FMA9165', 'FMA9187', 'FMA9209', 'FMA9248', 'FMA9922', 'FMA9945', 'FMA9968', 'FMA9991', 'FMA10014', 'FMA10037', 'FMA10059', 'FMA10081', 'FMA13072', 'FMA13073', 'FMA13074', 'FMA13075', 'FMA13076'];
const LUNG = ['FMA7333', 'FMA7383', 'FMA7337', 'FMA7370', 'FMA7371'];
const GREAT = ['FMA3736', 'FMA3768', 'FMA3784', 'FMA3932nsn', 'FMA3941', 'FMA4058', 'FMA4694', 'FMA3953'];
const CORTEX = ['FMA72653', 'FMA72654', 'FMA72655', 'FMA72656', 'FMA72661', 'FMA72662', 'FMA72665', 'FMA72666', 'FMA72667', 'FMA72668', 'FMA72669', 'FMA72670', 'FMA72685', 'FMA72686', 'FMA72687', 'FMA72688', 'FMA72717', 'FMA72718', 'FMA72800', 'FMA72801', 'FMA72804', 'FMA72805', 'FMA72975', 'FMA72976', 'FMA72977', 'FMA72978', 'BP51', 'FILL'];
const CEREB = ['FMA67944'], STEM = ['FMA61993nsn', 'FMA67943', 'FMA62004'];       // cerebellum; midbrain, pons, medulla
function merge(geos) {                                  // many static bones -> one mesh
  let nv = 0, ni = 0; geos.forEach(g => { nv += g.attributes.position.count; ni += g.index.count; });
  const p = new Float32Array(nv * 3), x = new Uint32Array(ni); let a = 0, b = 0;
  geos.forEach(g => { p.set(g.attributes.position.array, a * 3); const s = g.index.array; for (let i = 0; i < s.length; i++) x[b + i] = s[i] + a; a += g.attributes.position.count; b += s.length; });
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(p, 3)); g.setIndex(new THREE.BufferAttribute(x, 1)); g.computeVertexNormals(); return g;
}
const wet = (color, o = {}) => new THREE.MeshPhysicalMaterial({ color, roughness: o.rough ?? .42, metalness: 0, clearcoat: o.coat ?? .5, clearcoatRoughness: .3, side: THREE.DoubleSide, transparent: true, opacity: 1, emissive: o.em || '#000000', emissiveIntensity: o.ei ?? 0 });
const glow = (color, o = 1, extra = {}) => new THREE.MeshBasicMaterial({ color, transparent: true, opacity: o, depthTest: false, ...extra });
const dots = (n, r, m, seg = 10) => { const q = new THREE.InstancedMesh(new THREE.SphereGeometry(r, seg, Math.ceil(seg * .8)), m, n); q.frustumCulled = false; q.renderOrder = 7; return q; };
const setDot = (m, i, x, y, z, s) => { X.makeScale(s, s, s); X.setPosition(x, y, z); m.setMatrixAt(i, X); };
function waves(m) {
  m.onBeforeCompile = sh => { sh.uniforms.wR = WV.wR; sh.uniforms.wA = WV.wA; sh.vertexShader = 'varying vec3 vOP;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\nvOP = position;');
    sh.fragmentShader = 'uniform vec3 wR, wA; varying vec3 vOP;\n' + sh.fragmentShader.replace('#include <opaque_fragment>', '#include <opaque_fragment>\nvec3 dq = vec3(distance(vOP, vec3(0., 16.25, .8))) - wR; vec3 rg = clamp(wA * exp(-dq * dq / .034), 0., 1.); gl_FragColor.rgb = mix(gl_FragColor.rgb, vec3(0., .34, 1.), clamp(rg.x + rg.y, 0., 1.) * .92); gl_FragColor.rgb = mix(gl_FragColor.rgb, vec3(1., .52, .04), rg.z * .9);'); };
  m.customProgramCacheKey = () => 'brainwaves'; return m;
}
const shape = ph => { const f = ph - Math.floor(ph), u = f < .42 ? f / .42 : 1 - (f - .42) / .58; return .5 - .5 * Math.cos(Math.PI * u); };
const REST = 2.6;
function lungsTo(v) { const s = Math.cbrt((REST + v) / REST); R.lungs.g.scale.set(1 + (s - 1) * .36, 1 + (s - 1) * .5, 1 + (s - 1) * .5); R.ribs.g.scale.set(1 + (s - 1) * .36, 1, 1 + (s - 1) * .5); R.skin.m.material.uniforms.chest.value = v * .055; }
const beat = ph => { const f = ph - Math.floor(ph); return Math.exp(-Math.pow((f - .10) / .055, 2)) + .45 * Math.exp(-Math.pow((f - .30) / .07, 2)); };
const heartTo = ph => { const b = beat(ph); R.heart.g.scale.set(1 - .06 * b, 1 - .05 * b, 1 - .06 * b); };
const cam = (t, keys, up = 0) => { const c = K.camPath(t, keys); window.draw3(scene, c[0], c[1], c[2], up); };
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

// ---------------------------------------------------------------- the gut: every point knows how far along the way it lies
async function gut(name) {
  const b = await (await fetch('/atlas/' + name + '.bin')).arrayBuffer(), [n, m] = new Uint32Array(b, 0, 2), g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(b, 8, n * 3), 3)); g.setAttribute('aS', new THREE.BufferAttribute(new Float32Array(b, 8 + n * 12, n), 1));
  g.setAttribute('aC', new THREE.BufferAttribute(new Float32Array(b, 8 + n * 16, n * 3), 3)); g.setIndex(new THREE.BufferAttribute(new Uint32Array(b, 8 + n * 28, m), 1)); g.computeVertexNormals(); return g;
}
const U = { w: { value: -9 }, d: { value: 0 }, w2: { value: -9 }, d2: { value: 0 }, thin: { value: 0 }, wob: { value: 0 }, time: { value: 0 }, lit: { value: 1 }, shake: { value: 0 } };
// w, w2: where two rings of squeezing are (0..1 stomach, 1..1.4 duodenum, 1.4..4 the rest); d, d2: how hard; thin: an empty stomach is slacker
const SQ = `attribute float aS; attribute vec3 aC; uniform float w, d, w2, d2, thin, time, shake;
  float ring(float s, float c){ float k = s < 1. ? .085 : (s < 1.4 ? .05 : .11); return exp(-pow((s - c) / k, 2.)) * (s < 1. ? 1. - smoothstep(.76, .90, s) : smoothstep(1.03, 1.12, s)); }   // nothing moves at the joint, so the two stay together
  vec3 squeeze(vec3 p, vec3 n){ float g = clamp(d * ring(aS, w) + d2 * ring(aS, w2), 0., .93); vec3 q = mix(p, aC, aS < 1.4 ? max(g, thin * step(aS, 1.) * smoothstep(0., .25, aS)) : 0.);
    if (aS >= 1.4) q -= n * .04 * clamp(d * ring(aS, w) + d2 * ring(aS, w2), 0., 1.); q += n * shake * .03 * sin(time * 38. + p.x * 7. + p.y * 9.); return q; }`;
function gutMat(m) {                                     // a standard material that squeezes and lights up where the wave is
  m.onBeforeCompile = sh => { Object.assign(sh.uniforms, U); sh.vertexShader = SQ + '\nvarying float vG;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\ntransformed = squeeze(position, normal); vG = d * ring(aS, w) + d2 * ring(aS, w2);');
    sh.fragmentShader = 'uniform float lit; varying float vG;\n' + sh.fragmentShader.replace('#include <opaque_fragment>', '#include <opaque_fragment>\ngl_FragColor.rgb = mix(gl_FragColor.rgb, vec3(.10, .80, 1.) * (.20 + .42 * length(gl_FragColor.rgb)), clamp(vG, 0., 1.) * .88 * lit);'); };
  m.customProgramCacheKey = () => 'gut'; return m;
}
let env, scene, body, R = {}, line, food, horm, tube, stemAt;
const along = s => { let i = 0; while (i + 2 < line.length && s > line[i + 1][0]) i++; const a = line[i], b = line[i + 1], f = clamp((s - a[0]) / (b[0] - a[0])); return [1, 2, 3].map(k => lerp(a[k], b[k], f)); };
export async function ready() {
  const g = await B.load([...CORTEX, ...CEREB, ...STEM, ...LUNG, ...GREAT, ...RIBS, ...SPINE, 'FMA7274', 'FMA4720', 'PULM', 'SKIN', 'SHORTS', 'FMA13295', 'FMA7131', 'FMA7197', 'FMA14543nsn', 'FMA14542', 'FMA14544', 'FMA16586', 'FMA16587', 'FMA16202']);
  const [gs, gd, gi] = await Promise.all(['GUT_STOMACH', 'GUT_DUODENUM', 'GUT_SMALL'].map(gut)); line = await (await fetch('/atlas/GUT_LINE.json')).json();
  scene = new THREE.Scene(); B.lights(scene);
  env = new THREE.PMREMGenerator(window.renderer).fromScene(new RoomEnvironment(), .04).texture; scene.environment = env; scene.environmentIntensity = .42;
  body = new THREE.Group(); scene.add(body);
  const put = (name, geo, m, pivot) => { const me = new THREE.Mesh(geo, m); if (pivot) { const gr = new THREE.Group(); gr.position.copy(pivot); me.position.copy(pivot).negate(); gr.add(me); body.add(gr); R[name] = { m: me, g: gr }; } else { body.add(me); R[name] = { m: me, g: me }; } return me; };
  R.skin = { m: B.glass(g.SKIN, { a0: .06, a1: .90, pw: 2.1, uniforms: { time: U.time, shake: U.shake }, head: 'uniform float time, shake;', warp: 'q += normal * shake * .045 * sin(time * 40. + position.y * 6.) * exp(-pow((position.y - 10.2) / .9, 2.)) * smoothstep(.6, 1.6, position.z);' }) }; R.skin.g = R.skin.m; body.add(R.skin.m);
  put('shorts', g.SHORTS, B.mat('#1c4a9c', { side: THREE.DoubleSide, rough: .85 }));
  put('lungs', merge(LUNG.map(k => g[k])), wet('#e79f9f', { rough: .5 }), V3(0, 13.1, .85)); put('dia', g.FMA13295, wet('#d9745a', { rough: .5 })); put('heart', g.FMA7274, wet('#c8313f', { rough: .33, coat: .8 }), B.centre(g.FMA7274));
  put('great', merge(GREAT.map(k => g[k])), wet('#d83648', { rough: .35 })); put('svc', merge([g.FMA4720, g.PULM]), wet('#4f78c8', { rough: .4 })); put('liver', g.FMA7197, wet('#a3483f', { rough: .42, coat: .6 }));
  put('ribs', merge(RIBS.map(k => g[k])), B.mat('#efe6d2', { opacity: .42, rough: .7 }), V3(0, 13.2, .35)); R.ribs.m.material.depthWrite = true; R.ribs.m.renderOrder = 2;
  put('spine', merge([...SPINE, 'FMA16586', 'FMA16587', 'FMA16202'].map(k => g[k])), B.mat('#d9d3c4', { opacity: .5, rough: .8 })); R.spine.m.material.depthWrite = true;
  put('brain', merge(CORTEX.map(k => g[k])), waves(wet('#e3a49f', { rough: .55, coat: .35 }))); put('cereb', merge([...CEREB, ...STEM].map(k => g[k])), wet('#cf9a9c', { rough: .6, coat: .3 })); stemAt = B.centre(merge(STEM.slice(1).map(k => g[k])));
  put('eso', g.FMA7131, wet('#f0b9a6', { rough: .5 })); put('colon', merge([g.FMA14543nsn, g.FMA14542, g.FMA14544]), wet('#c98272', { rough: .5 }));
  put('duo', gd, gutMat(wet('#f0a58c', { rough: .42, coat: .6 }))); put('small', gi, gutMat(wet('#f2a391', { rough: .42, coat: .6 }))); put('stomS', gs, gutMat(wet('#f39a80', { rough: .38, coat: .8 })));
  const sm = B.glass(gs, { a0: .16, a1: .98, pw: 1.5, rim: '#ffe0bd', inner: '#ff9f78', uniforms: U, head: SQ, warp: 'q = squeeze(position, normal);' }); sm.renderOrder = 5; sm.frustumCulled = false; body.add(sm); R.stomach = { m: sm, g: sm }; for (const k of ['duo', 'small', 'stomS']) R[k].m.frustumCulled = false;
  const hot = new THREE.Mesh(gs, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, depthTest: false, side: THREE.DoubleSide, uniforms: U, vertexShader: SQ + 'varying float g; varying vec3 vN, vV; void main(){ vec4 mv = modelViewMatrix * vec4(squeeze(position, normal), 1.); g = d * ring(aS, w) + d2 * ring(aS, w2); vN = normalize(normalMatrix * normal); vV = normalize(-mv.xyz); gl_Position = projectionMatrix * mv; }', fragmentShader: 'uniform float lit; varying float g; varying vec3 vN, vV; void main(){ float f = pow(1. - abs(dot(normalize(vN), normalize(vV))), 1.3); gl_FragColor = vec4(.30, .88, 1., clamp(g, 0., 1.) * lit * (.16 + .55 * f)); }' })); hot.renderOrder = 6; hot.frustumCulled = false; body.add(hot);
  makeFood(gs); makeHormone(); makeMics(g.SKIN); makeTube();
}


// food in the stomach: a soft mash plus crumbs; `left` 0..1 is how much is still there
function makeFood(geo) {
  const m = new THREE.ShaderMaterial({ transparent: true, side: THREE.DoubleSide, uniforms: { ...U, level: { value: 11 }, a: { value: 1 } },
    vertexShader: SQ + `varying vec3 vP, vN, vV; void main(){ vec3 q = squeeze(position - normal * .035, normal); q = mix(q, aC, .06); vP = q; vec4 mv = modelViewMatrix * vec4(q, 1.); vN = normalize(normalMatrix * normal); vV = normalize(-mv.xyz); gl_Position = projectionMatrix * mv; }`,
    fragmentShader: `uniform float level, a, time; varying vec3 vP, vN, vV; void main(){ float s = level + .02 * sin(vP.x * 9. + time * 3.) + .012 * sin(vP.z * 15. - time * 2.6); if (vP.y > s) discard; vec3 col = vec3(.88, .52, .20), top = vec3(1., .80, .45), c = top; if (gl_FrontFacing) { float f = pow(1. - abs(dot(normalize(vN), normalize(vV))), 2.); c = mix(col, top, f * .5) * (.62 + .45 * smoothstep(10.6, s, vP.y)); c = mix(c, top, .8 * smoothstep(s - .04, s - .005, vP.y)); } gl_FragColor = vec4(c, a);
      #include <colorspace_fragment>
    }` });
  const mash = new THREE.Mesh(geo, m); mash.renderOrder = 3; mash.frustumCulled = false; body.add(mash); const n = 64, cg = new THREE.IcosahedronGeometry(.062, 0), crumbs = new THREE.InstancedMesh(cg, new THREE.MeshStandardMaterial({ color: '#ffffff', roughness: .6, depthTest: false }), n); crumbs.frustumCulled = false; crumbs.renderOrder = 4; body.add(crumbs);
  ['#ffcf5c', '#8fd46a', '#ff7a4a', '#ffe7b0'].forEach((c, j) => { for (let i = j; i < n; i += 4) crumbs.setColorAt(i, new THREE.Color(c)); }); const p = geo.attributes.position, S = geo.attributes.aS, c = geo.attributes.aC, home = []; let k = 0;   // resting places
  const N = geo.attributes.normal; while (home.length < n) { const i = Math.floor(rnd(k++ * 1.37 + 5) * p.count), s = S.getX(i); if (s < .50 || s > .84 || N.getY(i) > -.75) continue; const len = Math.hypot(...[0, 1, 2].map(j => p.array[i * 3 + j] - c.array[i * 3 + j])); if (len < .13) continue; const f = 1 - (.062 * (.5 + .5 * rnd(home.length + 31)) + .012) / len;   // lying on the floor: its own radius above the wall
    home.push([0, 1, 2].map(j => lerp(c.array[i * 3 + j], p.array[i * 3 + j], f)).concat(s, [0, 1, 2].map(j => c.array[i * 3 + j]))); }
  food = { mash, m, crumbs, n, home };
}
const smooth = (a, b, x) => { const u = clamp((x - a) / (b - a)); return u * u * (3 - 2 * u); };
// the surface for the share of the meal still there (volumes measured in the mesh)
const LEVEL = [[0, 10.69], [.012, 10.71], [.05, 10.76], [.10, 10.81], [.24, 10.92], [.50, 11.13], [.69, 11.26], [1, 11.46]], levelOf = v => { let i = 0; while (i + 2 < LEVEL.length && v > LEVEL[i + 1][0]) i++; const [a, x] = LEVEL[i], [b, y] = LEVEL[i + 1]; return lerp(x, y, clamp((v - a) / (b - a))); };
function foodTo(t, level, pos) {                         // pos(i) -> [x, y, z, size]
  food.mash.visible = level > 0; food.m.uniforms.level.value = level; food.crumbs.visible = !!pos; if (!pos) return;
  for (let i = 0; i < food.n; i++) { const [x, y, z, s] = pos(i), k = Math.max(s, .0001); Q.setFromEuler(EU.set(t * (1 + rnd(i)) + i, t * .8 + i * 2, 0)); X.compose(T3.set(x, y, z), Q, S3.set(k, k, k)); food.crumbs.setMatrixAt(i, X); } food.crumbs.instanceMatrix.needsUpdate = true;
}
// crumbs resting in the lower half of the stomach, stirred by the grinding
const rest = (t, left) => i => { const h = food.home[i], ring = (w, d) => d.value * Math.exp(-(((h[3] - w.value) / .085) ** 2)) * (1 - smooth(.76, .90, h[3])), g = Math.min(.93, ring(U.w, U.d) + ring(U.w2, U.d2)), k = 1 - .8 * g;   // squeezed towards the middle line together with the wall
  return [0, 1, 2].map(j => lerp(h[j], h[4 + j], g)).concat(rnd(i + 400) < left ? k * (.5 + .5 * rnd(i + 31)) : 0).map((v, j) => j < 3 ? v + (j === 1 ? 0 : .010 * k * Math.sin(t * (2 + j * .7) + i * (j + 1))) : v); };
// motilin: pink dots from the wall of the duodenum, through the blood, to the stomach
function makeHormone() { const n = 90; horm = { n, d: dots(n, .022, glow('#ff9ad8', 1)) }; horm.d.renderOrder = 9; body.add(horm.d); }
function hormTo(t, t0, a) {
  horm.d.visible = a > .02; if (!horm.d.visible) return;
  for (let i = 0; i < horm.n; i++) { const u = (t - t0) * .55 - rnd(i) * 1.1, v = u < 0 ? -1 : u % 1, p = along(1.06 + .26 * rnd(i + 10)), q = along(.45 + .5 * rnd(i + 20)), e = ease(clamp(v)), arc = Math.sin(Math.PI * e); setDot(horm.d, i, lerp(p[0], q[0], e) + .25 * arc * (rnd(i + 5) - .5), lerp(p[1], q[1], e) + .18 * arc * (rnd(i + 6) - .3), lerp(p[2], q[2], e) + .55 * arc, v < 0 ? .0001 : a * (.7 + .8 * rnd(i + 7)) * Math.min(1, v * 8, (1 - v) * 8)); } horm.d.instanceMatrix.needsUpdate = true;
}
// two small microphones taped to the belly
const MICS = [V3(.35, 10.95, 2.02), V3(-.50, 10.15, 2.02)];
function makeMics(skin) {
  const p = skin.attributes.position, G = new THREE.Group(); scene.add(G); R.mics = G;
  MICS.forEach(c => { let z = -9; for (let i = 0; i < p.count; i++) if (Math.hypot(p.getX(i) - c.x, p.getY(i) - c.y) < .16) z = Math.max(z, p.getZ(i)); c.z = z + .05;
    const g = new THREE.Group(), cap = new THREE.Mesh(new THREE.CylinderGeometry(.20, .23, .12, 40), new THREE.MeshStandardMaterial({ color: '#20242e', roughness: .35, metalness: .5 })), ringM = new THREE.Mesh(new THREE.TorusGeometry(.205, .025, 12, 48), new THREE.MeshStandardMaterial({ color: '#ffd54a', emissive: '#ffb800', emissiveIntensity: .5 })); cap.rotation.x = Math.PI / 2; ringM.position.z = .06; g.add(cap, ringM);
    for (const a of [.6, -.6]) { const tp = new THREE.Mesh(new THREE.BoxGeometry(.92, .15, .02), new THREE.MeshStandardMaterial({ color: '#f4f6fa', roughness: .8, transparent: true, opacity: .92 })); tp.rotation.z = a; tp.position.z = -.045; g.add(tp); } g.position.copy(c); g.scale.setScalar(.72); G.add(g); });
  G.visible = false;
}

// ---------------------------------------------------------------- a see-through piece of bowel (drawn): liquid, gas, a squeeze
const bubbleMat = () => new THREE.ShaderMaterial({ transparent: true, depthWrite: false, vertexShader: `varying vec3 vN, vV; void main(){ vec4 p = vec4(position, 1.); vec3 n = normal;
    #ifdef USE_INSTANCING
      p = instanceMatrix * p; n = mat3(instanceMatrix) * n;
    #endif
    vec4 mv = modelViewMatrix * p; vN = normalize(normalMatrix * n); vV = normalize(-mv.xyz); gl_Position = projectionMatrix * mv; }`,
  fragmentShader: `varying vec3 vN, vV; void main(){ vec3 n = normalize(vN); float f = pow(1. - abs(dot(n, normalize(vV))), 2.2), s = pow(max(0., dot(n, normalize(vec3(-.45, .62, .64)))), 60.), s2 = pow(max(0., dot(n, normalize(vec3(.5, -.55, .66)))), 18.) * .25; gl_FragColor = vec4(mix(vec3(.55, .85, 1.), vec3(1.), max(f * .8, s)), clamp(.16 + .85 * f + s + s2, 0., 1.)); }` });
const AXIS = new THREE.CatmullRomCurve3([V3(-5.2, .9, -.6), V3(-3.3, .35, 0), V3(-1.6, -.45, .25), V3(0, -.25, .3), V3(1.6, .45, .2), V3(3.3, .25, 0), V3(5.2, -.9, -.6)]), TR = .92;
function makeTube() {
  const sc = new THREE.Scene(); sc.environment = env; sc.environmentIntensity = .55; const k = new THREE.DirectionalLight('#fff0e0', 1.8); k.position.set(2, 6, 6); const b = new THREE.PointLight('#ff6a4a', 40, 0, 1.7); b.position.set(0, -3, -3.5); sc.add(k, b, new THREE.AmbientLight('#ffc0b0', .6));
  const mk = (rad, mat, order) => { const g = new THREE.TubeGeometry(AXIS, 260, rad, 56), m = new THREE.Mesh(g, mat); m.renderOrder = order; m.frustumCulled = false; sc.add(m); return { m, g, base: g.attributes.position.array.slice(), rad }; };
  const wall = mk(TR, new THREE.MeshPhysicalMaterial({ color: '#ff9f8e', transparent: true, opacity: .30, roughness: .22, clearcoat: 1, clearcoatRoughness: .2, side: THREE.DoubleSide, depthWrite: false, emissive: '#ff5a44', emissiveIntensity: .12 }), 5), liq = mk(TR * .93, new THREE.MeshPhysicalMaterial({ color: '#ffc56a', transparent: true, opacity: .42, roughness: .15, side: THREE.BackSide, emissive: '#d9822a', emissiveIntensity: .25 }), 1);
  const P = []; for (let i = 0; i <= 260; i++) P.push(AXIS.getPointAt(i / 260)); const n = 46, bub = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 30, 22), bubbleMat(), n); bub.frustumCulled = false; bub.renderOrder = 3; sc.add(bub);
  const big = [0, 1].map(() => { const q = new THREE.Mesh(new THREE.SphereGeometry(1, 48, 36), bub.material.clone()); q.renderOrder = 4; sc.add(q); return q; }); tube = { sc, wall, liq, P, n, bub, big };
}
function tubeTo(t, sq, depth) {                          // sq: where along the tube (0..1) the squeeze is
  if (window.LOG_ONLY) return; for (const o of [tube.wall, tube.liq]) { const p = o.g.attributes.position.array; for (let i = 0; i <= 260; i++) { const u = i / 260, c = tube.P[i], fold = 1 + .045 * Math.cos(u * 118) , k = fold * (1 - depth * Math.exp(-Math.pow((u - sq) / .055, 2)) + .10 * depth * Math.exp(-Math.pow((u - sq - .12) / .07, 2))); for (let j = 0; j <= 56; j++) { const q = (i * 57 + j) * 3; p[q] = c.x + (o.base[q] - c.x) * k; p[q + 1] = c.y + (o.base[q + 1] - c.y) * k; p[q + 2] = c.z + (o.base[q + 2] - c.z) * k; } } o.g.attributes.position.needsUpdate = true; o.g.computeVertexNormals(); }
}
// bubbles drift, and the squeeze drives them ahead of it; each one wobbles, the small ones faster
function bubblesTo(t, sq, hide) {
  for (let i = 0; i < tube.n; i++) { const r = .04 + .15 * Math.pow(rnd(i + 3), 2.2), home = .04 + .92 * rnd(i) + .012 * Math.sin(t * .9 + i), front = sq + .07 + .16 * rnd(i + 21), push = Math.max(0, front - home), slip = clamp((sq - home - .28) * 6), u = clamp(lerp(home + push, home, slip), .01, .99), p = AXIS.getPointAt(u), kk = 1 - .88 * Math.exp(-(((u - sq) / .06) ** 2)), q = Math.min(r, .55 * kk), ho = kk * .55 * (1 - r * 2.2), y = .18 + .55 * rnd(i + 50), w = .16 * (push > 0 && slip < 1 ? 1 : .3) * Math.sin(t * (30 - 70 * r) + i);
    const gone = hide * 1; X.compose(T3.set(p.x, p.y + y * ho, p.z + ho * (rnd(i + 70) - .5) * 1.3), Q.identity(), S3.set(q * (1 + w), q * (1 - w), q).multiplyScalar(Math.max(.0001, 1 - gone))); tube.bub.setMatrixAt(i, X); } tube.bub.instanceMatrix.needsUpdate = true;
}

// ---------------------------------------------------------------- the whole body
const BASE = { skin: 1, shorts: 1, lungs: .5, dia: .25, heart: .6, great: .25, svc: .25, liver: .28, ribs: .16, spine: .22, brain: 0, cereb: 0, eso: .7, colon: .30, duo: 1, small: 1, stomS: 0, stomach: 1 };
function show(t, o = {}) {
  body.visible = true; R.mics.visible = false; horm.d.visible = false; foodTo(t, 0, null); U.time.value = t; U.w.value = U.w2.value = -9; U.d.value = U.d2.value = U.thin.value = 0; U.shake.value = o.shake ?? rumble(t); U.lit.value = 1; WV.wA.value.set(0, 0, 0);
  for (const k in BASE) { const a = o[k] ?? BASE[k], q = R[k]; q.g.visible = a > .02; if (k === 'skin' || k === 'stomach') { q.m.material.uniforms.fade.value = a; continue; } const top = k === 'ribs' || k === 'spine' ? .5 : 1; q.m.material.transparent = a * top < .995; q.m.material.opacity = a * top; q.m.material.depthWrite = a > .5; }
  lungsTo(.35 + .35 * shape(t * .24)); heartTo(t * 1.15);
}
// the cleaning wave, sped up: every turn starts in the stomach and runs down; `u` counts turns
function wave(u, hard = 1) { const f = s => { const v = s - Math.floor(s); return v < .42 ? lerp(.35, 1.02, v / .42) : v < .55 ? lerp(1.02, 1.42, (v - .42) / .13) : lerp(1.42, 4.1, (v - .55) / .45); }, dep = s => s < .55 ? .42 * ramp(s, .35, .5) : s < 1.0 ? lerp(.42, .86, (s - .55) / .45) : .8; if (u < 0) return; const a = f(u); U.w.value = a; U.d.value = hard * dep(a); }

// ---------------------------------------------------------------- 2D furniture
const CX = 495, BX0 = 92, BX1 = 898, HX = h => lerp(BX0, BX1, clamp(h / 8));
// the clock: hours since the last bite, 0 to 8. Orange: food is being ground and emptied. Blue pulses: the cleaning waves.
function clock(t, h, o = {}) {
  const a = o.a ?? 1, y = 214, c = K.ctx; if (a < .02) return; K.box(40, 104, 910, 176, 30, 'rgba(6,12,32,.84)', 'rgba(160,215,255,.30)', 2.5, a); K.text('HOURS SINCE YOUR LAST BITE', CX, 142, 33, '#dcebfa', { a, g: 'ck' });
  K.box(BX0, y - 15, BX1 - BX0, 30, 15, 'rgba(255,255,255,.14)', null, 0, a); K.box(BX0, y - 15, HX(4) - BX0, 30, 15, 'rgba(255,150,60,.55)', null, 0, a); [4, 6, 8].forEach((k, i) => { const on = (o.pulse ?? -1) === k ? .5 + .5 * Math.sin(t * 9) : .25; c.save(); c.globalAlpha = a; c.shadowColor = CY; c.shadowBlur = 30 * on; c.fillStyle = CY; c.beginPath(); c.arc(HX(k), y, 17 + 6 * on, 0, 7); c.fill(); c.restore(); });
  [0, 2, 4, 6, 8].forEach(k => K.text(k, HX(k), 258, 30, k >= 4 ? CY : ORANGE, { a, g: 'ckn' }));
  if (h === null) return; const x = HX(h), yy = y; c.save(); c.globalAlpha = a; c.shadowColor = 'rgba(0,0,0,.6)'; c.shadowBlur = 14; c.fillStyle = '#ffffff'; c.beginPath(); c.arc(x, yy, 25, 0, 7); c.fill(); c.shadowBlur = 0; c.fillStyle = C.gold; c.beginPath(); c.arc(x, yy, 18, 0, 7); c.fill(); c.restore(); if (o.you) K.text('?', x, yy + 2, 30, C.dark, { a, g: 'you' });
}
// rings of sound from a point on the picture
function rings(x, y, t, t0, n = 3, r1 = 380, col = '255,213,74', gap = .22, life = .8) { const c = K.ctx; if (K.LOG.on) return; for (let i = 0; i < n; i++) { const u = (t - t0 - i * gap) / life; if (u <= 0 || u >= 1) continue; c.save(); c.globalAlpha = .85 * (1 - u); c.strokeStyle = `rgb(${col})`; c.lineWidth = 11 * (1 - u) + 2; c.beginPath(); c.arc(x, y, 50 + r1 * u, 0, 7); c.stroke(); c.restore(); } }
const ill = (s, a) => tagIllus(s, a, 1290);

// ---------------------------------------------------------------- the scenes
const HOME = [[1.5, 11.4, 11.0], [0, 10.60, .8], 35], BELLY = [[.7, 11.0, 8.4], [.06, 10.55, 1.0], 35];
function s0(t) {
  const cl = at(0, "it's") - .08; night(t); show(t); if (t > cl) wave((t - cl) / 1.9, .9); cam(t, [[0, ...HOME], [CUT[1], ...BELLY]]); vignette(); const p = window.proj(.25, 10.9, 1.9); rings(p[0], p[1], t, .12, 5, 430, '255,213,74', .26, .9);
  const a = 1 - mix(t, cl - .05, cl + .08), b = mix(t, cl, cl + .15); K.text('YOUR STOMACH', CX, 172, 92, '#ffffff', { a, st: 18, g: 'ttl' }); const s = rumble(t) * 9; K.text('GROWLS...', CX + s * Math.sin(t * 61), 296 + s * Math.sin(t * 47), 138, C.gold, { a, st: 24, g: 'ttl' });
  K.text("IT'S CLEANING", CX, 176, 104, '#ffffff', { a: b, st: 20, g: 'ttl2' }); K.text('ITSELF', CX, 300, 138, CY, { a: b, st: 24, g: 'ttl2', k: .9 + .1 * K.pop(ramp(t, cl, cl + .3)) });
}
function s1(t) {
  const cs = CUT[1], tm = at(1, 'timer') - .2, yo = at(1, 'right') - .1; night(t); show(t); wave((t - cs + 1.3) / 1.9, .9); cam(t, [[cs, ...BELLY], [CUT[2], [-.9, 11.1, 9.2], [.05, 10.6, 1.0], 35]]); vignette();
  const sweep = t < yo ? 0 : 4 + 3.7 * Math.sin((t - yo) * 2.1 - 1.2); clock(t, t < yo ? null : sweep, { a: mix(t, tm, tm + .3), you: 1 }); { const a = 1 - mix(t, cs, tm); K.text("IT'S CLEANING", CX, 176, 104, '#ffffff', { a, st: 20, g: 'ttl2' }); K.text('ITSELF', CX, 300, 138, CY, { a, st: 24, g: 'ttl2' }); }
  head('WHERE ARE YOU?', mix(t, yo, yo + .2), 368, 88, C.gold);
}
const H2 = [[0, 0], [.18, 0], [1, 4]], LEFT = [[0, 1], [1, .69], [2, .24], [4, .012]], leftAt = h => { let i = 0; while (i + 2 < LEFT.length && h > LEFT[i + 1][0]) i++; const [a, x] = LEFT[i], [b, y] = LEFT[i + 1]; return lerp(x, y, clamp((h - a) / (b - a))); };
const bite0 = at(2, 'for') - .1, hour2 = t => 3.95 * ease(ramp(t, bite0, L[2].end + .05));
function s2(t) {
  const cs = CUT[2], bi = at(2, 'bite') - .1, h = hour2(t), left = leftAt(h), lev = lerp(10.55, levelOf(left), ease(ramp(t, bi + .25, bi + .95))); night(t); show(t, { shake: 0, colon: .18, small: .55, liver: .12, lungs: .2, heart: .2, ribs: .06 }); const gr = ramp(t, at(2, 'grinds') - .5, at(2, 'grinds'));
  U.w.value = .45 + .53 * ((t * .62) % 1); U.d.value = .30 + .12 * gr; U.w2.value = .45 + .53 * ((t * .62 + .5) % 1); U.d2.value = .30 + .12 * gr; U.lit.value = 0;
  const e = ramp(t, bi - .25, bi + .65), ESO = new THREE.CatmullRomCurve3([V3(0, 13.6, .87), V3(.005, 12.8, .69), V3(.01, 12.0, .87), V3(.05, 11.8, .99), V3(.16, 11.55, 1.15)]), eso = i => { const u = clamp(e * 1.6 - .6 * rnd(i)), q = ESO.getPointAt(u); return [q.x, q.y, q.z, u > 0 && u < 1 ? .7 : 0]; }, rs = rest(t, .40), grow = ramp(t, bi + .7, bi + 1); foodTo(t, t < bi + .25 ? 0 : lev, i => { if (t < bi + .68 && i % 2) return eso(i); const q = rs(i); q[3] *= grow; return q; }); food.m.uniforms.a.value = 1;
  cam(t, [[cs, [.6, 12.0, 8.6], [.15, 11.5, 1.1], 35], [bite0, [.9, 11.5, 6.4], [.24, 11.10, 1.2], 35], [CUT[3], [-.2, 11.35, 5.9], [.22, 11.05, 1.2], 35]]); vignette(); clock(t, h);
  head('CLEANING: OFF', win(t, cs, bite0, .15, .15), 372, 84, '#ff8a6a'); const a = win(t, bite0, CUT[3], .2, .01); K.text('FOOD LEFT IN THE STOMACH', CX, 334, 42, '#ffffff', { a, st: 9, g: 'lf' });
  [[1, '69%'], [2, '24%'], [4, '1%']].forEach(([hr, v], i) => { const on = ramp(h, hr - .25, hr - .02), x = 65 + i * 290; K.box(x, 376, 276, 122, 24, 'rgba(8,14,36,.88)', on > .5 ? ORANGE : 'rgba(255,255,255,.28)', on > .5 ? 5 : 2, a); K.text('HOUR ' + hr, x + 138, 404, 30, '#dcebfa', { a, f: 'in', wt: 800, g: 'hr' + i }); K.text(v, x + 138, 456, 64, on > .5 ? ORANGE : '#8fa0bd', { a, g: 'pc' + i }); });
  const q = window.proj(.62, 11.3, 1.5); K.label('STOMACH', 660, 640, 44, '#ffd9a0', q[0], q[1], { a: win(t, cs + .3, CUT[3], .2, .01), g: 'lab1' }); ill('FOOD IS DRAWN. TYPICAL LIGHT MEAL', win(t, cs, CUT[3], .2, .01));
}
function s3(t) {
  const cs = CUT[3], mo = at(3, 'hormone') - .1, ca = at(3, 'calls') - .1; night(t); show(t, { shake: 0, colon: .12, small: .5, liver: .10, lungs: .2, heart: .2, ribs: .05 }); foodTo(t, levelOf(.012), rest(t, .40)); hormTo(t, mo, mix(t, mo, mo + .3)); if (t > ca) { U.w.value = lerp(.30, .55, ramp(t, ca, CUT[4])); U.d.value = .5 * ramp(t, ca, CUT[4]); }
  cam(t, [[cs, [-.2, 11.35, 5.9], [.22, 11.05, 1.2], 35], [mo + .4, [-.5, 11.1, 5.2], [.10, 10.95, 1.3], 35], [CUT[4], [.2, 11.2, 5.4], [.16, 11.0, 1.3], 35]]); vignette(); clock(t, 4, { pulse: 4 });
  head('NEARLY EMPTY', win(t, at(3, 'nearly') - .1, mo + .1, .15, .15), 372, 88, ORANGE); head('MOTILIN', mix(t, at(3, 'motilin') - .15, at(3, 'motilin') + .05), 372, 108, PINK);
  const p = window.proj(...along(1.2)); K.label('FIRST PART OF THE BOWEL', 60, 1180, 36, PINK, p[0], p[1], { a: win(t, mo - .25, CUT[4], .2, .01), max: 300, g: 'lab1' }); ill('FOOD AND PINK HORMONE DOTS ARE DRAWN', win(t, cs, CUT[4], .15, .01));
}
// three squeezes; every one carries a third of the crumbs out through the outlet into the duodenum
const SQ0 = at(4, 'clenches') - .15, PER = (CUT[5] - SQ0) / 3;
function s4(t) {
  const cs = CUT[4], u = (t - SQ0) / PER, k = Math.max(0, Math.floor(u)), f = clamp(u - k), pos = s => lerp(.42, 1.03, ease(clamp(s / .80))); night(t); show(t, { shake: 0, colon: .10, small: .5, liver: .08, lungs: .15, heart: .15, ribs: .04, duo: .55 });
  if (u >= 0) { U.w.value = pos(f); U.d.value = lerp(.22, .92, ramp(pos(f), .48, .82)) * Math.min(ramp(f, 0, .18), 1 - ramp(f, .86, 1)); } else { U.w.value = .55; U.d.value = .5 * (1 - ramp(t, cs, SQ0)); }
  const rs = rest(t, .40); foodTo(t, lerp(levelOf(.012), 10.50, ramp(t, SQ0 + .4, SQ0 + 2 * PER)), i => { const g = i % 3, [x, y, z, s] = rs(i), me = (t - SQ0) / PER - g; if (me < 0) return [x, y, z, s]; const at0 = food.home[i][3], w = pos(clamp(me)) + .05 + .07 * rnd(i + 5); if (me < .84 && w < at0) return [x, y, z, s]; const q = me < .84 ? w : 1.1 + (me - .84) * .30 + .07 * rnd(i + 5); if (q > 1.38) return [0, 0, 0, 0]; const c = along(q), r = q < .8 ? .05 : .02, sl = me < .84 ? ease(clamp((w - at0) / .08)) : 1; const z4 = [c[0] + r * (rnd(i + 90) - .5), c[1] + r * (rnd(i + 200) - .5), c[2] + r * (rnd(i + 300) - .5), s * lerp(1, q > .82 ? .55 : .9, sl)]; return z4.map((v, j) => j < 3 ? lerp([x, y, z][j], v, sl) : v); });
  cam(t, [[cs, [.2, 11.2, 5.4], [.16, 11.0, 1.3], 35], [SQ0 + .5, [.1, 11.0, 4.9], [.14, 10.98, 1.3], 35], [CUT[5], [-.5, 10.9, 4.9], [.06, 10.92, 1.3], 35]]); vignette(); clock(t, 4, { pulse: 4 });
  const a = mix(t, at(4, 'about') - .1, at(4, 'about') + .1); head('CLEANING WAVE', win(t, cs, at(4, 'about') - .05, .01, .1), 372, 90, CY); head('3 TIMES A MINUTE', a, 372, 80, CY);
  const p = window.proj(...along(1.0)); K.label('THE WAY OUT', 60, 1160, 42, CY, p[0], p[1], { a: win(t, at(4, 'shoves') - .2, CUT[5], .15, .01), g: 'lab1' }); ill('ILLUSTRATION, SPED UP', win(t, cs, CUT[5], .15, .01));
}
function s5(t) {
  const cs = CUT[5], u = ramp(t, cs, CUT[6] - .1); night(t); show(t, { shake: .25 * Math.sin(Math.PI * u), colon: .12, small: 1, liver: .08, lungs: .15, heart: .15, ribs: .04, skin: .8, shorts: .3 }); U.w.value = u < .22 ? lerp(.95, 1.42, u / .22) : lerp(1.42, 4.05, (u - .22) / .78); U.d.value = .95 - .35 * (1 - ramp(u, .18, .30));
  cam(t, [[cs, [-.5, 10.9, 4.9], [.06, 10.92, 1.3], 35], [cs + .9, [.3, 10.5, 7.2], [.04, 10.35, 1.1], 35], [CUT[6], [1.1, 10.2, 7.2], [.04, 10.15, 1.1], 35]]); vignette(); clock(t, 4, { pulse: 4 }); head('ROLLING DOWN', win(t, cs, CUT[6], .1, .01), 372, 90, CY);
  const p = window.proj(.75, 10.0, 1.6); K.label('SMALL INTESTINE', 620, 600, 42, '#ffc9b8', p[0], p[1], { a: win(t, at(5, 'down') - .1, CUT[6], .2, .01), g: 'lab1' }); ill('SPED UP, PATH SIMPLIFIED', win(t, cs, CUT[6], .15, .01));
}
const TB = t => { sky('#3d1020', '#6b2430', '#14050c', .45); halo(540, 860, 820, 'rgba(255,140,90,.30)'); specks(t, '255,205,185', .6, 30, 12); };
const sq6 = t => lerp(.26, .64, ramp(t, CUT[6], CUT[7]));
function s6(t) {
  const cs = CUT[6], ga = at(6, 'gas') - .06, wo = at(6, 'wobble') - .1, ri = at(6, 'ring') - .05; TB(t); tubeTo(t, sq6(t), .80); bubblesTo(t, sq6(t), 0); tube.big.forEach(q => q.visible = false);
  const c = K.camPath(t, [[cs, [.6, 1.2, 9.4], [0, 0, 0], 35], [ga + .4, [.2, .6, 7.4], [-.2, 0, 0], 35], [CUT[7], [1.05, .4, 7.2], [.95, .10, 0], 35]]); window.draw3(tube.sc, c[0], c[1], c[2], .02); vignette(); clock(t, 4, { pulse: 4 });
  const p = window.proj(...AXIS.getPointAt(clamp(sq6(t) + .10, 0, 1)).toArray()); for (let k = 0; k < 3; k++) rings(p[0], p[1] - 30, t, ri + k * .5, 2, 260, '255,236,170', .2, .7);
  head('WHY THE NOISE?', win(t, cs, ga, .05, .05), 372, 90); K.text('GAS', CX, 400, 190, C.gold, { a: win(t, ga, at(6, 'bubbles') - .1, .08, .15), st: 30, k: .85 + .15 * K.pop(ramp(t, ga, ga + .3)), g: 'gas' }); head('BUBBLES WOBBLE', win(t, at(6, 'bubbles') - .05, ri, .1, .1), 372, 84, ICE); head('...AND RING', win(t, ri, CUT[7], .1, .01), 372, 96, C.gold);
  const s = window.proj(...AXIS.getPointAt(clamp(sq6(t), 0, 1)).toArray()); K.label('SQUEEZE', 80, 1130, 42, CY, clamp(s[0], 60, 900), s[1] + 30, { a: win(t, at(6, 'pushed') + .35, CUT[7], .2, .01), g: 'lab1' }); ill('ILLUSTRATION: INSIDE THE BOWEL', win(t, cs, CUT[7], .15, .01));
}
function s7(t) {
  const cs = CUT[7], bg = at(7, 'big') - .08; TB(t); tubeTo(t, 1.3, .0); bubblesTo(t, -1, 1); const T = [[at(7, 'high') - .05, PING[0]], [at(7, 'low') - .05, PING[1]]], f = [26, 9], r0 = [.15, .56], where = [V3(-.88, -.10, .45), V3(.42, .0, .40)];
  tube.big.forEach((q, i) => { let w = .03 * Math.sin(t * f[i]); T[i].forEach(h => { const u = t - h; if (u > 0) w += .22 * Math.exp(-u * 3.2) * Math.sin(u * f[i] * 1.6); }); const k = r0[i] * (.85 + .15 * K.pop(ramp(t, cs, cs + .3))); q.visible = true; q.position.copy(where[i]); q.position.y += .03 * Math.sin(t * 1.7 + i); q.scale.set(k * (1 + w), k * (1 - w), k); });
  const c = K.camPath(t, [[cs, [.1, .3, 7.6], [-.12, .1, 0], 35], [CUT[8], [-.1, .2, 7.0], [-.14, .1, 0], 35]]); window.draw3(tube.sc, c[0], c[1], c[2], .0); vignette(); clock(t, 4, { pulse: 4 });
  where.forEach((v, i) => { const p = window.proj(...v.toArray()); T[i].forEach(h => rings(p[0], p[1], t, h, i ? 3 : 5, i ? 330 : 210, i ? '255,170,90' : '170,240,255', i ? .22 : .09, i ? .75 : .45)); });
  K.label('SMALL: HIGH', 60, 470, 54, CY, ...window.proj(-.88, .02, .5), { a: win(t, cs, CUT[8], .15, .01), g: 'lab1' }); K.label('BIG: LOW', 580, 1180, 54, ORANGE, ...window.proj(.50, -.34, .5), { a: win(t, bg, CUT[8], .15, .01), g: 'lab2' }); ill('ILLUSTRATION', win(t, cs, CUT[8], .15, .01));
}
function s8(t) {
  const cs = CUT[8], du = at(8, 'during') - .1, tw = at(8, 'twice') - .1, loud = mix(t, du, du + .5); night(t); show(t, { shake: .5 * loud, colon: .2, liver: .15, ribs: .08 }); if (t > du) wave((t - du) / 2.0 + .1); R.mics.visible = true;
  cam(t, [[cs, [2.2, 11.0, 8.2], [0, 10.05, 1.1], 35], [CUT[9], [.9, 10.8, 8.6], [0, 10.05, 1.1], 35]]); vignette(); clock(t, lerp(5, 6, ramp(t, du - .5, du)), { a: 1, pulse: t > du ? 6 : -1 }); if (t > du) MICS.forEach((m, i) => { const p = window.proj(m.x, m.y, m.z); for (let k = 0; k < 5; k++) rings(p[0], p[1], t, du + .2 + k * .6 + i * .3, 1, 170, '255,213,74', 0, .8); });
  head('FASTING VOLUNTEERS', win(t, at(8, 'microphones') - .2, du, .15, .1), 360, 66); const a = mix(t, tw, tw + .15); K.text('ABOUT 2x', CX, 372, 116, C.gold, { a, st: 20, k: .88 + .12 * K.pop(ramp(t, tw, tw + .3)), g: 'two' }); K.text('THE SOUND', CX, 462, 60, '#ffffff', { a, st: 12, g: 'two' });
  const b = mix(t, cs + .3, cs + .5), c = K.ctx, y = 1180, x0 = 70, x1 = 920; K.box(40, 1076, 910, 186, 24, 'rgba(6,14,34,.84)', 'rgba(160,215,255,.28)', 2.5, b); K.text('QUIET PHASE', 66, 1104, 28, '#bcd3ea', { a: b, al: 'l', f: 'in', wt: 700, g: 'tr' }); K.text('CLEANING WAVE', 924, 1104, 28, CY, { a: b * loud, al: 'r', f: 'in', wt: 700, g: 'tr' });
  if (b > .01 && !K.LOG.on) { c.save(); c.globalAlpha = b; for (let i = 0; i < 95; i++) { const x = x0 + (x1 - x0) * i / 94, tt = t - 3.6 * (1 - i / 94), q = tt > du + .2 ? 2 : 1, j = Math.floor(tt * 26), v = (.45 + .55 * rnd(j)) * (.6 + .4 * rnd(Math.floor(tt * 5) + 9)) * 25 * q; c.fillStyle = q > 1 ? CY : '#8aa4c8'; c.fillRect(x - 3, y + 10 - v, 6, v * 2); } c.restore(); }
  const p = window.proj(MICS[0].x, MICS[0].y, MICS[0].z); K.label('MICROPHONES', 70, 560, 42, C.gold, p[0], p[1], { a: win(t, at(8, 'microphones') - .1, du + .4, .15, .15), g: 'lab1' }); ill('DRAWN SOUND. HEIGHTS: AVERAGE RATIO', b * loud);
}
// hunger scores drawn to scale: 27.4 in the quiet phase, 62.5 during the stomach's wave
function gauge(t, v, a, hot) { const x = 800, y0 = 1230, hh = 640, c = K.ctx, yy = y0 - hh * v / 100; K.box(x - 50, y0 - hh, 100, hh, 50, 'rgba(6,12,32,.80)', 'rgba(255,255,255,.55)', 4, a); K.box(x - 38, yy, 76, y0 - 12 - yy, 38, hot ? '#ff7a3c' : '#5aa9ff', null, 0, a); K.text('HUNGER', x, y0 - hh - 88, 42, '#ffffff', { a, st: 9, g: 'gg' }); return yy; }
function s9(t) {
  const cs = CUT[9], wv = at(9, 'that') - .1, st = at(9, 'in') - .05, dbl = at(9, 'more') - .1; night(t); show(t, { shake: 0, brain: 1, cereb: 1, colon: .2, lungs: .35, ribs: .08, liver: .15, heart: .4, eso: .4 }); if (t > wv) { const f = ((t - wv) / 1.5) % 1; U.w.value = lerp(.4, 1.03, ease(f)); U.d.value = lerp(.22, .88, ramp(U.w.value, .48, .82)) * Math.min(ramp(f, 0, .2), 1 - ramp(f, .85, 1)); }
  const r = (t - wv) % 1.5; WV.wR.value.set(Math.max(0, r - .5) * 1.7, 9, 9); WV.wA.value.set(t > wv && r > .5 ? 1.2 * Math.exp(-(r - .5) * 1.6) : 0, 0, 0);
  cam(t, [[cs, [.9, 10.8, 8.6], [0, 10.05, 1.1], 35], [wv + .4, [3.6, 13.6, 16.6], [.50, 12.95, .9], 35], [CUT[10], [2.4, 13.4, 16.2], [.50, 12.95, .9], 35]]); vignette(); clock(t, 6, { pulse: 6, a: 1 - mix(t, wv, wv + .25) });
  const c = K.ctx; if (t > wv && !K.LOG.on) { const P = [[.35, 11.2, 1.5], [.10, 12.0, 1.0], [.10, 13.4, .7], [.06, 14.5, .6], [0, 15.2, .8]].map(p => window.proj(...p)); c.save(); c.globalAlpha = mix(t, wv, wv + .4); c.strokeStyle = C.gold; c.lineWidth = 9; c.lineJoin = 'round'; c.setLineDash([22, 16]); c.lineDashOffset = -t * 120; c.shadowColor = C.gold; c.shadowBlur = 18; c.beginPath(); P.forEach((p, i) => i ? c.lineTo(...p) : c.moveTo(...p)); c.stroke(); c.restore(); }
  head('THE STRANGE PART', win(t, cs, wv, .05, .1), 372, 80); head('IT CAN MAKE YOU HUNGRY', win(t, wv + .2, st + .1, .1, .1), 196, 58, ORANGE); const u = mix(t, dbl, dbl + .6), a = mix(t, st, st + .2); ill('ILLUSTRATION', win(t, wv + .2, st, .1, .1)); head('HUNGER, MEASURED', win(t, st + .1, dbl, .1, .1), 196, 72); head('MORE THAN DOUBLED', mix(t, dbl, dbl + .15), 196, 70, ORANGE); scores(t, lerp(27.4, 62.5, u), u, a);
}
function scores(t, v, u, a, seen = u) {             // both measured levels stay beside the gauge once they have been named
  gauge(t, v, a, u > .5); const Y = k => 1230 - 640 * k / 100, c = K.ctx, mark = (k, s, col, b) => { if (b < .02) return; c.save(); c.globalAlpha = b; c.fillStyle = col; c.fillRect(728, Y(k) - 3, 144, 6); c.restore(); K.text(String(k), 716, Y(k) - 16, 50, col, { a: b, st: 11, al: 'r', g: 'v' + k }); K.text(s, 716, Y(k) + 24, 28, '#ffffff', { a: b, st: 7, al: 'r', f: 'in', wt: 800, g: 's' + k }); };
  mark(27.4, 'QUIET PHASE', '#9fd0ff', a); mark(62.5, 'CLEANING WAVE', ORANGE, a * mix(seen, .5, 1)); tagIllus('AVERAGE SCORES, FASTING VOLUNTEERS', a, 1310); }
function s10(t) {
  const cs = CUT[10], fa = at(10, 'ease') - .25, u = 1 - mix(t, fa, fa + .8); night(t); show(t, { shake: 0, brain: 1, cereb: 1, colon: .2, lungs: .35, ribs: .08, liver: .15, heart: .4, eso: .4 }); const q = ramp(t, cs, cs + 1.5); if (q < 1) { U.w.value = lerp(1.2, 4.1, q); U.d.value = .9 * (1 - ramp(q, .8, 1)); }
  cam(t, [[cs, [2.4, 13.4, 16.2], [.50, 12.95, .9], 35], [CUT[11], [1.4, 13.3, 16.4], [.46, 12.9, .9], 35]]); vignette(); head('THE WAVE PASSES', win(t, cs, fa, .1, .1), 196, 84, CY); head('HUNGER CAN EASE', win(t, fa, CUT[11], .1, .01), 196, 84, C.gold); scores(t, lerp(27.4, 62.5, u), u, 1, 1);
}
function s11(t) {
  const cs = CUT[11], ag = at(11, 'starts') - .1, h = 6.4 + 1.6 * ease(ramp(t, cs, ag)); night(t); show(t, { shake: .3 * ramp(t, ag, ag + .3) }); if (t > ag) wave((t - ag) / 1.5 + .05); cam(t, [[cs, [1.4, 12.2, 11.4], [.2, 11.2, .9], 35], [CUT[12], [.6, 10.9, 8.8], [.02, 10.3, 1.0], 35]]); vignette(); clock(t, h, { pulse: t > ag ? 8 : -1 }); head('ABOUT 2 HOURS LATER', win(t, cs, ag, .05, .1), 372, 66); head('AGAIN!', win(t, ag, CUT[12], .08, .01), 380, 130, CY);
}
function s12(t) {
  const cs = CUT[12], fo = at(12, "that's") - .1; night(t); show(t, { colon: .18, small: .5, duo: .5, liver: .12, ribs: .06 }); U.lit.value = 0; U.w.value = .45 + .53 * ((t * .6) % 1); U.d.value = .34; U.w2.value = 1.4 + 2.6 * ((t * .35) % 1); U.d2.value = .4;
  foodTo(t, 11.34, rest(t, .9)); cam(t, [[cs, [-.7, 11.3, 8.2], [.1, 10.75, 1.1], 35], [CUT[13], [.9, 11.2, 7.6], [.12, 10.75, 1.1], 35]]); vignette(); clock(t, .4); const p = window.proj(.25, 10.7, 1.9); rings(p[0], p[1], t, cs, 4, 380, '255,176,96', .28, .9);
  head('GROWL AFTER LUNCH?', win(t, cs, fo, .05, .1), 372, 68); head('FOOD ON THE MOVE', win(t, fo, CUT[13], .1, .01), 372, 78, ORANGE); K.text('CLEANING: OFF', CX, 456, 54, '#ffffff', { a: mix(t, at(12, 'not') - .15, at(12, 'not') + .05), st: 11, g: 'off' }); ill('ILLUSTRATION: FOOD IS DRAWN', win(t, cs, CUT[13], .15, .01));
}
function s13(t) {                                     // the question, then follow; ends on the first picture, with the first growl coming
  const cs = CUT[13], co = at(13, 'comment') - .1, fo = CUT[14]; night(t); show(t, {}); cam(t, [[cs, [.9, 11.2, 8.4], [.1, 10.6, 1.0], 35], [TOTAL - .2, ...HOME], [TOTAL + 1, ...HOME]]); vignette(); const p = window.proj(.25, 10.9, 1.9); rings(p[0], p[1], t, GROWL[2][0], 5, 430, '255,213,74', .26, .9);
  const end = mix(t, TOTAL - .35, TOTAL - .1); clock(t, 4 + 3.8 * Math.sin((t - cs) * 1.9 - 1.3), { you: 1, a: 1 - end }); head('WHERE ARE YOU?', win(t, cs, TOTAL - .1, .15, .25), 368, 88, C.gold);
  const z = win(t, cs + .05, fo, .15, .15); K.box(60, 520, 400, 128, 26, 'rgba(8,16,40,.90)', ORANGE, 4, z); K.text('UNDER 4 H', 260, 560, 46, ORANGE, { a: z, g: 'za' }); K.text('DIGESTING', 260, 612, 40, '#ffffff', { a: z, g: 'za' }); K.box(490, 520, 440, 128, 26, 'rgba(8,16,40,.90)', CY, 4, z); K.text('OVER 4 H', 710, 560, 46, CY, { a: z, g: 'zb' }); K.text('CLEANING WAVES', 710, 612, 40, '#ffffff', { a: z, g: 'zb' }); K.box(60, 664, 870, 64, 24, 'rgba(8,16,40,.90)', null, 0, z); K.text('AFTER A LIGHT MEAL. BIG MEALS TAKE LONGER', 495, 697, 34, '#ffffff', { a: z, f: 'in', wt: 800, g: 'zn' });
  const k = mix(t, cs + .2, cs + .4) * (1 - mix(t, fo - .15, fo)); K.box(95, 1148, 800, 118, 59, C.gold, null, 0, k); K.text('COMMENT: UNDER OR OVER', 495, 1209, 48, C.dark, { a: k, g: 'com' }); const f = mix(t, fo, fo + .2); K.box(155, 1150, 680, 116, 58, C.gold, null, 0, f); K.text('FOLLOW BODYSCOPE', 495, 1210, 52, C.dark, { a: f, g: 'fol' });
}
const SC = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s13];
export function frame(t) {
  const c = K.ctx, e = rumble(t); c.save(); if (e > .01 && !K.LOG.on) c.translate(3.5 * e * Math.sin(t * 73), 3.5 * e * Math.sin(t * 59));
  SC[sceneOf(t)](t); caption(t); K.text('BODYSCOPE', 495, 1464, 24, 'rgba(255,255,255,.42)', { g: 'brand' }); c.restore();
}
export function thumb() {                              // the cover, 1080x1920
  const t = .85; K.useCtx(window.ctx); night(t); show(t, { shake: 0 }); wave(.40); cam(t, [[0, [.8, 10.9, 9.0], [0, 10.55, 1.0], 35], [9, [.8, 10.9, 9.0], [0, 10.55, 1.0], 35]]); vignette(); const p = window.proj(.25, 10.8, 1.9); rings(p[0], p[1], t, 0, 4, 520, '255,213,74', .2, 1.1);
  K.text('WHY DOES YOUR', 540, 252, 104, '#ffffff', { st: 24 }); K.text('STOMACH', 540, 384, 176, '#ffffff', { st: 32 }); K.text('GROWL?', 540, 566, 214, C.gold, { st: 38 }); K.box(130, 1452, 820, 160, 80, '#12b5d6', null, 0, 1); K.text("IT'S CLEANING", 540, 1536, 88, '#ffffff', { st: 0 });
  return window.canvas.toDataURL('image/jpeg', .93).split(',')[1];
}
