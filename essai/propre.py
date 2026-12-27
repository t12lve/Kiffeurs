"""Lave Lucia une fois, pour les captures, dans mon jeu d'essai. propre.py
C'est la salete du personnage, celle que la douche efface : PED::CLEAR_PED_ENV_DIRT ne suffit pas.
Une fois seulement : remise a zero en boucle, elle annule les tenues en cours de pose (« refused »)."""
import os, sys, time
F = r"D:\Kiffeur\runtime\native\scripts\kiffeurs_propre.luau"; L = r"D:\Kiffeur\runtime\native\vise.log"; R = "KIF propre " + time.strftime("%H%M%S")
open(F, "w", encoding="utf-8", newline="\n").write('''--!nocheck
local N, fait = vise.native.call, false
vise.on_tick(function()
    if fait or not vise.native.available() then return end; fait = true
    local p = N("PLAYER::PLAYER_PED_ID", "->h")
    local sale = N("PED::_GET_PED_DIRT_LEVEL", "h->f32", p)
    local qui = N("PERSCHAR::_GET_PERSCHAR_INFO_HASH", "h->i32", (N("PERSCHAR::_GET_PERSCHAR_INDEX_FROM_PED_INDEX", "h->h", p))) %% 4294967296
    N("PED::CLEAR_PED_BLOOD_DAMAGE", "h->", p); N("PED::CLEAR_PED_WETNESS", "h->", p); N("PERSCHAR::_RESET_PERSCHAR_DIRT", "u32->", qui)
    vise.log(string.format("%s qui=%%08X avant=%%.2f", qui, sale))
end)
''' % R)
t = time.time(); l = []
while time.time() - t < 20 and not l: time.sleep(.3); l = [x for x in open(L, encoding="utf-8", errors="replace") if R in x]
os.remove(F); print(l[0].strip() if l else "pas de reponse"); sys.exit(not l)
