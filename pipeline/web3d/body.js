// BodyScope: open-licensed anatomy in the browser, no Blender.
// Loads decimated binary STL files (BodyParts3D 3.0, CC BY-SA 2.1 Japan) over the render server,
// converts the atlas frame (millimetres, z up, -y = front) into a three.js scene (metres-ish, y up, +z = front).
import * as THREE from '/three/three/build/three.module.js';

export const MM = 0.01;                       // 1 mm -> 0.01 scene units (a body is about 16.4 tall)
const CENTRE = new THREE.Vector3(0, 0, 0);

// binary STL -> indexed BufferGeometry: equal corners are merged, so the surface shades smoothly instead of
// showing every triangle (the clustered meshes repeat each corner exactly)
function parseSTL(buf) {
  const dv = new DataView(buf), n = dv.getUint32(80, true), f = new Float32Array(3), u = new Uint32Array(f.buffer);
  const seen = new Map(), pos = [], idx = new Uint32Array(n * 3);
  for (let i = 0; i < n; i++) for (let v = 0; v < 3; v++) {
    const p = 84 + i * 50 + 12 + v * 12;
    f[0] = dv.getFloat32(p, true); f[1] = dv.getFloat32(p + 4, true); f[2] = dv.getFloat32(p + 8, true);
    const k = u[0] + '_' + u[1] + '_' + u[2]; let j = seen.get(k);
    if (j === undefined) { j = pos.length / 3; seen.set(k, j); pos.push(f[0], f[1], f[2]); }
    idx[i * 3 + v] = j;
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(pos), 3));
  g.setIndex(new THREE.BufferAttribute(idx, 1));
  return g;
}

// atlas (x right-, y front-, z up) -> scene (x, y up, z front)
const toScene = g => {
  const p = g.attributes.position.array;
  for (let i = 0; i < p.length; i += 3) { const x = p[i], y = p[i + 1], z = p[i + 2]; p[i] = x * MM; p[i + 1] = z * MM; p[i + 2] = -y * MM; }
  g.computeVertexNormals(); g.computeBoundingBox(); g.computeBoundingSphere(); return g;
};

export async function load(ids) {
  const out = {};
  await Promise.all(ids.map(async id => {
    const r = await fetch('/atlas/' + id + '.stl');
    if (!r.ok) throw new Error('atlas missing: ' + id);
    out[id] = toScene(parseSTL(await r.arrayBuffer()));
  }));
  return out;
}

export const mat = (color, o = {}) => new THREE.MeshStandardMaterial({
  color, roughness: o.rough ?? .55, metalness: o.metal ?? .05, transparent: (o.opacity ?? 1) < 1,
  opacity: o.opacity ?? 1, emissive: o.emissive ?? '#000000', emissiveIntensity: o.glow ?? 0,
  side: o.side ?? THREE.FrontSide, depthWrite: (o.opacity ?? 1) > .9, flatShading: !!o.flat,
});

export function lights(scene) {
  scene.add(new THREE.AmbientLight('#9db2e0', .70));
  const k = new THREE.DirectionalLight('#ffffff', 1.5); k.position.set(6, 12, 14); scene.add(k);
  const f = new THREE.DirectionalLight('#7fa8ff', .55); f.position.set(-9, 4, 8); scene.add(f);
  const b = new THREE.DirectionalLight('#ff9ec3', .35); b.position.set(2, 6, -12); scene.add(b);
  return scene;
}

// a mesh ready to place in the scene; keeps its own base colour for highlight()
export function part(geo, color, o = {}) {
  const m = new THREE.Mesh(geo, mat(color, o));
  m.userData.base = new THREE.Color(color); m.userData.o = o;
  return m;
}

export function highlight(mesh, u, col = '#ffd54a') {       // u 0..1 blends to col and lights it
  const c = mesh.userData.base.clone().lerp(new THREE.Color(col), Math.min(1, Math.max(0, u)));
  mesh.material.color.copy(c);
  mesh.material.emissive.copy(new THREE.Color(col));
  mesh.material.emissiveIntensity = .55 * u;
}

export function fade(mesh, u) {                              // u 0..1 opacity, hides at 0
  const o = mesh.userData.o || {}, top = o.opacity ?? 1;
  mesh.visible = u > .02; mesh.material.transparent = true;
  mesh.material.opacity = top * u; mesh.material.depthWrite = top * u > .9;
}

// The diaphragm and everything that touches it move together: how far a point sinks (scene units) when the muscle pulls by
// `pull`. The left half (x > 0) moves more, as in most hiccups. Shared by glass({pull: true}) and soft().
export const PULL = `uniform float pull; float sink(vec3 p){ return pull * (1. - smoothstep(11.9, 13.3, p.y)) * smoothstep(10.2, 11.6, p.y) * mix(.62, 1., smoothstep(-.35, .35, p.x)); }`;
// gives a standard material the same movement: soft(material, { pull: uniform }); `warp` is extra GLSL working on `transformed`
export function soft(m, u = {}, warp = '', head = '') {
  m.onBeforeCompile = sh => { Object.assign(sh.uniforms, u); sh.vertexShader = (u.pull ? PULL + '\n' : '') + head + '\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n' + (u.pull ? 'transformed.y -= sink(position);\n' : '') + warp); };
  m.customProgramCacheKey = () => 'soft' + !!u.pull + warp; return m;
}

// Glass skin: the outline glows, the middle is nearly clear, so organs show through and the figure stays modest.
// Below waterY (scene units) it turns to the cold colour; `cold` 0..1 is how strongly.
export function glass(geo, o = {}) {
  const m = new THREE.ShaderMaterial({
    transparent: true, depthWrite: false, side: THREE.FrontSide,
    uniforms: {
      rim: { value: new THREE.Color(o.rim || '#bfe0ff') }, inner: { value: new THREE.Color(o.inner || '#7fb2e8') },
      coldRim: { value: new THREE.Color(o.coldRim || '#5fe0ff') }, a0: { value: o.a0 ?? .07 }, a1: { value: o.a1 ?? .85 },
      pw: { value: o.pw ?? 2.0 }, waterY: { value: -100 }, cold: { value: 0 }, fade: { value: 1 }, pulse: { value: -1 }, chest: { value: 0 }, deep: { value: 0 }, ...(o.uniforms || {}),
    },
    vertexShader: (o.pull ? PULL + '\n' : '') + (o.head || '') + `
      uniform float chest; varying vec3 vN; varying vec3 vV; varying float vY;
      void main(){ vec3 q = position + normal * chest * exp(-pow((position.y - 12.4) / 1.05, 2.)) * (1. - smoothstep(1.35, 1.75, abs(position.x))); ${o.pull ? 'q.y -= sink(position);' : ''} ${o.warp || ''} vec4 w = modelMatrix * vec4(q,1.); vY = w.y; vec4 mv = viewMatrix * w; vN = normalize(normalMatrix * normal); vV = normalize(-mv.xyz); gl_Position = projectionMatrix * mv; }`,
    fragmentShader: `uniform vec3 rim, inner, coldRim; uniform float a0, a1, pw, waterY, cold, fade, pulse, deep; varying vec3 vN; varying vec3 vV; varying float vY;
      void main(){ float d = abs(dot(normalize(vN), normalize(vV))); float f = pow(1. - d, pw);
        float under = smoothstep(waterY + .06, waterY - .06, vY) * cold;
        float line = exp(-pow((vY - waterY) / .10, 2.)) * cold;
        vec3 c = mix(mix(inner, rim, f), mix(coldRim * .75, coldRim, f), under);
        float a = mix(a0, a1, f) + under * (.10 + .12 * f) + line * .5;
        if (pulse >= 0.) { float r = exp(-pow((vY - pulse) / .55, 2.)); c = mix(c, vec3(1.), r * .7); a += r * .35; }
        if (deep > 0.) a *= smoothstep(waterY - deep, waterY - deep * .15, vY);
        gl_FragColor = vec4(c, clamp(a, 0., 1.) * fade);
        #include <colorspace_fragment>
      }`,
  });
  const mesh = new THREE.Mesh(geo, m); mesh.renderOrder = 4; return mesh;
}

// centre of a geometry in scene units
export const centre = geo => { geo.computeBoundingBox(); return geo.boundingBox.getCenter(new THREE.Vector3()); };
export const box = geo => { geo.computeBoundingBox(); return geo.boundingBox; };
export { THREE, CENTRE };
