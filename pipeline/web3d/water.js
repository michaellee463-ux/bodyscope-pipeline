// Ice water in three.js: a cutaway tank with a moving surface, ice, bubbles and a splash. No textures, no video.
// Everything is a pure function of time, so any frame can be rendered on its own.
import * as THREE from '/three/three/build/three.module.js';
import { RoundedBoxGeometry } from '/three/three/examples/jsm/geometries/RoundedBoxGeometry.js';

const rnd = seed => { let s = seed; return () => (s = (s * 16807) % 2147483647) / 2147483647; };

// height of the surface at (x, z): small waves, plus rings from where the body went in
const WAVES = `
uniform float uT, uRing, uAmp;
float wave(vec2 p){
  float h = .045*sin(p.x*1.7+uT*1.9) + .035*sin(p.y*2.3-uT*1.6+p.x*.6) + .022*sin((p.x+p.y)*3.4+uT*2.7) + .014*sin(p.x*6.1-p.y*4.2+uT*3.6);
  float d = length(p - vec2(0., 1.)); float e = max(uRing, 0.);
  float r = exp(-e*.55) * step(0., uRing) * smoothstep(e*5.2+1.2, e*5.2-.6, d) * exp(-d*.12);
  return h*uAmp + .22*r*sin(d*3.4 - e*9.5);
}`;
export const waveJS = (x, z, t, ring, amp = 1) => {
  let h = .045 * Math.sin(x * 1.7 + t * 1.9) + .035 * Math.sin(z * 2.3 - t * 1.6 + x * .6) + .022 * Math.sin((x + z) * 3.4 + t * 2.7);
  return h * amp;
};

export function pool(o = {}) {
  const front = o.front ?? 3.4, back = o.back ?? -9, wide = o.wide ?? 15, depth = o.depth ?? 22, level = o.level ?? 13.75;
  const G = new THREE.Group(), U = { uT: { value: 0 }, uRing: { value: -1 }, uAmp: { value: 1 }, uFade: { value: 1 } };
  const top = new THREE.PlaneGeometry(wide * 2, front - back, 150, 80); top.rotateX(-Math.PI / 2); top.translate(0, 0, (front + back) / 2);
  const surf = new THREE.Mesh(top, new THREE.ShaderMaterial({
    transparent: true, depthWrite: false, side: THREE.DoubleSide, uniforms: { ...U },
    vertexShader: WAVES + `varying vec3 vW; varying vec3 vN; void main(){ vec3 p = position; vec2 q = p.xz; float e=.05; p.y += wave(q);
      vN = normalize(vec3(-(wave(q+vec2(e,0.))-wave(q-vec2(e,0.)))/(2.*e), 1., -(wave(q+vec2(0.,e))-wave(q-vec2(0.,e)))/(2.*e)));
      vec4 w = modelMatrix*vec4(p,1.); vW = w.xyz; gl_Position = projectionMatrix*viewMatrix*w; }`,
    fragmentShader: `uniform float uFade; varying vec3 vW; varying vec3 vN; void main(){
      vec3 v = normalize(cameraPosition - vW), n = normalize(vN); if (dot(v,n) < 0.) n = -n;
      float f = pow(1.-max(dot(v,n),0.), 3.); vec3 l = normalize(vec3(.35,.8,.45)); float s = pow(max(dot(reflect(-l,n),v),0.), 60.);
      vec3 c = mix(vec3(.02,.17,.30), vec3(.30,.62,.82), clamp(f*1.2+.12,0.,1.)) + vec3(1.,.97,.9)*s*1.1;
      float far = smoothstep(-9., -2., vW.z);
      gl_FragColor = vec4(c, (.50+.35*f+s*.5)*(.25+.75*far)*uFade); }`,
  }));
  surf.renderOrder = 6; G.add(surf);
  const face = new THREE.PlaneGeometry(wide * 2, depth, 240, 1); face.translate(0, -depth / 2, front);
  const glassy = new THREE.Mesh(face, new THREE.ShaderMaterial({
    transparent: true, depthWrite: false, uniforms: { ...U, uDepth: { value: depth } },
    vertexShader: WAVES + `uniform float uDepth; varying float vD; varying vec2 vP; void main(){ vec3 p = position; float topv = step(-.01, p.y); float h = wave(vec2(p.x, p.z)); p.y += topv*h; vD = topv > .5 ? 0. : uDepth; vP = p.xy; gl_Position = projectionMatrix*modelViewMatrix*vec4(p,1.); }`,
    fragmentShader: `uniform float uT, uFade; varying float vD; varying vec2 vP; void main(){
      float d = vD; float shaft = .5+.5*sin(vP.x*2.1+vP.y*.55+uT*.5) ; shaft *= .5+.5*sin(vP.x*3.7-vP.y*.35-uT*.33); shaft *= exp(-d*.16);
      vec3 c = mix(vec3(.16,.56,.78), vec3(.01,.05,.14), smoothstep(0.,9.,d)); float a = mix(.26,.62, smoothstep(0.,10.,d));
      float line = exp(-d*13.); gl_FragColor = vec4(c + shaft*.16 + line*vec3(.6,.75,.8), clamp(a + shaft*.05 + line*.6,0.,1.)*uFade); }`,
  }));
  glassy.renderOrder = 8; G.add(glassy);
  G.position.y = level;

  // ice: rounded blocks that float with about a tenth above the water line
  const R = rnd(o.seed ?? 77), ice = [], gm = [new RoundedBoxGeometry(1, 1, 1, 3, .13), new RoundedBoxGeometry(1, .8, 1.2, 3, .12)];
  const im = new THREE.MeshPhysicalMaterial({ color: '#dff3ff', roughness: .16, metalness: 0, clearcoat: 1, clearcoatRoughness: .1, transparent: true, opacity: .72, emissive: '#7cc6ee', emissiveIntensity: .22, depthWrite: false });
  const core = new THREE.MeshBasicMaterial({ color: '#ffffff', transparent: true, opacity: .16, depthWrite: false });
  for (let i = 0, k = 0; i < (o.ice ?? 34) && k < 900; k++) {
    const x = (R() - .5) * 2 * (o.iceWide ?? 8.5), z = back * .75 + R() * (front - back * .75 - .55), s = .55 + R() * .75;
    if (Math.hypot(x / 2.5, (z - 1) / 1.65) < 1.12) continue;                      // room for the body
    if (ice.some(b => Math.hypot(b.x - x, b.z - z) < (b.s + s) * .62)) continue;
    const m = new THREE.Group(), a = new THREE.Mesh(gm[i % 2], im); a.renderOrder = 5; const c = new THREE.Mesh(gm[0], core); c.scale.setScalar(.55); c.renderOrder = 5;
    m.add(a, c); m.scale.setScalar(s); G.add(m); ice.push({ m, x, z, s, r: R() * 6.28, p: R() * 6.28, w: .5 + R() * .6 }); i++;
  }
  // bubbles and drops
  const nb = 220, bub = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 10, 8), new THREE.MeshPhysicalMaterial({ color: '#d8f4ff', roughness: .05, transparent: true, opacity: .55, emissive: '#9fdcff', emissiveIntensity: .35, depthWrite: false }), nb);
  bub.renderOrder = 7; bub.frustumCulled = false; G.add(bub);
  const B = [...Array(nb)].map(() => ({ x: (R() - .5) * 5.4, z: -.6 + R() * 3.4, d: .5 + R() * 7.5, r: .02 + R() * R() * .075, v: 1.6 + R() * 2.2, p: R() * 6.28, t: R() * .9 }));
  const nd = 420, drop = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 8, 6), new THREE.MeshPhysicalMaterial({ color: '#e8f8ff', roughness: .05, transparent: true, opacity: .62, emissive: '#a9dcff', emissiveIntensity: .35 }), nd);
  drop.renderOrder = 9; drop.frustumCulled = false; G.add(drop);
  const D = [...Array(nd)].map(() => { const a = R() * 6.28, q = 1.5 + R() * .8; return { x: Math.cos(a) * q * 1.25, z: 1 + Math.sin(a) * q * .8, vx: Math.cos(a) * (1.2 + R() * 4.2), vz: Math.sin(a) * (1.0 + R() * 3.4), vy: 5.5 + R() * R() * 13, r: .009 + R() * R() * .030, t: R() * .22 }; });
  const X = new THREE.Matrix4();
  const update = (t, e = {}) => {          // e.entry: when the body hits the water (seconds), e.fade 0..1
    const te = e.entry === undefined ? -1 : t - e.entry;
    U.uT.value = t; U.uRing.value = te >= 0 && te < 9 ? te : -1; U.uFade.value = e.fade ?? 1;
    ice.forEach(b => {
      const push = te > 0 ? .5 * Math.exp(-te * .5) * Math.sin(Math.min(te * 5, 1.57)) * Math.exp(-Math.hypot(b.x, b.z - 1) * .18) : 0, d = Math.hypot(b.x, b.z - 1) || 1;
      b.m.position.set(b.x + b.x / d * push + .05 * Math.sin(t * b.w + b.p), -.28 * b.s + waveJS(b.x, b.z, t) * 1.5 + (te > 0 ? .16 * Math.exp(-te * .7) * Math.sin(te * 6 - d) : 0), b.z + (b.z - 1) / d * push);
      b.m.rotation.set(.12 * Math.sin(t * b.w + b.p), b.r + .06 * Math.sin(t * .3 + b.p), .12 * Math.cos(t * b.w * .8 + b.p));
    });
    B.forEach((b, i) => {
      const u = te - b.t, y = -b.d + Math.max(0, u) * b.v, on = te >= 0 && u > 0 && y < -.05;
      X.makeScale(on ? b.r : 0, on ? b.r : 0, on ? b.r : 0); X.setPosition(b.x + .08 * Math.sin(t * 5 + b.p), y, b.z); bub.setMatrixAt(i, X);
    });
    bub.instanceMatrix.needsUpdate = true;
    D.forEach((b, i) => {
      const u = te - b.t, y = b.vy * u - 15 * u * u, on = te >= 0 && u > 0 && y > -.05;
      const st = 1 + Math.min(2.2, Math.abs(b.vy - 30 * u) * .16); X.makeScale(on ? b.r : 0, on ? b.r * st : 0, on ? b.r : 0); X.setPosition(b.x + b.vx * u, y, b.z + b.vz * u); drop.setMatrixAt(i, X);
    });
    drop.instanceMatrix.needsUpdate = true;
  };
  return { group: G, update, level, ice, surf, glassy, front };
}
