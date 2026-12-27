"""Cree les bijoux de pied Kiffeurs dans Blender : modeles .obj, fichier .blend et planche. python outils/bijoux.py
Modeles originaux, en metres. Bague : axe du trou = Z, dessus de l'orteil = +Y. Chaine : axe de la jambe = Z, devant = +Y."""
import json, math, os, subprocess, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(R, "modeles", "kiffeurs")
BLENDER = r"C:\Program Files\Blender Foundation\Blender 5.3\blender.exe"

try: import bpy
except ImportError:
    if b"blender" in subprocess.run(["tasklist"], capture_output=True).stdout.lower(): sys.exit("Blender est deja utilise : j'attends qu'il soit libre.")
    r = subprocess.run([BLENDER, "-b", "--factory-startup", "--python-exit-code", "1", "-P", os.path.abspath(__file__)], capture_output=True, text=True, encoding="utf-8", errors="replace")
    print("\n".join(l for l in (r.stdout + r.stderr).splitlines() if l.startswith(("KIF", "Traceback", "  File")) or "Error" in l)); sys.exit(r.returncode)

from mathutils import Matrix, Vector
pi, cos, sin = math.pi, math.cos, math.sin
GROS, DEUX, TROIS = .0125, .0083, .0078        # rayon interieur : gros orteil, 2e, 3e
JX, JY = .0295, .041                           # demi-axes de la cheville
bpy.ops.wm.read_factory_settings(use_empty=True)
def mat(nom, c, metal, rug):
    m = bpy.data.materials.new(nom); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*c, 1); b.inputs["Metallic"].default_value = metal; b.inputs["Roughness"].default_value = rug; return m
MAT = {"or": mat("or", (.95, .62, .22), 1, .18), "argent": mat("argent", (.88, .88, .9), 1, .16), "noir": mat("noir", (.03, .03, .035), .9, .25), "rubis": mat("rubis", (.62, .01, .06), .1, .04),
       "glace": mat("glace", (.75, .9, 1), .2, .03), "fuchsia": mat("fuchsia", (.75, .02, .22), .1, .05), "perle": mat("perle", (.93, .87, .82), .15, .2)}
parts = []
def garder(o, m):
    bpy.context.view_layer.objects.active = o; o.select_set(True)
    if o.type != "MESH": bpy.ops.object.convert(target="MESH"); o = bpy.context.object
    o.data.materials.clear(); o.data.materials.append(MAT[m]); bpy.ops.object.select_all(action="DESELECT"); parts.append(o); return o
def tube(pts, r, m, ferme=True, cotes=2, rayons=None):
    c = bpy.data.curves.new("t", "CURVE"); c.dimensions = "3D"; c.bevel_depth = r; c.bevel_resolution = cotes; c.use_fill_caps = True; s = c.splines.new("POLY"); s.points.add(len(pts) - 1)
    for i, p in enumerate(pts): s.points[i].co = (*p, 1); s.points[i].radius = rayons[i] if rayons else 1
    s.use_cyclic_u = ferme; o = bpy.data.objects.new("t", c); bpy.context.collection.objects.link(o); return garder(o, m)
def plaque(pts, ep, m, pose, trou=None, biseau=.00025):           # contour plat, epaissi et arrondi
    c = bpy.data.curves.new("p", "CURVE"); c.dimensions = "2D"; c.fill_mode = "BOTH"; c.extrude = ep; c.bevel_depth = biseau; c.bevel_resolution = 1
    for l in [pts] + ([trou] if trou else []):
        s = c.splines.new("POLY"); s.points.add(len(l) - 1)
        for i, p in enumerate(l): s.points[i].co = (*p, 0, 1)
        s.use_cyclic_u = True
    o = bpy.data.objects.new("p", c); bpy.context.collection.objects.link(o); o.matrix_world = pose; return garder(o, m)
def bille(p, r, m, e=(1, 1, 1), seg=12):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2 + 1, radius=r, location=p, scale=e); return garder(bpy.context.object, m)
def pierre(p, r, m, dehors):                                       # brillant a 8 cotes : table, couronne, culasse
    v, f, n = [], [], 8
    for h, k in ((.45, .55), (.1, 1), (-.05, 1)): v += [(r * k * cos(2 * pi * i / n), r * k * sin(2 * pi * i / n), r * h) for i in range(n)]
    v.append((0, 0, -.8 * r)); f.append(tuple(range(n)))
    for a in (0, 1): f += [(a * n + i, (a + 1) * n + i, (a + 1) * n + (i + 1) % n, a * n + (i + 1) % n) for i in range(n)]
    f += [(2 * n + i, 3 * n, 2 * n + (i + 1) % n) for i in range(n)]
    me = bpy.data.meshes.new("g"); me.from_pydata(v, [], f); o = bpy.data.objects.new("g", me); bpy.context.collection.objects.link(o)
    o.matrix_world = Matrix.Translation(p) @ Vector((0, 0, 1)).rotation_difference(Vector(dehors)).to_matrix().to_4x4(); o["facettes"] = 1; return garder(o, m)
P = lambda r, a, z=0: (r * sin(a), r * cos(a), z)                  # a = 0 : dessus de l'orteil
cercle = lambda r, n=48, z=lambda a: 0, dr=lambda a: 0: [P(r + dr(2 * pi * i / n), 2 * pi * i / n, z(2 * pi * i / n)) for i in range(n)]
dessus = lambda y, x=0, z=0: Matrix.Translation((x, y, z)) @ Matrix.Rotation(-pi / 2, 4, "X")   # motif couche sur l'orteil
def coeur(s):                                                      # carre sur la pointe, deux demi-cercles, pointe arrondie
    c, q = 1.17 * s, .16 * s; h = c / math.sqrt(8); arc = lambda x, y, r, a, b, n: [(x + r * cos(a + (b - a) * i / n), 1.08 * (y + r * sin(a + (b - a) * i / n))) for i in range(n + 1)]
    return arc(0, -2 * h + q * math.sqrt(2), q, -.75 * pi, -.25 * pi, 4) + arc(h, h, c / 2, -.25 * pi, .75 * pi, 14) + arc(-h, h, c / 2, .25 * pi, 1.25 * pi, 14)[1:]
etoile = lambda s, b=5: [((s if i % 2 == 0 else s * .45) * sin(pi * i / b), (s if i % 2 == 0 else s * .45) * cos(pi * i / b)) for i in range(2 * b)]
rond = lambda s, n=20, x=0, y=0: [(x + s * cos(2 * pi * i / n), y + s * sin(2 * pi * i / n)) for i in range(n)]
def bandeau(r, l, ep, m, n=48, z=lambda a: 0):                     # anneau plat, bords arrondis
    prof = [(ep, -l / 2 + ep * .4), (ep, l / 2 - ep * .4), (ep * .6, l / 2), (0, l / 2 - ep * .3), (0, -l / 2 + ep * .3), (ep * .6, -l / 2)]; k = len(prof)
    v = [P(r + a, 2 * pi * i / n, b + z(2 * pi * i / n)) for i in range(n) for a, b in prof]
    f = [(i * k + j, i * k + (j + 1) % k, (i + 1) % n * k + (j + 1) % k, (i + 1) % n * k + j) for i in range(n) for j in range(k)]
    me = bpy.data.meshes.new("b"); me.from_pydata(v, [], f); o = bpy.data.objects.new("b", me); bpy.context.collection.objects.link(o); return garder(o, m)
def torsade(r, brins, a, tours, g, m, n=144):
    for b in range(brins): tube([P(r + a + a * cos(tours * t + 2 * pi * b / brins), t, a * sin(tours * t + 2 * pi * b / brins)) for t in (2 * pi * i / n for i in range(n))], g, m, cotes=1)

def jonc(r): tube(cercle(r + .0008), .0008, "or")
def large(r): bandeau(r, .0055, .0011, "argent")
def billes(r): tube([P(r + .0008, .42 + (2 * pi - .84) * i / 40) for i in range(41)], .0008, "argent", False); [bille(P(r + .001, s * .36), .0017, "argent") for s in (1, -1)]
def spirale(r): n = 120; tube([P(r + .0008, 2 * pi * 2.6 * i / n - .3, .0062 * (i / n - .5)) for i in range(n + 1)], .00078, "argent", False); [bille(P(r + .0008, a, z), .0014, "argent") for a, z in ((-.3, -.0031), (2 * pi * 2.6 - .3, .0031))]
def corde(r): torsade(r, 2, .0008, 14, .00075, "or")
def tresse(r):
    n = 160
    for b in range(3): tube([P(r + .0011 + .0005 * cos(2 * (9 * t + 2 * pi * b / 3)), t, .0016 * sin(9 * t + 2 * pi * b / 3)) for t in (2 * pi * i / n for i in range(n))], .0007, "argent", cotes=1)
def perles(r): k = round(2 * pi * (r + .001) / .0023); [bille(P(r + .001, 2 * pi * i / k), .00112, "or", seg=10) for i in range(k)]
def serti(p, r, m, metal, dehors): pierre(p, r, m, dehors); d = Vector(dehors); b = Vector(p) - d * r * .25; q = Vector((0, 0, 1)).rotation_difference(d); tube([b + q @ Vector((r * 1.02 * cos(t), r * 1.02 * sin(t), 0)) for t in (2 * pi * i / 20 for i in range(20))], r * .2, metal, cotes=1)
def solitaire(r): tube(cercle(r + .0007), .0007, "argent"); serti((0, r + .0022, 0), .0022, "glace", "argent", (0, 1, 0))
def trio(r): tube(cercle(r + .0008), .0008, "or"); [serti(P(r + .0018, a), s, "rubis", "or", P(1, a)) for a, s in ((0, .0019), (.42, .0014), (-.42, .0014))]
def eternite(r): bandeau(r, .0028, .0008, "argent"); k = round(2 * pi * r / .0027); [pierre(P(r + .0011, 2 * pi * i / k), .0011, "glace", P(1, 2 * pi * i / k)) for i in range(k)]
def coeur_(r): tube(cercle(r + .0007), .0007, "or"); plaque(coeur(.0034), .0005, "or", dessus(r + .0016)); plaque(coeur(.0022), .0003, "rubis", dessus(r + .0024))
def fleur(r):
    tube(cercle(r + .0007), .0007, "argent")
    for i in range(6): t = 2 * pi * i / 6; plaque([(.0024 * cos(t) + .0017 * cos(u) * cos(t) - .0011 * sin(u) * sin(t), .0024 * sin(t) + .0017 * cos(u) * sin(t) + .0011 * sin(u) * cos(t)) for u in (2 * pi * j / 14 for j in range(14))], .0003, "perle", dessus(r + .0018))
    bille((0, r + .0024, 0), .0011, "or")
def lune(r): tube(cercle(r + .0007), .0007, "argent"); plaque([(.0036 * cos(t), .0036 * sin(t)) for t in (.75 + (2 * pi - 1.5) * i / 24 for i in range(25))] + [(.0013 + .0027 * cos(t), .0027 * sin(t)) for t in (2 * pi - 1.13 - (2 * pi - 2.26) * i / 20 for i in range(21))], .0005, "argent", dessus(r + .0016)); serti((.0003, r + .0019, 0), .0012, "glace", "argent", (0, 1, 0))
def etoile_(r): tube(cercle(r + .0007), .0007, "or"); plaque(etoile(.0038), .0005, "or", dessus(r + .0016)); [plaque(etoile(.0019), .0004, "or", Matrix.Rotation(-a, 4, "Z") @ dessus(r + .0014)) for a in (.62, -.62)]
def serpent(r):                                                    # la tete finit sur le dessus de l'orteil, la queue dessous
    n = 90; t = [2 * pi * (1 - 1.45 * (1 - i / n)) for i in range(n + 1)]; tube([P(r + .001, a, .0072 * (i / n - .5) + .0005 * sin(a * 6)) for i, a in enumerate(t)], .0011, "or", False, rayons=[min(1, .15 + 2.5 * i / n) for i in range(n + 1)])
    x, y, z = .0012, r + .0016, .0036; bille((x, y, z), .002, "or", (1.6, .75, 1)); [bille((x + .0012, y + .0011, z + s), .00055, "rubis", seg=8) for s in (.001, -.001)]
def vague(r): [tube(cercle(r + .0007, 72, lambda a, d=d: d + .0011 * sin(5 * a)), .0006, m) for d, m in ((-.0011, "or"), (0, "argent"), (.0011, "or"))]
def infini(r): tube(cercle(r + .0007), .0007, "or"); tube([(.0052 * cos(t) / (1 + sin(t) ** 2), r + .0019 - .13 * (.0052 * cos(t)) ** 2 * 100, .0052 * sin(t) * cos(t) / (1 + sin(t) ** 2)) for t in (2 * pi * i / 48 for i in range(48))], .0007, "or")
def grelots(r):
    bandeau(r, .003, .0009, "argent")
    for i in range(5):
        a = (i - 2) * .3; c = P(r + .0031, a); bille(c, .0014, "argent"); tube([Vector(P(r + .0014, a)) + Vector((0, 0, .0006 * cos(t))) + Vector(P(1, a)) * .0006 * sin(t) for t in (2 * pi * j / 10 for j in range(10))], .0002, "argent", cotes=0); bandeau_ = P(r + .0045, a); bille(bandeau_, .0003, "noir", seg=8)
def chevron(r): z = lambda a: -.0042 * max(0, cos(a)) ** 6; [tube(cercle(r + .0007, 72, lambda a, d=d: z(a) + d), .0006, "or") for d in (.0009, -.0009)]; pierre((0, r + .0018, -.0042), .0011, "fuchsia", (0, 1, 0))
def feuille(r):                                                    # deux rameaux face a face, quatre paires de feuilles chacun
    tube(cercle(r + .0007), .0007, "or"); L = .0027; f = [(L * (1 - cos(u)) / 2, .0008 * sin(u) * abs(sin(u)) ** .4) for u in (2 * pi * (j + .5) / 16 for j in range(16))]
    for s in (1, -1):
        for k in range(4):
            for c in (1, -1): plaque(f, .00015, "or", Matrix.Rotation(-s * (.3 + .25 * k), 4, "Z") @ dessus(r + .0014) @ Matrix.Rotation((pi if s > 0 else 0) + c * .6, 4, "Z"), biseau=.00015)
def couronne(r):
    bandeau(r, .0022, .001, "or", z=lambda a: -.0015)
    for i in range(10): a = 2 * pi * i / 10; tube([P(r + .0006, a + d, z) for d, z in ((-.3, -.0006), (0, .0036), (.3, -.0006))], .00045, "or", False); bille(P(r + .0006, a, .0041), .0008, "or", seg=8)
    [pierre(P(r + .0013, 2 * pi * i / 10, -.0015), .0008, "rubis", P(1, 2 * pi * i / 10)) for i in range(10)]
def cage(r): [tube(cercle(r + .0007, z=lambda a, d=d: d), .0007, "noir") for d in (-.003, .003)]; [tube([P(r + .0007, a, -.003), P(r + .0007, a + .32, 0), P(r + .0007, a, .003)], .0005, "noir", False) for a in (2 * pi * i / 12 for i in range(12))]
def clous(r): bandeau(r, .0052, .0012, "noir"); k = 12; [pierre(P(r + .0014, 2 * pi * i / k), .0013, "argent", P(1, 2 * pi * i / k)) for i in range(k)]

E = lambda t, z=0, d=0: ((JX + d) * sin(t), (JY + d) * cos(t), z)
def maillons(n, l, g, m, tombe=0):                                 # maillons ovales, un sur deux tourne d'un quart
    for i in range(n):
        t = 2 * pi * i / n; c = Vector(E(t, -tombe * max(0, cos(t)) ** 2)); u = (Vector(E(t + .01)) - Vector(E(t - .01))).normalized(); w = Vector((0, 0, 1)) if i % 2 else u.cross(Vector((0, 0, 1)))
        tube([c + u * l * cos(a) + w * l * .62 * sin(a) for a in (2 * pi * j / 12 for j in range(12))], g, m, cotes=1)
def pendant(t, bas, tombe=0): c = Vector(E(t, -tombe * max(0, cos(t)) ** 2 - .0012, .0004)); tube([c + Vector((0, .0011 * cos(a), -.0008 + .0014 * sin(a))) for a in (2 * pi * j / 12 for j in range(12))], .0003, "argent", cotes=1); return c - Vector((0, 0, bas))
face = lambda p, t: Matrix.Translation(p) @ Matrix.Rotation(-t, 4, "Z") @ Matrix.Rotation(pi / 2, 4, "X") @ Matrix.Rotation(pi, 4, "Y")
def ch_fine(_): maillons(76, .0024, .00045, "or")
def ch_coeur(_): # le coeur part vers l'avant : le cou-de-pied remonte juste dessous
    maillons(60, .003, .0006, "argent", .002); q = Matrix.Translation(pendant(0, 0, .002) + Vector((0, .0015, 0))) @ Matrix.Rotation(.7, 4, "X") @ face(Vector((0, 0, -.0076)), 0)
    plaque(coeur(.0062), .0007, "argent", q); plaque(coeur(.0036), .0011, "rubis", q)
def ch_perles(_): k = 56; [bille(E(2 * pi * i / k), .0021 if i % 7 else .0027, "perle" if i % 7 else "or", seg=10) for i in range(k)]
def ch_breloques(_):
    maillons(60, .003, .0006, "or")
    for i in range(7):
        t = (i - 3) * .42; p = pendant(t, .0055); q = face(p, t); s = i % 3
        plaque([coeur(.0036), etoile(.0044), rond(.0034)][s], .0005, "or", q)
def ch_grelots(_):
    bandeau_cheville(.004, .0012, "argent")
    for i in range(22): t = 2 * pi * i / 22; bille(E(t, -.0056, .001), .0024, "argent", seg=10); tube([Vector(E(t, -.0026 + .0009 * sin(a), .001)) + Vector((cos(t), -sin(t), 0)) * .0009 * cos(a) for a in (2 * pi * j / 10 for j in range(10))], .00025, "argent", cotes=0)
def bandeau_cheville(l, ep, m):
    n = 64; prof = [(ep, -l / 2 + ep * .4), (ep, l / 2 - ep * .4), (0, l / 2), (0, -l / 2)]; v = [E(2 * pi * i / n, b, a) for i in range(n) for a, b in prof]
    f = [(i * 4 + j, i * 4 + (j + 1) % 4, (i + 1) % n * 4 + (j + 1) % 4, (i + 1) % n * 4 + j) for i in range(n) for j in range(4)]
    me = bpy.data.meshes.new("b"); me.from_pydata(v, [], f); o = bpy.data.objects.new("b", me); bpy.context.collection.objects.link(o); garder(o, m)
def ch_clous(_): bandeau_cheville(.016, .0018, "noir"); [pierre(E(2 * pi * (i + .5 * (z > 0)) / 22, z, .002), .0026, "argent", E(2 * pi * (i + .5 * (z > 0)) / 22)) for i in range(22) for z in (-.0036, .0036)]

LISTE = [("jonc_fin", "Jonc Fin", DEUX, jonc), ("jonc_large", "Jonc Large", GROS, large), ("deux_billes", "Deux Billes", DEUX, billes), ("spirale", "Spirale", DEUX, spirale), ("corde", "Corde", TROIS, corde), ("tresse", "Tresse", GROS, tresse),
    ("perles", "Chapelet", TROIS, perles), ("solitaire", "Solitaire", DEUX, solitaire), ("trio", "Trois Rubis", GROS, trio), ("eternite", "Éternité", DEUX, eternite), ("coeur", "Cœur Battant", DEUX, coeur_), ("fleur", "Fleur", DEUX, fleur),
    ("lune", "Lune", TROIS, lune), ("etoile", "Constellation", GROS, etoile_), ("serpent", "Serpent", GROS, serpent), ("vague", "Vague", TROIS, vague), ("infini", "Sans Fin", DEUX, infini), ("grelots", "Grelots", DEUX, grelots),
    ("chevron", "Chevron", TROIS, chevron), ("feuille", "Laurier", DEUX, feuille), ("couronne", "Couronne", GROS, couronne), ("cage", "La Cage", GROS, cage), ("clous", "Clous", GROS, clous),
    ("chaine_fine", "Chaîne Fine", 0, ch_fine), ("chaine_coeur", "Chaîne au Cœur", 0, ch_coeur), ("rang_perles", "Rang de Perles", 0, ch_perles), ("breloques", "Breloques", 0, ch_breloques), ("payal", "Payal à Grelots", 0, ch_grelots), ("manchette", "Manchette Cloutée", 0, ch_clous)]
os.makedirs(D, exist_ok=True); fiche = []; faits = []
for id, nom, r, faire in LISTE:
    parts.clear(); faire(r); bpy.ops.object.select_all(action="DESELECT")
    for o in parts:
        for p in o.data.polygons: p.use_smooth = not o.get("facettes")
        if not o.data.uv_layers: o.data.uv_layers.new(name="UVMap")
        o.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]; bpy.ops.object.join(); o = bpy.context.object; o.name = "kiffeurs_" + id; o.matrix_world = Matrix.Diagonal((1, .86 if r == GROS else 1, 1, 1)) @ o.matrix_world;  # le gros orteil est plus large que haut
    bpy.ops.object.transform_apply()
    bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.mesh.quads_convert_to_tris(); bpy.ops.object.mode_set(mode="OBJECT")
    o.data.name = o.name; tri = len(o.data.polygons)
    bpy.ops.wm.obj_export(filepath=os.path.join(D, o.name + ".obj"), export_selected_objects=True, forward_axis="Y", up_axis="Z", export_materials=True, export_triangulated_mesh=True)
    os.remove(os.path.join(D, o.name + ".mtl")); t = open(os.path.join(D, o.name + ".obj"), encoding="utf-8").read()
    fiche.append({"id": o.name, "fr": nom, "orteil": {GROS: "gros", DEUX: "2e", TROIS: "3e"}.get(r, "cheville"), "triangles": tri, "mm": [round(d * 1000, 1) for d in o.dimensions], "matieres": [m.name for m in o.data.materials], "usemtl": t.count("usemtl")}); faits.append(o); bpy.ops.object.select_all(action="DESELECT")
json.dump(fiche, open(os.path.join(D, "bijoux.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for f in fiche: print("KIF", f["id"], f["orteil"], f["triangles"], f["mm"], f["matieres"], f["usemtl"])

# planche : 6 colonnes, chaque bijou a la meme largeur
S = bpy.context.scene; C = 6
for i, o in enumerate(faits):
    k = .8 / max(o.dimensions); o.scale = (k, k, k); o.rotation_euler = (Matrix.Rotation(math.radians(-62), 3, "X") @ Matrix.Rotation(pi, 3, "Z") if fiche[i]["orteil"] == "cheville" else Matrix.Rotation(math.radians(48), 3, "X") @ Matrix.Rotation(math.radians(16), 3, "Y")).to_euler()
    o.location = (i % C, -(i // C), 0)
    c = bpy.data.curves.new("n", "FONT"); c.body = fiche[i]["fr"]; c.size = .085; c.align_x = "CENTER"; t = bpy.data.objects.new("n", c); S.collection.objects.link(t); t.location = (i % C, -(i // C) - .52, .3); c.materials.append(MAT["perle"])
L = (len(faits) + C - 1) // C; cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); S.collection.objects.link(cam); S.camera = cam; cam.data.type = "ORTHO"; cam.data.ortho_scale = max(C, L) + .3; cam.location = (C / 2 - .5, -L / 2 + .45, 5)
S.render.resolution_x, S.render.resolution_y = 320 * C, round(320 * (L + .2)); cam.data.sensor_fit = "HORIZONTAL"; cam.data.ortho_scale = C + .1
w = bpy.data.worlds.new("w"); S.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.05, .055, .065, 1); w.node_tree.nodes["Background"].inputs[1].default_value = 1
for p, e, s, c in (((1, 3, 6), 700, 4, (1, .93, .85)), ((6, -6, 5), 500, 5, (1, .8, .86)), ((-3, -3, 4), 300, 3, (.8, .88, 1))):
    l = bpy.data.lights.new("l", "AREA"); l.energy = e; l.size = s; l.color = c; o = bpy.data.objects.new("l", l); S.collection.objects.link(o); o.location = p; o.rotation_euler = (Vector((2.5, -2, 0)) - Vector(p)).to_track_quat("-Z", "Y").to_euler()
S.render.engine = "CYCLES"; S.cycles.samples = 48; S.cycles.use_denoising = True; S.view_settings.view_transform = "AgX"
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(D, "bijoux.blend")); S.render.filepath = os.path.join(D, "planche.png"); bpy.ops.render.render(write_still=True); print("KIF planche ok")
