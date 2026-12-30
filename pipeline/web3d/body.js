// BodyScope: open-licensed anatomy in the browser, no Blender.
// Loads decimated binary STL files (BodyParts3D 3.0, CC BY-SA 2.1 Japan) over the render server,
// converts the atlas frame (millimetres, z up, -y = front) into a three.js scene (metres-ish, y up, +z = front).
import * as THREE from '/three/three/build/three.module.js';

export const MM = 0.01;                       // 1 mm -> 0.01 scene units (a body is about 16.4 tall)
const CENTRE = new THREE.Vector3(0, 0, 0);

function parseSTL(buf) {                      // binary STL -> non-indexed BufferGeometry
  const dv = new DataView(buf), n = dv.getUint32(80, true), pos = new Float32Array(n * 9);
  for (let i = 0; i < n; i++) {
    const o = 84 + i * 50;
    for (let v = 0; v < 3; v++) {
      const p = o + 12 + v * 12;
      pos[i * 9 + v * 3] = dv.getFloat32(p, true);
      pos[i * 9 + v * 3 + 1] = dv.getFloat32(p + 4, true);
      pos[i * 9 + v * 3 + 2] = dv.getFloat32(p + 8, true);
    }
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  g.computeVertexNormals();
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

// centre of a geometry in scene units
export const centre = geo => { geo.computeBoundingBox(); return geo.boundingBox.getCenter(new THREE.Vector3()); };
export const box = geo => { geo.computeBoundingBox(); return geo.boundingBox; };
export { THREE, CENTRE };
