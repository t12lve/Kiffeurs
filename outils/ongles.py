"""Sculpte les 12 sets d'ongles longs 3D Kiffeurs dans Blender 5.3 :
120 modeles .obj (10 par set : _l1.._l5, _r1.._r5, centres sur le lit ungueal),
12 icones 56x56 RGBA, ongles.json (avec bare_spots), ongles.blend et planche_ongles.png.

Usage :
  python outils/ongles.py
Axes : +X le long de l'orteil, +Y normale dorsale, +Z lateral, origine (0,0,0) au centre du lit ungueal.
"""
import json
import math
import os
import subprocess
import sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(R, "modeles", "ongles")
ASSETS = os.path.join(R, "mod", "kiffeurs", "assets")
BLENDER = r"C:\Program Files\Blender Foundation\Blender 5.3\blender.exe"

try:
    import bpy
except ImportError:
    if b"blender" in subprocess.run(["tasklist"], capture_output=True).stdout.lower():
        sys.exit("Blender est deja utilise : j'attends qu'il soit libre.")
    r = subprocess.run(
        [BLENDER, "-b", "--factory-startup", "--python-exit-code", "1", "-P", os.path.abspath(__file__), "--", *sys.argv[1:]],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    print("\n".join(l for l in (r.stdout + r.stderr).splitlines()
                    if l.startswith(("ONG", "Traceback", "  File")) or "Error" in l))
    sys.exit(r.returncode)

import bmesh
from mathutils import Matrix, Vector

pi, cos, sin = math.pi, math.cos, math.sin

# Exact nail-bed parameters extracted from Lucia's high-LOD foot mesh (feet_fr1_000_nude_cull+hi.#dd),
# calibrated for flush contact (~0.40-0.50mm lift) with encapsulated underside/cuticle/lateral folds (zero original-nail gap).
TOE_BEDS = {
    1: dict(bone="Toe10", x0=0.0355, x1=0.0505, zc=0.00175,  half_w=0.0083, y0=0.0119, sx=0.135, sz=0.082, cz=-54.2, ext=0.0055, lift=0.00035),
    2: dict(bone="Toe20", x0=0.0410, x1=0.0500, zc=0.04030,  half_w=0.00575, y0=0.0112, sx=-0.074, sz=-0.021, cz=-79.7, ext=0.0036, lift=0.00050),
    3: dict(bone="Toe20", x0=0.0352, x1=0.0437, zc=0.02590,  half_w=0.0049, y0=0.0098, sx=-0.031, sz=0.109, cz=-65.3, ext=0.0032, lift=0.00045),
    4: dict(bone="Toe20", x0=0.0266, x1=0.0336, zc=0.01008,  zc_r=0.01138,  half_w=0.00485, y0=0.0050, sx=-0.262, sz=0.139, cz=-109.6, ext=0.0026, lift=0.00070),
    5: dict(bone="Toe20", x0=0.0179, x1=0.0226, zc=-0.00140, zc_r=-0.00010, half_w=0.00350, y0=-0.0008, sx=-0.403, sz=0.311, cz=-106.1, ext=0.0020, lift=0.00040),
}

# 12 luxury 3D long toenail sets: 8 Square/Flat-end + 4 Rounded/Smooth-Oval (NO pointy claws)
NAIL_SETS = [
    {"id": "french_carre",   "fr": "French Carré Blanc",  "en": "White French Square",    "shape": "square", "ext_mul": 1.00, "style": "french",  "bed": "rose",     "tip": "blanc",    "deco": None},
    {"id": "french_ciel",    "fr": "French Bleu Ciel",    "en": "Baby Blue French",       "shape": "square", "ext_mul": 0.95, "style": "french2", "bed": "rose",     "tip": "ciel",     "deco": "twin_gem"},
    {"id": "french_royal",   "fr": "French Bleu Royal",   "en": "Royal Blue Crystal",     "shape": "square", "ext_mul": 1.05, "style": "french",  "bed": "rose",     "tip": "royal",    "deco": "cluster"},
    {"id": "fleur_perle",    "fr": "Fleur & Perles",      "en": "Pearl Blossom Square",   "shape": "square", "ext_mul": 1.05, "style": "solid",   "bed": "rose",     "tip": "rose",     "deco": "pearl_flower"},
    {"id": "bordeaux_carre", "fr": "Bordeaux Gloss",      "en": "Glossy Wine Square",     "shape": "square", "ext_mul": 0.85, "style": "solid",   "bed": "bordeaux", "tip": "bordeaux", "deco": None},
    {"id": "corail_fleur",   "fr": "Corail Floral",       "en": "Coral Floral Square",    "shape": "square", "ext_mul": 0.95, "style": "coral2",  "bed": "perle",    "tip": "corail",   "deco": "coral_flower"},
    {"id": "noir_carre",     "fr": "Noir Laqué Carré",    "en": "Glossy Black Square",    "shape": "square", "ext_mul": 1.00, "style": "solid",   "bed": "noir",     "tip": "noir",     "deco": None},
    {"id": "nu_carre",       "fr": "Nude Naturel Carré",  "en": "Sheer Nude Square",      "shape": "square", "ext_mul": 1.00, "style": "solid",   "bed": "rose",     "tip": "rose",     "deco": None},
    {"id": "rubis_arrondi",  "fr": "Rubis Arrondi",       "en": "Ruby Gloss Rounded",     "shape": "round",  "ext_mul": 1.35, "style": "solid",   "bed": "rubis",    "tip": "rubis",    "deco": None},
    {"id": "french_arrondi", "fr": "French Arrondi",      "en": "French Rounded",         "shape": "round",  "ext_mul": 1.30, "style": "french",  "bed": "rose",     "tip": "blanc",    "deco": None},
    {"id": "rose_arrondi",   "fr": "Rose Tendre Arrondi", "en": "Soft Pink Rounded",      "shape": "round",  "ext_mul": 1.30, "style": "solid",   "bed": "rose",     "tip": "rose",     "deco": None},
    {"id": "blanc_arrondi",  "fr": "Blanc Nacré Arrondi", "en": "Pearl White Rounded",    "shape": "round",  "ext_mul": 1.30, "style": "solid",   "bed": "perle",    "tip": "perle",    "deco": None},
]

# Studio Cycles materials (approximate visual preview matching the donor palette + glossy clearcoat)
MAT_SPECS = {
    "rose":     ((0.92, 0.72, 0.75), 0.0, 0.05, 1.0),
    "blanc":    ((0.96, 0.96, 0.97), 0.0, 0.04, 1.0),
    "perle":    ((0.93, 0.90, 0.87), 0.1, 0.06, 1.0),
    "ciel":     ((0.64, 0.80, 0.96), 0.0, 0.04, 1.0),
    "royal":    ((0.12, 0.28, 0.82), 0.0, 0.04, 1.0),
    "bordeaux": ((0.36, 0.02, 0.06), 0.0, 0.03, 1.0),
    "corail":   ((0.96, 0.34, 0.14), 0.0, 0.04, 1.0),
    "noir":     ((0.02, 0.02, 0.025), 0.05, 0.03, 1.0),
    "rubis":    ((0.68, 0.02, 0.09), 0.0, 0.03, 1.0),
    "or":       ((0.95, 0.72, 0.28), 1.0, 0.14, 0.3),
    "cristal":  ((0.88, 0.95, 1.00), 0.2, 0.02, 1.0),
}

bpy.ops.wm.read_factory_settings(use_empty=True)
MATS = {}
for name, (col, met, rug, coat) in MAT_SPECS.items():
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1.0)
    b.inputs["Metallic"].default_value = met
    b.inputs["Roughness"].default_value = rug
    if "Coat Weight" in b.inputs:
        b.inputs["Coat Weight"].default_value = coat
        b.inputs["Coat Roughness"].default_value = 0.02
    MATS[name] = m


def bed_zc(b, side):
    return b["zc"] if side == "L" else b.get("zc_r", b["zc"])


def toe_pivot(toe_idx, side="L"):
    """Exact nail-bed surface center in bone-local coordinates for pivot-centering & bare_spots."""
    b = TOE_BEDS[toe_idx]
    xm = 0.5 * (b["x0"] + b["x1"])
    zc = bed_zc(b, side)
    return bed_surface(toe_idx, xm, zc, side)


def compute_bare_spots():
    """Bone-local (x, y, z, rx, ry, rz) for L1..L5 and R1..R5 reproducing exact v1.2.0 10/10 barefoot fit."""
    spots = {}
    for side in ("L", "R"):
        for toe_idx in range(1, 6):
            b = TOE_BEDS[toe_idx]
            p = toe_pivot(toe_idx, side)
            key = f"{side.lower()}{toe_idx}"
            spots[key] = {
                "suffix": f"_{key}",
                "bone": f"SKEL_{side}_{b['bone']}",
                "toe": toe_idx,
                "side": side,
                "scale": 1,
                "x": round(p.x, 6),
                "y": round(p.y, 6),
                "z": round(p.z, 6),
                "rx": 0.0,
                "ry": 0.0,
                "rz": 0.0,
            }
    return spots


def bed_surface(toe_idx, x, z, side="L"):
    """Exact 3D point on the lifted nail bed surface (calibrated clearance above skin)."""
    b = TOE_BEDS[toe_idx]
    xm = 0.5 * (b["x0"] + b["x1"])
    dx = x - xm
    dz = z - bed_zc(b, side)
    # Slight longitudinal apex arch for realistic salon gel curve
    t_norm = (x - b["x0"]) / max(b["x1"] - b["x0"], 1e-5)
    apex_amp = 0.00035 if toe_idx == 1 else 0.00045
    apex = apex_amp * sin(pi * min(1.0, max(0.0, t_norm * 0.75)))
    y = b["y0"] + b["sx"] * dx + b["sz"] * dz + b["cz"] * (dz * dz) + b["lift"] + apex
    z_out = z if side == "L" else -z
    return Vector((x, y, z_out))


def build_nail_plate(toe_idx, shape, ext_mul, mat_bed, mat_tip, is_french, side="L", has_pinstripe=False):
    """Build ONE unified, welded curved 3D nail plate (zero internal walls) with crescent smile curve."""
    b = TOE_BEDS[toe_idx]
    x0 = b["x0"] - 0.0003
    x1_nat = b["x1"]
    ext = b["ext"] * ext_mul
    x_tip = x1_nat + ext
    hw = b["half_w"] * 1.06
    thick = 0.00048 if toe_idx == 1 else 0.00040

    nu = 24  # longitudinal subdivisions (dense for smooth C-curve & RT highlights)
    nv = 18  # transverse subdivisions
    iu_smile = 16
    smile_c = 0.72 if toe_idx == 1 else 0.70
    smile_depth = (0.22 if toe_idx == 1 else 0.16) if is_french else 0.0

    def u_profile(u, v_norm):
        """Return (x, z) for normalized u in [0..1] (cuticle->tip) and v_norm in [-1..1]."""
        x_cut = x0 + 0.0014 * (v_norm * v_norm)
        if shape == "square":
            x_end = x_tip - 0.00035 * (abs(v_norm) ** 6)
            w_scale = 1.0 + 0.03 * u
        else:
            x_end = x_tip - (0.0036 if toe_idx == 1 else 0.0022) * (v_norm * v_norm)
            w_scale = 1.0 - 0.12 * (max(0.0, u - 0.65) / 0.35) ** 1.6
        cut_taper = 1.0 - 0.05 * ((1.0 - u) ** 2.5)
        w = hw * w_scale * cut_taper
        x = x_cut + u * (x_end - x_cut)
        z = bed_zc(b, side) + v_norm * w
        return x, z

    bm = bmesh.new()
    top_grid = []
    bot_grid = []
    for iu in range(nu + 1):
        row_t = []
        row_b = []
        for iv in range(nv + 1):
            vn = -1.0 + 2.0 * (iv / nv)
            u_sm = smile_c - smile_depth * (vn * vn)
            if iu <= iu_smile:
                u = u_sm * (iu / iu_smile)
            else:
                u = u_sm + (1.0 - u_sm) * ((iu - iu_smile) / (nu - iu_smile))
            t_loc = thick
            if u < 0.12:
                t_loc *= 0.45 + 0.55 * (u / 0.12)
            if u > 0.94:
                t_loc *= 0.70 + 0.30 * ((1.0 - u) / 0.06)
            edge_t = t_loc * (0.65 + 0.35 * (1.0 - abs(vn) ** 4))
            x, z = u_profile(u, vn)
            p_surf = bed_surface(toe_idx, x, z, side)
            dz = z - bed_zc(b, side)
            n_est = Vector((-b["sx"], 1.0, -(b["sz"] + 2.0 * b["cz"] * dz) * (1 if side == "L" else -1))).normalized()
            # Encapsulate cuticle (u->0), lateral folds (|vn|->1), and nail-bed underside (u<0.78)
            # so zero original nail/polish is visible from any grazing front/side angle, while keeping free edge crisp.
            bed_blend = 1.0 if u <= 0.62 else (0.0 if u >= 0.78 else 1.0 - (u - 0.62) / 0.16)
            bed_blend = bed_blend * bed_blend * (3.0 - 2.0 * bed_blend)
            cuticle_tuck = (0.00038 * ((1.0 - u / 0.14) ** 2)) if u < 0.14 else 0.0
            lat_wrap = ((0.00045 if toe_idx == 1 else 0.00032) * bed_blend + 0.00018 * (1.0 - bed_blend)) * (abs(vn) ** 3)
            tip_drop = (0.00025 * (((u - 0.72) / 0.28) ** 2)) if (toe_idx == 1 and u > 0.72) else 0.0
            p_top = p_surf + n_est * (edge_t - cuticle_tuck - lat_wrap - tip_drop)
            p_bot_free = p_top - n_est * edge_t
            p_bot_bed = p_surf - n_est * (0.00075 + 0.00025 * (abs(vn) ** 2))
            p_bot = p_bot_free * (1.0 - bed_blend) + p_bot_bed * bed_blend
            row_t.append(bm.verts.new(p_top))
            row_b.append(bm.verts.new(p_bot))
        top_grid.append(row_t)
        bot_grid.append(row_b)

    mat_names = [mat_bed]
    if is_french and mat_tip not in mat_names:
        mat_names.append(mat_tip)
    if has_pinstripe and "blanc" not in mat_names:
        mat_names.append("blanc")
    mat_idx_map = {name: idx for idx, name in enumerate(mat_names)}

    def face_mat(iu):
        if not is_french or mat_bed == mat_tip:
            return mat_idx_map[mat_bed]
        if has_pinstripe and iu == iu_smile - 1:
            return mat_idx_map["blanc"]
        return mat_idx_map[mat_bed] if iu < iu_smile else mat_idx_map[mat_tip]

    for iu in range(nu):
        mi = face_mat(iu)
        for iv in range(nv):
            f1 = bm.faces.new((top_grid[iu][iv], top_grid[iu + 1][iv], top_grid[iu + 1][iv + 1], top_grid[iu][iv + 1]))
            f1.material_index = mi
            f2 = bm.faces.new((bot_grid[iu][iv], bot_grid[iu][iv + 1], bot_grid[iu + 1][iv + 1], bot_grid[iu + 1][iv]))
            f2.material_index = mi
        f3 = bm.faces.new((top_grid[iu][0], bot_grid[iu][0], bot_grid[iu + 1][0], top_grid[iu + 1][0]))
        f3.material_index = mi
        f4 = bm.faces.new((top_grid[iu][nv], top_grid[iu + 1][nv], bot_grid[iu + 1][nv], bot_grid[iu][nv]))
        f4.material_index = mi

    mi_front = face_mat(0)
    mi_back = face_mat(nu - 1)
    for iv in range(nv):
        f5 = bm.faces.new((top_grid[0][iv], top_grid[0][iv + 1], bot_grid[0][iv + 1], bot_grid[0][iv]))
        f5.material_index = mi_front
        f6 = bm.faces.new((top_grid[nu][iv], bot_grid[nu][iv], bot_grid[nu][iv + 1], top_grid[nu][iv + 1]))
        f6.material_index = mi_back

    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(f"nail_{toe_idx}_{mat_bed}")
    bm.to_mesh(me)
    bm.free()
    for p in me.polygons:
        p.use_smooth = True
    o = bpy.data.objects.new(me.name, me)
    bpy.context.collection.objects.link(o)
    for mn in mat_names:
        o.data.materials.append(MATS[mn])
    return [o]


def add_sphere(pos, r, mat_name, scale=(1, 1, 1), seg=10):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2 + 1, radius=r, location=pos, scale=scale)
    o = bpy.context.object
    for p in o.data.polygons:
        p.use_smooth = True
    o.data.materials.clear()
    o.data.materials.append(MATS[mat_name])
    return o


def add_gem(pos, r, mat_name, normal):
    v, f, n = [], [], 8
    for h, k in ((0.45, 0.55), (0.1, 1.0), (-0.05, 1.0)):
        v += [(r * k * cos(2 * pi * i / n), r * k * sin(2 * pi * i / n), r * h) for i in range(n)]
    v.append((0, 0, -0.5 * r))
    f.append(tuple(range(n)))
    for a in (0, 1):
        f += [(a * n + i, (a + 1) * n + i, (a + 1) * n + (i + 1) % n, a * n + (i + 1) % n) for i in range(n)]
    f += [(2 * n + i, 3 * n, 2 * n + (i + 1) % n) for i in range(n)]
    me = bpy.data.meshes.new("gem")
    me.from_pydata(v, [], f)
    o = bpy.data.objects.new("gem", me)
    bpy.context.collection.objects.link(o)
    o.matrix_world = Matrix.Translation(pos) @ Vector((0, 0, 1)).rotation_difference(Vector(normal).normalized()).to_matrix().to_4x4()
    o.data.materials.append(MATS[mat_name])
    return o


def add_radial_petal(center_pos, n_up, radial_dir, length, width, thick, mat_name):
    """Add an oval/teardrop petal oriented radially around n_up."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=10, ring_count=6, radius=1.0, location=(0, 0, 0))
    o = bpy.context.object
    for p in o.data.polygons:
        p.use_smooth = True
    o.data.materials.clear()
    o.data.materials.append(MATS[mat_name])
    x_ax = (radial_dir - n_up * radial_dir.dot(n_up)).normalized()
    z_ax = n_up.normalized()
    y_ax = z_ax.cross(x_ax).normalized()
    rot = Matrix((
        (x_ax.x * length * 0.5, y_ax.x * width * 0.5, z_ax.x * thick * 0.5, center_pos.x),
        (x_ax.y * length * 0.5, y_ax.y * width * 0.5, z_ax.y * thick * 0.5, center_pos.y),
        (x_ax.z * length * 0.5, y_ax.z * width * 0.5, z_ax.z * thick * 0.5, center_pos.z),
        (0.0, 0.0, 0.0, 1.0),
    ))
    o.matrix_world = rot
    return o


def add_decorations(toe_idx, deco, side="L"):
    """Sculpt 3D pearls, radial-petal flowers, and crystal gems directly onto the lifted nail plate."""
    if not deco:
        return []
    b = TOE_BEDS[toe_idx]
    objs = []
    sgn = 1.0 if side == "L" else -1.0
    n_up = Vector((-b["sx"], 1.0, -b["sz"] * sgn)).normalized()

    def pt_on_nail(u_frac, v_frac, lift=0.00055):
        x = b["x0"] + u_frac * (b["x1"] + b["ext"] - b["x0"])
        z = bed_zc(b, side) + v_frac * b["half_w"]
        return bed_surface(toe_idx, x, z, side) + n_up * lift

    if deco == "twin_gem" and toe_idx == 1:
        # Ref 2: twin tiny crystals near cuticle center of big toe
        objs.append(add_gem(pt_on_nail(0.18, 0.0, 0.00065), 0.00075, "cristal", n_up))
        objs.append(add_gem(pt_on_nail(0.28, 0.05, 0.00060), 0.00055, "cristal", n_up))

    elif deco == "cluster" and toe_idx == 1:
        # Ref 6: 3D crystal cluster on big toe
        objs.append(add_gem(pt_on_nail(0.28, 0.0, 0.00075), 0.00125, "cristal", n_up))
        for ang in (0.0, 1.3, -1.3, 2.5, -2.5):
            p = pt_on_nail(0.28 + 0.07 * cos(ang), 0.20 * sin(ang), 0.00065)
            objs.append(add_gem(p, 0.00065, "cristal", n_up))

    elif deco == "pearl_flower":
        if toe_idx == 1:
            # Ref 1: deeper lateral pearl cuticle arc + plump 5-petal white blossom with gold center
            for i in range(13):
                vf = -0.86 + 1.72 * (i / 12.0)
                uf = 0.04 + 0.18 * (vf * vf)
                r = 0.00046 if i in (0, 12) else 0.00060
                objs.append(add_sphere(pt_on_nail(uf, vf, 0.00060), r, "perle", (1.0, 0.72, 1.0), seg=10))
            fc = pt_on_nail(0.20, -0.26, 0.00075)
            objs.append(add_sphere(fc, 0.00065, "or", (1.0, 0.75, 1.0), seg=10))
            for k in range(5):
                a = 2.0 * pi * k / 5.0
                pc = pt_on_nail(0.20 + 0.07 * cos(a), -0.26 + 0.15 * sin(a), 0.00068)
                objs.append(add_radial_petal(pc, n_up, pc - fc, 0.00150, 0.00105, 0.00055, "blanc"))
        elif toe_idx == 2:
            # Ref 1: mini pearl arc on 2nd toe
            for i in range(5):
                vf = -0.68 + 1.36 * (i / 4.0)
                uf = 0.05 + 0.12 * (vf * vf)
                objs.append(add_sphere(pt_on_nail(uf, vf, 0.00055), 0.00042, "perle", (1.0, 0.72, 1.0), seg=8))

    elif deco == "coral_flower" and toe_idx == 1:
        # Ref 5: 4 bold 5-petal coral flowers + 5 coral accent dots filling the milky-white big toe
        flowers = [(0.22, -0.35), (0.42, 0.34), (0.64, -0.28), (0.80, 0.34)]
        for cu, cv in flowers:
            fc = pt_on_nail(cu, cv, 0.00062)
            objs.append(add_sphere(fc, 0.00052, "perle", (1.0, 0.55, 1.0), seg=8))
            for k in range(5):
                a = 2.0 * pi * k / 5.0
                pc = pt_on_nail(cu + 0.065 * cos(a), cv + 0.13 * sin(a), 0.00058)
                objs.append(add_radial_petal(pc, n_up, pc - fc, 0.00165, 0.00100, 0.00042, "corail"))
        for du, dv in ((0.18, 0.32), (0.46, -0.42), (0.50, 0.02), (0.82, -0.36), (0.86, 0.02)):
            objs.append(add_sphere(pt_on_nail(du, dv, 0.00056), 0.00055, "corail", (1.0, 0.45, 1.0), seg=8))

    return objs


def build_part(style, side, toe_idx):
    """Build one pivot-centered exportable per-toe part: l1..l5 or r1..r5."""
    objs = []
    if style["style"] in ("french",):
        bed_m, tip_m, is_fr = style["bed"], style["tip"], True
    elif style["style"] in ("french2", "coral2"):
        if toe_idx == 1:
            bed_m, tip_m, is_fr = style["bed"], style["tip"], (style["style"] == "french2")
        else:
            bed_m, tip_m, is_fr = style["tip"], style["tip"], False
    else:
        bed_m, tip_m, is_fr = style["bed"], style["tip"], False

    has_pin = (style["id"] == "french_ciel" and toe_idx == 1)
    objs.extend(build_nail_plate(toe_idx, style["shape"], style["ext_mul"], bed_m, tip_m, is_fr, side, has_pinstripe=has_pin))
    objs.extend(add_decorations(toe_idx, style["deco"], side))

    bpy.ops.object.select_all(action="DESELECT")
    for o in objs:
        if not o.data.uv_layers:
            o.data.uv_layers.new(name="UVMap")
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    bpy.ops.object.join()
    o = bpy.context.object
    pivot = toe_pivot(toe_idx, side)
    o.data.transform(Matrix.Translation(-pivot))
    part = f"{side.lower()}{toe_idx}"
    tag = f"kiffeurs_ongle_{style['id']}_{part}"
    o.name = tag
    o.data.name = tag
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.mesh.normals_make_consistent(inside=False)
    bpy.ops.mesh.quads_convert_to_tris()
    bpy.ops.object.mode_set(mode="OBJECT")

    obj_path = os.path.join(D, tag + ".obj")
    bpy.ops.wm.obj_export(
        filepath=obj_path,
        export_selected_objects=True,
        forward_axis="Y",
        up_axis="Z",
        export_materials=True,
        export_triangulated_mesh=True,
    )
    mtl_path = os.path.join(D, tag + ".mtl")
    if os.path.exists(mtl_path):
        os.remove(mtl_path)

    mats = [m.name for m in o.data.materials]
    tri = len(o.data.polygons)
    bpy.ops.object.select_all(action="DESELECT")
    return o, {
        "id": tag,
        "style": style["id"],
        "part": part,
        "side": side,
        "toe": toe_idx,
        "bone": f"SKEL_{side}_{TOE_BEDS[toe_idx]['bone']}",
        "triangles": tri,
        "matieres": mats,
    }


def main():
    os.makedirs(D, exist_ok=True)
    os.makedirs(ASSETS, exist_ok=True)
    for fn in os.listdir(D):
        if (fn.endswith("_l25.obj") or fn.endswith("_r25.obj")) and fn.startswith("kiffeurs_ongle_"):
            os.remove(os.path.join(D, fn))

    fiche = []
    preview_objs = []
    bare_spots = compute_bare_spots()

    for st in NAIL_SETS:
        l_objs = {}
        for side in ("L", "R"):
            for toe_idx in range(1, 6):
                o, info = build_part(st, side, toe_idx)
                fiche.append(info)
                print("ONG", info["id"], info["triangles"], info["matieres"])
                if side == "L":
                    l_objs[toe_idx] = o
                else:
                    bpy.data.objects.remove(o, do_unlink=True)
        # Keep L1..L5 for icon & contact sheet
        preview_objs.append((st, l_objs))

    payload = {
        "version": "1.2.0",
        "pivot_convention": {
            "origin": "nail_bed_surface_center",
            "axes": "+X along toe length, +Y dorsal normal, +Z lateral",
        },
        "bare_spots": bare_spots,
        "models": fiche,
    }
    with open(os.path.join(D, "ongles.json"), "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)

    if "--no-render" in sys.argv:
        print("ONG obj-only ok")
        return

    # Studio lighting & Cycles setup
    M_1TO20 = Matrix((
        (0.997903, 0.0, 0.064731, 0.00212),
        (0.0, 1.0, 0.0, 0.00647),
        (-0.064731, 0.0, 0.997903, 0.063604),
        (0.0, 0.0, 0.0, 1.0),
    ))
    l_pivots = {t: Matrix.Translation(toe_pivot(t, "L")) for t in range(1, 6)}

    S = bpy.context.scene
    w = bpy.data.worlds.new("w")
    S.world = w
    w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (0.03, 0.032, 0.04, 1.0)
    w.node_tree.nodes["Background"].inputs[1].default_value = 0.35

    for p, e, s, c in (
        ((0.08, 0.12, 0.18), 0.55, 0.06, (1.0, 0.97, 0.94)),
        ((-0.12, 0.08, 0.12), 0.30, 0.08, (0.95, 0.90, 1.0)),
        ((0.02, 0.10, -0.10), 0.35, 0.06, (0.88, 0.94, 1.0)),
    ):
        l = bpy.data.lights.new("l", "AREA")
        l.energy = e
        l.size = s
        l.color = c
        lo = bpy.data.objects.new("l", l)
        S.collection.objects.link(lo)
        lo.location = p
        lo.rotation_euler = (Vector((0.038, 0.008, 0.032)) - Vector(p)).to_track_quat("-Z", "Y").to_euler()

    S.render.engine = "CYCLES"
    S.cycles.samples = 48
    S.cycles.use_denoising = True
    S.view_settings.view_transform = "AgX"

    # Hide all preview objects first, then render 56x56 RGBA icons
    for _, l_objs in preview_objs:
        for o in l_objs.values():
            o.hide_render = True

    cam_d = bpy.data.cameras.new("cam_icon")
    cam_d.type = "ORTHO"
    cam_d.ortho_scale = 0.068
    cam_o = bpy.data.objects.new("cam_icon", cam_d)
    S.collection.objects.link(cam_o)
    S.camera = cam_o

    # Use top-down +Z camera and place each nail set at origin using rot_sheet
    rot_sheet = Matrix.Rotation(math.radians(90), 4, "Z") @ Matrix.Rotation(math.radians(76), 4, "X")
    icon_t = rot_sheet @ Matrix.Translation((-0.038, -0.008, -0.035))
    for _, l_objs in preview_objs:
        for t, o in l_objs.items():
            o.matrix_world = icon_t @ (M_1TO20 @ l_pivots[t] if t == 1 else l_pivots[t])

    # Re-aim lights for top-down +Z view
    for lo in [o for o in S.collection.objects if o.type == "LIGHT"]:
        if lo.location.z < 0:
            lo.location.z = 0.22
        lo.location = (lo.location.x * 2.5, lo.location.y * 2.0, 0.35)
        lo.data.energy *= 4.0
        lo.data.size = 0.25
        lo.rotation_euler = (Vector((0.0, 0.0, 0.0)) - lo.location).to_track_quat("-Z", "Y").to_euler()

    cam_o.location = (0.0, 0.0, 0.25)
    cam_o.rotation_euler = (0.0, 0.0, 0.0)

    S.render.resolution_x = 56
    S.render.resolution_y = 56
    S.render.film_transparent = True
    S.render.image_settings.file_format = "PNG"
    S.render.image_settings.color_mode = "RGBA"

    for st, l_objs in preview_objs:
        for o in l_objs.values():
            o.hide_render = False
        S.render.filepath = os.path.join(ASSETS, f"kiffeurs_ongle_{st['id']}.png")
        bpy.ops.render.render(write_still=True)
        for o in l_objs.values():
            o.hide_render = True
        print("ONG icon", st["id"])

    # Now arrange all 12 sets on a 4x3 studio contact sheet in XY plane (+Y dorsal -> +Z camera)
    S.render.film_transparent = False
    S.render.image_settings.color_mode = "RGB"

    cols, rows = 4, 3
    sx, sy = 0.098, 0.085
    for idx, (st, l_objs) in enumerate(preview_objs):
        col = idx % cols
        row = idx // cols
        dx = (col - (cols - 1) / 2.0) * sx
        dy = ((rows - 1) / 2.0 - row) * sy + 0.008
        base_t = Matrix.Translation((dx, dy, 0.0)) @ icon_t
        for t, o in l_objs.items():
            o.hide_render = False
            o.matrix_world = base_t @ (M_1TO20 @ l_pivots[t] if t == 1 else l_pivots[t])
        # Label cleanly below the nails
        fc = bpy.data.curves.new(f"lbl_{st['id']}", "FONT")
        fc.body = st["fr"]
        fc.size = 0.0052
        fc.align_x = "CENTER"
        to = bpy.data.objects.new(f"lbl_{st['id']}", fc)
        S.collection.objects.link(to)
        to.location = (dx, dy - 0.035, 0.025)
        fc.materials.append(MATS["blanc"])

    cam_d.ortho_scale = cols * sx + 0.02
    cam_o.location = (0.0, 0.0, 0.40)
    cam_o.rotation_euler = (0.0, 0.0, 0.0)
    S.render.resolution_x = 1600
    S.render.resolution_y = 1100
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(D, "ongles.blend"))
    S.render.filepath = os.path.join(D, "planche_ongles.png")
    bpy.ops.render.render(write_still=True)
    print("ONG planche ok")


if __name__ == "__main__":
    main()
