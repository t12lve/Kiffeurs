--!nocheck
-- The drawer on the right of the screen. step() runs on the tick, draw() on the render thread: draw() calls no native.
local Words = require("@/words")

local Panel = { open = false, tab = 1, rows = {}, tabs = {}, status = "", device = "keyboard", preview = nil }
local ui = vise.ui
local W0, H0, PAD = 468, 1080, 24 -- drawn for a 1080-line screen, then scaled

local INK, INK2, INK3 = { 0.910, 0.918, 0.937 }, { 0.612, 0.639, 0.686 }, { 0.455, 0.482, 0.533 }
local DRAWER, SURFACE, ACTIVE = { 0.086, 0.094, 0.106 }, { 0.118, 0.129, 0.149 }, { 0.192, 0.212, 0.243 }
local ACCENT = { 0.878, 0.141, 0.369 }

local s, ox = 1, 0
local function rect(x, y, w, h, c, a, r) ui.draw_rect(ox + x * s, y * s, w * s, h * s, c[1], c[2], c[3], a or 1, (r or 0) * s) end
local function line(x, y, w, h, c, a, r) ui.draw_rect_outline(ox + x * s, y * s, w * s, h * s, c[1], c[2], c[3], a or 1, (r or 0) * s, math.max(1, s)) end
local function text(x, y, t, size, c, weight, align, a) ui.draw_text_px(ox + x * s, y * s, t, size * s, c[1], c[2], c[3], a or 1, weight or 0, align or 0) end
local function image(name, x, y, w, h, c, a) return ui.draw_image("@/assets/" .. name .. ".png", ox + x * s, y * s, w * s, h * s, c and c[1] or 1, c and c[2] or 1, c and c[3] or 1, a or 1) end

-- text cut to a width, with an ellipsis
local function fit(t, size, width, weight)
    if ui.measure_text_px(t, size * s, weight or 0) <= width * s then return t end
    while #t > 1 do
        repeat local last = string.byte(t, #t); t = string.sub(t, 1, #t - 1) until #t == 0 or last < 0x80 or last >= 0xC0 -- a whole UTF-8 letter
        if ui.measure_text_px(t .. "…", size * s, weight or 0) <= width * s then break end
    end
    return t .. "…"
end

local function nail(x, y, w, h, c, tip)
    rect(x, y, w, h, c, 1, w * 0.46)
    if tip then rect(x, y, w, h * 0.42, tip, 1, w * 0.46) end
    rect(x + w * 0.2, y + h * 0.14, math.max(2, w * 0.13), h * 0.5, { 1, 1, 1 }, 0.38, w * 0.07)
end

-- three toes for each foot that wears a ring, with the ring on its toe
local function ring_marks(cx, y, poses, c)
    local feet = {}
    for _, pose in poses do local f = string.sub(pose, 1, 1); feet[f] = feet[f] or {}; feet[f][tonumber(string.sub(pose, 2, 2))] = true end
    local both = feet.L and feet.R
    for f, toes in feet do
        local mid = if not both then cx elseif f == "R" then cx - 22 else cx + 22 -- as seen from in front of her
        for i, d in { { 0, 15, 40 }, { 16, 10, 34 }, { 28, 9, 30 } } do
            local x = if f == "L" then mid - 18 + d[1] else mid + 18 - d[1] - d[2]
            rect(x, y + 14 - d[3], d[2], d[3], INK3, 0.55, d[2] * 0.48)
            if toes[i] then rect(x - 2, y - 6, d[2] + 4, 5, c, 1, 2) end
        end
    end
end

local COLS, TW, TH, GAP = 4, 99, 104, 8
local LIST_H = 56
local TOP = { grid = 384, list = 384 }
local BOTTOM = 964

-- how many rows fit, and the first one to show so that the cursor stays in sight
local function window(count, height, at)
    local fits = math.max(1, math.floor((BOTTOM - TOP.grid + GAP) / (height + GAP)))
    Panel.first = math.clamp(Panel.first or 1, math.max(1, at - fits + 1), math.max(1, at))
    if count <= fits then Panel.first = 1 end
    return Panel.first, math.min(count, Panel.first + fits - 1), fits
end

local function scrollbar(first, last, count, fits)
    if count <= fits then return end
    local h = BOTTOM - TOP.grid
    rect(W0 - 10, TOP.grid, 2, h, INK, 0.1)
    rect(W0 - 10, TOP.grid + h * (first - 1) / count, 2, h * (last - first + 1) / count, INK2, 1)
end

local function draw_grid(page)
    local rows = math.ceil(#page.items / COLS)
    local first, last, fits = window(rows, TH, math.ceil(page.at / COLS))
    for i, it in page.items do
        local row, col = math.ceil(i / COLS), (i - 1) % COLS
        if row >= first and row <= last then
            local x, y = PAD + col * (TW + GAP), TOP.grid + (row - first) * (TH + GAP)
            local here = i == page.at
            rect(x, y, TW, TH, if here then ACTIVE else SURFACE, 1, 4)
            if it.model then image(it.model, x + TW / 2 - 28, y + 12, 56, 56)
            elseif it.rings then ring_marks(x + TW / 2, y + 40, it.rings, it.rgb)
            elseif it.rgb then nail(x + TW / 2 - 17, y + 16, 34, 46, it.rgb, it.tip)
            else line(x + TW / 2 - 17, y + 16, 34, 46, INK3, 1, 16); rect(x + TW / 2 - 8, y + 38, 16, 2, INK3) end
            text(x + TW / 2, y + 76, fit(it.name, 12, TW - 12, 0), 12, if here then INK else INK2, 0, 1)
            if it.love then image("heart", x + TW - 20, y + 8, 12, 12, ACCENT) end
            if it.on then rect(x, y + TH - 3, TW, 3, ACCENT) end
            if here then line(x, y, TW, TH, INK, 0.9, 4) end
        end
    end
    scrollbar(first, last, rows, fits)
end

local function draw_list(page)
    local first, last, fits = window(#page.items, LIST_H, page.at)
    local w = W0 - PAD * 2
    for i = first, last do
        local it, y, here = page.items[i], TOP.list + (i - first) * (LIST_H + GAP), i == page.at
        rect(PAD, y, w, LIST_H, if here then ACTIVE else SURFACE, 1, 4)
        local x = PAD + 16
        if it.swatches then
            for _, c in it.swatches do nail(x, y + 14, 20, 28, c); x += 26 end
            x += 6
        end
        local right = PAD + w - 16
        if it.love then image("heart", right - 12, y + 22, 12, 12, ACCENT); right -= 24 end
        if it.value then
            local vw = ui.measure_text_px(it.value, 14 * s, 1) / s
            text(right, y + 19, it.value, 14, if here then INK else INK2, 1, 2); right -= vw + 12
        end
        text(x, y + 18, fit(it.name, 15, right - x, 1), 15, if here then INK else INK2, 1)
        if it.on then rect(PAD, y, 3, LIST_H, ACCENT) end
        if here then line(PAD, y, w, LIST_H, INK, 0.9, 4) end
    end
    scrollbar(first, last, #page.items, fits)
end

local HINTS = {
    keyboard = { pick = "Enter", view = "Space", love = "F", tab = "Q E", close = "Backspace" },
    pad = { pick = "A", view = "X", love = "Y", tab = "LB RB", close = "B" },
}

function Panel.draw()
    if not Panel.open then return end
    local vw, vh = ui.viewport_size()
    if vw < 640 or vh < 360 then return end
    s = vh / H0
    ox = vw - W0 * s
    rect(0, 0, W0, H0, DRAWER, 0.94)
    rect(0, 0, 1, H0, INK, 0.14)

    if not image("wordmark", PAD, 22, 205, 44) then text(PAD, 26, "KIFFEURS", 30, INK, 2) end
    -- sections (auto-fitted so every tab stays inside the 468 px drawer in FR and EN)
    local max_w, min_gap = W0 - PAD * 2, 6
    local gaps = math.max(0, #Panel.tabs - 1)
    local tab_sz, tab_w, total_w = 14, {}, 0
    while true do
        total_w = 0
        for i, key in Panel.tabs do
            local w = ui.measure_text_px(Words.get("tab_" .. key), tab_sz * s, 1) / s
            tab_w[i] = w; total_w += w
        end
        if total_w + min_gap * gaps <= max_w or tab_sz <= 10 then break end
        tab_sz -= 0.5
    end
    local tab_gap = if gaps > 0 then math.clamp((max_w - total_w) / gaps, 2, 18) else 0
    local x = PAD
    for i, key in Panel.tabs do
        local t, here, w = Words.get("tab_" .. key), i == Panel.tab, tab_w[i]
        text(x, 92, t, tab_sz, if here then INK else INK2, 1)
        if here then rect(x, 114, w, 3, ACCENT) end
        x += w + tab_gap
    end
    rect(PAD, 117, W0 - PAD * 2, 1, INK, 0.1)

    -- her foot, painted with the choice under the cursor
    local page = Panel.page
    local pv = Panel.preview
    if pv then
        rect(PAD, 132, W0 - PAD * 2, 200, SURFACE, 1, 4)
        image(pv.art, PAD + 6, 136, 192, 192)
        if pv.rgb then image(pv.art .. "_nails", PAD + 6, 136, 192, 192, pv.rgb); image(pv.art .. "_shine", PAD + 6, 136, 192, 192) end
        if pv.chain then image("chain", PAD + 6, 136, 192, 192, pv.chain) end
        for _, pose in pv.rings or {} do if string.sub(pose, 1, 1) == "L" then image("ring" .. string.sub(pose, 2, 2), PAD + 6, 136, 192, 192) end end
    end
    local it = page and page.items[page.at]
    if it then
        local tx, tw = PAD + 212, W0 - PAD * 2 - 228
        local ty = 168
        for _, row in Panel.wrap(it.name, 22, tw, 2) do text(tx, ty, row, 22, INK, 2); ty += 27 end
        ty += 6
        for _, row in Panel.wrap(it.say or "", 14, tw, 0) do text(tx, ty, row, 14, INK2, 0); ty += 19 end
    end
    text(PAD, 346, fit(Panel.note or "", 14, W0 - PAD * 2), 14, if Panel.alert then ACCENT else INK2, 1)
    if page then
        if #page.items == 0 then text(PAD, TOP.grid, Words.get("empty"), 14, INK3)
        elseif page.kind == "grid" then draw_grid(page) else draw_list(page) end
    end

    -- keys
    local h, kx = HINTS[Panel.device] or HINTS.keyboard, PAD
    for _, k in { "pick", "view", "love", "tab", "close" } do
        local t = Words.get("h_" .. k)
        text(kx, 996, h[k], 12, INK, 1)
        text(kx, 1012, t, 12, INK2)
        kx += math.max(ui.measure_text_px(h[k], 12 * s, 1), ui.measure_text_px(t, 12 * s, 0)) / s + 20
    end
    -- status strip
    rect(0, H0 - 32, W0, 32, SURFACE)
    rect(PAD, H0 - 20, 8, 8, if Panel.busy then ACCENT else INK3, 1, 4)
    text(PAD + 18, H0 - 24, Panel.status, 13, INK, 1)
    text(W0 - PAD, H0 - 24, "LUCIA", 13, INK2, 1, 2)
end

function Panel.wrap(t, size, width, weight)
    local out, row = {}, ""
    for word in string.gmatch(t, "%S+") do
        local try = if row == "" then word else row .. " " .. word
        if row ~= "" and ui.measure_text_px(try, size * s, weight) > width * s then table.insert(out, row); row = word else row = try end
    end
    if row ~= "" then table.insert(out, row) end
    return out
end

-- moves the cursor; returns true when it moved
function Panel.move(dx, dy)
    local p = Panel.page
    if not p or #p.items == 0 then return false end
    local at = p.at
    if p.kind == "grid" then
        at += dx + dy * COLS
        if at > #p.items and dy > 0 and math.ceil(p.at / COLS) < math.ceil(#p.items / COLS) then at = #p.items end
    else at += dy end
    if at < 1 or at > #p.items then return false end
    p.at = at
    return true
end

return Panel
