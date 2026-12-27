import http from 'http';
import fs from 'fs';
import path from 'path';
import { execFileSync } from 'child_process';
import { createRequire } from 'module';

const require = createRequire(import.meta.url);
const { chromium } = require('C:/Users/t12lve/AppData/Roaming/npm/node_modules/@executeautomation/playwright-mcp-server/node_modules/playwright');

const ROOT = path.resolve('d:/Kiffeur');
const OUT_DIR = path.resolve('d:/Kiffeur/launch-film/youtube');
const CHROME = process.env.CHROME_PATH || 'C:/Users/t12lve/AppData/Local/ms-playwright/chromium-1255/chrome-win64/chrome.exe';

const MIME = {
  '.html': 'text/html; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.jpeg': 'image/jpeg',
  '.woff2': 'font/woff2',
  '.ttf': 'font/ttf',
  '.svg': 'image/svg+xml',
};

const server = http.createServer((req, res) => {
  const urlPath = decodeURIComponent(req.url.split('?')[0]);
  const filePath = path.join(ROOT, urlPath);
  if (!filePath.startsWith(ROOT) || !fs.existsSync(filePath) || fs.statSync(filePath).isDirectory()) {
    res.writeHead(404);
    res.end('Not found');
    return;
  }
  const ext = path.extname(filePath).toLowerCase();
  res.writeHead(200, { 'Content-Type': MIME[ext] || 'application/octet-stream' });
  fs.createReadStream(filePath).pipe(res);
});

await new Promise((resolve) => server.listen(0, '127.0.0.1', resolve));
const { port } = server.address();

const variants = [
  { id: 'a', name: 'thumbnail_A_you_looked' },
  { id: 'b', name: 'thumbnail_B_29_3d_jewels' },
  { id: 'c', name: 'thumbnail_C_gta6_mod_ecosystem' },
];

const browser = await chromium.launch({ executablePath: CHROME, headless: true });
const page = await browser.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 1 });

for (const v of variants) {
  const pngPath = path.join(OUT_DIR, `${v.name}.png`);
  await page.goto(`http://127.0.0.1:${port}/launch-film/youtube/render_thumbs.html?v=${v.id}`, { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(100);
  await page.screenshot({ path: pngPath, type: 'png' });
  console.log('Rendered:', pngPath);
}

await browser.close();
server.close();

const pyScript = `
import os
from PIL import Image, ImageDraw, ImageFont

out_dir = r"d:\\Kiffeur\\launch-film\\youtube"
names = [
    ("A — The Deadpan Wink", "thumbnail_A_you_looked"),
    ("B — Horology / 29 3D Jewels", "thumbnail_B_29_3d_jewels"),
    ("C — Mod Ecosystem / F11 + 4K", "thumbnail_C_gta6_mod_ecosystem"),
]

imgs = []
for label, base in names:
    png_p = os.path.join(out_dir, base + ".png")
    jpg_p = os.path.join(out_dir, base + ".jpg")
    im = Image.open(png_p).convert("RGB")
    assert im.size == (1280, 720), f"Unexpected size {im.size}"
    im.save(jpg_p, "JPEG", quality=94, subsampling=0, optimize=True)
    sz = os.path.getsize(jpg_p)
    print(f"{base}.jpg: {im.size}, {sz:,} bytes ({sz/1024:.1f} KB)")
    imgs.append((label, im))

sheet = Image.new("RGB", (1980, 620), (15, 15, 18))
draw = ImageDraw.Draw(sheet)
try:
    f_lbl = ImageFont.truetype(r"C:\\Windows\\Fonts\\arialbd.ttf", 22)
    f_badge = ImageFont.truetype(r"C:\\Windows\\Fonts\\arialbd.ttf", 18)
    f_sm = ImageFont.truetype(r"C:\\Windows\\Fonts\\arialbd.ttf", 11)
except Exception:
    f_lbl = f_badge = f_sm = ImageFont.load_default()

for i, (label, im) in enumerate(imgs):
    x = 20 + i * 650
    draw.text((x, 14), label, fill=(240, 236, 228), font=f_lbl)
    d_im = im.resize((630, 354), Image.LANCZOS)
    sheet.paste(d_im, (x, 48))
    bx1, by1, bx2, by2 = x + 630 - 58, 48 + 354 - 30, x + 630 - 8, 48 + 354 - 8
    draw.rounded_rectangle([bx1, by1, bx2, by2], radius=4, fill=(10, 10, 10))
    draw.text((bx1 + 8, by1 + 2), "0:56", fill=(255, 255, 255), font=f_badge)

    m_im = im.resize((280, 158), Image.LANCZOS)
    sheet.paste(m_im, (x, 422))
    mx1, my1, mx2, my2 = x + 280 - 36, 422 + 158 - 20, x + 280 - 5, 422 + 158 - 5
    draw.rounded_rectangle([mx1, my1, mx2, my2], radius=3, fill=(10, 10, 10))
    draw.text((mx1 + 5, my1 + 1), "0:56", fill=(255, 255, 255), font=f_sm)
    draw.text((x + 296, 432), "Mobile feed test\\n(280 px wide)\\nwith 0:56 badge", fill=(170, 174, 184), font=f_badge)

sheet.save(os.path.join(out_dir, "youtube_ABC_preview_sheet.jpg"), "JPEG", quality=92)
print("Saved preview sheet.")
`;

execFileSync('python', ['-c', pyScript], { stdio: 'inherit' });
