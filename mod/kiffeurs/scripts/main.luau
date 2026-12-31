--!nocheck
-- Kiffeurs: polish, anklets and bare feet for Lucia. This file joins the parts: menu, keys, app mailbox, worker.
local Dress = require("@/dress")
local Catalog = require("@/catalog")
local Closet = require("@/closet")(Dress, Catalog)
local Words = require("@/words")
local View = require("@/view")
local Toes = require("@/toes")
local Rings = require("@/rings")
local Nails = require("@/nails")
local Skin = require("@/skin")
local Panel = require("@/panel")
local Input = require("ui_kit_input")
local Game = require("ui_kit_game")

local VERSION = if vise.mod then vise.mod.version else "dev"
local KEYS = { "O", "NUM1", "NUM3", "SUBTRACT" } -- zero-FXX: verified conflict-free vs Tequila/VISE/ReShade/bindings.ini/ShutterSix
local LOOKS_MAX = 8

local set = vise.storage.get("settings")
if type(set) ~= "table" then set = {} end
if set.lang ~= "en" then set.lang = "fr" end
if type(set.key) == "string" and string.match(set.key, "^F%d+$") then
    set.key = KEYS[1]
    vise.storage.set("settings", set)
elseif not table.find(KEYS, set.key) then
    set.key = KEYS[1]
end
Words.lang = set.lang
View.lamp = set.lamp ~= false
local loves = vise.storage.get("loves")
if type(loves) ~= "table" then loves = {} end
local mine = vise.storage.get("looks") -- the player's own looks: { toe, ank, ring, hand }
if type(mine) ~= "table" then mine = {} end
local function keep_settings() vise.storage.set("settings", set) end

-- pages -------------------------------------------------------------------------------------------------------------
Panel.tabs = { "toe", "nail", "ank", "ring", "hand", "skin", "look", "room", "set" }
local PARTS = { "toe", "nail", "ank", "ring", "hand" }
local at = {} -- tab -> cursor
local build -- redraws the page after a change

local function rgb_of(slot, id)
    local it = Catalog.find(slot, id)
    return it and it.rgb
end

local function slot_page(slot)
    local items = {}
    local function add(id, name, say, it)
        table.insert(items, {
            name = name, say = say, rgb = it and it.rgb, tip = it and it.tip, model = it and it.model, rings = it and it.poses, on = Closet.want[slot] == id, love = loves[slot .. ":" .. id] == true,
            pick = function() Closet.choose(slot, id) end,
            fav = it and function() local k = slot .. ":" .. id; loves[k] = if loves[k] then nil else true; vise.storage.set("loves", loves) end,
            look = { [slot] = id },
        })
    end
    if slot == "ring" then add("own", Words.get("bare"), Words.get("bare_say")) else add("own", Words.get("own"), Words.get("own_say")) end
    if slot == "ank" then add("none", Words.get("none"), Words.get("none_say")) end
    local loved, rest = {}, {}
    for _, it in Catalog.items[slot] do table.insert(if loves[slot .. ":" .. it.id] then loved else rest, it) end
    for _, group in { loved, rest } do for _, it in group do add(it.id, Words.of(it), Words.of(it, "say"), it) end end
    return { kind = "grid", items = items }
end

local function name_of(slot, id)
    local it = Catalog.find(slot, id)
    return if it then Words.of(it) elseif id == "none" then Words.get("none") else Words.get("own")
end

local function keep_look()
    if #mine >= LOOKS_MAX then return end
    table.insert(mine, 1, { toe = Closet.want.toe, nail = Closet.want.nail, ank = Closet.want.ank, ring = Closet.want.ring, hand = Closet.want.hand })
    vise.storage.set("looks", mine)
end

local function look_page()
    local items = {}
    local function add(look, name, say, fav, love)
        local swatches = {}
        for _, slot in PARTS do local c = rgb_of(slot, look[slot]); if c then table.insert(swatches, c) end end
        local on = true
        for _, slot in PARTS do local id = look[slot] or "own"; if (slot == "ring" or slot == "nail") and id == "none" then id = "own" end; if Closet.want[slot] ~= id then on = false end end
        table.insert(items, { name = name, say = say, swatches = swatches, on = on, love = love, fav = fav, look = look, pick = function() Closet.choose_all(look) end })
    end
    for i, look in mine do
        local sub = name_of("toe", look.toe) .. ", " .. name_of("ank", look.ank)
        if look.nail and look.nail ~= "own" then sub = name_of("nail", look.nail) .. ", " .. sub end
        add(look, string.format("%s %d", if Words.lang == "en" then "My look" else "Mon look", i), sub,
            function() table.remove(mine, i); vise.storage.set("looks", mine) end, true)
    end
    for _, look in Catalog.looks do add(look, Words.of(look), Words.of(look, "say")) end
    if #mine < LOOKS_MAX then
        table.insert(items, { name = Words.get("look_keep"), say = Words.get("say_keep"), value = "+", pick = keep_look })
    end
    return { kind = "list", items = items }
end

local function on_hands() return Panel.tabs[Panel.tab] == "hand" end
local function next_view() View.show(View.after(View.at, on_hands())) end
local function next_hand_view() View.show(View.after(View.at, true)) end

local function surprise()
    local look = {}
    for _, slot in PARTS do
        local list = Catalog.items[slot]
        if #list > 0 then look[slot] = list[math.random(#list)].id end
    end
    Closet.choose_all(look)
end

local function yes_no(v) return Words.get(if v then "on" else "off") end

local function light(on) View.lamp = on; set.lamp = on; keep_settings() end

local ZOOMS = { 1, 1.5, 2 }
local function zoom(to) View.zoom = to; if not View.at then View.show(1) end end

local function restore_all()
    Closet.restore()
    Skin.reset()
end

local function skin_page()
    local items = {
        { name = Words.get("room_bare"), say = Words.get("say_bare"), value = yes_no(Closet.want.shoe == "none"), on = Closet.want.shoe == "none",
          pick = function() Closet.choose("shoe", if Closet.want.shoe == "none" then "own" else "none") end },
    }
    for _, mode in Skin.MODES do
        table.insert(items, {
            name = Words.get("skin_" .. mode),
            say = Words.get("say_skin_" .. mode),
            on = Skin.want == mode,
            pick = function() Skin.choose(mode) end,
        })
    end
    table.insert(items, {
        name = Words.get("skin_pack"),
        say = Words.get("say_skin_pack"),
        value = Words.get("pack_" .. Skin.pack),
        on = Skin.pack ~= "stock",
    })
    return { kind = "list", items = items }
end

local function room_page()
    local items = {
        { name = Words.get("room_surprise"), say = Words.get("say_surprise"), pick = surprise },
        { name = Words.get("room_view"), say = Words.get("say_view"), value = Words.get(if View.at then "v_" .. View.list[View.at].id else "v_off"), pick = next_view },
        { name = Words.get("room_zoom"), say = Words.get("say_zoom"), value = "x" .. View.zoom, on = View.zoom > 1,
          pick = function() zoom(ZOOMS[table.find(ZOOMS, View.zoom) % #ZOOMS + 1]) end },
        { name = Words.get("room_lamp"), say = Words.get("say_lamp"), value = yes_no(View.lamp), on = View.lamp, pick = function() light(not View.lamp) end },
        { name = Words.get("room_bare"), say = Words.get("say_bare"), value = yes_no(Closet.want.shoe == "none"), on = Closet.want.shoe == "none",
          pick = function() Closet.choose("shoe", if Closet.want.shoe == "none" then "own" else "none") end },
        { name = Words.get("room_all"), say = Words.get("say_all"), pick = restore_all },
    }
    if Toes.ready() then table.insert(items, 6, { name = Words.get("room_wiggle"), say = Words.get("say_wiggle"), value = yes_no(Toes.on), on = Toes.on, pick = Toes.toggle }) end
    return { kind = "list", items = items }
end

local function set_page()
    return { kind = "list", items = {
        { name = Words.get("set_auto"), say = Words.get("say_auto"), value = yes_no(Closet.auto), pick = function() Closet.set_auto(not Closet.auto) end },
        { name = Words.get("set_lang"), say = Words.get("say_lang"), value = Words.get("lang"), pick = function()
            set.lang = if set.lang == "fr" then "en" else "fr"; Words.lang = set.lang; keep_settings()
        end },
        { name = Words.get("set_key"), say = Words.get("say_key"), value = set.key, pick = function()
            set.key = KEYS[table.find(KEYS, set.key) % #KEYS + 1]; keep_settings()
        end },
    } }
end

local function preview()
    local page = Panel.page
    local it = page and page.items[page.at]
    local look = it and it.look or {}
    local function of(slot)
        local id = look[slot] or Closet.want[slot]
        if id == "own" then id = Closet.worn[slot] end
        return rgb_of(slot, id)
    end
    if Panel.tabs[Panel.tab] == "hand" then return { art = "hand", rgb = of("hand") or { 0.85, 0.66, 0.6 } } end
    local ring = look.ring or Closet.want.ring
    local poses = Catalog.find("ring", ring)
    return { art = "foot", rgb = of("nail") or of("toe") or { 0.85, 0.66, 0.6 }, chain = of("ank"), rings = poses and poses.poses }
end

function build()
    local key = Panel.tabs[Panel.tab]
    local page = if key == "skin" then skin_page() elseif key == "look" then look_page() elseif key == "room" then room_page() elseif key == "set" then set_page() else slot_page(key)
    page.at = math.clamp(at[key] or 1, 1, math.max(1, #page.items))
    Panel.page = page
    Panel.preview = preview()
    Panel.status = Words.get(Closet.state)
    Panel.busy = Closet.state ~= "idle"
    local note_key = Closet.why or (if Closet.nails_paused then "nail_paused" else nil)
    Panel.note = if note_key then Words.get(note_key) else nil
    Panel.alert = note_key ~= nil and Closet.state == "idle"
end

-- app mailbox -------------------------------------------------------------------------------------------------------
-- app -> game: {"menu_id":"kiffeurs","k":"seq=12;toe=or;ank=none;ring=duo;hand=own;shoe=own;view=close;act=wiggle"}
local seen, ack = nil, 0
local function fields(raw)
    if type(raw) ~= "string" or not string.find(raw, '"menu_id"%s*:%s*"kiffeurs"') then return nil end
    local k = string.match(raw, '"k"%s*:%s*"([%w_=;]*)"')
    if not k then return nil end
    local f = {}
    for name, value in string.gmatch(k, "(%w+)=([%w_]+)") do f[name] = value end
    return if tonumber(f.seq) then f else nil
end
local ok_first, first = pcall(vise.menu.poll_cmd)
local waiting = if ok_first then fields(first) else nil
if waiting then seen = waiting.seq end -- written before this session: not an order

local ACTS = { view = function() View.show(View.after(View.at, false)) end, hands = next_hand_view, unview = function() View.show(nil) end, wiggle = function() if Toes.ready() then Toes.toggle() end end,
    surprise = surprise, restore = restore_all, auto = function() Closet.set_auto(true) end, manual = function() Closet.set_auto(false) end,
    keep = keep_look, lamp = function() light(true) end, dark = function() light(false) end }
local function mailbox()
    local ok, raw = pcall(vise.menu.poll_cmd)
    local f = if ok then fields(raw) else nil
    if not f or f.seq == seen then return end
    seen, ack = f.seq, tonumber(f.seq)
    for _, slot in { "toe", "nail", "ank", "ring", "hand", "shoe" } do if f[slot] then Closet.choose(slot, f[slot]) end end
    if f.skin then Skin.choose(f.skin) end
    if f.pack then Skin.choose_pack(f.pack) end
    if f.view then View.show_named(f.view) end
    local z = tonumber(f.zoom)
    if z and table.find(ZOOMS, z / 10) then zoom(z / 10) end -- 10, 15 or 20
    if f.act and ACTS[f.act] then ACTS[f.act]() end
    Closet.rev += 1
end

-- game -> app
local beat, told = 0, -1
local function tell()
    beat += 1
    told = Closet.rev + Skin.rev
    local away = Dress.refusal()
    if away ~= "jason" and away ~= "absent" then away = nil end
    vise.storage.set("state", {
        v = VERSION, beat = beat, ack = ack, state = Closet.state, why = Closet.why or away or "", want = Closet.want, worn = Closet.worn,
        nails_paused = Closet.nails_paused, shoe_kind = Closet.shoe_kind,
        skin = Skin.want, skin_on = Skin.applied, pack = Skin.pack,
        auto = Closet.auto, view = if View.at then View.list[View.at].id else "", zoom = View.zoom, lamp = View.lamp, wiggle = Toes.on, toes = Toes.ready(), lucia = away == nil,
    })
end

-- ticks -------------------------------------------------------------------------------------------------------------
Game.install({ hooks = {}, busy = function() return Panel.open end })
local quiet_for = 0 -- the game does not see the key that closed the drawer

local function show(on)
    if on == Panel.open then return end
    Panel.open = on
    if on then build(); Input.settle() else View.show(nil); quiet_for = 0.35 end
end

local built, slow = -1, 0
vise.on_tick(function(dt)
    dt = if type(dt) == "number" and dt > 0 and dt < 1 then dt else 1 / 60
    Game.next_tick()
    if vise.input.just_pressed(set.key) or (vise.input.pad_is_down("LB") and vise.input.pad_just_pressed("DPAD_DOWN")) then show(not Panel.open) end
    slow += dt
    if slow >= 0.2 then slow = 0; mailbox() end
    if Panel.open then
        Input.poll(dt)
        Input.block_game()
        Panel.device = Input.device()
        local acted = false
        for i, action in { "tab_left", "tab_right" } do
            if Input.pressed(action) then Panel.tab = (Panel.tab - 1 + (if i == 1 then -1 else 1)) % #Panel.tabs + 1; Panel.first = 1; acted = true end
        end
        if View.at and (View.list[View.at].hand ~= nil) ~= on_hands() then View.show(View.after(nil, on_hands())) end
        for action, d in { up = { 0, -1 }, down = { 0, 1 }, left = { -1, 0 }, right = { 1, 0 } } do
            if Input.pressed(action) and Panel.move(d[1], d[2]) then at[Panel.tabs[Panel.tab]] = Panel.page.at; acted = true end
        end
        local it = Panel.page.items[Panel.page.at]
        if Input.pressed("accept") and it and it.pick then it.pick(); acted = true end
        if Input.pressed("extra") and it and it.fav then it.fav(); acted = true end
        if Input.pressed("alt") then next_view(); acted = true end
        if Input.pressed("back") then show(false) end
        if acted or built ~= Closet.rev + Skin.rev then built = Closet.rev + Skin.rev; build() end
    elseif quiet_for > 0 then
        quiet_for -= dt
        Input.block_game()
    end
    local lucia = if (View.at or Toes.on) and Dress.refusal() == nil then Dress.me() else nil
    View.step(lucia, Panel.open)
    Toes.step(lucia, dt)
end)

-- the worker: it may wait, so it has a tick handler of its own
local pause, prev_state = 0, Closet.state
vise.on_tick(function(dt)
    pause -= (if type(dt) == "number" and dt > 0 then dt else 1 / 60) * 1000
    local why = Dress.refusal()
    if why == nil and Closet.state == "idle" then
        pcall(Skin.step, Dress.me(), false, Closet.auto)
    end
    if pause > 0 and told == Closet.rev + Skin.rev then return end
    if pause <= 0 or Closet.state == "idle" then
        local ok, wait = pcall(Closet.step)
        pause = if ok then wait else 3000
        if not ok then vise.log("kiffeurs: " .. tostring(wait)) end
    end
    if prev_state ~= "idle" and Closet.state == "idle" and (Closet.auto or Skin.applied ~= "own") then
        Skin.reapply()
    end
    prev_state = Closet.state
    if told ~= Closet.rev + Skin.rev then tell() end
end)
vise.timer.every(4000, tell)

-- the rings may wait too
local ring_pause = 0
vise.on_tick(function(dt)
    ring_pause -= if type(dt) == "number" and dt > 0 then dt else 1 / 60
    if ring_pause > 0 then return end
    ring_pause = 0.25
    local why = Dress.refusal()
    local ped = if why ~= "absent" and why ~= "jason" then Dress.me() else nil
    local chain = Catalog.find("ank", Closet.want.ank)
    for _, slot in { "ring", "ank" } do
        local item = nil
        if slot == "ring" and Closet.bare then item = Catalog.find("ring", Closet.want.ring)
        elseif slot == "ank" and Closet.ankle and chain and chain.model then item = chain end
        local ok, id = pcall(Rings.step, slot, ped, item)
        if not ok then ring_pause = 5; vise.log("kiffeurs: rings " .. tostring(id))
        elseif slot == "ring" then Closet.ringed(id) else Closet.chained(id) end
    end
    local nail_item = if Closet.nails_ok() then Catalog.find("nail", Closet.want.nail) else nil
    local ok_n, nail_id = pcall(Nails.step, ped, nail_item, Closet.shoe_profile)
    if not ok_n then ring_pause = 5; vise.log("kiffeurs: nails " .. tostring(nail_id))
    else Closet.nailed(nail_id) end
end)

if vise.ui.available() then vise.ui.on_hud(Panel.draw) end
vise.on_unload(function(reason)
    if reason == "shutdown" then return end
    View.close()
    Toes.stop()
    Rings.drop()
    Nails.drop()
    -- the borrowed outfits are not released here: she may still wear a piece of them
end)
vise.log("kiffeurs " .. VERSION .. ": " .. string.format(Words.get("hello"), set.key))
