# Product film in Blender (4 Dec.), after the founder's reference: a photoreal can, a macro shot, fruit bursting around it.
# For PitUp the hero is a real 3D phone with the app; the real shop products burst around it like the fruit.
# usage: blender -b -noaudio --python b3d_produit.py -- <tex dir> <hdri.hdr> <out prefix> <frames "a-b" or "a"> [res% samples]
import bpy, bmesh, math, sys
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:]
TEX, HDRI, OUT, FR = argv[:4]
RES = int(argv[4]) if len(argv) > 4 else 50
SPP = int(argv[5]) if len(argv) > 5 else 48
FPS = 30
S = lambda t: round(t * FPS) + 1   # seconds -> frame

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = SPP; sc.cycles.use_denoising = True
sc.cycles.use_adaptive_sampling = True; sc.cycles.max_bounces = 6; sc.cycles.transmission_bounces = 4
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1080, 1920, RES
sc.render.fps = FPS; sc.render.use_motion_blur = True; sc.render.motion_blur_shutter = .35
sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 94
import os
VIEW = os.environ.get("VIEW", "agx")
try:
    if VIEW == "agx": sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Punchy'
    else: sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'Medium High Contrast'
except TypeError:
    pass
sc.view_settings.exposure = .15

# ---------- world: blurred sunny garden (Poly Haven, CC0)
w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True; nt = w.node_tree
img = bpy.data.images.load(HDRI); soft = img.copy(); soft.scale(96, 48)   # the camera sees a soft copy: a strong background blur
mp = nt.nodes.new("ShaderNodeMapping"); tc = nt.nodes.new("ShaderNodeTexCoord")
mp.inputs["Rotation"].default_value[2] = math.radians(float(__import__("os").environ.get("HROT", "200")))
nt.links.new(tc.outputs["Generated"], mp.inputs["Vector"])
env = nt.nodes.new("ShaderNodeTexEnvironment"); env.image = img
envb = nt.nodes.new("ShaderNodeTexEnvironment"); envb.image = soft; envb.interpolation = 'Cubic'
for e in (env, envb): nt.links.new(mp.outputs[0], e.inputs[0])
lp = nt.nodes.new("ShaderNodeLightPath"); mix = nt.nodes.new("ShaderNodeMix"); mix.data_type = 'RGBA'
nt.links.new(lp.outputs["Is Camera Ray"], mix.inputs["Factor"]); nt.links.new(env.outputs[0], mix.inputs["A"]); nt.links.new(envb.outputs[0], mix.inputs["B"])
nt.links.new(mix.outputs["Result"], nt.nodes["Background"].inputs[0]); nt.nodes["Background"].inputs[1].default_value = 1.0

# ---------- helpers
def rrect_pts(w, h, r, seg=14):
    pts = []
    for cx, cz, a0 in ((w/2-r, h/2-r, 0), (-w/2+r, h/2-r, 90), (-w/2+r, -h/2+r, 180), (w/2-r, -h/2+r, 270)):
        for i in range(seg + 1):
            a = math.radians(a0 + 90 * i / seg); pts.append((cx + r*math.cos(a), cz + r*math.sin(a)))
    return pts

def slab(name, w, h, d, r, bevel=0.0):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    vs = [bm.verts.new((x, -d/2, z)) for x, z in rrect_pts(w, h, r)]
    f = bm.faces.new(vs); ext = bmesh.ops.extrude_face_region(bm, geom=[f])
    bmesh.ops.translate(bm, vec=(0, d, 0), verts=[v for v in ext["geom"] if isinstance(v, bmesh.types.BMVert)])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob)
    if bevel:
        m = ob.modifiers.new("b", 'BEVEL'); m.width = bevel; m.segments = 5; m.limit_method = 'ANGLE'
    for p in me.polygons: p.use_smooth = True
    return ob

def face(name, w, h, r, img=None):
    """flat rounded face in XZ, facing -Y, UV from its bounds"""
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    pts = rrect_pts(w, h, r) if r else [(w/2, h/2), (-w/2, h/2), (-w/2, -h/2), (w/2, -h/2)]
    f = bm.faces.new([bm.verts.new((x, 0, z)) for x, z in pts])
    uv = bm.loops.layers.uv.new()
    for l in f.loops: l[uv].uv = (l.vert.co.x / w + .5, l.vert.co.z / h + .5)
    if f.normal.y > 0: bmesh.ops.reverse_faces(bm, faces=[f])
    bm.to_mesh(me); bm.free(); ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob); return ob

def mat(name, col, metal=0., rough=.4, coat=0.):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Metallic"].default_value = metal
    b.inputs["Roughness"].default_value = rough; b.inputs["Coat Weight"].default_value = coat
    return m

def img_mat(name, path, alpha=False, emit=0.):
    m = bpy.data.materials.new(name); m.use_nodes = True; n = m.node_tree.nodes; b = n["Principled BSDF"]
    t = n.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(path); t.extension = 'CLIP'
    m.node_tree.links.new(t.outputs["Color"], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = .45
    if alpha: m.node_tree.links.new(t.outputs["Alpha"], b.inputs["Alpha"])
    if emit:
        m.node_tree.links.new(t.outputs["Color"], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = emit
    return m

def key(ob, f, loc=None, rot=None, scl=None):
    for attr, v in (("location", loc), ("rotation_euler", rot), ("scale", scl)):
        if v is not None: setattr(ob, attr, v); ob.keyframe_insert(attr, frame=f)

def fcurves(ob):
    """Blender 5 keeps F-curves in the channel bag of the action slot (action.fcurves is gone)"""
    act = ob.animation_data.action
    if hasattr(act, "fcurves"): return list(act.fcurves)
    from bpy_extras import anim_utils
    cb = anim_utils.action_get_channelbag_for_slot(act, ob.animation_data.action_slot)
    return list(cb.fcurves) if cb else []

# ---------- the phone (about iPhone 15 Pro proportions, x10 scale: 1 unit = 10 cm)
PW, PH, PD, PR = .716, 1.47, .083, .11
ph = bpy.data.objects.new("phone", None); sc.collection.objects.link(ph)
body = slab("body", PW, PH, PD, PR, bevel=.012); body.parent = ph
body.data.materials.append(mat("titanium", (.16, .19, .24), metal=1, rough=.22))
glass = slab("glass", PW - .012, PH - .012, .006, PR - .006); glass.parent = ph; glass.location.y = -PD/2 - .001
glass.data.materials.append(mat("black", (.003, .003, .004), rough=.05, coat=1))
SW, SH = PW - .06, PH - .06
screens = {}
for i, (k, f) in enumerate((("splash", "splash.jpg"), ("market", "market.jpg"), ("rdc", "rdc.jpg"))):
    s = face("scr_" + k, SW, SH, PR - .03); s.parent = ph; s.location.y = -PD/2 - .0045 - .0003 * i
    s.data.materials.append(img_mat("m_" + k, f"{TEX}/{f}", emit=float(os.environ.get("EMIT", "1.0")))); screens[k] = s
isl = slab("island", .2, .058, .004, .029); isl.parent = ph; isl.location = (0, -PD/2 - .0062, SH/2 - .075)
isl.data.materials.append(mat("isl", (0, 0, 0), rough=.15, coat=1))
for k, side in ((0, 1), (1, 1), (2, -1)):   # side buttons
    b = slab(f"btn{k}", .012, .11 if k < 2 else .17, .03, .006); b.parent = ph
    b.location = (side * (PW/2 + .003), 0, .28 - .16 * k); b.data.materials.append(body.data.materials[0])


# ---------- the products: the founder's own photos (4 Dec.), rebuilt in relief.
# Depth Anything V2 Small (Apache-2.0) gives the depth; work/height_maps.py rounds it to zero at the silhouette,
# so a front surface (pushed toward the camera) and a back surface (pushed away) meet at the edge: a closed volume.
import numpy as np
DEP = os.environ.get("DEP", TEX + "/../depth")
PROD = [("g_halfzip", .66, .09, .06), ("g_brogue", .56, .16, .10), ("g_teesg", .62, .07, .05),
        ("g_penny", .56, .16, .10), ("g_pantalons", .62, .05, .04)]   # name, size (long side), front and back relief (x size)
def relief(name, size, fa, ba, N=170):
    img = bpy.data.images.load(f"{DEP}/{name}_h.png"); W, H = img.size
    hp = np.array(img.pixels[:], dtype=np.float32).reshape(H, W, 4)[:, :, 0]   # rows from the bottom
    sc_ = size / max(W, H); nx, nz = (N, max(2, round(N * H / W))) if W >= H else (max(2, round(N * W / H)), N)
    xs, zs = np.linspace(0, W - 1, nx), np.linspace(0, H - 1, nz)
    g = hp[np.ix_(zs.round().astype(int), xs.round().astype(int))]
    inside = g > .004
    me = bpy.data.meshes.new(name); bm = bmesh.new(); uv = bm.loops.layers.uv.new()
    for side, amp in ((-1, fa), (1, ba)):
        vid = {}
        for j in range(nz):
            for i in range(nx):
                if inside[j, i] or (j and inside[j-1, i]) or (i and inside[j, i-1]) or (j and i and inside[j-1, i-1]) \
                   or (j < nz-1 and inside[j+1, i]) or (i < nx-1 and inside[j, i+1]):
                    vid[j, i] = bm.verts.new(((xs[i] - W/2) * sc_, side * g[j, i] * amp * size, (zs[j] - H/2) * sc_))
        for j in range(nz - 1):
            for i in range(nx - 1):
                if inside[j, i] and inside[j+1, i] and inside[j, i+1] and inside[j+1, i+1]:
                    q = [vid[j, i], vid[j, i+1], vid[j+1, i+1], vid[j+1, i]]
                    f = bm.faces.new(q if side > 0 else q[::-1])
                    for l in f.loops: l[uv].uv = (l.vert.co.x / (W * sc_) + .5, l.vert.co.z / (H * sc_) + .5)
    bmesh.ops.remove_doubles(bm, verts=[v for v in bm.verts if abs(v.co.y) < 1e-4], dist=1e-4)
    bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob)
    m = img_mat("pm_" + name, f"{DEP}/{name}.png", alpha=True)
    m.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = .62 if fa < .12 else .38
    ob.data.materials.append(m); return ob
prods = [relief(*p) for p in PROD]

# ---------- the parcels: kraft boxes closed with PitUp blue tape. They stand for the delivery ("nous te livrons"),
# where the reference had the drink's bubbles. Nothing on screen without a meaning (founder, 4 Dec.).
import random; random.seed(7)
BLUE = (.012, .25, .58)
kraft = mat("kraft", (.42, .27, .14), rough=.78); tape = mat("tape", BLUE, rough=.35, coat=.4)
bits = []
for i in range(11):
    w_, d_, h_ = random.uniform(.09, .15), random.uniform(.07, .11), random.uniform(.06, .095)
    box = bpy.data.objects.new(f"parcel{i}", None); sc.collection.objects.link(box)
    bpy.ops.mesh.primitive_cube_add(size=1); c = bpy.context.object; c.scale = (w_, d_, h_); bpy.ops.object.transform_apply(scale=True)
    bv = c.modifiers.new("b", 'BEVEL'); bv.width = .006; bv.segments = 3; c.data.materials.append(kraft); c.parent = box
    bpy.ops.mesh.primitive_cube_add(size=1); t = bpy.context.object; t.scale = (w_ + .002, .026, h_ + .002); bpy.ops.object.transform_apply(scale=True)
    t.data.materials.append(tape); t.parent = box
    box.rotation_euler = [random.uniform(-.6, .6) for _ in range(3)]
    bits.append(box)

# ---------- lights: warm key, cool rim for the titanium edge
def area(name, loc, rot, size, power, col):
    l = bpy.data.lights.new(name, 'AREA'); l.size = size; l.energy = power; l.color = col
    o = bpy.data.objects.new(name, l); o.location = loc; o.rotation_euler = [math.radians(a) for a in rot]
    sc.collection.objects.link(o); return o
area("key", (-2.2, -2.6, 1.8), (62, 0, -40), 2.4, 260, (1, .93, .84))
area("rim", (2.4, 1.6, 1.2), (-70, 0, 125), 1.2, 320, (.78, .88, 1))
area("top", (0, -.4, 3), (8, 0, 0), 2, 90, (1, 1, 1))

# ---------- cameras: A macro along the frame, B the hero shot
def cam(name, lens, fstop, focus):
    c = bpy.data.cameras.new(name); c.lens = lens; c.dof.use_dof = True; c.dof.aperture_fstop = fstop
    c.dof.focus_distance = focus; c.sensor_width = 36
    o = bpy.data.objects.new(name, c); sc.collection.objects.link(o); return o
camA = cam("A", 50, 2.2, 1.2); camB = cam("B", 50, 2.8, 3.)
fA = bpy.data.objects.new("focusA", None); sc.collection.objects.link(fA); fA.parent = ph; fA.location = (0, -PD/2, 0)
camA.data.dof.focus_object = fA; camB.data.dof.focus_object = ph
def look(o, at):
    d = Vector(at) - o.location; o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()

# ======== timeline (seconds)
T_CUT, T_BURST, T_END = 2.0, 2.45, 6.0
# A: macro, the camera slides down the right edge of the phone, the PitUp splash on the glass, the phone turns slightly
for t, loc, at in ((0, (.3, -1.25, .18), (0, -.05, 0)), (T_CUT, (-.12, -1.1, .05), (0, -.05, 0))):
    camA.location = loc; look(camA, at); camA.keyframe_insert("location", frame=S(t)); camA.keyframe_insert("rotation_euler", frame=S(t))
# B: from a little higher and farther, pushes in slowly
for t, loc in ((T_CUT, (.12, -3.9, .3)), (T_END, (0, -3.45, .1))):
    camB.location = loc; look(camB, (0, 0, .05)); camB.keyframe_insert("location", frame=S(t)); camB.keyframe_insert("rotation_euler", frame=S(t))
mk = sc.timeline_markers.new("A", frame=1); mk.camera = camA
mk = sc.timeline_markers.new("B", frame=S(T_CUT)); mk.camera = camB
sc.camera = camA

# phone: turned in the macro, then in B it settles from a turn to almost facing the camera
key(ph, S(0), loc=(0, 0, 0), rot=(math.radians(6), 0, math.radians(-32)))
key(ph, S(T_CUT) - 1, rot=(math.radians(2), 0, math.radians(-6)))
key(ph, S(T_CUT), loc=(0, 0, 0), rot=(math.radians(8), 0, math.radians(-38)))
key(ph, S(T_END), loc=(0, 0, .04), rot=(math.radians(3), math.radians(-3), math.radians(-12)))

# screens: splash until the burst, then the Marché
for k, s in screens.items():
    for f, vis in ((1, k == "splash"), (S(T_BURST), k == "market")):
        s.hide_render = not vis; s.keyframe_insert("hide_render", frame=f)

# burst: products and bits fly out from behind the phone at T_BURST (fast ease-out), then drift slowly
SLOTS = [(-.52, -.7, .5, -20), (.5, -.55, .48, 16), (-.5, -.5, -.42, 14), (.52, -.8, -.12, -14), (-.02, -.55, -.98, 6)]
for p, (x, y, z, rz) in zip(prods, SLOTS):
    key(p, S(0), loc=(0, .3, 0), rot=(0, 0, 0), scl=(.01, .01, .01))
    key(p, S(T_BURST), loc=(0, .3, 0), rot=(0, 0, 0), scl=(.01, .01, .01))
    key(p, S(T_BURST + .55), loc=(x, y, z), rot=(math.radians(random.uniform(-14, 14)), 0, math.radians(rz)), scl=(1, 1, 1))
    key(p, S(T_END), loc=(x * 1.08, y - .1, z + .12), rot=(math.radians(random.uniform(-10, 10)), 0, math.radians(-rz * .6)), scl=(1, 1, 1))
for o in bits:
    a = random.uniform(0, 2 * math.pi); r = random.uniform(.45, 1.1); el = random.uniform(-.95, .95)
    end = (r * math.cos(a), random.uniform(-1.6, .4), el)
    key(o, S(0), loc=(0, .25, 0), scl=(.01, .01, .01)); key(o, S(T_BURST), loc=(0, .25, 0), scl=(.01, .01, .01))
    r0 = list(o.rotation_euler)
    key(o, S(T_BURST + random.uniform(.4, .7)), loc=end, scl=(1, 1, 1), rot=r0)
    key(o, S(T_END), loc=(end[0] * 1.12, end[1] - .15, end[2] + .2), scl=(1, 1, 1), rot=[v + random.uniform(-.5, .5) for v in r0])
# fast ease-out on every burst segment (keys at T_BURST): EXPO out
for ob in prods + bits:
    for fc in fcurves(ob):
        for kp in fc.keyframe_points:
            if int(kp.co.x) == S(T_BURST): kp.interpolation = 'EXPO'; kp.easing = 'EASE_OUT'

# SHOT=C: the title plate of the reference, the blurred garden alone with a few bits drifting past (1.6 s)
if os.environ.get("SHOT") == "C":
    for o in [ph] + list(ph.children_recursive) + prods: o.hide_render = True
    for o in [ph] + list(ph.children_recursive) + prods: o.animation_data_clear() if o.animation_data else None
    for o in [ph] + list(ph.children_recursive) + prods: o.hide_render = True
    camC = cam("C", 50, 2.0, 3.0); camC.location = (0, -3, .25); look(camC, (0, 0, .55))
    for m in list(sc.timeline_markers): sc.timeline_markers.remove(m)
    sc.camera = camC
    for o in bits:
        o.animation_data_clear(); x, z = random.uniform(-.7, .7), random.uniform(-.6, 1.6); y = random.uniform(-1.8, .8)
        key(o, 1, loc=(x, y, z), scl=(1, 1, 1)); key(o, 49, loc=(x + random.uniform(-.15, .15), y - .25, z + .35), scl=(1, 1, 1))
        for fc in fcurves(o):
            for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
sc.frame_start, sc.frame_end = 1, S(T_END)
a, _, b = FR.partition("-")
if b:
    sc.frame_start, sc.frame_end = int(a), int(b); sc.render.filepath = OUT + "_####"
    bpy.ops.render.render(animation=True)
else:
    sc.frame_set(int(a)); sc.render.filepath = f"{OUT}_{int(a):04d}.jpg"; bpy.ops.render.render(write_still=True)
