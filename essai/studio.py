"""Fige l'heure et la meteo pendant les photos, dans mon jeu d'essai. studio.py heure[,meteo] (sans argument : rend l'heure et la meteo)."""
import os, sys
F = r"D:\Kiffeur\runtime\native\scripts\kiffeurs_studio.luau"
if len(sys.argv) < 2: os.path.exists(F) and os.remove(F); sys.exit()
h, m = (sys.argv[1] + ",EXTRASUNNY").split(",")[:2]
open(F, "w", encoding="utf-8", newline="\n").write('''--!nocheck
local N, fait = vise.native.call, false
vise.on_tick(function()
    if fait or not vise.native.available() then return end; fait = true
    vise.log("KIF studio " .. tostring(pcall(N, "CLOCK::SET_CLOCK_TIME", "i32,i32,i32,b->", %s, 0, 0, true)) .. " " .. tostring(pcall(N, "CLOCK::PAUSE_CLOCK", "b->", true))
        .. " " .. tostring(pcall(N, "MISC::SET_WEATHER_TYPE", "u32,b,b,b,f32,b,b->", vise.joaat("%s"), true, true, true, 0.0, false, false)) .. " " .. tostring(pcall(N, "MISC::_SET_WEATHER_TYPE_FROZEN", "b->", true)))
end)
vise.on_unload(function() pcall(N, "CLOCK::PAUSE_CLOCK", "b->", false); pcall(N, "MISC::_SET_WEATHER_TYPE_FROZEN", "b->", false); pcall(N, "MISC::CLEAR_WEATHER_TYPE_PERSIST", "->") end)
''' % (h, m))
