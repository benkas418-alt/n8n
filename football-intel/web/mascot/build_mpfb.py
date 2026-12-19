"""D146 (plan B): the sign-in mascot on a real human body from MPFB (MakeHuman, CC0 assets).

MPFB gives the anatomy and a Mixamo-named skeleton. On top of it: the kit from the owner's
reference (cut out of the body mesh, so it follows every bone), anime eyes, short locs,
two-tone shading with ink lines, and four clips: idle (juggle loop), drop, recover, win.
Mixamo animations can later replace the hand-made keys: the bone names already match.

Run: blender -b -P build_mpfb.py -- <out_dir> [still|clips]
Needs the MPFB extension (extensions.blender.org/add-ons/mpfb) installed in Blender 4.2.
"""

import math
import os
import sys

import bmesh
import bpy
from mathutils import Euler, Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from look import ball_mesh, srgb, toon  # noqa: E402

from bl_ext.user_default.mpfb.services.humanservice import HumanService  # noqa: E402
from bl_ext.user_default.mpfb.services.targetservice import TargetService  # noqa: E402

ARGS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT = ARGS[0] if ARGS else "/tmp/mascot"
MODE = ARGS[1] if len(ARGS) > 1 else "still"
os.makedirs(OUT, exist_ok=True)

# ---------------------------------------------------------------- scene and look
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.device = "CPU"
scene.cycles.samples = 20
scene.cycles.use_denoising = True
scene.render.film_transparent = True
scene.render.resolution_x, scene.render.resolution_y = 420, 600
scene.render.fps = 24
scene.view_settings.view_transform = "Standard"

NOLINES = bpy.data.collections.new("nolines")
scene.collection.children.link(NOLINES)
scene.render.use_freestyle = True
scene.render.line_thickness_mode = "ABSOLUTE"
fs = scene.view_layers[0].freestyle_settings
ls = fs.linesets[0] if fs.linesets else fs.linesets.new("ink")
ls.select_by_visibility = ls.select_by_edge_types = True
ls.select_silhouette, ls.select_border, ls.select_crease = True, False, False
ls.select_by_collection = True
ls.collection = NOLINES
ls.collection_negation = "EXCLUSIVE"
if ls.linestyle is None:
    ls.linestyle = bpy.data.linestyles.new("ink")
ls.linestyle.color = (0.06, 0.04, 0.03)
ls.linestyle.thickness = 1.4

world = bpy.data.worlds.new("world")
scene.world = world
world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = (0.85, 0.9, 0.95, 1)
world.node_tree.nodes["Background"].inputs[1].default_value = 0.5
for name, energy, rot in (("key", 3.2, (24, -14, -35)), ("rim", 1.6, (70, 30, 150))):
    light = bpy.data.objects.new(name, bpy.data.lights.new(name, "SUN"))
    light.data.energy = energy
    light.data.angle = math.radians(5)
    light.rotation_euler = Euler([math.radians(a) for a in rot])
    scene.collection.objects.link(light)

SKIN = toon("skin", "#6b3f26", 0.4)
SKIN_D = toon("skin_dark", "#4a2817", 0.42)
HAIR = toon("locs", "#0b0908", 0.28, gloss=0.06)
KIT = toon("kit", "#1d6b42", 0.36, dark="#103622")
SHORTS = toon("shorts", "#0f3a24", 0.32, dark="#08180f")
BLACK = toon("trim_black", "#111413", 0.42)
TRIM = toon("trim", "#f4f2ea", 0.6)
SOCK = toon("socks", "#121514", 0.42)
BOOT = toon("boots", "#1f8a52", 0.4, gloss=0.25)
WHITE = toon("eye_white", "#f2efe8", 0.75)
IRIS = toon("iris", "#0c0a0a", 0.45, gloss=0.4)
BALL_W = toon("ball_white", "#f7f6f1", 0.6, gloss=0.2)
BALL_B = toon("ball_black", "#1f2421", 0.55, gloss=0.2)


def link(obj, coll=None):
    (coll or scene.collection).objects.link(obj)
    return obj


# ---------------------------------------------------------------- the human
macro = TargetService.get_default_macro_info_dict()
macro.update({"gender": 1.0, "age": 0.42, "muscle": 0.7, "weight": 0.36, "height": 0.6, "proportions": 0.95})
macro["race"] = {"african": 1.0, "asian": 0.0, "caucasian": 0.0}
HUMAN = HumanService.create_human(macro_detail_dict=macro, feet_on_ground=True)
RIG = HumanService.add_builtin_rig(HUMAN, "mixamo")
HUMAN.data.materials.clear()
HUMAN.data.materials.append(SKIN)
for p in HUMAN.data.polygons:
    p.use_smooth = True
sub = HUMAN.modifiers.new("subsurf", "SUBSURF")
sub.levels = sub.render_levels = 1
for pb in RIG.pose.bones:
    pb.rotation_mode = "XYZ"


def B(name):
    return RIG.pose.bones["mixamorig:" + name]


def rest_coords(obj):
    """Vertex positions with the body shape applied (shape keys) and no modifiers."""
    states = [(m, m.show_viewport) for m in obj.modifiers]
    for m, _ in states:
        m.show_viewport = False
    dg = bpy.context.evaluated_depsgraph_get()
    ev = obj.evaluated_get(dg)
    me = ev.to_mesh()
    co = [obj.matrix_world @ v.co for v in me.vertices]
    nrm = [v.normal.copy() for v in me.vertices]
    ev.to_mesh_clear()
    for m, s in states:
        m.show_viewport = s
    return co, nrm


CO, NRM = rest_coords(HUMAN)


def group_set(obj, name, minw=0.5):
    gi = obj.vertex_groups[name].index
    return {v.index for v in obj.data.vertices if any(g.group == gi and g.weight >= minw for g in v.groups)}


BODY = group_set(HUMAN, "body", 0.01)


def centre(name):
    pts = [CO[i] for i in group_set(HUMAN, name)]
    return sum(pts, Vector()) / len(pts)


def cut(name, keep, offset, mat, smooth_steps=0, levels=1, voxel=0.0):
    """A garment cut out of the body: the kept vertices, pushed out along the normals."""
    obj = HUMAN.copy()
    obj.data = HUMAN.data.copy()
    obj.name = name
    link(obj)
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    bm.verts.ensure_lookup_table()
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.index not in BODY or not keep(CO[v.index])], context="VERTS")
    bm.to_mesh(obj.data)
    bm.free()
    obj.data.materials.clear()
    obj.data.materials.append(mat)
    for m in list(obj.modifiers):
        if m.type in ("MASK", "SUBSURF"):
            obj.modifiers.remove(m)
    if smooth_steps:
        sm = obj.modifiers.new("smooth", "SMOOTH")
        sm.factor, sm.iterations = 1.0, smooth_steps
        bpy.ops.object.select_all(action="DESELECT")
    disp = obj.modifiers.new("cloth_gap", "DISPLACE")
    disp.strength, disp.mid_level = offset, 0.0
    order = [m.name for m in obj.modifiers]
    for i, mname in enumerate([n for n in order if n in ("smooth", "cloth_gap")]):
        bpy.context.view_layer.objects.active = obj
        bpy.ops.object.modifier_move_to_index(modifier=mname, index=i)
    if voxel:  # solid shell (boots): rebuilt after the rig moves it, then rounded
        rm = obj.modifiers.new("solid", "REMESH")
        rm.mode, rm.voxel_size = "VOXEL", voxel
        sm2 = obj.modifiers.new("round", "SMOOTH")
        sm2.factor, sm2.iterations = 1.0, 6
        return obj
    s2 = obj.modifiers.new("subsurf", "SUBSURF")
    s2.levels = s2.render_levels = levels
    return obj


SH_R, SH_L = (RIG.matrix_world @ B("RightArm").head), (RIG.matrix_world @ B("LeftArm").head)
NECK_Z = (RIG.matrix_world @ B("Neck").head).z
HIP_Z = (RIG.matrix_world @ B("Hips").head).z


def jersey_keep(c):
    if c.z > NECK_Z - 0.02 or c.z < HIP_Z - 0.02:
        return False
    if abs(c.x) < 0.19:
        return not (c.z > NECK_Z - 0.06 and abs(c.x) < 0.065 and c.y < 0.04)  # neck opening
    sh = SH_R if c.x < 0 else SH_L
    return (c - sh).length < 0.21 and c.z > sh.z - 0.2


JERSEY = cut("jersey", jersey_keep, 0.02, KIT)
SHORTS_O = cut("shorts", lambda c: 0.68 < c.z < HIP_Z + 0.04 and abs(c.x) < 0.26, 0.013, SHORTS)
SOCKS = cut("socks", lambda c: 0.1 < c.z < 0.47 and abs(c.x) < 0.3, 0.006, SOCK)
SCALP_Z = centre("helper-l-eye").z


def scalp_keep(c):
    return (c.z > SCALP_Z + 0.045 and abs(c.x) < 0.11) or (c.z > SCALP_Z - 0.05 and c.y > 0.0 and abs(c.x) < 0.1 and c.z > NECK_Z + 0.02)


CAP = cut("hair_cap", scalp_keep, 0.006, HAIR)


def bone_child(obj, bone):
    bpy.context.view_layer.update()
    mw = obj.matrix_world.copy()
    obj.parent = RIG
    obj.parent_type = "BONE"
    obj.parent_bone = "mixamorig:" + bone
    bpy.context.view_layer.update()
    obj.matrix_world = mw
    return obj


# Boots: a closed hull around each foot, carried by the foot bone; the bare foot is hidden.
feet_vg = HUMAN.vertex_groups.new(name="hidden_feet")
feet_vg.add([i for i in BODY if CO[i].z < 0.13], 1.0, "REPLACE")
hide = HUMAN.modifiers.new("hide_feet", "MASK")
hide.vertex_group, hide.invert_vertex_group = "hidden_feet", True
for side in ("Right", "Left"):
    sx = -1 if side == "Right" else 1
    pts = [CO[i] for i in BODY if CO[i].z < 0.125 and CO[i].x * sx > 0]
    bm = bmesh.new()
    for p in pts:
        bm.verts.new(p + Vector((0, 0, 0)))
    hull = bmesh.ops.convex_hull(bm, input=bm.verts)
    bmesh.ops.delete(bm, geom=list({g for g in hull["geom_interior"] + hull["geom_unused"] if isinstance(g, bmesh.types.BMVert)}), context="VERTS")
    c0 = sum((v.co for v in bm.verts), Vector()) / len(bm.verts)
    for v in bm.verts:  # a little room around the foot
        d = v.co - c0
        v.co = c0 + Vector((d.x * 1.12, d.y * 1.06, d.z * 1.1 if d.z > 0 else d.z))
    me = bpy.data.meshes.new("boot_" + side)
    bm.to_mesh(me)
    bm.free()
    boot = link(bpy.data.objects.new("boot_" + side, me))
    me.materials.append(BOOT)
    for p in me.polygons:
        p.use_smooth = True
    sb = boot.modifiers.new("subsurf", "SUBSURF")
    sb.levels = sb.render_levels = 2
    bone_child(boot, side + "Foot")


def prim(op, name, mat, bone, **kw):
    op(**kw)
    obj = bpy.context.active_object
    obj.name = name
    obj.data.materials.append(mat)
    for p in obj.data.polygons:
        p.use_smooth = True
    if bone:
        bone_child(obj, bone)
    return obj


def surface_y(x, z, objs_co, rad=0.02):
    ys = [c.y for c in objs_co if abs(c.x - x) < rad and abs(c.z - z) < rad]
    return min(ys) if ys else -0.13


# Number 11 on the chest and black collar.
chest_z = HIP_Z + 0.3
num_y = surface_y(0.0, chest_z, CO) - 0.018
bpy.ops.object.text_add(location=(0.0, num_y, chest_z), rotation=(math.radians(90), 0, 0))
num = bpy.context.active_object
num.data.body = "11"
num.data.align_x, num.data.align_y = "CENTER", "CENTER"
num.data.size, num.data.extrude, num.data.offset = 0.14, 0.002, 0.003
num.data.materials.append(TRIM)
bone_child(num, "Spine2")
neck_c = RIG.matrix_world @ B("Neck").head
collar = prim(bpy.ops.mesh.primitive_torus_add, "collar", BLACK, "Spine2", major_radius=0.07, minor_radius=0.012,
              location=(neck_c.x, neck_c.y + 0.005, NECK_Z - 0.035))
collar.scale = (1.05, 0.9, 1)
collar.rotation_euler = (math.radians(-12), 0, 0)

# Sleeve cuffs (black with a white line) and white bands on the socks.
for side in ("Right", "Left"):
    arm = B(side + "Arm")
    a, b = RIG.matrix_world @ arm.head, RIG.matrix_world @ arm.tail
    d = (b - a).normalized()
    for k, (dist, mat, minor, extra) in enumerate(((0.19, BLACK, 0.012, 0.0), (0.172, TRIM, 0.005, 0.004))):
        ring = prim(bpy.ops.mesh.primitive_torus_add, f"cuff_{side}{k}", mat, None, major_radius=0.062 + extra, minor_radius=minor,
                    major_segments=28, minor_segments=6, location=a + d * dist)
        ring.rotation_euler = Vector((0, 0, 1)).rotation_difference(d).to_euler()
        bone_child(ring, side + "Arm")
    leg = B(side + "Leg")
    a, b = RIG.matrix_world @ leg.head, RIG.matrix_world @ leg.tail
    d = (b - a).normalized()
    for k, z in enumerate((0.43, 0.405)):
        u = (a.z - z) / (a.z - b.z)
        band = prim(bpy.ops.mesh.primitive_torus_add, f"band_{side}{k}", TRIM, None, major_radius=0.053, minor_radius=0.0055,
                    major_segments=28, minor_segments=6, location=a.lerp(b, u))
        band.rotation_euler = Vector((0, 0, 1)).rotation_difference(d).to_euler()
        bone_child(band, side + "Leg")
wrist = RIG.matrix_world @ B("RightHand").head
wb = prim(bpy.ops.mesh.primitive_torus_add, "wristband", BLACK, None, major_radius=0.034, minor_radius=0.013, location=wrist)
wb.rotation_euler = Vector((0, 0, 1)).rotation_difference((RIG.matrix_world @ B("RightHand").tail) - wrist).to_euler()
bone_child(wb, "RightForeArm")

# ---------------------------------------------------------------- anime eyes and brows
for side, grp in ((1, "helper-l-eye"), (-1, "helper-r-eye")):
    pts = [CO[i] for i in group_set(HUMAN, grp)]
    c = sum(pts, Vector()) / len(pts)
    r = max((p - c).length for p in pts) * 0.95
    ball = prim(bpy.ops.mesh.primitive_uv_sphere_add, f"eye{side}", WHITE, "Head", segments=24, ring_count=16, radius=r, location=c)
    iris = prim(bpy.ops.mesh.primitive_uv_sphere_add, f"iris{side}", IRIS, "Head", segments=24, ring_count=16, radius=r * 0.62,
                location=c + Vector((0, -r * 0.62, 0.0)))
    iris.scale = (1.0, 0.45, 1.12)
    glint = prim(bpy.ops.mesh.primitive_uv_sphere_add, f"glint{side}", WHITE, "Head", radius=r * 0.16,
                 location=c + Vector((-side * r * 0.3, -r * 0.98, r * 0.3)))
    lash = prim(bpy.ops.mesh.primitive_cube_add, f"lash{side}", HAIR, "Head", size=1, location=c + Vector((side * 0.002, -r * 0.82, r * 0.62)))
    lash.scale = (r * 2.5, 0.004, 0.0042)
    lash.rotation_euler = (math.radians(-12), math.radians(side * -8), 0)
    brow = prim(bpy.ops.mesh.primitive_cube_add, f"brow{side}", HAIR, "Head", size=1, location=c + Vector((side * 0.004, -r * 0.6, r * 1.75)))
    brow.scale = (r * 2.6, 0.007, 0.0065)
    brow.rotation_euler = (0, math.radians(side * -14), 0)  # inner ends low: a focused look
EYE_Z = c.z


# ---------------------------------------------------------------- locs
def locs():
    """Short twisted locs from the scalp: chin length, messy on top, a fringe above the brows."""
    head_c = RIG.matrix_world @ B("Head").head
    cands = [i for i in BODY if scalp_keep(CO[i])]
    roots, used = [], []
    step = max(1, len(cands) // 160)
    for i in sorted(cands, key=lambda i: (round(CO[i].z, 2), CO[i].x))[::step]:
        if all((CO[i] - u).length > 0.018 for u in used):
            used.append(CO[i])
            roots.append(i)
    rnd = [0.13, 0.71, 0.37, 0.92, 0.55, 0.08, 0.66, 0.29, 0.83, 0.47, 0.19, 0.6, 0.95, 0.33, 0.77, 0.04, 0.51, 0.88, 0.24, 0.69, 0.42, 0.11, 0.97, 0.58]
    pivots = []
    for k, i in enumerate(roots):
        root, n = CO[i], NRM[i].normalized()
        r, r2 = rnd[k % len(rnd)], rnd[(k * 7 + 3) % len(rnd)]
        front = root.y < head_c.y - 0.05 and root.z < EYE_Z + 0.11
        if front and k % 3:
            continue  # a light fringe only: the face stays readable
        out = Vector((n.x, n.y, 0)).normalized() if Vector((n.x, n.y)).length > 0.1 else Vector((r - 0.5, r2 - 0.5, 0)).normalized()
        length = 0.09 + 0.09 * r + (0.05 if root.y > head_c.y + 0.02 else 0.0)
        if front:
            length = min(length * 0.6, max(0.025, root.z - (EYE_Z + 0.05)))
            down = Vector((n.x * 0.5, -0.5, -0.75)).normalized()
        else:
            down = (out * (0.85 - 4.0 * max(0.0, root.z - EYE_Z)) + Vector((0, 0.08, -1.0))).normalized()
        wob = Vector(((r2 - 0.5) * 0.02, (r - 0.5) * 0.016, 0))
        pts = [root - n * 0.004, root + n * 0.026, root + n * 0.03 + down * length * 0.5 + wob, root + n * 0.026 + down * length + wob * 1.5]
        cu = bpy.data.curves.new(f"loc{k}", "CURVE")
        cu.dimensions = "3D"
        cu.bevel_depth = 0.0085 + 0.003 * r2
        cu.bevel_resolution, cu.resolution_u = 2, 5
        sp = cu.splines.new("BEZIER")
        sp.bezier_points.add(len(pts) - 1)
        for bp, co, rad in zip(sp.bezier_points, pts, (1.0, 1.1, 1.0, 0.7)):
            bp.co = co
            bp.handle_left_type = bp.handle_right_type = "AUTO"
            bp.radius = rad
        obj = link(bpy.data.objects.new(f"loc{k}", cu))
        obj.data.materials.append(HAIR)
        pivot = link(bpy.data.objects.new(f"locpivot{k}", None))
        pivot.location = root
        bone_child(pivot, "Head")
        bpy.context.view_layer.update()
        mw = obj.matrix_world.copy()
        obj.parent = pivot
        obj.matrix_world = mw
        pivots.append((pivot, r))
    return pivots


LOCS = locs()
BALL = ball_mesh(link, BALL_W, BALL_B)
BALL_R = 0.11

bpy.ops.mesh.primitive_plane_add(size=5, location=(0, 0, 0))
ground = bpy.context.active_object
ground.is_shadow_catcher = True
for c in ground.users_collection:
    c.objects.unlink(ground)
NOLINES.objects.link(ground)

H = HUMAN.dimensions.z
cam = link(bpy.data.objects.new("cam", bpy.data.cameras.new("cam")))
scene.camera = cam
cam.data.lens = 50
cam.data.sensor_fit = "VERTICAL"
cam.data.sensor_height = 24
cam.location = (-2.2, -5.0, H * 0.52)
cam.rotation_euler = (Vector((0.0, 0.0, H * 0.5)) - cam.location).to_track_quat("-Z", "Y").to_euler()


# ---------------------------------------------------------------- posing (Mixamo axes, probed)
# Thigh +X = leg forward; knee -X = bend; foot -X = toes down; head/spine +X = lean forward;
# right arm +Z / left arm -Z = arm down toward the body.
def pose(bone, x=0.0, y=0.0, z=0.0, frame=None):
    pb = B(bone)
    pb.rotation_euler = (math.radians(x), math.radians(y), math.radians(z))
    if frame is not None:
        pb.keyframe_insert("rotation_euler", frame=frame)


def leg(t, spec, frame):
    side = "Right" if t == "r" else "Left"
    pose(side + "UpLeg", spec["thigh"], 0, 0, frame)
    pose(side + "Leg", spec["shin"], 0, 0, frame)
    pose(side + "Foot", spec["foot"], 0, 0, frame)


STAND = {"thigh": 4, "shin": -8, "foot": 4}
SUPPORT = {"thigh": 8, "shin": -16, "foot": 8}
CONTACT = {"thigh": 68, "shin": -56, "foot": -30}
WINDUP = {"thigh": 36, "shin": -72, "foot": -12}
FOLLOW = {"thigh": 60, "shin": -30, "foot": -34}


def upper(frame, head=22, turn=0, sway=0, arms=38, spine=8):
    pose("Hips", 0, 0, sway, frame)
    pose("Spine", spine, 0, -sway * 0.6, frame)
    pose("Neck", 4, turn * 0.4, 0, frame)
    pose("Head", head, turn * 0.6, 0, frame)
    pose("RightArm", 0, 0, arms, frame)
    pose("LeftArm", 0, 0, -arms, frame)
    pose("RightForeArm", 10, 0, 0, frame)
    pose("LeftForeArm", 10, 0, 0, frame)


def rest_pose():
    for pb in RIG.pose.bones:
        pb.rotation_euler = (0, 0, 0)
    upper(None)
    leg("r", STAND, None)
    leg("l", STAND, None)


def foot_point(t):
    bpy.context.view_layer.update()
    pb = B("RightFoot" if t == "r" else "LeftFoot")
    return (RIG.matrix_world @ pb.head).lerp(RIG.matrix_world @ pb.tail, 0.6) + Vector((0, 0, 0.045))


def contact_point(t):
    rest_pose()
    leg(t, CONTACT, None)
    leg("l" if t == "r" else "r", SUPPORT, None)
    return foot_point(t) + Vector((0, -0.02, BALL_R))


def key_ball(frame, co):
    BALL.location = co
    BALL.keyframe_insert("location", frame=frame)


def flight(f0, f1, a, b, apex):
    for i in range(f1 - f0 + 1):
        u = i / (f1 - f0)
        p = a.lerp(b, u)
        p.z += 4 * (apex - (a.z + b.z) / 2) * u * (1 - u)
        key_ball(f0 + i, p)


def spin(f0, f1, turns):
    BALL.rotation_euler = (0, 0, 0)
    BALL.keyframe_insert("rotation_euler", frame=f0)
    BALL.rotation_euler = (-2 * math.pi * turns, 0, 0)
    BALL.keyframe_insert("rotation_euler", frame=f1)


LOC_BASE = {}


def sway_locs(f0, f1, amp=4.0, period=12):
    for pivot, r in LOCS:
        base = LOC_BASE.setdefault(pivot.name, pivot.rotation_euler.copy())
        for f in range(f0, f1 + 1, 3):
            ph = 2 * math.pi * ((f - f0) / period + r)
            pivot.rotation_euler = (base.x + math.radians(amp * math.sin(ph)), base.y + math.radians(amp * 0.5 * math.cos(ph)), base.z)
            pivot.keyframe_insert("rotation_euler", frame=f)


CR, CL = contact_point("r"), contact_point("l")
APEX = CR.z + 0.5
IDLE, DROP, RECOVER, WIN = (1, 24), (101, 136), (201, 230), (301, 324)


def idle_ball(f):
    a, c, u = (CR, CL, f / 12) if f <= 12 else (CL, CR, (f - 12) / 12)
    p = a.lerp(c, u)
    p.z += 4 * (APEX - (a.z + c.z) / 2) * u * (1 - u)
    return p


rest_pose()
b = IDLE[0]
for f in (0, 24):
    leg("r", CONTACT, b + f)
    leg("l", SUPPORT, b + f)
    upper(b + f, head=26, sway=5)
leg("r", FOLLOW, b + 5)
leg("r", STAND, b + 9)
leg("r", STAND, b + 15)
leg("r", WINDUP, b + 20)
leg("l", SUPPORT, b + 5)
leg("l", WINDUP, b + 8)
leg("l", CONTACT, b + 12)
leg("l", FOLLOW, b + 17)
leg("l", STAND, b + 21)
leg("r", SUPPORT, b + 12)
upper(b + 6, head=16, arms=34)
upper(b + 12, head=26, sway=-5, arms=40)
upper(b + 18, head=16, arms=34)
flight(b, b + 12, CR, CL, APEX)
flight(b + 12, b + 24, CL, CR, APEX)
spin(b, b + 24, 2)
sway_locs(b, b + 24)

# Drop: the right foot comes up late, the ball hits the knee, bounces away and rolls.
b = DROP[0]
leg("r", STAND, b)
leg("l", SUPPORT, b)
upper(b, head=16, arms=34)
knee_hit = CR + Vector((0.0, 0.05, 0.3))
peak = idle_ball(18)
for i in range(6):
    u = i / 5
    key_ball(b + i, peak.lerp(knee_hit, u))
leg("r", WINDUP, b + 4)
leg("r", {"thigh": 40, "shin": -74, "foot": -10}, b + 6)
upper(b + 6, head=22, sway=4, arms=44)
land1 = Vector((0.24, -0.66, BALL_R))
flight(b + 5, b + 16, knee_hit, land1, knee_hit.z + 0.22)
land2 = Vector((0.14, -0.56, BALL_R))
flight(b + 16, b + 24, land1, land2, BALL_R + 0.16)
rest_spot = Vector((-0.14, -0.46, BALL_R))
for i in range(1, 13):
    u = i / 12
    key_ball(b + 24 + i, land2.lerp(rest_spot, 1 - (1 - u) ** 2))
spin(b, b + 36, -3)
leg("r", STAND, b + 12)
leg("l", STAND, b + 12)
upper(b + 12, head=18, turn=-28, arms=62, spine=12)
upper(b + 22, head=26, turn=-6, arms=72, spine=22)
upper(b + 27, head=26, turn=12, arms=72, spine=22)
upper(b + 31, head=26, turn=-12, arms=72, spine=22)
upper(b + 36, head=24, arms=70, spine=20)
leg("r", STAND, b + 36)
leg("l", STAND, b + 36)
sway_locs(b, b + 36, amp=6, period=10)

# Recover: sole on the ball, roll it back, flick it up, back to the loop.
b = RECOVER[0]
leg("r", STAND, b)
leg("l", STAND, b)
upper(b, head=24, arms=70, spine=20)
key_ball(b, rest_spot)
leg("r", {"thigh": 30, "shin": -34, "foot": 6}, b + 7)
leg("l", SUPPORT, b + 7)
upper(b + 7, head=24, arms=46, spine=16)
key_ball(b + 7, rest_spot)
pulled = Vector((-0.14, -0.28, BALL_R))
leg("r", {"thigh": 12, "shin": -30, "foot": 4}, b + 13)
for i in range(1, 7):
    key_ball(b + 7 + i, rest_spot.lerp(pulled, i / 6))
leg("r", {"thigh": 6, "shin": -40, "foot": -22}, b + 16)
key_ball(b + 16, pulled)
leg("r", {"thigh": 40, "shin": -30, "foot": -30}, b + 19)
upper(b + 19, head=22, arms=36, spine=8, sway=4)
leg("r", WINDUP, b + 26)
leg("r", {"thigh": 50, "shin": -50, "foot": -26}, b + 29)
leg("l", SUPPORT, b + 29)
upper(b + 29, head=24, sway=5, arms=38)
flight(b + 16, b + 29, pulled, idle_ball(23), APEX + 0.05)
spin(b, b + 29, 1.5)
sway_locs(b, b + 29, amp=5)

# Win: a big kick straight up, both arms in the air.
b = WIN[0]
leg("r", CONTACT, b)
leg("l", SUPPORT, b)
upper(b, head=26, sway=5)
leg("r", {"thigh": 85, "shin": -20, "foot": -30}, b + 4)
leg("r", STAND, b + 12)
leg("l", STAND, b + 12)
for i in range(13):
    u = i / 12
    key_ball(b + i, CR + Vector((0.02 * u, -0.05 * u, 3.6 * (1 - (1 - u) ** 2))))
for f, a in ((b + 6, -20), (b + 12, -82), (b + 18, -76), (b + 23, -82)):
    pose("RightArm", -25, 0, a, f)
    pose("LeftArm", -25, 0, -a, f)
    pose("RightForeArm", 0, 0, 0, f)
    pose("LeftForeArm", 0, 0, 0, f)
pose("Head", -16, 0, 0, b + 10)
pose("Spine", -6, 0, 0, b + 12)
pose("Head", -20, 0, 0, b + 23)
spin(b, b + 12, 2)
sway_locs(b, b + 23, amp=6, period=8)

if BALL.animation_data:
    for fc in BALL.animation_data.action.fcurves:
        if fc.data_path == "location":
            for kp in fc.keyframe_points:
                kp.interpolation = "LINEAR"

bpy.ops.wm.save_as_mainfile(filepath=f"{OUT}/mascot_mpfb.blend")
CLIPS = {"idle": IDLE, "drop": DROP, "recover": RECOVER, "win": WIN}
if MODE == "still":
    for name, f in (("idle", 1), ("idle", 7), ("drop", 126), ("win", 312)):
        scene.frame_set(f)
        scene.render.filepath = f"{OUT}/still_{name}_{f}.png"
        bpy.ops.render.render(write_still=True)
elif MODE == "clips":
    for name, (f0, f1) in CLIPS.items():
        os.makedirs(f"{OUT}/{name}", exist_ok=True)
        for f in range(f0, f1 + 1):
            scene.frame_set(f)
            scene.render.filepath = f"{OUT}/{name}/{f - f0:03d}.png"
            bpy.ops.render.render(write_still=True)
