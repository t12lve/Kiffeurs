// A pretend game, for the tests: it answers as mod/kiffeurs/scripts/main.luau does. ?closed: no game. ?bare: no ShutterSix.
export default function () {
  const ask = new URLSearchParams(location.search), own = { toe: "own", nail: "own", ank: "own", ring: "own", hand: "own", shoe: "own" };
  let fn = () => {}, seq = 100;
  const link = { live: !ask.has("closed"), installed: true, loves: { "toe:or": true }, looks: [{ toe: "latex", nail: "own", ank: "none", ring: "duo", hand: "chrome" }], studio: { photo: !ask.has("bare"), nr: !ask.has("bare") },
    feet: { installed: "clean", vise_textures: true, available: ["stock", "clean", "deep", "sand", "dirty"], engines: 1 },
    state: { ack: 0, state: "idle", why: "", want: { ...own }, worn: { ...own }, skin: "own", skin_on: "own", pack: "clean", shoe_kind: "open", nails_paused: false, view: "", zoom: 1, lamp: true, wiggle: false, toes: true, lucia: true } };
  const tell = () => fn(structuredClone(link));
  window.mock = { sent: [], link, tell };
  const calls = {
    boot: () => ({ settings: { lang: "fr", on_top: false, nr: true }, link: structuredClone(link), version: "test" }),
    order: ({ fields: f }) => {
      window.mock.sent.push(f);
      const s = link.state, id = ++seq;
      for (const k in own) if (f[k]) s.want[k] = f[k];
      if (f.skin) { s.skin = f.skin; s.skin_on = f.skin; }
      if (f.pack) s.pack = f.pack;
      if (f.ring && f.ring !== "own") { s.want.shoe = "none"; s.shoe_kind = "bare"; s.nails_paused = false; }
      if (f.shoe === "none") { s.shoe_kind = "bare"; s.nails_paused = false; }
      if (f.shoe === "own") { s.shoe_kind = "open"; s.nails_paused = false; }
      if (f.view) s.view = f.view === "off" ? "" : f.view;
      if (f.zoom) { s.zoom = f.zoom / 10; s.view ||= "close"; }
      if (f.act === "restore") { s.want = { ...own }; s.skin = "own"; s.skin_on = "own"; }
      if (f.act === "wiggle") s.wiggle = !s.wiggle;
      if (f.act === "lamp" || f.act === "dark") s.lamp = f.act === "lamp";
      if (f.act === "keep") link.looks.unshift({ ...s.want });
      s.ack = id; s.state = "working"; setTimeout(tell, 30);
      setTimeout(() => { s.state = "idle"; s.worn = { ...s.want }; tell(); }, 250);
      return id;
    },
    feet_pack: ({ preset }) => {
      link.feet.installed = preset;
      link.state.pack = preset;
      setTimeout(tell, 20);
      return { feet: structuredClone(link.feet), restart_needed: link.live };
    },
    photo: ({ nr }) => ({ file: "C:/Photos/Kiffeurs_1.png", by: link.studio.photo ? "shuttersix" : "window", nr }),
    settings: () => {}, open_photos: () => {},
  };
  return { call: async (name, args) => { window.mock.last = [name, args]; return calls[name](args); }, on: async (_, f) => { fn = f; } };
}
