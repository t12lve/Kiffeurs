--!nocheck
-- Lucia wiggles her toes: the big toe (Toe10) and the four others (Toe20) of each foot. Call from vise.on_tick only.
local Toes = { on = false }

local BONES = { "SKEL_L_Toe10", "SKEL_L_Toe20", "SKEL_R_Toe10", "SKEL_R_Toe20" }
local LIFT = 0.32 -- radians, at most
local clock = 0

function Toes.ready()
    local ok, yes = pcall(function() return vise.anim.pose.is_available() end)
    return ok and yes == true
end

function Toes.stop()
    if Toes.on then pcall(function() vise.anim.pose.clear_all() end) end
    Toes.on, clock = false, 0
end

function Toes.toggle()
    if Toes.on then Toes.stop() else Toes.on, clock = true, 0 end
end

-- slow waves, the big toe first, with a rest between two waves
function Toes.angle(bone, t)
    local late = if bone % 2 == 0 then 0.22 else 0
    local side = if bone > 2 then 0.9 else 0
    local phase = (t - late - side) % 3.2
    return if phase > 1.6 then 0 else LIFT * math.sin(phase / 1.6 * math.pi * 2) * math.sin(phase / 1.6 * math.pi)
end

function Toes.step(ped, dt)
    if not Toes.on then return end
    if not ped then pcall(function() vise.anim.pose.clear_all() end); return end
    clock += dt
    local rows = {}
    for i, name in BONES do
        local half = Toes.angle(i, clock) / 2
        rows[name] = { rot = { x = 0, y = 0, z = math.sin(half), w = math.cos(half) } }
    end
    -- the poses end by themselves if this script stops
    local ok, done, why = pcall(vise.anim.pose.set_many, ped, rows, { additive = true, weight = 1, ttl_ms = 250 })
    if not (ok and done) then
        vise.log("kiffeurs: toes " .. tostring(if ok then why else done))
        Toes.stop()
    end
end

return Toes
