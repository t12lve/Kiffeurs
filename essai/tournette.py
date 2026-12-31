"""Tour de camera autour des pieds, avec un flash ShutterSix (spot a ombres) tenu a cote de l'objectif. Module pour tournage.py ; essai : tournette.py angle[,rayon,haut,fov,force]
Angle 0 = face aux orteils, sens horaire vu du dessus. Le centre est mesure une fois (centre())."""
import math, os, sys, time
sys.path[:0] = [r"D:\Kiffeur\essai", r"D:\ShutterSix\tools\shuttersix-mcp"]; sys.dont_write_bytecode = True
import server
from serie import photo
D = r"D:\Kiffeur\runtime\native\scripts"; F = D + r"\kiffeurs_tournette.luau"; L = r"D:\Kiffeur\runtime\native\vise.log"
def lire(code, m, limite=8):
    f = D + r"\kiffeurs_mesure.luau"; open(f, "w", encoding="utf-8", newline="\n").write(code); t = time.time()
    try:
        while time.time() - t < limite:
            time.sleep(.15); l = [q.split(m)[1].strip() for q in open(L, encoding="utf-8", errors="replace") if m in q]
            if l: return l[-1]
    finally: os.remove(f)
def centre(pied=None):
    """Milieu des orteils et des talons, sol, et cap des pieds en radians. pied="L" ou "R" : les orteils et le cap de ce pied."""
    m = "KIF TOUR %d" % (time.time() * 10 % 1e7)
    r = lire('''--!nocheck
local N, fait = vise.native.call, false
vise.on_tick(function() if fait or not vise.native.available() then return end; fait = true
    local p = N("PLAYER::PLAYER_PED_ID", "->h"); local s = ""
    for _, n in { "SKEL_L_Foot", "SKEL_L_Toe20", "SKEL_R_Foot", "SKEL_R_Toe20" } do
        s ..= string.format("%%.4f,%%.4f,%%.4f,", N("ENTITY::GET_WORLD_POSITION_OF_ENTITY_BONE", "h,i32->v3", p, N("ENTITY::GET_ENTITY_BONE_INDEX_BY_NAME", "h,u32->i32", p, vise.joaat(n)))) end
    vise.log("%s " .. s) end)''' % m, m)
    v = [float(q) for q in r.strip(",").split(",")]; lf, lt, rf, rt = [v[i:i + 3] for i in (0, 3, 6, 9)]
    if pied: f, t = (lf, lt) if pied == "L" else (rf, rt); return [t[0], t[1], t[2] + .01], math.atan2(t[1] - f[1], t[0] - f[0])
    c = [(lf[i] + rf[i]) * .15 + (lt[i] + rt[i]) * .35 for i in range(3)]; c[2] = min(lt[2], rt[2]) + .02
    return c, math.atan2(lt[1] - lf[1] + rt[1] - rf[1], lt[0] - lf[0] + rt[0] - rf[0])
def pose(c, cap, angle, rayon=.75, haut=.42, fov=34, force=20000, cote=.12, vise=0, reflet=8000, passe=0, loin=.7, hr=.5):
    """vise : hauteur visee. reflet : force de la lampe d'en face, passe : son decalage en degres, loin et hr : sa distance et sa hauteur."""
    c = [c[0], c[1], c[2] + vise]
    a = cap - math.radians(angle); x, y, z = c[0] + math.cos(a) * rayon, c[1] + math.sin(a) * rayon, c[2] + haut
    lx, ly, lz = x - math.sin(a) * cote, y + math.cos(a) * cote, z + .14
    open(F, "w", encoding="utf-8", newline="\n").write('''--!nocheck
local N, cam = vise.native.call, nil
vise.on_unload(function() if cam then N("CAMERA::RENDER_SCRIPT_CAMS", "b,b,i32,b,b,i32->", false, false, 0, true, false, 0); N("CAMERA::DESTROY_CAM", "i32,b->", cam, false) end end)
vise.on_tick(function() if not vise.native.available() then return end
    pcall(N, "HUD::HIDE_HUD_AND_RADAR_THIS_FRAME", "->")
    if cam then return end
    cam = N("CAMERA::CREATE_CAMERA_WITH_PARAMS", "u32,v3,v3,f32,b,i32->i32", vise.joaat("DEFAULT_SCRIPTED_CAMERA"), %f, %f, %f, 0, 0, 0, %f, true, 2)
    N("CAMERA::POINT_CAM_AT_COORD", "i32,v3->", cam, %f, %f, %f)
    N("CAMERA::SET_CAM_ACTIVE", "i32,b->", cam, true); N("CAMERA::RENDER_SCRIPT_CAMS", "b,b,i32,b,b,i32->", true, false, 0, true, false, 0)
end)
''' % (x, y, z, fov, *c))
    b = a + math.pi + math.radians(passe)
    lampe("Kiffeurs flash", [lx, ly, lz], c, force)
    return lampe("Kiffeurs reflet", [c[0] + math.cos(b) * loin, c[1] + math.sin(b) * loin, c[2] - vise + hr], c, reflet)
def lampe(nom, p, c, force): # sans ombres, la lampe ne fait aucun reflet sur les ongles
    d = [c[i] - p[i] for i in range(3)]; k = {l["name"]: l["index"] for l in server.manage_studio_lights(action="list")["lights"]}
    a = dict(action="update", index=k[nom]) if nom in k else dict(action="add", name=nom)
    return server.manage_studio_lights(**a, light_type="spot", attach="world", pos=p, dir_pitch_deg=math.degrees(math.atan2(d[2], math.hypot(d[0], d[1]))), dir_yaw_deg=math.degrees(math.atan2(-d[0], d[1])),
        intensity=float(force), kelvin=5600.0, range_m=6.0, inner_cone_deg=22.0, outer_cone_deg=38.0, cast_shadows=True, enabled=True)
def fin():
    os.path.exists(F) and os.remove(F)
    for l in reversed(server.manage_studio_lights(action="list")["lights"]):
        if l.get("name", "").startswith("Kiffeurs "): server.manage_studio_lights(action="delete", index=l["index"])
if __name__ == "__main__":
    if len(sys.argv) < 2: fin(); sys.exit()
    c, cap = centre(); print(c, math.degrees(cap)); print(pose(c, cap, *[float(q) for q in sys.argv[1].split(",")])); time.sleep(2); photo("tour_essai")
