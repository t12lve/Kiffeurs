import { connect } from "./bridge.js";
import W from "./words.js";
import C from "./data/catalogue.js";

const $ = (id) => document.getElementById(id);
const SLOTS = { toe: C.vernis, ank: C.bijoux, ring: C.bagues, hand: C.mains }, TABS = ["toe", "ank", "ring", "hand", "look"];
const VIEWS = ["off", "close", "top", "left", "right", "floor", "back", "hand", "fingers"], ZOOMS = [10, 15, 20], SKIN = "#d8a898";
const OWN = { toe: "own", ank: "own", ring: "own", hand: "own", shoe: "own" };
let door, set, link = { live: false, installed: true }, tab = "toe", hover = null;
let want = { ...OWN }, sent = null; // what the player asked for, until the game has read it
let told = null, busy = false;

const w = (key) => W[key][set.lang === "en" ? 1 : 0];
const name = (item) => item[set.lang], say = (item) => item["mot_" + set.lang] ?? item["say_" + set.lang];
const find = (slot, id) => SLOTS[slot].find((i) => i.id === id);
const el = (tag, props = {}, ...kids) => { const e = Object.assign(document.createElement(tag), props); e.append(...kids.filter((k) => k != null)); return e; };
const button = (text, click, on) => { const b = el("button", { textContent: text, onclick: click }); if (on != null) b.ariaPressed = String(on); return b; };

// orders ------------------------------------------------------------------------------------------------------------
async function order(fields) {
  if (!link.live) return;
  try { sent = { seq: await door.call("order", { fields }), at: Date.now() }; told = null; }
  catch { told = w("order_no"); }
  draw();
}
function pick(change) {
  want = { ...want, ...change };
  if (change.ring && change.ring !== "own") want.shoe = "none"; // the rings only fit bare feet: the mod does the same
  order(change); draw();
}

// the drawing: the layers of the logo, tinted -----------------------------------------------------------------------
const images = {};
const load = (n) => images[n] ??= new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = no; i.src = `img/${n}.png`; });
let turn = 0;
async function paint(look) {
  const my = ++turn, hand = tab === "hand", art = hand ? "hand" : "foot", color = (slot) => find(slot, look[slot])?.couleur;
  const layers = [[art], [art + "_nails", color(hand ? "hand" : "toe") ?? SKIN], [art + "_shine"]];
  if (!hand) {
    if (color("ank")) layers.push(["chain", color("ank")]);
    for (const pose of find("ring", look.ring)?.poses ?? []) if (pose[0] === "L") layers.push(["ring" + pose[1]]);
  }
  const loaded = await Promise.all(layers.map(([n]) => load(n)));
  if (my !== turn) return;
  const c = $("art").getContext("2d"), one = new OffscreenCanvas(384, 384), o = one.getContext("2d");
  c.clearRect(0, 0, 384, 384);
  layers.forEach(([, tint], i) => {
    if (!tint) return c.drawImage(loaded[i], 0, 0);
    o.globalCompositeOperation = "copy"; o.drawImage(loaded[i], 0, 0);
    o.globalCompositeOperation = "multiply"; o.fillStyle = tint; o.fillRect(0, 0, 384, 384);
    o.globalCompositeOperation = "destination-in"; o.drawImage(loaded[i], 0, 0);
    c.drawImage(one, 0, 0);
  });
}

function nail(item) {
  const n = el("span", { className: item ? "nail" : "nail none" });
  if (item) { n.style.setProperty("--c", item.couleur); if (item.couleur2) n.style.setProperty("--t", item.couleur2); }
  return n;
}
// three toes of each foot that wears a ring, seen from in front of her
function toes(item) {
  const NS = "http://www.w3.org/2000/svg", svg = document.createElementNS(NS, "svg"), feet = [...new Set(item.poses.map((p) => p[0]))].sort().reverse(); // R, then L
  svg.setAttribute("viewBox", `0 0 ${feet.length * 44} 46`); svg.setAttribute("class", "toes"); svg.ariaHidden = "true";
  const rect = (x, y, wd, h, r, fill) => { const e = document.createElementNS(NS, "rect"); for (const [k, v] of Object.entries({ x, y, width: wd, height: h, rx: r, fill })) e.setAttribute(k, v); svg.append(e); };
  feet.forEach((f, k) => [[0, 15, 42], [17, 10, 36], [29, 9, 31]].forEach(([d, wd, h], i) => {
    const x = k * 44 + (f === "L" ? 3 + d : 41 - d - wd);
    rect(x, 46 - h, wd, h, wd / 2, "#747b88"); if (item.poses.includes(f + (i + 1))) rect(x - 2, 25, wd + 4, 5, 2, "#e8eaef");
  }));
  return svg;
}

// the page ----------------------------------------------------------------------------------------------------------
function entries() {
  if (tab !== "look") {
    const special = [tab === "ring" ? ["own", "bare"] : ["own", "own"], ...(tab === "ank" ? [["none", "none"]] : [])];
    const loved = (i) => link.loves?.[tab + ":" + i.id] === true, list = SLOTS[tab];
    return [...special.map(([id, key]) => ({ id, name: w(key), say: w(key + "_say"), look: { [tab]: id }, face: nail() })),
      ...[...list.filter(loved), ...list.filter((i) => !loved(i))].map((i) => ({ id: i.id, name: name(i), say: say(i), look: { [tab]: i.id }, face: i.poses ? toes(i) : nail(i), love: loved(i) }))];
  }
  const face = (l) => el("span", { className: "swatches" }, ...["toe", "ank", "ring", "hand"].map((s) => find(s, l[s])).filter(Boolean).map(nail));
  const full = (l) => ({ toe: l.toe ?? "own", ank: l.ank ?? "own", ring: !l.ring || l.ring === "none" ? "own" : l.ring, hand: l.hand ?? "own" });
  const mine = Array.isArray(link.looks) ? link.looks : [];
  return [...mine.map((l, i) => ({ id: "mine" + i, name: `${w("mine")} ${i + 1}`, say: w("mine_say"), look: full(l), face: face(l) })),
    ...C.looks.map((l) => ({ id: l.id, name: name(l), say: say(l), look: full(l), face: face(l) })),
    ...(link.live && mine.length < 8 ? [{ id: "keep", name: w("keep"), say: w("keep_say"), look: {}, face: el("span", { className: "swatches plus", textContent: "+" }), act: () => order({ act: "keep" }) }] : [])];
}
const wears = (look) => Object.keys(look).length > 0 && Object.entries(look).every(([slot, id]) => want[slot] === id);

let key = "", list = [];
function grid() {
  list = entries();
  const now = JSON.stringify([tab, set.lang, link.loves, link.looks, link.live]);
  if (now !== key) { // the tiles stay the same elements, so that the keyboard keeps its place
    key = now;
    const held = document.activeElement?.dataset?.id;
    $("grid").className = tab === "look" ? "looks" : "";
    $("grid").replaceChildren(...list.map((e) => {
      const b = el("button", { className: "tile", onclick: () => e.act ? e.act() : pick(e.look) }, e.face, el("span", { textContent: e.name }), e.love ? el("img", { className: "love", src: "img/heart.png", alt: "" }) : null);
      b.dataset.id = e.id;
      b.onpointerenter = b.onfocus = () => { hover = e.id; stage(); };
      b.onpointerleave = b.onblur = () => { if (hover === e.id) { hover = null; stage(); } };
      return b;
    }));
    if (held) $("grid").querySelector(`[data-id="${held}"]`)?.focus();
  }
  list.forEach((e, i) => { $("grid").children[i].ariaPressed = String(wears(e.look)); });
}

function stage() {
  const at = list.find((e) => e.id === hover) ?? list.find((e) => wears(e.look) && e.id !== "own");
  $("name").textContent = at?.name ?? w("hello"); $("line").textContent = at?.say ?? w("hello_say");
  $("art").ariaLabel = at?.name ?? w("hello");
  paint({ ...want, ...at?.look });
}

function draw() {
  const s = link.state ?? {}, live = link.live;
  document.documentElement.lang = set.lang;
  const news = !link.installed ? "absent_mod" : !live ? "closed" : W[s.why] ? s.why : s.state in W ? s.state : "idle";
  if ($("link").textContent !== w(news)) $("link").textContent = w(news);
  $("link").className = !live ? "" : s.state === "working" ? "work" : "live";
  $("lang").textContent = w("other"); $("top").textContent = w("on_top"); $("top").ariaPressed = String(set.on_top);
  [...$("tabs").children].forEach((b) => { b.textContent = w(b.dataset.tab); b.ariaSelected = String(b.dataset.tab === tab); b.tabIndex = b.dataset.tab === tab ? 0 : -1; });
  grid(); stage();
  fill("acts", [button(w("surprise"), surprise), button(w("barefoot"), () => pick({ shoe: want.shoe === "none" ? "own" : "none", }), want.shoe === "none"),
    s.toes === false ? null : button(w("tap"), () => order({ act: "wiggle" }), s.wiggle === true), button(w("restore"), () => { want = { ...OWN }; order({ act: "restore" }); })]);
  $("l_view").textContent = w("view"); $("l_photo").textContent = w("photo");
  fill("views", VIEWS.map((v) => button(w(v === "hand" ? "v_hand" : v), () => order({ view: v }), live && (s.view || "off") === v)));
  const nr = button(w("nr"), () => { set.nr = !set.nr; keep(); draw(); }, live && set.nr && link.studio?.nr === true); nr.title = link.studio?.nr ? "" : w("nr_no");
  fill("tools", [...ZOOMS.map((z) => button("×" + (z / 10).toLocaleString(set.lang), () => order({ zoom: String(z) }), live && s.zoom * 10 === z)), button(w("lamp"), () => order({ act: s.lamp ? "dark" : "lamp" }), live && s.lamp === true), nr]);
  nr.disabled ||= !link.studio?.nr;
  $("told").textContent = told ?? ""; $("folder").textContent = w("folder");
  $("shoot").textContent = w(busy ? "shooting" : "shoot"); $("shoot").disabled = !live || busy;
}
// the buttons keep their place and the keyboard focus over a redraw
function fill(id, kids) {
  const box = $(id), at = [...box.children].indexOf(document.activeElement);
  box.replaceChildren(...kids.filter(Boolean));
  for (const b of box.children) b.disabled = !link.live;
  if (at >= 0) box.children[at]?.focus();
}

function surprise() {
  const any = (l) => l[Math.floor(Math.random() * l.length)].id;
  pick({ toe: any(C.vernis), ank: any(C.bijoux), ring: any(C.bagues), hand: any(C.mains) });
}
const keep = () => door.call("settings", { set }).catch(() => {});
async function shoot() {
  busy = true; told = null; draw();
  try { await door.call("photo", { nr: set.nr && link.studio?.nr === true }); told = w("shot"); $("folder").hidden = false; }
  catch (e) { told = w(e === "black" ? "shot_black" : "shot_no"); }
  busy = false; draw();
}

// a letter that the game did not read within 5 s is lost: show again what the game says
function hear(news) {
  link = news;
  const s = link.state;
  if (sent && (s?.ack === sent.seq || Date.now() - sent.at > 5000)) sent = null;
  if (link.live && s?.want && !sent) want = { ...OWN, ...s.want };
  draw();
}

door = await connect();
const start = await door.call("boot");
set = start.settings; if (set.lang !== "en") set.lang = "fr";
$("tabs").append(...TABS.map((t) => { const b = button("", () => { tab = t; hover = null; draw(); }); b.role = "tab"; b.dataset.tab = t; return b; }));
$("tabs").onkeydown = (e) => { const d = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (!d) return; tab = TABS[(TABS.indexOf(tab) + d + TABS.length) % TABS.length]; draw(); $("tabs").children[TABS.indexOf(tab)].focus(); };
$("lang").onclick = () => { set.lang = set.lang === "fr" ? "en" : "fr"; told = null; keep(); draw(); };
$("top").onclick = () => { set.on_top = !set.on_top; keep(); draw(); };
$("shoot").onclick = shoot;
$("folder").onclick = () => door.call("open_photos").catch(() => {});
$("folder").hidden = true;
await door.on("link", hear);
hear(start.link);
document.body.dataset.ready = "1";
