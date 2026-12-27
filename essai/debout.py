"""La fait marcher deux secondes, puis l'arrete : elle decroise les pieds. debout.py"""
import os, time
F = r"D:\Kiffeur\runtime\native\scripts\kiffeurs_marche.luau"
CODE = '''--!nocheck
local fait = false
vise.on_tick(function() if fait then return end; fait = true
    local ped = vise.native.call("PLAYER::PLAYER_PED_ID", "->h")
    pcall(vise.native.call, %s) end)'''
try:
    open(F, "w", newline="\n").write(CODE % '"TASK::TASK_WANDER_STANDARD", "h,f32,i32->", ped, 40000.0, 0'); time.sleep(3.5)
    open(F, "w", newline="\n").write(CODE % '"TASK::CLEAR_PED_TASKS", "h,b,b->", ped, true, false'); time.sleep(3)
finally: os.path.exists(F) and os.remove(F)
