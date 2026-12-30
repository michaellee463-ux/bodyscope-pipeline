// What Alcohol Does to Your Body, Hour by Hour - the picture for every second.
// 3D: BodyParts3D meshes (CC BY-SA 2.1 Japan) in three.js. 2D: the kit's charts, labels and captions.
import * as THREE from 'three';
import * as K from '/kit/kit.js';
import * as B from '/kit/body.js';

const TL = window.TL, L = TL.lines, TOTAL = TL.total;
const { W, H, C } = K;

// ---------------------------------------------------------------- timing helpers
const IDX = {};
L.forEach((l, i) => { if (!IDX[l.scene]) IDX[l.scene] = [i, i]; IDX[l.scene][1] = i; });
const t0 = i => L[i].start, t1 = i => L[i].end;
const A = n => L[IDX[n][0]].start;                 // scene start
const Z = n => L[IDX[n][1]].end;                   // scene end
const clean = s => String(s).toLowerCase().replace(/[^a-z']/g, '');
function at(i, word) {                             // when a word is first spoken in sentence i
  const ws = L[i].words, w = clean(word);
  for (const x of ws) if (clean(x.w) === w) return x.t;
  for (const x of ws) if (clean(x.w).startsWith(w)) return x.t;
  return L[i].start;
}
const sceneAt = t => { for (const l of L) if (t <= l.end) return l.scene; return L[L.length - 1].scene; };

// ---------------------------------------------------------------- the body
const BRAIN_CORTEX = ['FMA72653', 'FMA72654', 'FMA72655', 'FMA72656', 'FMA72661', 'FMA72662', 'FMA72665', 'FMA72666',
  'FMA72667', 'FMA72668', 'FMA72669', 'FMA72670', 'FMA72685', 'FMA72686', 'FMA72687', 'FMA72688',
  'FMA72717', 'FMA72718', 'FMA72800', 'FMA72801', 'FMA72804', 'FMA72805', 'FMA72975', 'FMA72976',
  'FMA72977', 'FMA72978'];
const FRONTAL = ['FMA72653', 'FMA72654', 'FMA72655', 'FMA72656', 'FMA72661', 'FMA72662'];
const IDS = [...BRAIN_CORTEX, 'FMA67944', 'FMA61822', 'FMA86464', 'FMA61993nsn', 'FMA67943', 'FMA62004',
  'FMA7163', 'FMA7148', 'FMA7206', 'FMA7207', 'FMA7208', 'FMA14543nsn', 'FMA7131', 'FMA7197', 'FMA7202',
  'FMA7204', 'FMA7205', 'FMA15571', 'FMA15572', 'FMA15900', 'FMA14752', 'FMA14753', 'FMA14335', 'FMA14336',
  'FMA7274', 'FMA3768', 'FMA3736', 'FMA3784', 'FMA4720', 'FMA10951', 'FMA7333', 'FMA7337', 'FMA7370', 'FMA7371',
  'FMA7196', 'FMA7198nsn'];

const COL = {
  skin: '#e8c6a8', brain: '#cdb6d6', deep: '#9f86b8', stomach: '#e09a6a', gut: '#dba878', liver: '#a85a4c',
  gall: '#7fb86a', kidney: '#9c5f4e', bladder: '#d9c86f', heart: '#cf4450', vein: '#4f78c8', art: '#d8434f',
  lung: '#d79a9a', spleen: '#8d5668', panc: '#d8b878', eso: '#d8a890',
};

const M = {};                 // id -> mesh
let scene, groups = {};

export async function ready() {
  const geos = await B.load(IDS);
  scene = new THREE.Scene();
  B.lights(scene);
  const add = (id, col, o = {}) => { const m = B.part(geos[id], col, { side: THREE.DoubleSide, ...o }); m.visible = false; scene.add(m); M[id] = m; return m; };
  BRAIN_CORTEX.forEach(id => add(id, COL.brain, { rough: .72 }));
  ['FMA61822', 'FMA86464'].forEach(id => add(id, '#efe6f6', { rough: .8 }));
  ['FMA67944', 'FMA61993nsn', 'FMA67943', 'FMA62004'].forEach(id => add(id, COL.deep, { rough: .7 }));
  const sk = add('FMA7163', COL.skin, { opacity: .17, rough: .95 }); sk.renderOrder = 3; sk.material.depthWrite = false;
  add('FMA7148', COL.stomach, { rough: .5 });
  ['FMA7206', 'FMA7207', 'FMA7208', 'FMA14543nsn'].forEach(id => add(id, COL.gut, { rough: .55 }));
  add('FMA7131', COL.eso, { rough: .55 });
  add('FMA7197', COL.liver, { rough: .5 });
  add('FMA7202', COL.gall, { rough: .45 });
  ['FMA7204', 'FMA7205'].forEach(id => add(id, COL.kidney, { rough: .5 }));
  ['FMA15571', 'FMA15572'].forEach(id => add(id, '#c8b26a', { rough: .6 }));
  add('FMA15900', COL.bladder, { rough: .5 });
  ['FMA14752', 'FMA14753'].forEach(id => add(id, COL.art, { rough: .45 }));
  ['FMA14335', 'FMA14336'].forEach(id => add(id, COL.vein, { rough: .45 }));
  add('FMA7274', COL.heart, { rough: .45 });
  ['FMA3768', 'FMA3736', 'FMA3784'].forEach(id => add(id, COL.art, { rough: .45 }));
  ['FMA4720', 'FMA10951'].forEach(id => add(id, COL.vein, { rough: .45 }));
  ['FMA7333', 'FMA7337', 'FMA7370', 'FMA7371'].forEach(id => add(id, COL.lung, { opacity: .35, rough: .85 }));
  add('FMA7196', COL.spleen, { rough: .5 });
  add('FMA7198nsn', COL.panc, { rough: .5 });

  groups = {
    brain: [...BRAIN_CORTEX, 'FMA61822', 'FMA86464', 'FMA67944', 'FMA61993nsn', 'FMA67943', 'FMA62004'],
    gut: ['FMA7148', 'FMA7206', 'FMA7207', 'FMA7208', 'FMA14543nsn', 'FMA7131'],
    liver: ['FMA7197', 'FMA7202'],
    kidneys: ['FMA7204', 'FMA7205', 'FMA15571', 'FMA15572', 'FMA15900', 'FMA14752', 'FMA14753', 'FMA14335', 'FMA14336'],
    heart: ['FMA7274', 'FMA3768', 'FMA3736', 'FMA3784', 'FMA4720', 'FMA10951'],
    lungs: ['FMA7333', 'FMA7337', 'FMA7370', 'FMA7371'],
    extra: ['FMA7196', 'FMA7198nsn'],
    skin: ['FMA7163'],
  };
  CEN.brain = new THREE.Vector3(0, 15.5, .95);
  CEN.gut = new THREE.Vector3(.1, 10.6, 1.3);
  CEN.liver = B.centre(geos['FMA7197']);
  CEN.kidney = new THREE.Vector3(0, 10.0, .8);
  CEN.heart = B.centre(geos['FMA7274']);
  CEN.body = new THREE.Vector3(0, 10.5, 1.0);
}

const CEN = {};
const vis = (ids, u) => ids.forEach(id => { const m = M[id]; if (!m) return; m.visible = u > .02; B.fade(m, u); });
const hot = (ids, u, col) => ids.forEach(id => { if (M[id]) B.highlight(M[id], u, col); });

// camera: a point to look at, a distance, a yaw (degrees around the body) and a height offset
function cam(c, dist, yaw, lift = 0) {
  const r = yaw * Math.PI / 180;
  return [[c.x + dist * Math.sin(r), c.y + lift, c.z + dist * Math.cos(r)], [c.x, c.y, c.z]];
}

// ---------------------------------------------------------------- 2D furniture
const CHAP = {
  hook: 'The clock starts', stomach: 'Minute 0: the stomach', brain: 'Minute 6: the brain',
  peak: 'Minute 36-62: the peak', liver: 'Hour 1: the liver', flush: 'The second step',
  water: 'Hour 1-4: water', heart: 'Hour 2-4: the heart', sleep: 'Hour 3-8: sleep',
  hangover: 'Hour 8-14: the hangover', myths: 'Beer before wine, and coffee', end: 'What nobody can explain yet',
};
const CLOCK = {
  hook: ['', 0], stomach: ['MINUTE 0', .02], brain: ['MINUTE 6', .09], peak: ['MINUTE 36-62', .2],
  liver: ['HOUR 1', .32], flush: ['HOUR 1', .38], water: ['HOUR 1-4', .48], heart: ['HOUR 2-4', .6],
  sleep: ['HOUR 3-8', .74], hangover: ['HOUR 8-14', .93], myths: ['', 1], end: ['', 1],
};
const SRC = {
  hook: 'Mitchell et al., Alcohol Clin Exp Res 2014;38:1200 (15 healthy men, 0.5 g/kg)',
  stomach: 'Cederbaum, Clin Liver Dis 2012;16:667',
  brain: 'Biller et al., J Cereb Blood Flow Metab 2009;29:891 (15 healthy volunteers)',
  peak: 'Mitchell et al., Alcohol Clin Exp Res 2014;38:1200 - means of 15 men, one drinking session each',
  liver: 'Cederbaum, Clin Liver Dis 2012;16:667; Jones, Forensic Sci Int 2010;200:1; NIAAA',
  flush: 'Brooks et al., PLoS Med 2009;6:e50; IARC Monographs 100E (2012), Group 1',
  water: 'Ragland 1990; Polhuis et al., Nutrients 2017;9:660; Linkola et al. 1978 (7 men)',
  heart: 'Pietila et al., JMIR Ment Health 2018;5:e23; Marcus et al., Ann Intern Med 2021;174:1503; Tonelo et al. 2013',
  sleep: 'Gardiner et al., Sleep Med Rev 2025;80:102030 (27 studies); Ebrahim et al. 2013',
  hangover: 'Verster et al., J Clin Med 2020;9:823; van de Loo et al. 2020; Gunn et al., Addiction 2018 (19 studies)',
  myths: 'Kochling et al., Am J Clin Nutr 2019;109:345 (90 people); NIAAA, The Truth About Holiday Spirits',
  end: '3D anatomy: BodyParts3D, The Database Center for Life Science (CC BY-SA 2.1 Japan)',
};

function clockHUD(t) {
  const sc = sceneAt(t), [lab, f] = CLOCK[sc] || ['', 0];
  const x = 120, y = 150, r = 52;
  const a = K.clamp(K.ramp(t, A('stomach') - .6, A('stomach') + .4) - K.ramp(t, Z('hangover'), Z('hangover') + 1.2));
  if (a <= .01) return;
  const ctx = K.ctx;
  if (ctx) {
    ctx.save(); ctx.globalAlpha = a;
    ctx.lineWidth = 7; ctx.strokeStyle = 'rgba(255,255,255,.14)';
    ctx.beginPath(); ctx.arc(x, y, r, 0, 7); ctx.stroke();
    ctx.strokeStyle = C.gold; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.arc(x, y, r, -Math.PI / 2, -Math.PI / 2 + Math.max(.03, f) * 2 * Math.PI); ctx.stroke();
    ctx.restore();
  }
  if (!lab) return;
  const num = lab.replace(/^MINUTE /, '').replace(/^HOUR /, '');
  K.text(num, x, y - 4, num.length > 4 ? 26 : 34, C.white, { a, g: 'clock' });
  K.text(lab.startsWith('HOUR') ? (num === '1' ? 'hour' : 'hours') : 'minutes', x, y + 28, 18, C.mute, { a: a * .85, f: 'in', wt: 700, g: 'clock' });
  K.text('INTO THE NIGHT', x, y + 78, 17, C.mute, { a: a * .7, wt: 700, g: 'clock' });
}

function caption(t) {
  const l = L.find(x => t >= x.start - .18 && t <= x.end + .35);
  if (!l) return;
  const a = K.win(t, l.start - .18, l.end + .35, .16, .22);
  const size = 36, y = H - 118;
  const words = l.words, parts = words.map(w => w.w);
  const full = parts.join(' ');
  const lines = (() => { K.ctx.save(); K.ctx.font = `400 ${size}px ${K.HEAD}`; const r = K.wrap(full, 1340); K.ctx.restore(); return r; })();
  let k = 0;
  const rows = lines.map(ln => { const n = ln.split(' ').length, r = words.slice(k, k + n); k += n; return r; });
  const lh = size * 1.3, y0 = y - (rows.length - 1) * lh / 2;
  K.box(W / 2 - 700, y0 - lh / 2 - 18, 1400, rows.length * lh + 26, 16, 'rgba(5,10,26,.72)', null, 0, a * .9);
  rows.forEach((r, i) => {
    const text = r.map(w => w.w).join(' ');
    const wid = K.widthOf(text, size);
    let x = W / 2 - wid / 2;
    r.forEach(w => {
      const on = t >= w.t - .04 && t <= w.e + .08;
      K.text(w.w, x, y0 + i * lh, size, on ? C.gold : C.white, { a, al: 'l', g: 'cap' });
      x += K.widthOf(w.w + ' ', size);
    });
  });
}

// a titled panel on the right or left
function panel(x, y, w, h, a, title) {
  K.box(x, y, w, h, 18, C.panel, 'rgba(255,255,255,.10)', 2, a);
  if (title) K.text(title, x + w / 2, y + 40, 28, C.mute, { a, wt: 800, g: 'ptitle' });
}

// ---------------------------------------------------------------- scenes
function sHook(t) {
  const i0 = IDX.hook[0];
  vis(groups.skin, K.mix(t, 0, 1.6) * .9);
  vis(groups.brain, K.mix(t, .3, 2));
  vis(groups.gut, K.mix(t, .3, 2)); vis(groups.liver, K.mix(t, .3, 2));
  vis(groups.heart, K.mix(t, .3, 2)); vis(groups.kidneys, K.mix(t, .3, 2));
  vis(groups.lungs, K.mix(t, .6, 2.4) * .7); vis(groups.extra, K.mix(t, .6, 2.4));
  const spin = 8 + 10 * K.ease(K.ramp(t, 0, Z('hook')));
  const [p, l] = cam(CEN.body, 23, spin, 1.2);
  window.draw3(scene, p, l, 31);
  K.shade(0, 360, .55, 0);
  K.text('WHAT ALCOHOL DOES TO YOUR BODY', W / 2, 92, 46, C.white, { a: K.win(t, .2, t0(i0 + 2) + .6, .4, .5), g: 'ttl', st: 4 });
  K.text('hour by hour', W / 2, 146, 32, C.gold, { a: K.win(t, .5, t0(i0 + 2) + .6, .4, .5), f: 'in', wt: 700, g: 'ttl' });

  // the two peaks, side by side
  const b = t0(i0 + 1), a1 = K.win(t, at(i0 + 1, 'thirty-six'), Z('hook'), .35, .5);
  const a2 = K.win(t, at(i0 + 1, 'sixty-two'), Z('hook'), .35, .5);
  const card = (x, lab, mins, col, a) => {
    if (a <= .01) return;
    K.box(x - 230, 300, 460, 250, 20, C.panel, col, 3, a);
    K.text(lab, x, 352, 32, col, { a, g: 'hk' });
    K.text(mins, x, 430, 86, C.white, { a, g: 'hk' });
    K.text('minutes to peak', x, 500, 24, C.mute, { a, f: 'in', wt: 600, g: 'hk' });
  };
  card(W / 2 - 300, 'VODKA + TONIC', '36', C.gold, a1);
  card(W / 2 + 300, 'BEER', '62', C.blue, a2);
  const a3 = K.win(t, at(i0 + 2, 'twenty-six'), Z('hook'), .3, .45);
  if (a3 > .01) {
    K.line2([W / 2 - 70, 430], [W / 2 + 70, 430], C.white, 3, a3 * .6, [10, 8]);
    K.chip('26 minutes apart', W / 2, 600, 30, 'rgba(255,213,74,.18)', C.gold, { a: a3, g: 'hk' });
    K.text('same alcohol, same men, same 20 minutes of drinking', W / 2, 660, 25, C.mute, { a: a3, f: 'in', wt: 600, g: 'hk' });
  }
  K.source(SRC.hook, K.win(t, 1.2, Z('hook'), .5, .5));
}

function sStomach(t) {
  const i = IDX.stomach[0];
  vis(groups.skin, 0);
  vis(groups.brain, 1 - K.mix(t, A('stomach'), A('stomach') + 1.2));
  vis(groups.heart, .35); vis(groups.lungs, .2); vis(groups.kidneys, .25); vis(groups.extra, .4);
  vis(groups.liver, 1 - .55 * K.mix(t, A('stomach'), A('stomach') + 1.2));
  vis(groups.gut, 1);
  hot(['FMA7148'], K.win(t, t0(i), at(i + 1, 'little'), .4, .5) * .8, C.gold);
  hot(['FMA7206', 'FMA7207', 'FMA7208'], K.win(t, at(i + 1, 'small'), t1(i + 2), .4, .6) * .85, C.gold);
  const [p, l] = cam(CEN.gut, 8.2, 12 + 10 * K.ramp(t, A('stomach'), Z('stomach')), .45);
  window.draw3(scene, p, l, 31);

  const pr = window.proj(.43, 11.22, 2.0), pd = window.proj(-.04, 10.52, 1.7), pj = window.proj(.09, 9.89, 2.0);
  K.label('stomach', pr[0] - 210, pr[1] - 120, 26, C.gold, pr[0], pr[1], { a: K.win(t, t0(i) + .4, Z('stomach') - .3, .4, .5), g: 'lab', al: 'r' });
  K.label('duodenum', pd[0] + 240, pd[1] - 30, 24, C.white, pd[0], pd[1], { a: K.win(t, at(i + 1, 'crosses'), Z('stomach') - .3, .4, .5), g: 'lab' });
  K.label('jejunum', pj[0] + 250, pj[1] + 90, 24, C.white, pj[0], pj[1], { a: K.win(t, at(i + 1, 'absorption'), Z('stomach') - .3, .4, .5), g: 'lab' });

  // the gate: how fast the stomach empties
  const a = K.win(t, t0(i + 2), Z('stomach'), .35, .5);
  if (a > .01) {
    panel(1320, 300, 520, 300, a, 'WHAT SETS THE PACE');
    const u = K.ramp(t, t0(i + 2), t0(i + 2) + 2.2);
    K.text('how fast your stomach empties', 1580, 400, 27, C.white, { a, max: 440, g: 'gate' });
    const gx = 1400, gy = 470, gw = 360;
    K.box(gx, gy, gw, 26, 13, 'rgba(255,255,255,.10)', null, 0, a);
    K.box(gx, gy, gw * (0.9 - .55 * K.mix(t, t0(i + 3) - .3, t0(i + 3) + 1.4)) * u, 26, 13, C.gold, null, 0, a);
    K.text('food in the stomach slows it down', 1580, 540, 24, C.gold,
      { a: K.win(t, t0(i + 3) - .3, Z('stomach'), .35, .5), max: 440, f: 'in', wt: 700, g: 'gate' });
  }
  K.source(SRC.stomach, K.win(t, A('stomach') + .4, Z('stomach'), .5, .5));
}

function sBrain(t) {
  const i = IDX.brain[0];
  vis(groups.gut, 1 - K.mix(t, A('brain'), A('brain') + 1.3));
  vis(groups.liver, .45 * (1 - K.mix(t, A('brain'), A('brain') + 1.3)));
  vis(groups.heart, .3 * (1 - K.mix(t, A('brain'), A('brain') + 1.3)));
  vis(groups.lungs, 0); vis(groups.kidneys, 0); vis(groups.extra, 0);
  vis(groups.skin, 0);
  vis(groups.brain, K.mix(t, A('brain') - .4, A('brain') + 1.1));
  hot(FRONTAL, K.win(t, at(i, 'chemistry'), t1(i) + .6, .5, .8) * .9, C.gold);
  hot(['FMA67944'], K.win(t, at(i + 1, 'cerebellum'), t1(i + 1) + .8, .5, .8) * .9, C.blue);
  const [p, l] = cam(CEN.brain, 5.4, -14 + 24 * K.ramp(t, A('brain'), Z('brain')), .3);
  window.draw3(scene, p, l, 34);

  const a1 = K.win(t, t0(i) + .5, Z('brain') - .2, .4, .5);
  if (a1 > .01) {
    panel(96, 300, 470, 330, a1, 'FIRST MEASURED CHANGE');
    K.text('5.79', 331, 400, 78, C.gold, { a: a1, g: 'bm' });
    K.text('minutes, front of the brain', 331, 462, 24, C.white, { a: a1, f: 'in', wt: 600, g: 'bm' });
    const a2 = K.win(t, at(i + 1, 'cerebellum'), Z('brain') - .2, .35, .5);
    K.text('8.64', 331, 530, 60, C.blue, { a: a2, g: 'bm' });
    K.text('minutes, cerebellum (balance)', 331, 582, 23, C.white, { a: a2, f: 'in', wt: 600, g: 'bm' });
  }
  const a3 = K.win(t, t0(i + 2), Z('brain'), .35, .5);
  if (a3 > .01) {
    K.chip('alcohol follows the water in your tissues', W / 2, H - 230, 28, 'rgba(90,169,255,.16)', C.blue, { a: a3, g: 'bn' });
  }
  K.source(SRC.brain, K.win(t, A('brain') + .4, Z('brain'), .5, .5));
}

// the peak chart: three curves from the quoted means
function sPeak(t) {
  const i = IDX.peak[0];
  vis(groups.brain, 1 - K.mix(t, A('peak'), A('peak') + 1.2));
  vis(groups.skin, 0);
  const [p, l] = cam(CEN.body, 26, 16, 1.4);
  window.draw3(scene, p, l, 31);
  K.shade(0, H, .55, .55);

  const X0 = 400, X1 = 1380, Y0 = 810, Y1 = 250, TMAX = 180, VMAX = 95;
  const px = m => X0 + (X1 - X0) * m / TMAX, py = v => Y0 - (Y0 - Y1) * v / VMAX;
  const a = K.win(t, t0(i) + .2, Z('peak'), .4, .4);
  if (a > .01) {
    K.ctx && (() => { const c = K.ctx; c.save(); c.globalAlpha = a; c.strokeStyle = 'rgba(255,255,255,.12)'; c.lineWidth = 2; c.beginPath(); c.moveTo(X0, Y1 - 20); c.lineTo(X0, Y0); c.lineTo(X1, Y0); c.stroke(); c.restore(); })();
    for (const v of [25, 50, 75]) {
      K.line2([X0, py(v)], [X1, py(v)], 'rgba(255,255,255,.07)', 2, a);
      K.text(String(v), X0 - 30, py(v), 22, C.mute, { a: a * .9, al: 'r', g: 'ax', wt: 600, f: 'in' });
    }
    for (const m of [30, 60, 90, 120, 150, 180]) K.text(String(m), px(m), Y0 + 32, 22, C.mute, { a: a * .9, g: 'ax', wt: 600, f: 'in' });
    K.text('minutes after the first sip', (X0 + X1) / 2, Y0 + 72, 24, C.mute, { a, f: 'in', wt: 700, g: 'ax' });
    K.text('blood alcohol, mg/dL', 190, (Y0 + Y1) / 2, 24, C.mute, { a, f: 'in', wt: 700, g: 'ax', max: 230 });
  }
  const curve = (peak, tp, col, name, show) => {
    if (show <= .01) return;
    const c = K.ctx; if (!c) return;
    c.save(); c.globalAlpha = show; c.strokeStyle = col; c.lineWidth = 5; c.lineJoin = 'round'; c.beginPath();
    const end = TMAX * show;
    for (let m = 0; m <= end; m += 2) {
      const v = m <= tp ? peak * Math.pow(m / tp, .85) : Math.max(0, peak - (m - tp) * 0.25);
      const X = px(m), Y = py(v); m === 0 ? c.moveTo(X, Y) : c.lineTo(X, Y);
    }
    c.stroke(); c.restore();
    if (show > .5) {
      const aa = K.clamp((show - .5) * 3);
      K.ctx && (() => { const c2 = K.ctx; c2.save(); c2.globalAlpha = aa; c2.fillStyle = col; c2.beginPath(); c2.arc(px(tp), py(peak), 8, 0, 7); c2.fill(); c2.restore(); })();
      K.line2([px(tp), py(peak)], [px(tp), Y0], col, 2, aa * .45, [7, 7]);
    }
  };
  const gr = K.ramp(t, t0(i + 1) + .6, t0(i + 1) + 3.6);
  curve(77.4, 36, C.gold, 'vodka', gr);
  curve(61.7, 54, C.violet, 'wine', gr * .96);
  curve(50.3, 62, C.blue, 'beer', gr * .92);
  if (gr > .5) {                                   // legend: drink, peak, time to peak
    const aa = K.clamp((gr - .5) * 3) * a;
    K.box(1410, 242, 470, 212, 16, 'rgba(6,12,30,.80)', 'rgba(255,255,255,.10)', 2, aa);
    [['VODKA/TONIC', '77.4', '36 min', C.gold], ['WINE', '61.7', '54 min', C.violet], ['BEER', '50.3', '62 min', C.blue]]
      .forEach(([n, v, m, col], k) => {
        const yy = 302 + k * 46;
        K.line2([1436, yy], [1486, yy], col, 5, aa);
        K.text(n, 1502, yy, 23, col, { a: aa, al: 'l', g: 'leg' });
        K.text(v, 1752, yy, 23, C.white, { a: aa, al: 'r', g: 'leg' });
        K.text(m, 1858, yy, 22, C.mute, { a: aa, al: 'r', f: 'in', wt: 700, g: 'leg' });
      });
    K.text('peak, mg/dL, and when', 1645, 432, 21, C.mute, { a: aa, f: 'in', wt: 600, g: 'leg2' });
  }

  const ad = K.win(t, t0(i + 1), Z('peak'), .35, .5);
  if (ad > .01) {
    panel(1410, 492, 470, 212, ad, 'EVERY MAN DRANK THE SAME');
    K.text('35 g of alcohol in 20 minutes', 1645, 594, 25, C.white, { a: ad, max: 430, g: 'dose' });
    K.text('two and a half standard drinks, for a 70 kg person', 1645, 644, 20, C.mute, { a: ad, f: 'in', wt: 600, max: 430, g: 'dose' });
  }
  K.source(SRC.peak, K.win(t, A('peak') + .4, Z('peak'), .5, .5));
}

function sLiver(t) {
  const i = IDX.liver[0];
  vis(groups.brain, 0); vis(groups.skin, 0);
  vis(groups.gut, K.mix(t, A('liver'), A('liver') + 1.2) * .5);
  vis(groups.liver, K.mix(t, A('liver') - .3, A('liver') + 1));
  vis(groups.heart, .25); vis(groups.extra, .3); vis(groups.kidneys, .2); vis(groups.lungs, 0);
  hot(['FMA7197'], K.win(t, t0(i), Z('liver'), .8, 1) * .55, C.gold);
  const [p, l] = cam(CEN.liver, 4.6, 8 + 14 * K.ramp(t, A('liver'), Z('liver')), .1);
  window.draw3(scene, p, l, 34);
  const pl = window.proj(CEN.liver.x, CEN.liver.y + .3, CEN.liver.z + .7);
  K.label('liver', pl[0] - 180, pl[1] - 140, 28, C.gold, pl[0], pl[1], { a: K.win(t, t0(i) + .3, t1(i + 2), .4, .6), g: 'lab', al: 'r' });

  // where the alcohol goes: 90 / 10
  const a1 = K.win(t, t0(i + 1), t1(i + 3) + .4, .35, .6);
  if (a1 > .01) {
    panel(1230, 250, 610, 250, a1, 'WHERE THE ALCOHOL GOES');
    const bx = 1270, bw = 530, by = 350;
    const u = K.ramp(t, t0(i + 1), t0(i + 1) + 1.6);
    K.box(bx, by, bw, 46, 10, 'rgba(255,255,255,.08)', null, 0, a1);
    K.box(bx, by, bw * .9 * u, 46, 10, C.gold, null, 0, a1);
    K.text('90% broken down, nearly all in the liver', 1535, 420, 24, C.white, { a: a1, max: 540, g: 'go' });
    K.text('under 10% leaves in breath, sweat and urine', 1535, 458, 23, C.blue,
      { a: K.win(t, t0(i + 2), t1(i + 3) + .4, .35, .6), max: 540, f: 'in', wt: 700, g: 'go' });
  }
  // the fixed rate
  const a2 = K.win(t, t0(i + 3), Z('liver'), .35, .5);
  if (a2 > .01) {
    panel(1230, 540, 610, 250, a2, 'AND IT WILL NOT GO FASTER');
    K.text('7 g', 1380, 650, 72, C.gold, { a: a2, g: 'rate' });
    K.text('an hour', 1380, 706, 24, C.mute, { a: a2, f: 'in', wt: 600, g: 'rate' });
    K.text('= half a standard drink', 1660, 650, 26, C.white, { a: a2, max: 300, g: 'rate' });
    K.text('for a 70 kg person; 3 to 4 fold variation between people', 1535, 752, 21, C.mute,
      { a: K.win(t, t0(i + 4), Z('liver'), .35, .5), max: 560, f: 'in', wt: 600, g: 'rate' });
  }
  // the quote
  const a3 = K.win(t, at(i + 5, 'coffee'), Z('liver'), .3, .45);
  if (a3 > .01) {
    K.box(130, 620, 940, 190, 18, 'rgba(255,95,122,.10)', C.red, 2, a3);
    K.text('"There are no quick cures - only time will help."', 600, 686, 32, C.white, { a: a3, max: 860, g: 'quote' });
    K.text('National Institute on Alcohol Abuse and Alcoholism', 600, 758, 23, C.mute, { a: a3, f: 'in', wt: 700, g: 'quote' });
  }
  K.source(SRC.liver, K.win(t, A('liver') + .4, Z('liver'), .5, .5));
}

function sFlush(t) {
  const i = IDX.flush[0];
  vis(groups.liver, 1); vis(groups.gut, .25); vis(groups.skin, 0);
  vis(groups.heart, .2); vis(groups.extra, .2); vis(groups.kidneys, .15);
  const [p, l] = cam(CEN.liver, 6.4, 24, .4);
  window.draw3(scene, p, l, 33);
  K.shade(0, H, .62, .62);

  const y = 420, a = K.win(t, t0(i), Z('flush'), .4, .5);
  const step = (x, name, sub, col, al) => {
    if (al <= .01) return;
    K.box(x - 190, y - 85, 380, 170, 18, C.panel, col, 3, al);
    K.text(name, x, y - 24, 32, col, { a: al, g: 'st' });
    K.text(sub, x, y + 32, 22, C.mute, { a: al, f: 'in', wt: 600, max: 330, g: 'st' });
  };
  const a1 = K.win(t, t0(i), Z('flush'), .4, .5);
  const a2 = K.win(t, at(i + 1, 'acetaldehyde'), Z('flush'), .35, .5);
  const a3 = K.win(t, at(i + 2, 'clears'), Z('flush'), .35, .5);
  step(390, 'ALCOHOL', 'what you drank', C.white, a1);
  step(960, 'ACETALDEHYDE', 'damages DNA, causes cancer in people', C.red, a2);
  step(1530, 'ACETATE', 'harmless, used for energy', C.green, a3);
  K.arrow([600, y], [750, y], C.mute, 4, a2);
  K.arrow([1170, y], [1320, y], C.mute, 4, a3);
  K.text('step one', 675, y - 44, 22, C.mute, { a: a2, f: 'in', wt: 700, g: 'st2' });
  K.text('step two', 1245, y - 44, 22, C.mute, { a: a3, f: 'in', wt: 700, g: 'st2' });

  const a4 = K.win(t, at(i + 3, 'variant'), Z('flush'), .3, .45);
  if (a4 > .01) {
    K.ctx && (() => { const c = K.ctx; c.save(); c.globalAlpha = a4; c.strokeStyle = C.red; c.lineWidth = 7; c.lineCap = 'round';
      c.beginPath(); c.moveTo(1215, y - 30); c.lineTo(1275, y + 30); c.moveTo(1275, y - 30); c.lineTo(1215, y + 30); c.stroke(); c.restore(); })();
    K.box(560, 640, 800, 210, 18, 'rgba(10,14,32,.88)', C.red, 2, a4);
    K.text('over 100-fold less activity', 960, 700, 34, C.red, { a: a4, g: 'fl' });
    K.text('in carriers of the common East Asian variant of the second enzyme', 960, 756, 24, C.white, { a: a4, max: 720, g: 'fl' });
    K.text('flushing, nausea, a racing heart - acetaldehyde the body cannot clear fast enough', 960, 810, 22, C.mute,
      { a: K.win(t, t0(i + 4), Z('flush'), .3, .45), max: 740, f: 'in', wt: 600, g: 'fl' });
  }
  const a5 = K.win(t, at(i + 5, 'counts'), Z('flush'), .3, .45);
  if (a5 > .01) {
    K.chip('at least 540 million people, about 8% of the world in 2009', W / 2, 200, 30, 'rgba(255,213,74,.16)', C.gold, { a: a5, g: 'fl2' });
  }
  K.source(SRC.flush, K.win(t, A('flush') + .4, Z('flush'), .5, .5));
}

function sWater(t) {
  const i = IDX.water[0];
  vis(groups.liver, 1 - K.mix(t, A('water'), A('water') + 1.2));
  vis(groups.gut, .18); vis(groups.skin, 0); vis(groups.heart, .18); vis(groups.extra, .15);
  vis(groups.kidneys, K.mix(t, A('water') - .3, A('water') + 1));
  hot(['FMA7204', 'FMA7205'], K.win(t, t0(i), t1(i) + 1, .5, .8) * .8, C.gold);
  const [p, l] = cam(CEN.kidney, 5.0, 170 + 12 * K.ramp(t, A('water'), Z('water')), .2);
  window.draw3(scene, p, l, 34);
  const pk = window.proj(-.66, 10.51, .2), pb = window.proj(-.01, 8.16, .5);
  K.label('kidneys', pk[0] - 150, pk[1] - 90, 26, C.gold, pk[0], pk[1], { a: K.win(t, t0(i) + .4, Z('water') - .3, .4, .5), g: 'lab', al: 'r' });


  const a1 = K.win(t, t0(i) + .3, Z('water'), .35, .5);
  if (a1 > .01) {
    panel(1150, 250, 690, 200, a1, 'WHILE BLOOD ALCOHOL IS RISING');
    K.text('alcohol suppresses the hormone that tells the kidneys to hold water', 1495, 360, 26, C.white, { a: a1, max: 620, g: 'w1' });
  }
  const a2 = K.win(t, t0(i + 1), Z('water'), .35, .5);
  if (a2 > .01) {
    panel(1150, 480, 690, 330, a2, 'BUT IN A CONTROLLED TRIAL');
    const bar = (yy, lab, w, col, al) => {
      K.box(1200, yy, 560, 10, 5, 'rgba(255,255,255,.08)', null, 0, al);
      K.box(1200, yy, 560 * w, 10, 5, col, null, 0, al);
      K.text(lab, 1200, yy - 26, 23, C.white, { a: al, al: 'l', max: 560, g: 'w2' });
    };
    bar(600, 'wine or spirits: a short, small rise', .45, C.gold, a2);
    bar(700, 'beer: no different from alcohol-free beer', 0, C.blue, K.win(t, t0(i + 2), Z('water'), .3, .45));
    K.text('30 g of alcohol, elderly men, urine measured hourly for four hours', 1495, 770, 21, C.mute, { a: a2, max: 620, f: 'in', wt: 600, g: 'w2' });
  }
  const a3 = K.win(t, t0(i + 3), Z('water'), .3, .45);
  if (a3 > .01) K.chip('in seven men, the hormone did not track the extra urine', W / 2 - 330, H - 230, 27, 'rgba(90,169,255,.16)', C.blue, { a: a3, g: 'w3' });
  K.source(SRC.water, K.win(t, A('water') + .4, Z('water'), .5, .5));
}

function sHeart(t) {
  const i = IDX.heart[0];
  vis(groups.kidneys, 1 - K.mix(t, A('heart'), A('heart') + 1.2));
  vis(groups.gut, .12); vis(groups.liver, .15); vis(groups.skin, 0); vis(groups.extra, .1);
  vis(groups.lungs, .18 * K.mix(t, A('heart'), A('heart') + 1.4));
  vis(groups.heart, K.mix(t, A('heart') - .3, A('heart') + 1));
  const beat = 1 + .018 * Math.sin(t * 7.2) * K.ramp(t, A('heart'), A('heart') + 1);
  if (M['FMA7274']) M['FMA7274'].scale.setScalar(beat);
  hot(['FMA7274'], (.35 + .25 * Math.sin(t * 7.2)) * K.win(t, A('heart'), Z('heart'), .6, .8), C.red);
  const [p, l] = cam(CEN.heart, 4.2, 14 + 16 * K.ramp(t, A('heart'), Z('heart')), .05);
  window.draw3(scene, p, l, 34);

  const a1 = K.win(t, t0(i), t1(i + 1), .35, .6);
  if (a1 > .01) {
    panel(1140, 230, 700, 345, a1, 'RECOVERY IN THE FIRST 3 HOURS OF SLEEP');
    const u = K.ramp(t, t0(i) + .6, t0(i) + 3.2);
    [['low', 9.3, C.blue], ['moderate', 24.0, C.amber], ['high', 39.2, C.red]].forEach(([lab, v, col], k) => {
      const yy = 330 + k * 72, w = 460 * (v / 45) * u;
      K.box(1290, yy, 460, 30, 8, 'rgba(255,255,255,.07)', null, 0, a1);
      K.box(1290, yy, w, 30, 8, col, null, 0, a1);
      K.text(lab, 1270, yy + 15, 22, C.white, { a: a1, al: 'r', g: 'hr' });
      if (u > .45) K.text('-' + v.toFixed(1), 1826, yy + 15, 24, col, { a: a1, al: 'r', g: 'hr' });
    });
    K.text('percentage points, 4,098 people wearing monitors', 1490, 522, 22, C.mute, { a: a1, max: 640, f: 'in', wt: 600, g: 'hr' });
    K.text('low is up to 0.25 g/kg, high is over 0.75 g/kg', 1490, 552, 22, C.mute, { a: a1, max: 640, f: 'in', wt: 600, g: 'hr' });
  }
  const a2 = K.win(t, t0(i + 1), t1(i + 3) + .3, .35, .6);
  if (a2 > .01) {
    panel(1140, 590, 700, 280, a2, 'IN 100 PATIENTS WHO ALREADY HAD AF');
    K.text('2.0x', 1300, 700, 54, C.amber, { a: a2, g: 'af' });
    K.text('after 1 drink', 1300, 752, 22, C.mute, { a: a2, f: 'in', wt: 600, g: 'af' });
    const a2b = K.win(t, t0(i + 2), t1(i + 3) + .3, .3, .5);
    K.text('3.6x', 1660, 700, 54, C.red, { a: a2b, g: 'af' });
    K.text('after 2 or more', 1660, 752, 22, C.mute, { a: a2b, f: 'in', wt: 600, g: 'af' });
    K.text('odds of an episode in the next four hours', 1490, 806, 22, C.mute, { a: a2, max: 640, f: 'in', wt: 600, g: 'af' });
    K.text('may not apply to people without it', 1490, 844, 22, C.amber, { a: K.win(t, t0(i + 3) - .4, t1(i + 3) + 1.4, .3, .5), max: 640, f: 'in', wt: 700, g: 'af' });
  }
  const a3 = K.win(t, t0(i + 4), Z('heart'), .35, .5);
  if (a3 > .01) {
    K.box(120, 250, 880, 220, 18, 'rgba(10,14,32,.88)', C.red, 2, a3);
    K.text('"HOLIDAY HEART", 1978', 560, 318, 34, C.red, { a: a3, g: 'hh' });
    K.text('a rhythm disturbance, most often atrial fibrillation, in healthy people after binge drinking', 560, 400, 24, C.white, { a: a3, max: 800, g: 'hh' });
  }
  K.source(SRC.heart, K.win(t, A('heart') + .4, Z('heart'), .5, .5));
}

function sSleep(t) {
  const i = IDX.sleep[0];
  vis(groups.heart, 1 - K.mix(t, A('sleep'), A('sleep') + 1.2));
  vis(groups.lungs, 0); vis(groups.gut, .1); vis(groups.liver, .12); vis(groups.skin, 0);
  vis(groups.brain, K.mix(t, A('sleep') - .3, A('sleep') + 1));
  hot(BRAIN_CORTEX, .25 * K.win(t, A('sleep'), Z('sleep'), .8, .8), C.violet);
  const [p, l] = cam(CEN.brain, 4.8, 200 + 14 * K.ramp(t, A('sleep'), Z('sleep')), .1);
  window.draw3(scene, p, l, 34);
  K.shade(H, H - 520, .5, 0);

  const a = K.win(t, t0(i) + .3, Z('sleep'), .4, .5);
  if (a > .01) {
    panel(1060, 230, 790, 420, a, 'A NIGHT, DRAWN AS A SLEEP CHART');
    const X0 = 1160, X1 = 1820, Y = 420, rows = ['awake', 'dream', 'light', 'deep'];
    rows.forEach((r, k) => K.text(r, X0 - 14, Y - 60 + k * 54, 21, C.mute, { a, al: 'r', g: 'sl', f: 'in', wt: 600 }));
    const blocks = [   // illustration: first half consolidated, dream pushed back, second half broken
      [0, .12, 2], [.12, .34, 3], [.34, .46, 2], [.46, .56, 1], [.56, .66, 2], [.66, .72, 0],
      [.72, .80, 1], [.80, .86, 0], [.86, .93, 2], [.93, 1, 0],
    ];
    const u = K.ramp(t, t0(i) + .5, t0(i) + 3);
    blocks.forEach(([b0, b1, lev]) => {
      if (b0 > u) return;
      const x = X0 + (X1 - X0) * b0, w = (X1 - X0) * (Math.min(b1, u) - b0);
      K.box(x, Y - 76 + lev * 54, Math.max(2, w), 34, 7, lev === 1 ? C.violet : lev === 0 ? 'rgba(255,95,122,.75)' : 'rgba(90,169,255,.45)', null, 0, a);
    });
    K.text('first half: deeper', 1280, 610, 22, C.blue, { a, f: 'in', wt: 700, g: 'sl2' });
    K.text('second half: broken up', 1660, 610, 22, C.red, { a: K.win(t, t0(i + 2), Z('sleep'), .3, .45), f: 'in', wt: 700, g: 'sl2' });
    K.text('illustration, not measured data', 1455, 648, 19, C.mute, { a, f: 'in', wt: 600, g: 'sl2' });
  }
  const a2 = K.win(t, t0(i + 1), Z('sleep'), .35, .5);
  if (a2 > .01) {
    K.box(110, 300, 830, 250, 18, C.panel, 'rgba(255,255,255,.10)', 2, a2);
    K.text('27 studies', 525, 370, 44, C.gold, { a: a2, g: 'rv' });
    K.text('dream sleep already disrupted at about two standard drinks, and worse with every step up', 525, 460, 25, C.white, { a: a2, max: 740, g: 'rv' });
  }
  const a3 = K.win(t, t0(i), t1(i) + .4, .3, .5);
  if (a3 > .01) {
    K.chip('falling asleep faster: only at about five drinks', W / 2 - 420, 200, 26, 'rgba(255,213,74,.16)', C.gold, { a: a3, g: 'rv2' });
    K.text('an older review reported it at every dose', W / 2 - 420, 250, 22, C.mute, { a: a3, f: 'in', wt: 600, max: 700, g: 'rv2' });
  }
  K.source(SRC.sleep, K.win(t, A('sleep') + .4, Z('sleep'), .5, .5));
}

function sHangover(t) {
  const i = IDX.hangover[0];
  vis(groups.brain, 1); vis(groups.liver, .35); vis(groups.skin, 0);
  hot(BRAIN_CORTEX, .3 * K.win(t, A('hangover'), Z('hangover'), .8, .8), C.red);
  const [p, l] = cam(CEN.brain, 5.2, 150 + 18 * K.ramp(t, A('hangover'), Z('hangover')), .1);
  window.draw3(scene, p, l, 34);
  K.shade(0, H, .6, .6);

  const X0 = 180, X1 = 1120, Y0 = 760, Y1 = 330;
  const a = K.win(t, t0(i), Z('hangover'), .4, .5);
  if (a > .01) {
    K.line2([X0, Y0], [X1, Y0], 'rgba(255,255,255,.18)', 2, a);
    K.text('blood alcohol', X0 - 10, Y1 - 30, 24, C.mute, { a, al: 'l', f: 'in', wt: 700, g: 'hg' });
    const u = K.ramp(t, t0(i), t0(i) + 3.4);
    const c = K.ctx;
    if (c) {
      c.save(); c.globalAlpha = a; c.strokeStyle = C.gold; c.lineWidth = 5; c.beginPath();
      for (let k = 0; k <= 100 * u; k++) {
        const f = k / 100, v = f < .18 ? f / .18 : Math.max(0, 1 - (f - .18) / .62);
        const X = X0 + (X1 - X0) * f, Y = Y0 - (Y0 - Y1) * v;
        k === 0 ? c.moveTo(X, Y) : c.lineTo(X, Y);
      }
      c.stroke(); c.restore();
    }
    const zx = X0 + (X1 - X0) * .80;
    const az = K.win(t, t0(i + 1), Z('hangover'), .35, .5);
    K.box(zx, Y1 - 10, X1 - zx, Y0 - Y1 + 10, 10, 'rgba(255,95,122,.16)', C.red, 2, az);
    K.text('the hangover starts here', zx + 110, Y1 - 50, 25, C.red, { a: az, max: 300, g: 'hg2' });
    K.text('when blood alcohol approaches zero', (X0 + X1) / 2, Y0 + 50, 23, C.white, { a: az, max: 620, f: 'in', wt: 700, g: 'hg2' });
  }
  const a2 = K.win(t, t0(i + 2), Z('hangover'), .35, .5);
  if (a2 > .01) {
    panel(1260, 250, 580, 300, a2, 'WHAT TRACKS SEVERITY');
    ['interleukin 6', 'TNF-alpha', 'C-reactive protein'].forEach((s, k) =>
      K.chip(s, 1550, 350 + k * 66, 26, 'rgba(255,95,122,.14)', C.red, { a: a2, g: 'inf' }));
    K.text('inflammation markers in the blood', 1550, 520, 22, C.mute, { a: a2, max: 520, f: 'in', wt: 600, g: 'inf' });
  }
  const a3 = K.win(t, t0(i + 3), Z('hangover'), .35, .5);
  if (a3 > .01) {
    panel(1260, 590, 580, 270, a3, 'THE NEXT DAY');
    K.text('19 studies, 1,163 people', 1550, 690, 30, C.white, { a: a3, max: 520, g: 'nd' });
    K.text('attention and driving still measurably worse, with blood alcohol already under 0.02%', 1550, 780, 22, C.mute, { a: a3, max: 520, f: 'in', wt: 600, g: 'nd' });
  }
  K.source(SRC.hangover, K.win(t, A('hangover') + .4, Z('hangover'), .5, .5));
}

function sMyths(t) {
  const i = IDX.myths[0];
  vis(groups.brain, 1 - K.mix(t, A('myths'), A('myths') + 1));
  vis(groups.liver, .3); vis(groups.gut, .2); vis(groups.skin, 0);
  const [p, l] = cam(CEN.body, 24, 200, 1.2);
  window.draw3(scene, p, l, 31);
  K.shade(0, H, .66, .66);

  const a1 = K.win(t, t0(i), Z('myths'), .4, .5);
  const glassPair = (x, first, second, al) => {
    if (al <= .01) return;
    K.box(x - 250, 300, 500, 220, 18, C.panel, 'rgba(255,255,255,.10)', 2, al);
    K.text(first + '  then  ' + second, x, 370, 30, C.white, { a: al, g: 'my' });
    K.box(x - 180, 430, 360, 22, 11, 'rgba(255,255,255,.08)', null, 0, al);
    K.box(x - 180, 430, 360 * .62, 22, 11, C.amber, null, 0, al);
    K.text('hangover, next morning', x, 486, 21, C.mute, { a: al, f: 'in', wt: 600, g: 'my' });
  };
  glassPair(W / 2 - 330, 'BEER', 'WINE', a1);
  glassPair(W / 2 + 330, 'WINE', 'BEER', a1);
  const a2 = K.win(t, t0(i + 1), Z('myths'), .3, .45);
  if (a2 > .01) {
    K.chip('no difference', W / 2, 580, 34, 'rgba(57,217,138,.16)', C.green, { a: a2, g: 'my2' });
    K.text('what did predict it: how drunk people felt, and whether they vomited', W / 2, 650, 26, C.white, { a: a2, max: 900, g: 'my2' });
    K.text('62 of 90 people drank both orders, to the same breath alcohol', W / 2, 700, 22, C.mute, { a: a2, max: 900, f: 'in', wt: 600, g: 'my2' });
  }
  const a3 = K.win(t, t0(i + 2), Z('myths'), .3, .45);
  if (a3 > .01) {
    const cross = (x, lab) => {
      K.box(x - 150, 760, 300, 110, 14, 'rgba(255,95,122,.10)', C.red, 2, a3);
      K.text(lab, x, 815, 26, C.white, { a: a3, g: 'my3' });
      K.ctx && (() => { const c = K.ctx; c.save(); c.globalAlpha = a3 * .8; c.strokeStyle = C.red; c.lineWidth = 5; c.lineCap = 'round';
        c.beginPath(); c.moveTo(x - 120, 785); c.lineTo(x + 120, 845); c.stroke(); c.restore(); })();
    };
    cross(W / 2 - 420, 'hot coffee'); cross(W / 2, 'cold shower'); cross(W / 2 + 420, 'a long walk');
    K.text('NIAAA: there are no quick cures, only time will help', W / 2, 726, 23, C.mute, { a: a3, max: 1100, f: 'in', wt: 600, g: 'my3' });
  }
  K.source(SRC.myths, K.win(t, A('myths') + .4, Z('myths'), .5, .5));
}

function sEnd(t) {
  const i = IDX.end[0];
  vis(groups.skin, .9 * K.mix(t, A('end'), A('end') + 1.4));
  vis(groups.brain, 1); vis(groups.gut, 1); vis(groups.liver, 1); vis(groups.heart, 1);
  vis(groups.kidneys, 1); vis(groups.lungs, .6); vis(groups.extra, .7);
  const [p, l] = cam(CEN.body, 23, 200 + 22 * K.ramp(t, A('end'), TOTAL), 1.2);
  window.draw3(scene, p, l, 31);
  K.shade(0, 420, .6, 0); K.shade(H, H - 420, .6, 0);

  const a1 = K.win(t, t0(i), TOTAL, .4, 9);
  if (a1 > .01) {
    K.text('NOBODY KNOWS EXACTLY WHAT CAUSES A HANGOVER', W / 2, 150, 40, C.white, { a: a1, max: 1500, g: 'end', st: 4 });
    K.text('which is why nothing reliably ends one early', W / 2, 212, 28, C.gold, { a: K.win(t, t0(i + 1) - .8, TOTAL, .35, 9), f: 'in', wt: 700, g: 'end' });
  }
  const a2 = K.win(t, t0(i + 2) - .3, TOTAL, .35, 9);
  if (a2 > .01) {
    K.box(W / 2 - 620, 744, 1240, 150, 20, 'rgba(255,213,74,.12)', C.gold, 2, a2);
    K.text('Which hour surprised you most?', W / 2, 796, 36, C.white, { a: a2, g: 'end2' });
    K.text('minute 6, hour 1, or hour 8 - tell me in the comments', W / 2, 854, 26, C.gold, { a: a2, f: 'in', wt: 700, g: 'end2' });
  }
  K.source(SRC.end, K.win(t, A('end') + .4, TOTAL, .5, 9));
}

const DRAW = { hook: sHook, stomach: sStomach, brain: sBrain, peak: sPeak, liver: sLiver, flush: sFlush,
  water: sWater, heart: sHeart, sleep: sSleep, hangover: sHangover, myths: sMyths, end: sEnd };

// ---------------------------------------------------------------- the frame
export function frame(t) {
  const ctx = K.ctx;
  if (ctx) { ctx.fillStyle = C.bg; ctx.fillRect(0, 0, W, H); }
  const sc = sceneAt(t);
  DRAW[sc](t);
  const title = CHAP[sc];
  if (title) K.chapter(title, t, A(sc) + .2, Z(sc) - .2, { x: 330, y: 56, size: 26 });
  clockHUD(t);
  K.brand(.42);
  caption(t);
}

export function thumb() {
  const c = document.createElement('canvas'); c.width = 1280; c.height = 720;
  const g = c.getContext('2d');
  // a clean anatomy plate: no caption, no clock, no chart, no chapter chip
  const ctx = K.ctx;
  ctx.fillStyle = C.bg; ctx.fillRect(0, 0, W, H);
  vis(groups.brain, 0); vis(groups.skin, 0); vis(groups.lungs, .18);
  vis(groups.gut, .42); vis(groups.liver, 1); vis(groups.heart, .5);
  vis(groups.extra, .3); vis(groups.kidneys, .22);
  hot(['FMA7197'], .74, C.gold);
  const [p, l] = cam(CEN.liver, 5.2, 16, .30);
  window.draw3(scene, p, l, 34);
  g.drawImage(window.canvas, 0, 0, 1280, 720);
  // darken top and bottom so the words carry
  const vg = g.createLinearGradient(0, 0, 0, 720);
  vg.addColorStop(0, 'rgba(4,8,20,.84)'); vg.addColorStop(.40, 'rgba(4,8,20,.20)');
  vg.addColorStop(.62, 'rgba(4,8,20,.58)'); vg.addColorStop(1, 'rgba(4,8,20,.90)');
  g.fillStyle = vg; g.fillRect(0, 0, 1280, 720);
  const save = K.ctx; K.useCtx(g);
  K.text('ALCOHOL', 640, 136, 124, C.white, { st: 9, glow: 'rgba(255,95,122,.45)' });
  K.text('HOUR BY HOUR', 640, 252, 88, C.gold, { st: 7 });
  K.box(236, 452, 808, 124, 22, 'rgba(9,16,38,.92)', C.gold, 5);
  K.text('36 min to peak, 7 g an hour out', 640, 514, 46, C.white);
  K.text('every number from a study', 640, 638, 34, 'rgba(190,205,235,.92)', { f: 'in', wt: 700 });
  K.useCtx(save);
  return c.toDataURL('image/jpeg', 0.93).split(',')[1];
}

