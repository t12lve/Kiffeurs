import { connect } from "./bridge.js";
import W from "./words.js";
import C from "./data/catalogue.js";

const $ = (id) => document.getElementById(id);
const SLOTS = { toe: C.vernis, nail: C.ongles ?? [], ank: C.bijoux, ring: C.bagues, hand: C.mains }, TABS = ["toe", "nail", "ank", "ring", "hand", "skin", "look"];
const SKIN_MODES = ["own", "clean", "glow", "damp", "dust", "dirty", "filthy"];
const FEET_PACKS = ["stock", "clean", "deep", "sand", "dirty"];
const VIEWS = ["off", "close", "top", "left", "right", "floor", "back", "hand", "fingers"], ZOOMS = [10, 15, 20];
const OWN = { toe: "own", nail: "own", ank: "own", ring: "own", hand: "own", shoe: "own" };
let door, set, link = { live: false, installed: true }, tab = "toe", hover = null;
let want = { ...OWN }, wantSkin = "own", sending = 0; // what the player asked for, until the game has read it
let told = null, busy = false, packRestart = false, hoverInfo = null;

const w = (key) => W[key][set.lang === "en" ? 1 : 0];
const name = (item) => item[set.lang], say = (item) => item["mot_" + set.lang] ?? item["say_" + set.lang];
const find = (slot, id) => SLOTS[slot].find((i) => i.id === id);
const el = (tag, props = {}, ...kids) => { const e = Object.assign(document.createElement(tag), props); e.append(...kids.filter((k) => k != null)); return e; };
const button = (text, click, on) => { const b = el("button", { textContent: text, onclick: click }); if (on != null) b.ariaPressed = String(on); return b; };

// orders ------------------------------------------------------------------------------------------------------------
async function order(fields) {
  if (!link.live) return;
  sending++; told = null;
  try { await door.call("order", { fields }); }
  catch { told = w("order_no"); want = { ...OWN, ...link.state?.want }; wantSkin = link.state?.skin ?? "own"; }
  sending--;
  draw();
}
function pick(change) {
  want = { ...want, ...change };
  if (change.ring && change.ring !== "own") want.shoe = "none"; // the rings only fit bare feet: the mod does the same
  order(change); draw();
}
function pickSkin(mode) {
  wantSkin = mode;
  order({ skin: mode }); draw();
}
async function pickPack(preset) {
  told = null;
  try {
    const res = await door.call("feet_pack", { preset });
    if (res?.feet) link = { ...link, feet: res.feet };
    if (res?.restart_needed) packRestart = true;
    told = w(res?.restart_needed ? "pack_restart" : "pack_ready");
  } catch {
    told = w("pack_err");
  }
  draw();
}

// the pictures: photos taken in the game by essai/photos.py ----------------------------------------------------------
// what shows a look: its own photo if it is one of ours, else one photo for each piece she wears
const same = (a, b) => ["toe", "nail", "ank", "ring", "hand"].every((s) => (a[s] ?? "own") === (b[s] ?? "own"));
const full = (l) => ({ toe: l.toe ?? "own", nail: l.nail ?? "own", ank: l.ank ?? "own", ring: !l.ring || l.ring === "none" ? "own" : l.ring, hand: l.hand ?? "own" });
function shots(look) {
  const ours = C.looks.find((l) => same(full(l), look));
  if (ours) return ["look_" + ours.id];
  const worn = Object.keys(SLOTS).filter((s) => find(s, look[s])).map((s) => s + "_" + look[s]);
  return worn.length ? worn : [(SLOTS[tab] ? tab : "toe") + "_own"];
}
const album = (names) => el("span", { className: "album" }, ...names.map((n) => el("img", { src: `photos/${n}.jpg`, alt: "", loading: "lazy", draggable: false })));

// the page ----------------------------------------------------------------------------------------------------------
function entries() {
  if (tab !== "look") {
    const special = [tab === "ring" ? ["own", "bare"] : tab === "nail" ? ["own", "nail_none"] : ["own", "own"], ...(tab === "ank" ? [["none", "none"]] : [])];
    const loved = (i) => link.loves?.[tab + ":" + i.id] === true, list = SLOTS[tab];
    return [...special.map(([id, key]) => ({ id, name: w(key), say: w(key + "_say"), look: { [tab]: id }, face: album([tab + "_own"]) })),
      ...[...list.filter(loved), ...list.filter((i) => !loved(i))].map((i) => ({ id: i.id, name: name(i), say: say(i), look: { [tab]: i.id }, face: album([tab + "_" + i.id]), love: loved(i) }))];
  }
  const mine = Array.isArray(link.looks) ? link.looks : [];
  return [...mine.map((l, i) => ({ id: "mine" + i, name: `${w("mine")} ${i + 1}`, say: w("mine_say"), look: full(l), face: album(shots(full(l))) })),
    ...C.looks.map((l) => ({ id: l.id, name: name(l), say: say(l), look: full(l), face: album(["look_" + l.id]) })),
    ...(link.live && mine.length < 8 ? [{ id: "keep", name: w("keep"), say: w("keep_say"), look: {}, face: el("span", { className: "album plus", textContent: "+" }), act: () => order({ act: "keep" }) }] : [])];
}
const wears = (look) => Object.keys(look).length > 0 && Object.entries(look).every(([slot, id]) => want[slot] === id);

let key = "", list = [], shown = "";
function drawSkinPanel() {
  const feet = link.feet ?? { installed: "stock", vise_textures: true, available: FEET_PACKS, engines: 1 };
  const avail = new Set(feet.available ?? FEET_PACKS);
  const engines = feet.engines ?? 1;
  const now = JSON.stringify(["skin", set.lang, link.live, want.shoe, wantSkin, feet.installed, feet.vise_textures, engines, packRestart, [...avail]]);
  if (now === key) return;
  key = now;
  const g = $("grid");
  const held = document.activeElement?.dataset?.skinId;
  g.className = "skin-panel";
  const bindHover = (elNode, skinId, info) => {
    elNode.dataset.skinId = skinId;
    elNode.onpointerenter = elNode.onfocus = () => { hoverInfo = info; stage(); };
    elNode.onpointerleave = elNode.onblur = () => { if (hoverInfo === info) { hoverInfo = null; stage(); } };
    return elNode;
  };
  const shoeRow = el("div", { className: "skin-row" },
    bindHover(button(w("barefoot"), () => pick({ shoe: "none" }), want.shoe === "none"), "shoe:none", { name: w("barefoot"), say: w("barefoot_say"), photo: "skin_" + (feet.installed || "clean") }),
    bindHover(button(w("shoes_on"), () => pick({ shoe: "own" }), want.shoe !== "none"), "shoe:own", { name: w("shoes_on"), say: w("shoes_on_say"), photo: "toe_own" }),
  );
  for (const b of shoeRow.children) b.disabled = !link.live;

  const liveRow = el("div", { className: "skin-row" },
    ...SKIN_MODES.map((m) => {
      const b = button(w("skin_" + m), () => pickSkin(m), wantSkin === m);
      b.disabled = !link.live;
      const preview = m === "dirty" || m === "filthy" ? "skin_dirty" : m === "dust" ? "skin_sand" : "skin_" + (feet.installed || "clean");
      return bindHover(b, "mode:" + m, { name: w("skin_" + m), say: w("skin_" + m + "_say"), photo: preview });
    }),
  );

  const noEngine = engines === 0;
  const noteKey = noEngine ? "pack_no_game" : !feet.vise_textures ? "pack_no_plugin" : packRestart ? "pack_restart" : "pack_ready";
  const note = el("p", { className: "skin-note" + (noEngine || !feet.vise_textures || packRestart ? " warn" : ""), textContent: w(noteKey) });
  const packGrid = el("div", { className: "skin-packs" },
    ...FEET_PACKS.map((p) => {
      const b = el("button", { className: "tile", onclick: () => pickPack(p) }, album(["skin_" + p]), el("span", { textContent: w("pack_" + p) }));
      b.ariaPressed = String((feet.installed || "stock") === p);
      b.disabled = noEngine || !avail.has(p);
      return bindHover(b, "pack:" + p, { name: w("pack_" + p), say: w("pack_" + p + "_say"), photo: "skin_" + p });
    }),
  );

  g.replaceChildren(
    el("div", { className: "skin-sec" }, el("h3", { textContent: w("skin_sec_shoes") }), shoeRow),
    el("div", { className: "skin-sec" }, el("h3", { textContent: w("skin_sec_live") }), liveRow),
    el("div", { className: "skin-sec" }, el("h3", { textContent: w("skin_sec_hd") }), note, packGrid),
  );
  if (held) g.querySelector(`[data-skin-id="${held}"]`)?.focus();
}

function grid() {
  if (tab === "skin") { list = []; drawSkinPanel(); return; }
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
  if (tab === "skin") {
    const activePack = link.feet?.installed || "clean";
    const info = hoverInfo ?? { name: w("pack_" + activePack), say: w("pack_" + activePack + "_say"), photo: "skin_" + activePack };
    $("name").textContent = info.name; $("line").textContent = info.say; $("art").ariaLabel = info.name;
    if (info.photo !== shown) { shown = info.photo; $("art").replaceChildren(...album([info.photo]).children); }
    return;
  }
  const at = list.find((e) => e.id === hover) ?? list.find((e) => wears(e.look) && e.id !== "own");
  $("name").textContent = at?.name ?? w("hello"); $("line").textContent = at?.say ?? w("hello_say");
  $("art").ariaLabel = at?.name ?? w("hello");
  // the piece under the pointer alone, else everything she wears
  const names = hover && at && tab !== "look" ? [`${tab}_${at.id === "none" ? "own" : at.id}`] : shots({ ...want, ...at?.look });
  if (names.join() !== shown) { shown = names.join(); $("art").replaceChildren(...album(names).children); }
}

function draw() {
  const s = link.state ?? {}, live = link.live;
  document.documentElement.lang = set.lang;
  const news = !link.installed ? "absent_mod" : !live ? "closed" : W[s.why] ? s.why : s.state in W ? s.state : "idle";
  if ($("link").textContent !== w(news)) $("link").textContent = w(news);
  $("link").className = !live ? "" : s.state === "working" ? "work" : "live";
  $("lang").textContent = w("other"); $("top").textContent = w("on_top"); $("top").ariaPressed = String(set.on_top);
  [...$("tabs").children].forEach((b) => { b.textContent = w(b.dataset.tab); b.ariaSelected = String(b.dataset.tab === tab); b.tabIndex = b.dataset.tab === tab ? 0 : -1; });
  const nailPaused = live && (s.nails_paused === true || s.shoe_kind === "closed");
  $("nail_note").hidden = tab !== "nail";
  $("nail_note").className = "skin-note" + (nailPaused ? " warn" : "");
  $("nail_note").textContent = tab === "nail" ? w(nailPaused ? "nail_paused" : "nail_opentoe") : "";
  grid(); stage();
  fill("acts", [button(w("surprise"), surprise), button(w("barefoot"), () => pick({ shoe: want.shoe === "none" ? "own" : "none", }), want.shoe === "none"),
    s.toes === false ? null : button(w("tap"), () => order({ act: "wiggle" }), s.wiggle === true), button(w("restore"), () => { want = { ...OWN }; wantSkin = "own"; order({ act: "restore" }); })]);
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
  pick({ toe: any(C.vernis), ...(C.ongles?.length ? { nail: any(C.ongles) } : {}), ank: any(C.bijoux), ring: any(C.bagues), hand: any(C.mains) });
}
const keep = () => door.call("settings", { set }).catch(() => {});
async function shoot() {
  busy = true; told = null; draw();
  try { await door.call("photo", { nr: set.nr && link.studio?.nr === true }); told = w("shot"); $("folder").hidden = false; }
  catch (e) { told = w(e === "black" ? "shot_black" : "shot_no"); }
  busy = false; draw();
}

// what the game says, unless an order is still on its way
function hear(news) {
  const wasLive = link.live;
  link = news;
  if (!link.live && wasLive) packRestart = false;
  const s = link.state;
  if (link.live && s?.want && !sending) {
    want = { ...OWN, ...s.want };
    if (typeof s.skin === "string") wantSkin = s.skin;
  }
  draw();
}

door = await connect();
const start = await door.call("boot");
set = start.settings; if (set.lang !== "en") set.lang = "fr";
$("tabs").append(...TABS.map((t) => { const b = button("", () => { tab = t; hover = null; hoverInfo = null; draw(); }); b.role = "tab"; b.dataset.tab = t; return b; }));
$("tabs").onkeydown = (e) => { const d = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (!d) return; tab = TABS[(TABS.indexOf(tab) + d + TABS.length) % TABS.length]; hover = null; hoverInfo = null; draw(); $("tabs").children[TABS.indexOf(tab)].focus(); };
$("lang").onclick = () => { set.lang = set.lang === "fr" ? "en" : "fr"; told = null; keep(); draw(); };
$("top").onclick = () => { set.on_top = !set.on_top; keep(); draw(); };
$("shoot").onclick = shoot;
$("folder").onclick = () => door.call("open_photos").catch(() => {});
$("folder").hidden = true;
await door.on("link", hear);
hear(start.link);
document.body.dataset.ready = "1";
