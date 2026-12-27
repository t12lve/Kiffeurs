--!nocheck
-- Lucia taps her foot, toes up and heel down. Call from vise.on_tick only.
-- The game puts the skin of her toes back on the ground after us, so the toes alone cannot move: the whole foot does.
local Toes = { on = false }

local BONES = { "SKEL_L_Foot", "SKEL_R_Foot" }
local LIFT = 0.30 -- radians, at most
local TAP, TAPS, TURN = 0.7, 3, 3.4 -- seconds for a tap, taps in a row, seconds before the other foot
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

-- how far a foot is lifted at a time: three soft taps, a rest, then the other foot. Never below the ground
function Toes.angle(foot, t)
    local phase = (t - (foot - 1) * TURN) % (TURN * #BONES)
    return if phase > TAP * TAPS then 0 else LIFT * math.sin(phase / TAP * math.pi) ^ 2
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
        vise.log("kiffeurs: feet " .. tostring(if ok then why else done))
        Toes.stop()
    end
end

return Toes
