// BodyScope renderer: three.js + Canvas 2D in headless Chromium, frames piped to ffmpeg. No Blender.
//   node render.js <ep> shots <t..>      single frames  -> <work>/shots/<t>.jpg
//   node render.js <ep> audit            every text on screen, 10x a second -> <ep>/build/text_audit.json
//   node render.js <ep> segs <n> [i..]   the video in 5 s pieces -> <work>/segs/seg_XXX.mp4
//   node render.js <ep> thumb            the cover (1280x720, or 1080x1920 for Shorts) -> <ep>/thumbnail.jpg
// Needs three (THREE_DIR, default /tmp/ms_engine/node_modules), Playwright Chromium, and the decimated
// atlas meshes in ATLAS_DIR (default /tmp/bs_work/dec).
const http = require('http'), fs = require('fs'), path = require('path'), { spawn } = require('child_process');
let pw; for (const m of ['playwright', '/opt/node-tools/node_modules/playwright']) { try { pw = require(m); break; } catch (e) { } }
const EP = path.resolve(process.argv[2]), MODE = process.argv[3], ARG = process.argv.slice(4);
const ROOT = path.resolve(__dirname, '../..'), THREE_DIR = process.env.THREE_DIR || '/tmp/ms_engine/node_modules';
const ATLAS = process.env.ATLAS_DIR || '/tmp/bs_work/dec';
const WORK = process.env.BS_WORK || path.join('/tmp/bs_render', path.basename(EP)), SEG_FRAMES = 150;
const FLAGS = ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--disable-dev-shm-usage'];
const TLJ = path.join(EP, 'build', 'timeline.json'), TLO = fs.existsSync(TLJ) ? JSON.parse(fs.readFileSync(TLJ)) : {}, VW = TLO.w || 1920, VH = TLO.h || 1080;
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.jpg': 'image/jpeg', '.png': 'image/png', '.ttf': 'font/ttf', '.stl': 'model/stl' };
const map = u => u === '/' ? path.join(__dirname, 'index.html')
  : u.startsWith('/three/') ? path.join(THREE_DIR, u.slice(7))
  : u.startsWith('/kit/') ? path.join(__dirname, u.slice(5))
  : u.startsWith('/atlas/') ? path.join(ATLAS, u.slice(7))
  : u.startsWith('/fonts/') ? path.join(ROOT, 'assets/fonts', u.slice(7))
  : u.startsWith('/episode/') ? path.join(EP, u.slice(9)) : path.join(__dirname, u);
const serve = () => new Promise(ok => {
  const s = http.createServer((q, a) => {
    const f = map(decodeURIComponent(q.url.split('?')[0]));
    if (!fs.existsSync(f) || fs.statSync(f).isDirectory()) { console.log('404', q.url); a.writeHead(404); return a.end('no'); }
    a.writeHead(200, { 'content-type': TYPES[path.extname(f)] || 'application/octet-stream', 'access-control-allow-origin': '*' });
    fs.createReadStream(f).pipe(a);
  }).listen(0, '127.0.0.1', () => ok(s));
});
async function page(port) {
  const b = await pw.chromium.launch({ args: FLAGS }), p = await b.newPage({ viewport: { width: VW, height: VH } });
  p.on('pageerror', e => console.log('PAGE ERROR', e.message));
  p.on('console', m => { if (m.type() === 'error' || m.text().startsWith('FAILED') || m.text().startsWith('LOG')) console.log(m.text().slice(0, 600)); });
  await p.goto(`http://127.0.0.1:${port}/`);
  await p.waitForFunction('window.READY || window.FAILED', null, { timeout: 180000 });
  if (await p.evaluate('window.FAILED')) { console.log(await p.evaluate('window.FAILED')); process.exit(1); }
  return [b, p];
}
(async () => {
  const srv = await serve(), port = srv.address().port;
  for (const d of ['shots', 'segs']) fs.mkdirSync(path.join(WORK, d), { recursive: true });
  if (MODE === 'shots') {
    const ts = ARG.map(Number), n = Math.min(3, ts.length);
    await Promise.all([...Array(n).keys()].map(async w => {
      const [b, p] = await page(port);
      for (let i = w; i < ts.length; i += n) { const d = await p.evaluate(t => grab(t), ts[i]); fs.writeFileSync(path.join(WORK, 'shots', `${ts[i]}.jpg`), Buffer.from(d, 'base64')); console.log('shot', ts[i]); }
      await b.close();
    }));
  } else if (MODE === 'thumb') {
    const [b, p] = await page(port);
    fs.writeFileSync(path.join(EP, 'thumbnail.jpg'), Buffer.from(await p.evaluate(() => thumb()), 'base64')); await b.close(); console.log('thumbnail written');
  } else if (MODE === 'audit') {
    const part = await Promise.all([0, 1, 2, 3].map(async w => {
      const [b, p] = await page(port);
      const n = await p.evaluate('Math.floor(TOTAL * 10)');
      const r = await p.evaluate(([a, z]) => audit(a, z), [Math.floor(n * w / 4), Math.floor(n * (w + 1) / 4)]);
      await b.close(); return r;
    }));
    const all = [].concat(...part).sort((a, b) => a[0] - b[0]);
    fs.writeFileSync(path.join(EP, 'build', 'text_audit.json'), JSON.stringify(all));
    console.log('audited', all.length);
  } else if (MODE === 'segs') {
    const [b0, p0] = await page(port), nf = await p0.evaluate('NFRAMES'), fps = await p0.evaluate('FPS'); await b0.close();
    const nseg = Math.ceil(nf / SEG_FRAMES), todo = ARG.length > 1 ? ARG.slice(1).map(Number) : [...Array(nseg).keys()], T0 = Date.now();
    let done = 0; const all = todo.length;
    await Promise.all([...Array(+ARG[0] || 4).keys()].map(async () => {
      let [b, p] = await page(port), mine = 0;
      while (todo.length) {
        const i = todo.shift(), a = i * SEG_FRAMES, z = Math.min(nf, a + SEG_FRAMES);
        const out = path.join(WORK, 'segs', `seg_${String(i).padStart(3, '0')}.mp4`), tmp = out.replace('.mp4', '.part.mp4');
        const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-c:v', 'mjpeg', '-r', String(fps), '-i', '-',
          '-vf', 'scale=in_range=pc:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p',
          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-g', '60', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', tmp]);
        ff.stderr.on('data', d => process.stdout.write(String(d).slice(0, 200)));
        for (let f = a; f < z; f++) if (!ff.stdin.write(Buffer.from(await p.evaluate(t => grab(t), f / fps), 'base64'))) await new Promise(r => ff.stdin.once('drain', r));
        ff.stdin.end(); await new Promise((r, j) => ff.on('close', c => c ? j(new Error('ffmpeg ' + c)) : r()));
        fs.renameSync(tmp, out); done++;
        console.log(`seg ${i} (${a}-${z - 1}) ${done}/${all} ${((Date.now() - T0) / 1000).toFixed(0)} s`);
        if (++mine % 8 === 0 && todo.length) { await b.close();[b, p] = await page(port); }
      }
      await b.close();
    }));
  }
  srv.close();
})().catch(e => { console.error(e); process.exit(1); });
