--!nocheck
-- A camera of our own, low and close to her feet, while the drawer is open. Call from vise.on_tick only.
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
}
View.at = nil -- index in View.list while our camera is on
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

-- the point between the balls of her feet: right in any pose and with any heel
local function toes_at(ped)
    local sx, sy, sz = 0, 0, 0
    for _, name in { "SKEL_L_Toe0", "SKEL_R_Toe0" } do
        local ok, bone = quiet("ENTITY::GET_ENTITY_BONE_INDEX_BY_NAME", "h,u32->i32", ped, vise.joaat(name))
        if not ok or bone < 0 then return nil end
        local ok2, x, y, z = quiet("ENTITY::GET_WORLD_POSITION_OF_ENTITY_BONE", "h,i32->v3", ped, bone)
        if not ok2 or (x == 0 and y == 0) then return nil end
        sx, sy, sz = sx + x / 2, sy + y / 2, sz + z / 2
    end
    return sx, sy, sz
end

-- keeps the camera on her feet; ped = nil closes it
function View.step(ped)
    if not View.at or not ped then if cam then View.close() end; return end
    local v = View.list[View.at]
    local ok2, fx, fy = quiet("ENTITY::GET_ENTITY_FORWARD_VECTOR", "h->v3", ped)
    local x, y, z = toes_at(ped)
    if not ok2 or not x then View.close(); return end
    local t = math.rad(v.turn)
    local dx, dy = fx * math.cos(t) - fy * math.sin(t), fx * math.sin(t) + fy * math.cos(t)
    local cx, cy, cz = x + dx * v.far, y + dy * v.far, z + v.high
    if not cam then
        local made, c = quiet("CAMERA::CREATE_CAMERA_WITH_PARAMS", "u32,v3,v3,f32,b,i32->i32", HASH, cx, cy, cz, 0, 0, 0, v.fov, true, 2)
        if not made or c == 0 then View.at = nil; vise.log("kiffeurs: no camera (" .. tostring(c) .. ")"); return end
        cam = c
        quiet("CAMERA::SET_CAM_ACTIVE", "i32,b->", cam, true)
        quiet("CAMERA::RENDER_SCRIPT_CAMS", "b,b,i32,b,b,i32->", true, true, 350, true, false, 0)
    end
    quiet("CAMERA::SET_CAM_COORD", "i32,v3,b->", cam, cx, cy, cz, false)
    quiet("CAMERA::SET_CAM_FOV", "i32,f32->", cam, v.fov)
    quiet("CAMERA::POINT_CAM_AT_COORD", "i32,v3->", cam, x, y, z + v.aim)
end

return View
