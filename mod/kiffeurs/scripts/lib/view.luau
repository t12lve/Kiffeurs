--!nocheck
-- A camera of our own, close to her feet or her hand, while the drawer is open. Call from vise.on_tick only.
local View = {}

local N = vise.native.call
local HASH = vise.joaat("DEFAULT_SCRIPTED_CAMERA")
-- turn around her (degrees from her front), metres away, metres above her toes, metres of aim above them, lens
View.list = {
    { id = "close", turn = 18, far = 0.85, high = 0.38, aim = 0, fov = 26 },
    { id = "top", turn = 0, far = 0.42, high = 0.95, aim = -0.02, fov = 30 },
    { id = "left", turn = 78, far = 0.85, high = 0.16, aim = 0.03, fov = 28 },
    { id = "right", turn = -78, far = 0.85, high = 0.16, aim = 0.03, fov = 28 },
    { id = "floor", turn = 28, far = 0.95, high = 0.03, aim = 0.02, fov = 24 },
    { id = "back", turn = 180, far = 0.95, high = 0.24, aim = 0.03, fov = 28 },
    -- a hand: metres away from its back, where the nails are, and metres towards the fingertips
    { id = "hand", hand = "R", far = 0.36, tip = 0.05, fov = 30 },
    { id = "fingers", hand = "L", far = 0.36, tip = 0.05, fov = 30 },
}
View.at = nil -- index in View.list while our camera is on
View.zoom = 1 -- 1, 1.5 or 2: how much closer the lens gets
View.lamp = true -- a soft lamp above our camera: the nights are dark
local GLOW = 2600 -- brightness one metre away; too weak to see in daylight
local cam = nil

local function quiet(name, sig, ...) return pcall(N, name, sig, ...) end

function View.close()
    View.at = nil
    if not cam then return end
    quiet("CAMERA::RENDER_SCRIPT_CAMS", "b,b,i32,b,b,i32->", false, true, 250, true, false, 0)
    quiet("CAMERA::SET_CAM_ACTIVE", "i32,b->", cam, false)
    quiet("CAMERA::DESTROY_CAM", "i32,b->", cam, false)
    cam = nil
end

function View.show(index) View.at = index end

-- an angle by its name; "off" or an unknown name gives the game's own camera back
function View.show_named(id)
    View.at = nil
    for i, v in View.list do if v.id == id then View.at = i end end
end

-- the next angle of the feet or of the hand, then nil (the game's own camera)
function View.after(index, hand)
    for i = (index or 0) + 1, #View.list do if (View.list[i].hand ~= nil) == hand then return i end end
    return nil
end

local function bone_at(ped, name)
    local ok, bone = quiet("ENTITY::GET_ENTITY_BONE_INDEX_BY_NAME", "h,u32->i32", ped, vise.joaat(name))
    if not ok or bone < 0 then return nil end
    local ok2, x, y, z = quiet("ENTITY::GET_WORLD_POSITION_OF_ENTITY_BONE", "h,i32->v3", ped, bone)
    return if ok2 and (x ~= 0 or y ~= 0) then vector.create(x, y, z) else nil
end

-- where the camera goes and what it looks at, in any pose and with any heel
local function feet(ped, v)
    local ok, fx, fy = quiet("ENTITY::GET_ENTITY_FORWARD_VECTOR", "h->v3", ped)
    local l, r = bone_at(ped, "SKEL_L_Toe0"), bone_at(ped, "SKEL_R_Toe0")
    if not ok or not l or not r then return nil end
    local t, at = math.rad(v.turn), (l + r) / 2
    if View.zoom > 1 then at = if v.id == "right" then r else l end -- too close for both feet: the one with most of the rings
    local dx, dy = fx * math.cos(t) - fy * math.sin(t), fx * math.sin(t) + fy * math.cos(t)
    return at + vector.create(dx * v.far, dy * v.far, v.high), at + vector.create(0, 0, v.aim)
end

local function hand(ped, v)
    local bone = "SKEL_" .. v.hand .. "_"
    local wrist, index, middle, little = bone_at(ped, bone .. "Hand"), bone_at(ped, bone .. "Finger10"), bone_at(ped, bone .. "Finger20"), bone_at(ped, bone .. "Finger40")
    if not wrist or not index or not middle or not little then return nil end
    local along, across = vector.normalize(middle - wrist), index - little
    local back = vector.normalize(if v.hand == "R" then vector.cross(along, across) else vector.cross(across, along))
    local at = middle + along * v.tip
    return at + back * v.far + along * v.far * 0.35, at
end

-- keeps the camera on her; ped = nil closes it. drawer = true: she stays in the part of the screen that the drawer leaves free
function View.step(ped, drawer)
    if not View.at or not ped then if cam then View.close() end; return end
    local v = View.list[View.at]
    local from, to = (if v.hand then hand else feet)(ped, v)
    if not from then View.close(); return end
    local look, fov = to - from, v.fov / View.zoom
    if drawer then
        local side = vector.normalize(vector.cross(look, vector.create(0, 0, 1)))
        to += side * vector.magnitude(look) * math.tan(math.rad(fov / 2)) * 16 / 9 * 0.24 -- the drawer takes 24 % of the width
    end
    if not cam then
        local made, c = quiet("CAMERA::CREATE_CAMERA_WITH_PARAMS", "u32,v3,v3,f32,b,i32->i32", HASH, from.x, from.y, from.z, 0, 0, 0, fov, true, 2)
        if not made or c == 0 then View.at = nil; vise.log("kiffeurs: no camera (" .. tostring(c) .. ")"); return end
        cam = c
        quiet("CAMERA::SET_CAM_ACTIVE", "i32,b->", cam, true)
        quiet("CAMERA::RENDER_SCRIPT_CAMS", "b,b,i32,b,b,i32->", true, true, 350, true, false, 0)
    end
    quiet("CAMERA::SET_CAM_COORD", "i32,v3,b->", cam, from.x, from.y, from.z, false)
    quiet("CAMERA::SET_CAM_FOV", "i32,f32->", cam, fov)
    quiet("CAMERA::POINT_CAM_AT_COORD", "i32,v3->", cam, to.x, to.y, to.z)
    if View.lamp then
        local far = vector.magnitude(look)
        local at = from + vector.create(0, 0, far * 0.4)
        quiet("GRAPHICS::DRAW_LIGHT_WITH_RANGE", "v3,i32,i32,i32,f32,f32->", at.x, at.y, at.z, 255, 220, 196, 2.5, GLOW * far * far)
    end
end

return View
