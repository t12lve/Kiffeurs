"""Quels os obeissent a une pose ? Mesure la position de l'os enfant avec et sans pose. os_pose.py"""
import os, time
F = r"D:\Kiffeur\runtime\native\scripts\kiffeurs_os.luau"
try:
    open(F, "w", newline="\n").write('''--!nocheck
local N = vise.native.call
local T = { {"SKEL_L_Toe10","SKEL_L_Toe10_NUB"}, {"SKEL_L_Toe10","SKEL_L_Toe11"}, {"SKEL_L_Toe0","SKEL_L_Toe10"}, {"SKEL_L_Foot","SKEL_L_Toe0"}, {"SKEL_L_Calf","SKEL_L_Foot"}, {"SKEL_L_Forearm","SKEL_L_Hand"}, {"SKEL_Neck_1","SKEL_Head"}, {"SKEL_L_Finger10","SKEL_L_Finger11"} }
local function at(ped, n) local b = N("ENTITY::GET_ENTITY_BONE_INDEX_BY_NAME", "h,u32->i32", ped, vise.joaat(n)); if b < 0 then return nil end
    local x, y, z = N("ENTITY::GET_WORLD_POSITION_OF_ENTITY_BONE", "h,i32->v3", ped, b); return vector.create(x, y, z) end
local ok, inf = pcall(function() return vise.anim.pose.is_available() end); vise.log("KIF OS dispo " .. tostring(ok) .. " " .. tostring(inf))
for k, v in vise.anim.pose do vise.log("KIF OS api " .. k) end
local i, t = 1, 0
local a
vise.on_tick(function(dt)
    local ped = N("PLAYER::PLAYER_PED_ID", "->h"); local r = T[i]; if not r then return end
    t += 1
    if t == 1 then a = at(ped, r[2]) end
    if t > 1 then
        local p, d, w = pcall(vise.anim.pose.set_many, ped, { [r[1]] = { rot = { x = 0, y = 0, z = math.sin(.3), w = math.cos(.3) } } }, { additive = true, weight = 1, ttl_ms = 200 })
        if t == 30 then local b = at(ped, r[2]); vise.log(string.format("KIF OS %s -> %s : %s %s %s", r[1], r[2], if a and b then string.format("%.1f mm", vector.magnitude(a - b) * 1000) else "os absent", tostring(d), tostring(w))) end
    end
    if t > 60 then i += 1; t = 0 end
end)''')
    time.sleep(22)
finally: os.path.exists(F) and os.remove(F)
print("".join(l for l in open(r"D:\Kiffeur\runtime\native\vise.log", encoding="utf-8", errors="replace") if "KIF OS" in l))
