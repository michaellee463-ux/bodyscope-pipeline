// Drawn arteries that hug the brain. BodyParts3D has no brain arteries, so these are an ILLUSTRATION: the
// branches follow the textbook fan of the middle cerebral artery over the side of the brain, laid onto the
// atlas surface. Pulses move along them (uD = distance travelled), and the small branches can tighten (uK).
import * as THREE from '/three/three/build/three.module.js';

// how far out the brain reaches (|x|) for each height and depth, one side at a time
export function surfaceMap(geos, side, cell = .02) {
  const Y0 = 14.4, Z0 = -.2, ny = Math.round(2.3 / cell), nz = Math.round(2.4 / cell), g = new Float32Array(ny * nz).fill(-1);
  for (const geo of geos) { const p = geo.attributes.position.array; for (let i = 0; i < p.length; i += 3) { const x = p[i] * side; if (x < 0) continue; const a = Math.floor((p[i + 1] - Y0) / cell), b = Math.floor((p[i + 2] - Z0) / cell); if (a < 0 || b < 0 || a >= ny || b >= nz) continue; const k = a * nz + b; if (x > g[k]) g[k] = x; } }
  let h = g; const R = Math.round(.07 / cell);
  const mx = new Float32Array(h.length);                                     // bridge the folds between the ridges
  for (let a = 0; a < ny; a++) for (let b = 0; b < nz; b++) { let m = -1; for (let i = -R; i <= R; i++) for (let j = -R; j <= R; j++) { const q = a + i, r = b + j; if (q >= 0 && r >= 0 && q < ny && r < nz) m = Math.max(m, h[q * nz + r]); } mx[a * nz + b] = m; }
  const S = Math.round(.06 / cell), sm = new Float32Array(h.length);
  for (let a = 0; a < ny; a++) for (let b = 0; b < nz; b++) { let s = 0, n = 0; for (let i = -S; i <= S; i++) for (let j = -S; j <= S; j++) { const q = a + i, r = b + j; if (q >= 0 && r >= 0 && q < ny && r < nz && mx[q * nz + r] > 0) { s += mx[q * nz + r]; n++; } } sm[a * nz + b] = n ? s / n : 0; }
  return (y, z) => { const a = Math.min(ny - 1, Math.max(0, Math.round((y - Y0) / cell))), b = Math.min(nz - 1, Math.max(0, Math.round((z - Z0) / cell))); return sm[a * nz + b]; };
}

// side view, [depth z, height y]: the trunk comes out of the fold between the frontal and temporal lobes, runs back
// along it and sends branches up over the frontal and parietal lobes and down over the temporal lobe
const TRUNK = [[1.29, 15.56], [1.17, 15.66], [.99, 15.735], [.80, 15.72]], STEM = TRUNK[0];
const FAN = [                                                       // s: where on the trunk it leaves (0..3)
  { r: .027, s: 0, p: [[1.42, 15.66], [1.53, 15.80], [1.56, 15.97]], b: [[1, [1.60, 15.72], [1.67, 15.76]], [2, [1.45, 15.97], [1.41, 16.09]]] },
  { r: .029, s: .4, p: [[1.27, 15.80], [1.28, 15.96], [1.23, 16.15]], b: [[2, [1.37, 16.04], [1.38, 16.14]]] },
  { r: .030, s: 1, p: [[1.09, 15.84], [1.06, 16.00], [.99, 16.20]], b: [[2, [1.14, 16.08], [1.15, 16.19]], [2, [.96, 16.05], [.90, 16.13]]] },
  { r: .030, s: 2, p: [[.90, 15.89], [.84, 16.04], [.79, 16.21]], b: [[1, [.99, 15.93], [.98, 16.03]], [2, [.74, 16.03], [.68, 16.12]]] },
  { r: .029, s: 3, p: [[.69, 15.84], [.60, 15.98], [.52, 16.10]], b: [[1, [.60, 15.86], [.48, 15.92]]] },
  { r: .029, s: 3, p: [[.60, 15.70], [.42, 15.76], [.27, 15.84]], b: [[1, [.50, 15.64], [.34, 15.64], [.22, 15.68]]] },
  { r: .028, s: .3, p: [[1.13, 15.50], [.92, 15.45], [.70, 15.47], [.50, 15.44]], b: [[1, [1.02, 15.38], [.90, 15.34]], [2, [.80, 15.38], [.66, 15.36]]] },
  { r: .027, s: 2, p: [[.84, 15.60], [.64, 15.57], [.44, 15.55], [.27, 15.49]], b: [[2, [.54, 15.46], [.40, 15.42]]] },
  { r: .022, s: 0, p: [[1.29, 15.45], [1.23, 15.34]], b: [] },
];

function tube(pts, r0, r1, l0, ord, out) {                                  // tapered tube; centre + normal kept so it can tighten
  const c = new THREE.CatmullRomCurve3(pts), n = Math.max(10, Math.round(c.getLength() / .035)), fr = c.computeFrenetFrames(n, false), base = out.pos.length / 3, S = 9, len = c.getLength();
  for (let i = 0; i <= n; i++) {
    const u = i / n, p = c.getPointAt(u), r = r0 + (r1 - r0) * u;
    for (let k = 0; k < S; k++) { const a = k / S * Math.PI * 2, nx = fr.normals[i].clone().multiplyScalar(Math.cos(a)).addScaledVector(fr.binormals[i], Math.sin(a)); out.pos.push(p.x, p.y, p.z); out.nor.push(nx.x, nx.y, nx.z); out.rad.push(r); out.len.push(l0 + u * len); out.ord.push(ord); }
  }
  for (let i = 0; i < n; i++) for (let k = 0; k < S; k++) { const a = base + i * S + k, b = base + i * S + (k + 1) % S; out.idx.push(a, b, a + S, b, b + S, a + S); }
  return [c, len];
}

export function arteries(geos, o = {}) {
  const out = { pos: [], nor: [], rad: [], len: [], ord: [], idx: [] }, stems = {};
  for (const side of o.sides || [1, -1]) {
    const H = surfaceMap(geos, side), at = ([z, y], lift = .012) => new THREE.Vector3(side * (H(y, z) + lift), y, z);
    const neck = o.neck ? o.neck[side] : new THREE.Vector3(side * .16, 13.85, 1.08), st = at(STEM, .0), fine = L => { const d = [at(L[0])]; for (let i = 1; i < L.length; i++) for (const u of [.5, 1]) d.push(at([L[i - 1][0] + (L[i][0] - L[i - 1][0]) * u, L[i - 1][1] + (L[i][1] - L[i - 1][1]) * u])); return d; };
    const up = [neck, new THREE.Vector3(side * .24, 14.25, .98), new THREE.Vector3(side * .25, 14.75, .92), new THREE.Vector3(side * .14, 15.06, 1.00), new THREE.Vector3(side * .13, 15.30, 1.12), new THREE.Vector3(side * .17, 15.49, 1.17), new THREE.Vector3(side * .38, 15.55, 1.23), st];
    const [tc, tl] = tube(up, .050, .042, 0, 0, out); stems[side] = { curve: tc, len: tl, tip: st };
    const [kc, kl] = tube([st, ...fine(TRUNK).slice(1)], .040, .028, tl, .8, out);
    for (const f of FAN) {
      const u0 = f.s / (TRUNK.length - 1), s0 = f.s ? kc.getPointAt(u0) : st.clone(), l0 = tl + kl * u0, from = [s0.z, s0.y];
      const pts = [s0, ...fine([from, ...f.p]).slice(1)], [c, l] = tube(pts, f.r, f.r * .55, l0, 1, out);
      for (const [k, ...q] of f.b) { const s = c.getPointAt(k / f.p.length); tube([s, ...q.map(z => at(z))], f.r * .62, f.r * .34, l0 + l * k / f.p.length, 2, out); }
    }
  }
  const g = new THREE.BufferGeometry(), F = (n, a, k) => g.setAttribute(n, new THREE.Float32BufferAttribute(a, k));
  F('position', out.pos, 3); F('normal', out.nor, 3); F('aRad', out.rad, 1); F('aLen', out.len, 1); F('aOrd', out.ord, 1); g.setIndex(out.idx);
  const U = { uD: { value: 0 }, uK: { value: 0 }, uGlow: { value: 1 }, uFat: { value: o.fat ?? 1 } };
  const m = new THREE.MeshStandardMaterial({ color: o.color || '#e2283f', roughness: .35, metalness: .05, emissive: '#7a0a18', emissiveIntensity: .5 });
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, U);
    s.vertexShader = 'uniform float uK, uFat; attribute float aRad, aLen, aOrd; varying float vL; varying float vO;\n' + s.vertexShader.replace('#include <begin_vertex>', 'float k = 1. - uK * (aOrd < .5 ? 0. : aOrd < .9 ? .18 : aOrd < 1.5 ? .28 : .34); vec3 transformed = position + normal * aRad * uFat * k; vL = aLen; vO = aOrd;');
    s.fragmentShader = 'uniform float uD, uGlow; varying float vL; varying float vO;\n' + s.fragmentShader.replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n float ph = fract((vL - uD) * 2.1); float pu = smoothstep(.62, .92, ph) * (1. - smoothstep(.92, 1., ph)); totalEmissiveRadiance += vec3(1., .44, .26) * pu * .95 * uGlow;');
  };
  const mesh = new THREE.Mesh(g, m); mesh.frustumCulled = false; return { mesh, U, stems };
}
