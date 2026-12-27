"""Render 60 fps Cycles OptiX macro 3D jewelry turntables with transparent alpha from modeles/kiffeurs/bijoux.blend.
Run via:
  "C:\Program Files\Blender Foundation\Blender 5.3\blender.exe" -b -P render_jewels.py [-- --preview]
"""
import math, os, sys, time
import bpy
from mathutils import Euler, Vector

PREVIEW = "--preview" in sys.argv
BLEND_PATH = r"d:\Kiffeur\modeles\kiffeurs\bijoux.blend"
OUT_ROOT = r"d:\Kiffeur\launch-film\assets\jewels_preview" if PREVIEW else r"d:\Kiffeur\launch-film\assets\jewels"

# Note on geometry coordinates in outils/bijoux.py:
#   Rings: hole axis = Z, decorative crest (heart, rubies, serpent head, crown front) = +Y.
#   So camera sits along +Y looking toward origin (0,0,0) with an elevated hero angle, OR we rotate ring +180 deg Z!
#   Anklets (Payal): leg axis = Z, front = +Y, 22 bells hang downward at -Z!
# (object_name, short_id, n_frames, cam_elev_deg, roll_deg, yaw_start_deg, yaw_end_deg, cam_dist)
JEWELS = [
    ("kiffeurs_couronne", "couronne",  96,  24.0,  -8.0,  -32.0,   42.0, 2.90),
    ("kiffeurs_serpent",  "serpent",   84,  28.0,  10.0,  -38.0,   38.0, 2.85),
    ("kiffeurs_trio",     "trio",      72,  32.0,  -6.0,  -34.0,   34.0, 2.85),
    ("kiffeurs_coeur",    "coeur",     72,  30.0,   8.0,  -34.0,   34.0, 2.85),
    ("kiffeurs_payal",    "payal",    114,  18.0,  -5.0,  -45.0,   55.0, 2.95),
]

bpy.ops.wm.open_mainfile(filepath=BLEND_PATH)
scene = bpy.context.scene

# Enable RTX 5090 OptiX GPU rendering
scene.render.engine = "CYCLES"
prefs = bpy.context.preferences.addons["cycles"].preferences
prefs.compute_device_type = "OPTIX"
prefs.get_devices()
for d in prefs.devices:
    d.use = (d.type == "OPTIX")
scene.cycles.device = "GPU"
scene.cycles.samples = 64
scene.cycles.use_adaptive_sampling = True
scene.cycles.adaptive_threshold = 0.015
scene.cycles.use_denoising = True
scene.cycles.denoiser = "OPTIX"
scene.cycles.max_bounces = 8
scene.cycles.glossy_bounces = 6
scene.cycles.transmission_bounces = 8
scene.cycles.transparent_max_bounces = 6

scene.render.resolution_x = 1080
scene.render.resolution_y = 1080
scene.render.resolution_percentage = 100
scene.render.film_transparent = True
scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.color_mode = "RGBA"
scene.render.image_settings.compression = 15

scene.view_settings.view_transform = "AgX"
try:
    scene.view_settings.look = "AgX - Medium High Contrast"
except Exception:
    pass
scene.view_settings.exposure = -0.05

# Remove old lights, cameras, and text objects
for obj in list(bpy.data.objects):
    if obj.type in ("LIGHT", "CAMERA", "FONT"):
        bpy.data.objects.remove(obj, do_unlink=True)

# Luxury Parisian Horology PBR material tuning (zero alteration to mesh geometry!)
def tune_mat(name, base=None, metallic=None, rough=None, coat=0.0, coat_rough=0.03, trans=0.0, ior=1.45):
    m = bpy.data.materials.get(name)
    if not m or not m.use_nodes:
        return
    bsdf = m.node_tree.nodes.get("Principled BSDF")
    if not bsdf:
        return
    if base is not None:
        bsdf.inputs["Base Color"].default_value = (*base, 1.0)
    if metallic is not None:
        bsdf.inputs["Metallic"].default_value = metallic
    if rough is not None:
        bsdf.inputs["Roughness"].default_value = rough
    if "Coat Weight" in bsdf.inputs:
        bsdf.inputs["Coat Weight"].default_value = coat
        bsdf.inputs["Coat Roughness"].default_value = coat_rough
    if "Transmission Weight" in bsdf.inputs:
        bsdf.inputs["Transmission Weight"].default_value = trans
    if "IOR" in bsdf.inputs:
        bsdf.inputs["IOR"].default_value = ior

tune_mat("or",      base=(0.96, 0.62, 0.16), metallic=1.0,  rough=0.16, coat=0.15, coat_rough=0.05)
tune_mat("argent",  base=(0.90, 0.92, 0.96), metallic=1.0,  rough=0.13, coat=0.12, coat_rough=0.04)
tune_mat("rubis",   base=(0.74, 0.012, 0.045), metallic=0.06, rough=0.025, coat=1.0, coat_rough=0.015, trans=0.25, ior=1.77)
tune_mat("glace",   base=(0.86, 0.94, 1.0),  metallic=0.05, rough=0.02, coat=1.0, coat_rough=0.01, trans=0.55, ior=2.4)
tune_mat("noir",    base=(0.02, 0.02, 0.025), metallic=0.92, rough=0.18, coat=0.40, coat_rough=0.05)

# Clean dark studio dome world (NO zebra stripes! Smooth vertical velvet falloff for pure Cartier reflections)
world = bpy.data.worlds.new("JewelerStudioWorld")
scene.world = world
world.use_nodes = True
wn = world.node_tree.nodes
wl = world.node_tree.links
wn.clear()
w_out = wn.new("ShaderNodeOutputWorld")
w_bg = wn.new("ShaderNodeBackground")
w_tc = wn.new("ShaderNodeTexCoord")
w_sep = wn.new("ShaderNodeSeparateXYZ")
w_map = wn.new("ShaderNodeMapRange")
w_map.inputs["From Min"].default_value = -0.6
w_map.inputs["From Max"].default_value = 0.8
w_ramp = wn.new("ShaderNodeValToRGB")
w_ramp.color_ramp.elements[0].position = 0.0
w_ramp.color_ramp.elements[0].color = (0.010, 0.008, 0.014, 1.0)
e_mid = w_ramp.color_ramp.elements.new(0.55)
e_mid.color = (0.095, 0.075, 0.088, 1.0)
w_ramp.color_ramp.elements[1].position = 1.0
w_ramp.color_ramp.elements[1].color = (0.42, 0.34, 0.28, 1.0)
wl.new(w_tc.outputs["Generated"], w_sep.inputs["Vector"])
wl.new(w_sep.outputs["Z"], w_map.inputs["Value"])
wl.new(w_map.outputs["Result"], w_ramp.inputs["Fac"])
wl.new(w_ramp.outputs["Color"], w_bg.inputs["Color"])
w_bg.inputs["Strength"].default_value = 0.85
wl.new(w_bg.outputs["Background"], w_out.inputs["Surface"])

# Sculpted 4-light Parisian Jeweler Studio Softbox Rig (camera is on +Y looking toward 0,0,0)
def add_light(name, pos, target, energy, size_x, size_y, color):
    ld = bpy.data.lights.new(name, "AREA")
    ld.shape = "RECTANGLE"
    ld.size = size_x
    ld.size_y = size_y
    ld.energy = energy
    ld.color = color
    lo = bpy.data.objects.new(name, ld)
    scene.collection.objects.link(lo)
    lo.location = Vector(pos)
    lo.rotation_euler = (Vector(target) - Vector(pos)).to_track_quat("-Z", "Y").to_euler()
    return lo

# Key softbox: upper-left-front warm 18k champagne strip
add_light("Key",  (-2.8,  2.4,  2.6), (0, 0, 0), 260.0, 2.2, 0.85, (1.00, 0.88, 0.72))
# Specular highlight strip: upper-right-front crisp ivory softbox for clean metallic catchlights
add_light("Spec", ( 2.5,  2.8,  1.6), (0, 0, 0), 170.0, 1.4, 0.55, (1.00, 0.96, 0.90))
# Back Rim: behind-right golden-white rim to carve the silhouette cleanly from obsidian velvet
add_light("Rim",  ( 2.2, -3.0,  2.0), (0, 0, 0), 340.0, 2.6, 0.90, (1.00, 0.92, 0.82))
# Vice Crimson/Fuchsia lower edge accent: whisper of Worship Red / Dusk Fuchsia in shadow reflections
add_light("Ruby", (-2.2,  1.2, -2.0), (0, 0, 0),  65.0, 2.0, 0.90, (0.95, 0.12, 0.34))

# Macro 85mm cinema lens
cam_data = bpy.data.cameras.new("MacroCam")
cam_data.lens = 85.0
cam_data.dof.use_dof = True
cam_data.dof.aperture_fstop = 5.6
cam_obj = bpy.data.objects.new("MacroCam", cam_data)
scene.collection.objects.link(cam_obj)
scene.camera = cam_obj

# Hide all jewel meshes initially
for o in bpy.data.objects:
    if o.type == "MESH":
        o.hide_render = True
        o.hide_viewport = True

os.makedirs(OUT_ROOT, exist_ok=True)
t_global = time.time()

for obj_name, short_id, n_frames, elev_deg, roll_deg, yaw0, yaw1, dist in JEWELS:
    obj = bpy.data.objects.get(obj_name)
    if not obj:
        print(f"MISSING OBJECT: {obj_name}")
        continue

    obj.hide_render = False
    obj.hide_viewport = False
    obj.location = (0.0, 0.0, 0.0)
    obj.rotation_euler = (0.0, 0.0, 0.0)
    obj.scale = (1.0, 1.0, 1.0)
    bpy.context.view_layer.update()

    # Recenter mesh vertices to bounding-box center
    bbox = [Vector(c) for c in obj.bound_box]
    center = sum(bbox, Vector((0, 0, 0))) / 8.0
    for v in obj.data.vertices:
        v.co -= center
    obj.data.update()
    bpy.context.view_layer.update()

    max_dim = max(obj.dimensions)
    norm_s = 1.0 / max(max_dim, 1e-5)
    obj.scale = (norm_s, norm_s, norm_s)
    bpy.context.view_layer.update()

    # Position camera on +Y looking toward origin (so crest of rings & front of payal face camera!)
    el = math.radians(elev_deg)
    cam_pos = Vector((0.0, dist * math.cos(el), dist * math.sin(el)))
    cam_obj.location = cam_pos
    cam_obj.rotation_euler = (Vector((0, 0, 0)) - cam_pos).to_track_quat("-Z", "Y").to_euler()
    cam_data.dof.focus_distance = max(0.5, dist - 0.35)

    # Parent pivot for slight editorial roll tilt; spin jewel around its own Z axis (and gentle pitch breath)
    pivot = bpy.data.objects.new(f"Pivot_{short_id}", None)
    scene.collection.objects.link(pivot)
    pivot.location = (0, 0, 0)
    # Rings sit horizontally (band around Z, crest at +Y). Tilt them slightly forward (+X toward +Y camera)
    # except payal which is already upright with bells hanging along -Z!
    base_pitch = math.radians(-10.0 if short_id == "payal" else 18.0)
    pivot.rotation_euler = Euler((base_pitch, math.radians(roll_deg), 0.0), "XYZ")
    obj.parent = pivot

    out_dir = os.path.join(OUT_ROOT, short_id)
    os.makedirs(out_dir, exist_ok=True)
    t0 = time.time()
    frame_list = [n_frames // 2] if PREVIEW else list(range(n_frames))
    for f in frame_list:
        u = f / max(1, n_frames - 1)
        # Decelerated editorial entry into silky continuous glide (never freezes)
        eased = 0.25 * (1.0 - (1.0 - u) ** 3) + 0.75 * u
        yaw = math.radians(yaw0 + (yaw1 - yaw0) * eased)
        pitch_wobble = math.radians(3.0 * math.sin(u * math.pi * 1.5))
        obj.rotation_euler = Euler((pitch_wobble, 0.0, yaw), "XYZ")
        scene.render.filepath = os.path.join(out_dir, f"f{f:04d}.png")
        bpy.ops.render.render(write_still=True)
    dt = time.time() - t0
    print(f"RENDERED {short_id}: {len(frame_list)}/{n_frames} frames in {dt:.1f}s")

    obj.parent = None
    bpy.data.objects.remove(pivot, do_unlink=True)
    obj.hide_render = True
    obj.hide_viewport = True

print(f"ALL JEWELS DONE in {time.time() - t_global:.1f}s")
