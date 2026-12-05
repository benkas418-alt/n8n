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

def screen_mat(name, path, strength):
    """a real screen: pure light, no diffuse from the scene lights (the founder, 5 Dec.: the screens looked blurred and saturated),
    a thin clear glass on top for the reflections, cubic sampling for sharp text"""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt_ = m.node_tree; n = nt_.nodes
    for x in list(n): n.remove(x)
    t = n.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(path); t.extension = 'CLIP'; t.interpolation = 'Cubic'
    em = n.new("ShaderNodeEmission"); em.inputs["Strength"].default_value = strength
    gl = n.new("ShaderNodeBsdfGlossy"); gl.inputs["Roughness"].default_value = .04; gl.inputs["Color"].default_value = (1, 1, 1, 1)
    fr = n.new("ShaderNodeFresnel"); fr.inputs["IOR"].default_value = 1.5
    k = n.new("ShaderNodeMath"); k.operation = 'MULTIPLY'; k.inputs[1].default_value = float(os.environ.get("SCRREF", ".25"))   # a faint glass, not a veil
    mx = n.new("ShaderNodeMixShader"); out = n.new("ShaderNodeOutputMaterial")
    nt_.links.new(t.outputs["Color"], em.inputs["Color"]); nt_.links.new(fr.outputs[0], k.inputs[0]); nt_.links.new(k.outputs[0], mx.inputs[0])
    nt_.links.new(em.outputs[0], mx.inputs[1]); nt_.links.new(gl.outputs[0], mx.inputs[2]); nt_.links.new(mx.outputs[0], out.inputs["Surface"])
    return m

SCR = os.environ.get("SCR")   # screen strength; when set, the screens use screen_mat()
def scr_mat(name, path):
    return screen_mat(name, path, float(SCR)) if SCR else img_mat(name, path, emit=float(os.environ.get("EMIT", "1.0")))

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
    s.data.materials.append(scr_mat("m_" + k, f"{TEX}/{f}")); screens[k] = s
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

# ======== extra shots of the long version (4 Dec., "la vidéo est trop courte… rajouter d'autres histoires")
SHOT = os.environ.get("SHOT", "")
def off(objs):
    for o in objs:
        if o.animation_data: o.animation_data_clear()
        o.hide_render = True
def solo(keep):
    off([o for o in [ph] + list(ph.children_recursive) + prods + bits + list(sum([list(b.children) for b in bits], [])) if o not in keep])
    for m in list(sc.timeline_markers): sc.timeline_markers.remove(m)
    for o in keep:   # the kept objects start clean: no key left from the burst of shot B
        if o.animation_data: o.animation_data_clear()
        o.scale = (1, 1, 1)

def make_box(W, D, H, open_):
    """kraft parcel on the origin of its root; four flaps hinged on the top edges (side ones under the long ones);
    blue PitUp tape across the top; PitUp label on the front"""
    root = bpy.data.objects.new("box", None); sc.collection.objects.link(root); T = .008
    def plate(name, sx, sy, sz, loc, parent):
        bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object; o.name = name
        o.scale = (sx, sy, sz); bpy.ops.object.transform_apply(scale=True); o.location = loc; o.parent = parent
        b = o.modifiers.new("b", 'BEVEL'); b.width = .002; o.data.materials.append(kraft); return o
    plate("bot", W, D, T, (0, 0, T/2), root)
    for sx, sy, x, y in ((W, T, 0, -D/2), (W, T, 0, D/2), (T, D, -W/2, 0), (T, D, W/2, 0)):
        plate("side", sx, sy, H, (x, y, H/2), root)
    flaps = []   # (pivot, axis, sign, long)
    for name, hinge, size, axis, sign, off_ in (
            ("fl_l", (-W/2, 0, H), (W/2 - .004, D - .01, T), 1, 1, (W/4, 0, T/2)),
            ("fl_r", (W/2, 0, H), (W/2 - .004, D - .01, T), 1, -1, (-W/4, 0, T/2)),
            ("fl_f", (0, -D/2, H + T), (W, D/2, T), 0, -1, (0, D/4, T/2)),
            ("fl_b", (0, D/2, H + T), (W, D/2, T), 0, 1, (0, -D/4, T/2))):
        pv = bpy.data.objects.new(name, None); sc.collection.objects.link(pv); pv.parent = root; pv.location = hinge
        plate(name + "_p", *size, off_, pv); flaps.append((pv, axis, sign, name in ("fl_f", "fl_b")))
    tp = bpy.data.objects.new("tape_pv", None); sc.collection.objects.link(tp); tp.parent = root; tp.location = (-W/2 - .004, 0, H + T * 2.2)
    bpy.ops.mesh.primitive_cube_add(size=1); t = bpy.context.object; t.scale = (W + .008, .07, .003); bpy.ops.object.transform_apply(scale=True)
    t.location = ((W + .008) / 2, 0, 0); t.parent = tp; t.data.materials.append(tape)
    lab = face("label", .22, .1375, .012); lab.data.materials.append(img_mat("lab", f"{TEX}/label.jpg"))
    lab.parent = root; lab.location = (W * .18, -D/2 - .0045, H * .55)
    def set_open(f, k, which="all"):   # k = 1 open, 0 closed; which = "all", "side" or "long"
        for pv, axis, sign, long_ in flaps:
            if which == "side" and long_ or which == "long" and not long_: continue
            r = [0, 0, 0]; r[axis] = -sign * math.radians(118) * k
            pv.rotation_euler = r; pv.keyframe_insert("rotation_euler", frame=f)
    return root, set_open, flaps, tp

if SHOT == "D":   # "Tu choisis ton style.": a slow close orbit on the derbies, the loafers out of focus behind
    brog, peny = prods[1], prods[3]; solo([brog, peny])
    for o, l0, l1, r0, r1 in ((brog, (0, 0, .05), (0, 0, .08), (6, 0, -22), (3, 0, 10)), (peny, (.42, 1.1, -.18), (.38, 1.1, -.12), (4, 0, 18), (2, 0, 4))):
        key(o, 1, loc=l0, rot=[math.radians(v) for v in r0], scl=(1, 1, 1)); key(o, 91, loc=l1, rot=[math.radians(v) for v in r1], scl=(1, 1, 1))
    cD = cam("D", 70, 2.4, 2.2); cD.data.dof.focus_object = brog
    for f, loc in ((1, (.25, -2.45, .32)), (91, (-.1, -2.05, .22))):
        cD.location = loc; look(cD, (0, 0, .02)); cD.keyframe_insert("location", frame=f); cD.keyframe_insert("rotation_euler", frame=f)
    sc.camera = cD
elif SHOT == "E":   # "On prépare ta commande.": the tees and the half-zip go into an open PitUp parcel, the flaps close, the tape runs
    tees, hz = prods[2], prods[0]; solo([tees, hz])
    root, set_open, flaps, tp = make_box(.62, .46, .34, True); root.location = (0, 0, -.42)
    set_open(1, 1); set_open(40, 1, "side"); set_open(52, 0, "side"); set_open(48, 1, "long"); set_open(62, 0, "long")
    tp.scale = (0, 1, 1); tp.keyframe_insert("scale", frame=64); tp.scale = (1, 1, 1); tp.keyframe_insert("scale", frame=80)
    for o, f0, f1, z0 in ((tees, 4, 30, 1.25), (hz, 12, 38, 1.45)):
        key(o, 1, loc=(0, 0, z0 + .3), rot=(math.radians(-80), 0, math.radians(8)), scl=(.62, .62, .62))
        key(o, f0, loc=(0, 0, z0), rot=(math.radians(-80), 0, math.radians(8)), scl=(.62, .62, .62))
        key(o, f1, loc=(0, 0, -.2 + (.05 if o is hz else 0)), rot=(math.radians(-90), 0, 0), scl=(.55, .55, .55))
    cE = cam("E", 50, 2.8, 2.4); cE.data.dof.focus_object = root
    for f, loc in ((1, (.95, -2.0, 1.25)), (91, (.75, -1.75, 1.05))):
        cE.location = loc; look(cE, (0, 0, -.25)); cE.keyframe_insert("location", frame=f); cE.keyframe_insert("rotation_euler", frame=f)
    sc.camera = cE
elif SHOT == "F":   # "Livrée chez toi.": the closed parcel flies in across the garden and settles in front of us
    solo([])
    root, set_open, flaps, tp = make_box(.62, .46, .34, False); set_open(1, 0)
    key(root, 1, loc=(-1.6, 3.2, 1.1), rot=(math.radians(-30), math.radians(40), math.radians(-70)))
    key(root, 34, loc=(0, 0, -.2), rot=(math.radians(-6), 0, math.radians(-18)))
    key(root, 76, loc=(0, -.05, -.14), rot=(math.radians(-4), 0, math.radians(-8)))
    for fc in fcurves(root):
        for kp in fc.keyframe_points:
            if int(kp.co.x) == 1: kp.interpolation = 'EXPO'; kp.easing = 'EASE_OUT'
    cF = cam("F", 50, 2.8, 2.6); cF.data.dof.focus_object = root
    for f, loc in ((1, (.2, -2.75, .45)), (76, (0, -2.45, .3))):
        cF.location = loc; look(cF, (0, 0, -.05)); cF.keyframe_insert("location", frame=f); cF.keyframe_insert("rotation_euler", frame=f)
    sc.camera = cF
elif SHOT == "G":   # the end plate: the garden, parcels on their way far behind, the camera rises slowly
    solo(bits + [c for b_ in bits for c in b_.children])
    for o in bits:
        o.animation_data_clear(); x, z, y = random.uniform(-1.2, 1.2), random.uniform(-.8, .6), random.uniform(1.5, 4)
        key(o, 1, loc=(x, y, z), scl=(1, 1, 1)); key(o, 106, loc=(x + random.choice((-.5, .5)), y + .4, z + .1), scl=(1, 1, 1))
        for fc in fcurves(o):
            for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
    cG = cam("G", 50, 2.0, 1.5)
    for f, loc, at in ((1, (0, -3, .1), (0, 0, .35)), (106, (0, -2.9, .2), (0, 0, .6))):
        cG.location = loc; look(cG, at); cG.keyframe_insert("location", frame=f); cG.keyframe_insert("rotation_euler", frame=f)
    sc.camera = cG

elif SHOT == "H":   # founder, 4 Dec.: the phone with a tablet and a PC; a figurine walks in, poses by the phone, looks at us
    solo([ph] + list(ph.children_recursive))
    for k, s in screens.items(): s.hide_render = k != "market"
    ph.location = (-.08, -.32, PH / 2); ph.rotation_euler = (math.radians(-3), 0, math.radians(-8))
    gnd = bpy.data.objects.new("ground", bpy.data.meshes.new("g")); sc.collection.objects.link(gnd)
    gnd.data.from_pydata([(-30, -30, 0), (30, -30, 0), (30, 30, 0), (-30, 30, 0)], [], [(0, 1, 2, 3)]); gnd.is_shadow_catcher = True
    alu = mat("alu", (.56, .58, .62), metal=1, rough=.3); blk = mat("bezel", (.004, .004, .005), rough=.06, coat=1)
    # tablet, portrait, leaning back on a small foot: the product page of the Congo jersey
    TW, TH, TD = 1.78, 2.47, .062
    tab = bpy.data.objects.new("tablet", None); sc.collection.objects.link(tab)
    tb = slab("tab_body", TW, TH, TD, .13, bevel=.01); tb.parent = tab; tb.data.materials.append(alu)
    tg = slab("tab_glass", TW - .01, TH - .01, .004, .125); tg.parent = tab; tg.location.y = -TD/2 - .001; tg.data.materials.append(blk)
    ts = face("tab_scr", TW - .12, TH - .12, .07); ts.parent = tab; ts.location.y = -TD/2 - .0035
    ts.data.materials.append(scr_mat("m_tab", f"{TEX}/tablet_p.jpg"))
    tab.location = (-1.02, .8, TH / 2 * math.cos(math.radians(12)) + .02); tab.rotation_euler = (math.radians(-12), 0, math.radians(14))
    ft = slab("tab_foot", .9, .06, .5, .02); ft.location = (-1.02 + .1, 1.12, .03); ft.rotation_euler = (0, 0, math.radians(14)); ft.data.materials.append(alu)
    # laptop, open at 105 degrees: the Marché, a shop and a product side by side
    LW, LD, LT = 3.0, 2.05, .055
    lap = bpy.data.objects.new("laptop", None); sc.collection.objects.link(lap)
    base = slab("lap_base", LW, LD, LT, .1, bevel=.008); base.parent = lap; base.rotation_euler = (math.radians(90), 0, 0); base.location = (0, 0, LT / 2)
    base.data.materials.append(alu)
    kb = face("keys", LW - .5, LD * .42, .03); kb.parent = lap; kb.rotation_euler = (math.radians(-90), 0, 0); kb.location = (0, .18, LT + .001)
    kb.data.materials.append(mat("keys", (.02, .02, .022), rough=.6))
    tpad = face("pad", LW * .36, LD * .3, .04); tpad.parent = lap; tpad.rotation_euler = (math.radians(-90), 0, 0); tpad.location = (0, -.6, LT + .001)
    tpad.data.materials.append(mat("pad", (.48, .5, .54), metal=1, rough=.4))
    hinge = bpy.data.objects.new("hinge", None); sc.collection.objects.link(hinge); hinge.parent = lap; hinge.location = (0, LD / 2 - .02, LT)
    hinge.rotation_euler = (math.radians(-15), 0, 0)
    lid = slab("lid", LW, 1.98, .035, .1, bevel=.006); lid.parent = hinge; lid.location = (0, .02, .99); lid.data.materials.append(alu)
    lg = face("lid_glass", LW - .02, 1.96, .09); lg.parent = hinge; lg.location = (0, .02 - .0185, .99); lg.data.materials.append(blk)
    lsc = face("lap_scr", 2.82, 1.7625, 0); lsc.parent = hinge; lsc.location = (0, .02 - .02, 1.02)
    lsc.data.materials.append(scr_mat("m_lap", f"{TEX}/laptop.jpg"))
    lap.location = (.42, 2.0, 0); lap.rotation_euler = (0, 0, math.radians(-6))
    # the figurine
    # FIG=0: no figurine (founder, 5 Dec.: "Retire la figurine"); the shot is then 3 s, a push-in on the three screens
    FIG = os.environ.get("FIG", "1") != "0"; HN = 135 if FIG else 90
    cH = cam("H", 35, 4.0, 4.)
    if FIG:
        sys.path.insert(0, os.path.dirname(os.path.abspath(sys.argv[sys.argv.index("--python") + 1])))
        import b3d_figurine as fg
        F = fg.build(sc, mat); F["root"].scale = (.9, .9, .9)
        cpos = ((1, (.5, -6.4, 2.0), (.15, .5, .95)), (HN, (.3, -2.75, .95), (.2, -.3, .74)))
        tgt = math.degrees(math.atan2(.3 - .57, 2.75 - .3))   # heading that turns -Y toward where the camera ends
        fg.animate(F, 8, 62, ((2.1, -.2), (.57, -.3)), tgt, 78, 92, HN)
        fend = (.35, -.32, .7)
    else:
        cpos = ((1, (.4, -6.2, 1.95), (-.05, .5, .95)), (HN, (.05, -3.6, 1.15), (-.15, .2, .85)))
        fend = (-.08, -.32, .8)
    fH = bpy.data.objects.new("focusH", None); sc.collection.objects.link(fH)
    key(fH, 1, loc=(.2, .1, .8)); key(fH, HN, loc=fend); cH.data.dof.focus_object = fH
    for f, loc, at in cpos:
        cH.location = loc; look(cH, at); cH.keyframe_insert("location", frame=f); cH.keyframe_insert("rotation_euler", frame=f)
    cH.data.dof.aperture_fstop = 4.0; cH.data.dof.keyframe_insert("aperture_fstop", frame=1)
    cH.data.dof.aperture_fstop = float(os.environ.get("HFSTOP", "2.6")); cH.data.dof.keyframe_insert("aperture_fstop", frame=HN)
    area("keyH", (-2.4, -2.6, 3.4), (45, 0, -42), 3, 300, (1, .94, .86))
    sc.camera = cH
    if os.environ.get("CLOSE"):   # check the figurine up close
        cc = cam("close", 50, 8, 1.2); cc.location = (.45, -1.6, .65); look(cc, (.5, -.3, .55)); sc.camera = cc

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
if os.environ.get("DBG"):   # print the camera and the products at that frame instead of rendering
    sc.frame_set(int(a)); c = sc.camera; print("CAM", c.name, c.data.lens, [round(v, 2) for v in c.matrix_world.translation])
    for o in prods: print("OBJ", o.name, o.hide_render, [round(v, 2) for v in o.matrix_world.translation], [round(v, 2) for v in o.dimensions])
    raise SystemExit
if b:
    sc.frame_start, sc.frame_end = int(a), int(b); sc.render.filepath = OUT + "_####"
    bpy.ops.render.render(animation=True)
else:
    sc.frame_set(int(a)); sc.render.filepath = f"{OUT}_{int(a):04d}.jpg"; bpy.ops.render.render(write_still=True)
