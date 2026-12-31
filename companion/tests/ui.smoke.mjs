// The interface in a real browser engine, with the pretend game of ui/mock.js. The bench is the one of ShutterSix Companion.
//   node tests/ui.smoke.mjs [folder for pictures]
// No package to install. Uses Edge, Chrome or Chromium; BROWSER=<path> picks another one.
import assert from "node:assert/strict";
import { spawn } from "node:child_process";
import { existsSync, mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { createServer } from "node:http";
import { tmpdir } from "node:os";
import { extname, join, normalize } from "node:path";
import { fileURLToPath } from "node:url";

const here = fileURLToPath(new URL("..", import.meta.url)), pictures = process.argv[2];
const csp = JSON.parse(readFileSync(join(here, "app/tauri.conf.json"), "utf8")).app.security.csp;
const TYPES = { ".html": "text/html", ".js": "text/javascript", ".css": "text/css", ".json": "application/json", ".woff2": "font/woff2", ".png": "image/png", ".jpg": "image/jpeg" };

// The files, with the same security policy as the program.
const server = createServer((req, res) => {
  const path = normalize(decodeURIComponent(new URL(req.url, "http://x").pathname)).replace(/^[\\/]+/, "") || "index.html";
  const file = join(here, "ui", path);
  if (path.includes("..") || !existsSync(file)) { res.writeHead(404).end(); return; }
  res.writeHead(200, { "content-type": TYPES[extname(file)] || "application/octet-stream", "content-security-policy": csp, "cache-control": "no-store" }).end(readFileSync(file));
});
await new Promise((r) => server.listen(0, "127.0.0.1", r));
const origin = `http://127.0.0.1:${server.address().port}`;

const browser = [process.env.BROWSER, "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe", "C:/Program Files/Microsoft/Edge/Application/msedge.exe", "C:/Program Files/Google/Chrome/Application/chrome.exe",
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge", "/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser"].find((p) => p && existsSync(p));
if (!browser) throw Error("No browser found. Set BROWSER=<path>.");
const profile = mkdtempSync(join(tmpdir(), "kiffeurs-ui-"));
const child = spawn(browser, ["--headless=new", "--disable-gpu", "--no-first-run", "--hide-scrollbars", "--disable-extensions", "--disable-component-extensions-with-background-pages", "--disable-background-timer-throttling", "--disable-renderer-backgrounding", "--disable-backgrounding-occluded-windows", "--disable-features=CalculateNativeWinOcclusion,UseEcoQoSForBackgroundProcess", `--user-data-dir=${profile}`, "--remote-debugging-port=0", "about:blank"], { stdio: ["ignore", "ignore", "pipe"] });
const wait = (ms) => new Promise((r) => setTimeout(r, ms));
const port = await new Promise((ok, no) => {
  let said = "";
  child.stderr.on("data", (d) => { said += d; const m = said.match(/127\.0\.0\.1:(\d+)/); if (m) ok(m[1]); });
  child.on("exit", () => no(Error("The browser stopped: " + said)));
  setTimeout(() => no(Error("The browser did not start: " + said)), 20000).unref();
});
let page;
for (let i = 0; i < 50 && !page; i++) { page = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find((x) => x.type === "page"); if (!page) await wait(100); }
const ws = new WebSocket(page.webSocketDebuggerUrl);
await new Promise((r) => { ws.onopen = r; });
let serial = 0;
const open = new Map(), errors = [];
ws.onmessage = ({ data }) => {
  const d = JSON.parse(data);
  if (d.id) { open.get(d.id)(d); open.delete(d.id); }
  if (/chrome-extension:|A listener indicated an asynchronous response/.test(data)) return; // what the browser itself brings
  if (d.method === "Runtime.exceptionThrown") errors.push(d.params.exceptionDetails.exception?.description || d.params.exceptionDetails.text);
  if (d.method === "Log.entryAdded" && d.params.entry.level === "error") errors.push(d.params.entry.text);
  if (d.method === "Runtime.consoleAPICalled" && d.params.type === "error") errors.push(JSON.stringify(d.params.args.map((a) => a.description || a.value)));
};
const cdp = (method, params = {}) => new Promise((r) => { open.set(++serial, r); ws.send(JSON.stringify({ id: serial, method, params })); });
for (const m of ["Runtime.enable", "Log.enable", "Page.enable"]) await cdp(m);

const js = async (code) => {
  const { result } = await cdp("Runtime.evaluate", { expression: `(async () => { const q = (s) => document.querySelector(s), all = (s) => [...document.querySelectorAll(s)]; ${code} })()`, awaitPromise: true, returnByValue: true });
  if (result.exceptionDetails) throw Error(result.exceptionDetails.exception?.description || result.exceptionDetails.text);
  return result.result.value;
};
const load = async (query, w = 1280, h = 800) => {
  await cdp("Emulation.setDeviceMetricsOverride", { width: w, height: h, deviceScaleFactor: 1, mobile: false });
  await cdp("Page.navigate", { url: `${origin}/?${query}` });
  for (let i = 0; i < 300; i++) { await wait(50); if (await js(`return document.readyState === "complete" && document.body?.dataset.ready === "1"`)) return; }
  throw Error("The page did not start: " + query + "\n" + errors.join("\n"));
};
/** A real click at the middle of the element: what covers it takes the click. */
const click = async (selector) => {
  const at = await js(`const e = q(${JSON.stringify(selector)}); if (!e) return null; e.scrollIntoView({ block: "center" }); const r = e.getBoundingClientRect(); return [r.x + r.width / 2, r.y + Math.min(r.height / 2, 60)]`);
  assert.ok(at, "not on the page: " + selector);
  for (const type of ["mousePressed", "mouseReleased"]) await cdp("Input.dispatchMouseEvent", { type, x: at[0], y: at[1], button: "left", clickCount: 1 });
  await wait(180);
};
const CODES = { Enter: 13, Escape: 27, ArrowRight: 39, ArrowDown: 40, ArrowLeft: 37, ArrowUp: 38, Tab: 9 };
const key = async (k, modifiers = 0) => {
  const text = k.length === 1 && !modifiers ? k : k === "Enter" ? "\r" : undefined;
  const windowsVirtualKeyCode = CODES[k] || k.toUpperCase().charCodeAt(0);
  await cdp("Input.dispatchKeyEvent", { type: "keyDown", key: k, modifiers, text, windowsVirtualKeyCode });
  await cdp("Input.dispatchKeyEvent", { type: "keyUp", key: k, modifiers, windowsVirtualKeyCode });
  await wait(120);
};
const picture = async (name) => { if (pictures) { mkdirSync(pictures, { recursive: true }); writeFileSync(join(pictures, name + ".png"), Buffer.from((await cdp("Page.captureScreenshot", { format: "png" })).result.data, "base64")); } };

let passed = 0, failed = 0;
const test = async (name, run) => {
  errors.length = 0;
  try { await run(); assert.deepEqual(errors, [], "errors in the console"); passed++; console.log("ok   " + name); }
  catch (e) { failed++; console.log("FAIL " + name + "\n     " + String(e.message).split("\n").slice(0, 14).join("\n     ")); await picture("fail-" + failed); }
};

const sent = () => js(`return mock.sent.at(-1)`);
const pressed = () => js(`return all('#grid [aria-pressed="true"]').map((b) => b.dataset.id)`);

await test("a click on a polish asks for that polish only, and marks it", async () => {
  await load("");
  await click('[data-id="cerise"]');
  assert.deepEqual(await sent(), { toe: "cerise" });
  assert.deepEqual(await pressed(), ["cerise"]);
  assert.match(await js(`return q("#link").textContent`), /prépare/);
  await wait(400);
  assert.match(await js(`return q("#link").textContent`), /prête/);
  await picture("orteils");
});
await test("the favourites of the game come first", async () => {
  assert.equal(await js(`return q("#grid").children[1].dataset.id`), "or");
});
await test("3D nails tab orders nail, keeps open-toe shoes, and shows closed-shoe pause note", async () => {
  await click('[data-tab="nail"]');
  assert.equal(await js(`return q("#nail_note").hidden`), false);
  assert.match(await js(`return q("#nail_note").textContent`), /pause auto/);
  await click('[data-id="french_carre"]');
  await wait(300);
  assert.deepEqual(await sent(), { nail: "french_carre" });
  assert.deepEqual(await pressed(), ["french_carre"]);
  assert.equal(await js(`return q("#acts").children[1].ariaPressed`), "false");
  await js(`mock.link.state.nails_paused = true; mock.link.state.shoe_kind = "closed"; mock.tell();`);
  await wait(100);
  assert.ok(await js(`return q("#nail_note.warn") !== null`));
  assert.match(await js(`return q("#nail_note").textContent`), /pause/);
  await js(`mock.link.state.nails_paused = false; mock.link.state.shoe_kind = "open"; mock.tell();`);
  await wait(100);
  await picture("ongles");
});
await test("a ring takes the shoes off", async () => {
  await click('[data-tab="ring"]'); await click('[data-id="trio"]'); await wait(300);
  assert.deepEqual(await sent(), { ring: "trio" });
  assert.equal(await js(`return q("#acts").children[1].ariaPressed`), "true");
  await picture("bagues");
});
await test("an ankle chain leaves the shoes alone", async () => {
  await click('[data-id="serpent"]'); await wait(300); assert.deepEqual(await sent(), { ring: "serpent" });
  await click('[data-tab="ank"]'); await click('[data-id="chaine_coeur"]'); await wait(300);
  assert.deepEqual(await sent(), { ank: "chaine_coeur" });
});
await test("every piece and every look shows a photo of the game, and nothing is drawn", async () => {
  for (const [slot, n] of [["toe", 21], ["nail", 13], ["ank", 14], ["ring", 32], ["hand", 35], ["look", 17]]) {
    await click(`[data-tab="${slot}"]`);
    assert.equal(await js(`const i = all("#grid .album"); await Promise.all(all("#grid img, #art img").map((x) => { x.loading = "eager"; return x.decode(); })); return i.filter((a) => a.querySelector('img[src^="photos/"]')).length`), n);
    await picture("photos_" + slot);
  }
  assert.equal(await js(`return all("canvas, svg").length`), 0);
});
await test("a look dresses everything at once, and hers comes back", async () => {
  await click('[data-tab="look"]'); await click('[data-id="culte"]'); await wait(300);
  assert.deepEqual(await sent(), { toe: "adoration", nail: "own", ank: "maille", ring: "promesse", hand: "carmin" });
  assert.deepEqual(await pressed(), ["culte"]);
  await picture("looks");
  await js(`q("#acts").children[3].click()`); await wait(300);
  assert.deepEqual(await sent(), { act: "restore" }); assert.deepEqual(await pressed(), []);
});
await test("a kept look shows up", async () => {
  await click('[data-id="keep"]'); await wait(300);
  assert.deepEqual(await sent(), { act: "keep" }); assert.ok(await js(`return !!q('[data-id="mine1"]')`));
});
await test("views, zoom, lamp and photo", async () => {
  await click("#views button:nth-child(6)"); await wait(100); assert.deepEqual(await sent(), { view: "floor" });
  assert.equal(await js(`return q("#views button:nth-child(6)").ariaPressed`), "true");
  await click("#tools button:nth-child(3)"); await wait(100); assert.deepEqual(await sent(), { zoom: "20" });
  await click("#tools button:nth-child(4)"); assert.deepEqual(await sent(), { act: "dark" });
  await click("#shoot"); assert.deepEqual(await js(`return mock.last`), ["photo", { nr: true }]);
  assert.match(await js(`return q("#told").textContent`), /rangée/); assert.equal(await js(`return q("#folder").hidden`), false);
});
await test("without ShutterSix the photo is taken without DLSS 5", async () => {
  await load("bare");
  assert.equal(await js(`return q("#tools button:nth-child(5)").disabled`), true);
  await click("#shoot"); assert.deepEqual(await js(`return mock.last`), ["photo", { nr: false }]);
});
await test("with the game closed one can look, and nothing is sent", async () => {
  await load("closed");
  await click('[data-id="or"]');
  assert.equal(await js(`return mock.sent.length`), 0); assert.deepEqual(await pressed(), ["or"]);
  assert.equal(await js(`return q("#shoot").disabled`), true); assert.match(await js(`return q("#link").textContent`), /fermé/);
  // HD foot packs remain switchable offline while live foot controls stay disabled
  await click('[data-tab="skin"]');
  assert.equal(await js(`return q('[data-skin-id="shoe:none"]').disabled`), true);
  assert.equal(await js(`return q('[data-skin-id="mode:dirty"]').disabled`), true);
  assert.equal(await js(`return q('[data-skin-id="pack:deep"]').disabled`), false);
  await click('[data-skin-id="pack:deep"]');
  assert.equal(await js(`return q('[data-skin-id="pack:deep"]').ariaPressed`), "true");
  assert.equal(await js(`return mock.sent.length`), 0);
  await picture("ferme");
});
await test("feet panel controls shoes, live dirt/cleanliness, HD packs, focus and warn contrast", async () => {
  await load("");
  await click('[data-tab="skin"]');
  assert.equal(await js(`await Promise.all(all("#grid img, #art img").map((x) => { x.loading = "eager"; return x.decode(); })); return all('#grid .skin-packs img[src^="photos/skin_"]').length`), 5);
  await click('[data-skin-id="shoe:none"]'); await wait(250);
  assert.deepEqual(await sent(), { shoe: "none" });
  assert.equal(await js(`return q('[data-skin-id="shoe:none"]').ariaPressed`), "true");
  await js(`q('[data-skin-id="mode:dirty"]').focus()`); await key("Enter"); await wait(250);
  assert.deepEqual(await sent(), { skin: "dirty" });
  assert.equal(await js(`return document.activeElement?.dataset?.skinId`), "mode:dirty");
  await click('[data-skin-id="pack:deep"]'); await wait(200);
  assert.equal(await js(`return q('[data-skin-id="pack:deep"]').ariaPressed`), "true");
  assert.ok(await js(`return q('.skin-note.warn') !== null`), "restart warning should appear when switching live");
  assert.deepEqual(await js(`
    const lum = (c) => { const [r, g, b] = c.map((v) => (v /= 255) <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4); return .2126 * r + .7152 * g + .0722 * b; };
    const rgb = (s) => s.match(/[\\d.]+/g).map(Number), under = (e) => { for (; e; e = e.parentElement) { const c = rgb(getComputedStyle(e).backgroundColor); if (c[3] !== 0) return c.slice(0, 3); } };
    const e = q('.skin-note.warn');
    const a = lum(rgb(getComputedStyle(e).color).slice(0, 3)), b = lum(under(e));
    const k = (Math.max(a, b) + .05) / (Math.min(a, b) + .05);
    return k < 4.5 ? ['warn contrast ' + k.toFixed(2)] : [];
  `), []);
  await picture("pieds");
});
await test("keyboard: tabs with the arrows, a tile with Enter, the focus stays", async () => {
  await load("");
  await js(`q('[data-tab="toe"]').focus()`); await key("ArrowRight");
  assert.equal(await js(`return document.activeElement.dataset.tab`), "nail");
  await key("ArrowRight");
  assert.equal(await js(`return document.activeElement.dataset.tab`), "ank");
  await js(`q('[data-id="coeur"]').focus()`); await key("Enter"); await wait(300);
  assert.deepEqual(await sent(), { ank: "coeur" }); assert.equal(await js(`return document.activeElement.dataset.id`), "coeur");
});
await test("every word exists in both languages", async () => {
  assert.deepEqual(await js(`const w = (await import("./words.js")).default; return Object.entries(w).filter(([, v]) => v.length !== 2 || !v[0] || !v[1]).map(([k]) => k)`), []);
  await click("#lang"); assert.equal(await js(`return document.documentElement.lang + q('[data-tab="ank"]').textContent`), "enAnkle");
});
for (const [w, h] of [[1180, 820], [900, 640]]) for (const lang of ["fr", "en"]) await test(`targets, contrast and overflow, ${w}x${h}, ${lang}`, async () => {
  await load("", w, h); if (lang === "en") await click("#lang");
  for (const tab of ["toe", "nail", "ank", "ring", "hand", "skin", "look"]) {
    await click(`[data-tab="${tab}"]`);
    if (lang === "fr") await picture(`${w}-${tab}`);
    assert.deepEqual(await js(`
      const bad = [], lum = (c) => { const [r, g, b] = c.map((v) => (v /= 255) <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4); return .2126 * r + .7152 * g + .0722 * b; };
      const rgb = (s) => s.match(/[\\d.]+/g).map(Number), under = (e) => { for (; e; e = e.parentElement) { const c = rgb(getComputedStyle(e).backgroundColor); if (c[3] !== 0) return c.slice(0, 3); } };
      for (const b of all("button")) { if (b.hidden) continue; const r = b.getBoundingClientRect(); if (r.width < 43.9 || r.height < 43.9) bad.push("small " + b.textContent); if (b.scrollWidth > b.clientWidth + 1 || b.scrollHeight > b.clientHeight + 1) bad.push("cut " + b.textContent); }
      for (const e of all("button, p, h2, h3, .label")) { if (!e.textContent || e.disabled) continue; const a = lum(rgb(getComputedStyle(e).color).slice(0, 3)), b = lum(under(e)); const k = (Math.max(a, b) + .05) / (Math.min(a, b) + .05); if (k < 4.5) bad.push("contrast " + k.toFixed(2) + " " + e.textContent); }
      if (document.documentElement.scrollWidth > innerWidth || document.documentElement.scrollHeight > innerHeight) bad.push("page too big");
      return bad;`), [], tab);
  }
});

console.log(`${passed} passed, ${failed} failed`);
ws.close(); child.kill(); server.close();
await wait(300); try { rmSync(profile, { recursive: true, force: true }); } catch {}
process.exit(failed ? 1 : 0);
