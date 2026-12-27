import path from 'node:path';
import fs from 'node:fs';
import { pathToFileURL } from 'node:url';
import { launchChrome } from '../.motionmaxxing/scripts/_cdp.mjs';

const url = pathToFileURL(path.resolve('d:/Kiffeur/launch-film/index.html')).href;
const b = await launchChrome({ args: ['--allow-file-access-from-files'] });
try {
  const p = await b.newPage({ width: 1920, height: 1080, scale: 1 });
  await p.goto(url, { timeout: 45000 });
  await p.eval('window.__ready', { timeout: 60000 });

  const seek = async (f) => {
    await p.eval(`window.__seek(${f / 60})`);
    await p.eval('new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)))');
  };
  const rect = async (sel) => p.eval(`(() => {
    const e = document.querySelector(${JSON.stringify(sel)});
    if (!e) return null;
    const r = e.getBoundingClientRect();
    const cs = getComputedStyle(e);
    return { x: +r.left.toFixed(1), y: +r.top.toFixed(1), x2: +r.right.toFixed(1), y2: +r.bottom.toFixed(1),
             w: +r.width.toFixed(1), h: +r.height.toFixed(1), cx: +((r.left+r.right)/2).toFixed(1), cy: +((r.top+r.bottom)/2).toFixed(1),
             fs: cs.fontSize };
  })()`);

  await seek(420);
  const motR = await rect('#s1b-mot');
  console.log('f420 #s1b-mot:', motR, 'red_dot:', +(motR.x + 94.3/529*motR.w).toFixed(1), +(motR.y + 17.1/120*motR.h).toFixed(1));

  await seek(1982);
  console.log('f1982 #f11-r-lamp:', await rect('#f11-r-lamp'));
  console.log('f1982 #f11-drawer:', await rect('#f11-drawer'));

  await seek(2272);
  console.log('f2272 #tile-culte:', await rect('#tile-culte'));
  console.log('f2272 #comp-stage-name:', await rect('#comp-stage-name'));

  await seek(2450);
  console.log('f2450 #comp-shoot:', await rect('#comp-shoot'));
  const chips = await p.eval(`[...document.querySelectorAll('.comp-foot .comp-row:nth-child(2) .comp-chip')].map(e => {
    const r = e.getBoundingClientRect();
    return { t: e.textContent, x: +r.left.toFixed(1), x2: +r.right.toFixed(1), y: +r.top.toFixed(1), y2: +r.bottom.toFixed(1), h: +r.height.toFixed(1) };
  })`);
  console.log('f2450 photo chips:', chips);
  console.log('f2450 #comp-told:', await rect('#comp-told'));

  await seek(3240);
  const logoR = await rect('#final-logo-img');
  console.log('f3240 #final-logo-img:', logoR, 'red_dot:', +(logoR.x + 334.3/769*logoR.w).toFixed(1), +(logoR.y + 125.1/340*logoR.h).toFixed(1));

  // Forward vs Backward seek pixel parity on f=195 (#s1a-dict)
  await seek(195);
  const pngFwd = await p.shot({ format: 'png' });
  await seek(3210);
  await seek(195);
  const pngRev = await p.shot({ format: 'png' });
  fs.mkdirSync('d:/Kiffeur/launch-film/audit_frames', { recursive: true });
  fs.writeFileSync('d:/Kiffeur/launch-film/audit_frames/seek_fwd_195.png', pngFwd);
  fs.writeFileSync('d:/Kiffeur/launch-film/audit_frames/seek_rev_195.png', pngRev);
  console.log('seek195 byte-identical fwd vs rev:', Buffer.compare(pngFwd, pngRev) === 0);

  // Motion.selfTest
  const st = await p.eval('Motion.selfTest(M, { samples: 24 })');
  console.log('SELFTEST:', JSON.stringify(st));
} finally {
  await b.close();
}
