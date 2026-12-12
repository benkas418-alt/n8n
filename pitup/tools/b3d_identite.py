# Identity motion v4 (11 Dec.): "il y a du Katanga dans ton téléphone". Real 3D in Blender on a light PitUp backdrop.
# The founder asked why Blender was not used (reference: a "Claude + Blender" reel, everything modelled with Python).
# Shot A: the back of a phone turns, its cover flies off, the cobalt battery shows, then the Katanga ore beside it,
#         then the ore alone, which leaves the frame ("on a vendu la pierre").
# Shot B: the phone from the front with the real app (marketplace scroll, then a real product page), then a PitUp parcel.
# Shot C: the ore and the phone side by side ("le cobalt vient de chez nous. Maintenant, la technologie aussi").
# Shot D (v6, 12 Dec.): the phone alone, from the front, on a PitUp-blue backdrop, the real Marché scroll then the product page.
# usage: blender -b -noaudio --python b3d_identite.py -- <tex dir> <out dir> <shot A|B|C> [frames "a-b"] [res% spp]
import bpy, bmesh, math, sys, os
import numpy as np
from mathutils import Vector

a = sys.argv[sys.argv.index("--") + 1:]
TEX, OUT, SHOT = a[0], a[1], a[2]
FR = a[3] if len(a) > 3 else ""
RES = int(a[4]) if len(a) > 4 else 100
SPP = int(a[5]) if len(a) > 5 else 32
FPS = 30
S = lambda t: round(t * FPS) + 1   # seconds (local to the shot) -> frame
LEN = {"A": 9.9, "B": 5.7, "C": 3.15, "D": 2.3}[SHOT]

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = SPP; sc.cycles.use_denoising = True
sc.cycles.use_adaptive_sampling = True; sc.cycles.max_bounces = 6
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1080, 1920, RES
sc.render.fps = FPS; sc.render.use_motion_blur = True; sc.render.motion_blur_shutter = .3
sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 95
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Punchy'
sc.frame_start, sc.frame_end = 1, S(LEN)

# ---------- world and backdrop: light, PitUp blue tint at the top (rules: light background, never dark with a halo)
w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (.92, .95, .99, 1); w.node_tree.nodes["Background"].inputs[1].default_value = .55

def mat(name, col, metal=0., rough=.4, coat=0.):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Metallic"].default_value = metal
    b.inputs["Roughness"].default_value = rough; b.inputs["Coat Weight"].default_value = coat
    return m

def srgb(h):
    h = h.lstrip("#"); c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c)

wall = bpy.data.meshes.new("wall"); bm = bmesh.new()
bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=9); bm.to_mesh(wall); bm.free()
wo = bpy.data.objects.new("wall", wall); sc.collection.objects.link(wo); wo.rotation_euler = (math.radians(90), 0, 0); wo.location = (0, 2.6, 0)
wm = bpy.data.materials.new("wallm"); wm.use_nodes = True; n = wm.node_tree.nodes; b = n["Principled BSDF"]
tc = n.new("ShaderNodeTexCoord"); sep = n.new("ShaderNodeSeparateXYZ"); ramp = n.new("ShaderNodeValToRGB")
wm.node_tree.links.new(tc.outputs["Generated"], sep.inputs[0]); wm.node_tree.links.new(sep.outputs["Y"], ramp.inputs[0])
ramp.color_ramp.elements[0].position = .3; ramp.color_ramp.elements[0].color = (*srgb("#f6f9fc"), 1)
ramp.color_ramp.elements[1].position = .7; ramp.color_ramp.elements[1].color = (*srgb("#b9dcf3"), 1)
wm.node_tree.links.new(ramp.outputs[0], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = .9
wm.node_tree.links.new(ramp.outputs[0], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = 1.9
wall.materials.append(wm)
if SHOT == "D":   # v6: the blue of the PitUp end card instead of the light backdrop
    ramp.color_ramp.elements[0].color = (*srgb("#1672ab"), 1); ramp.color_ramp.elements[1].color = (*srgb("#3aa2df"), 1)
    b.inputs["Emission Strength"].default_value = 1.0
    w.node_tree.nodes["Background"].inputs[0].default_value = (*srgb("#1f88c9"), 1)

# ---------- helpers (same as b3d_produit.py)
def rrect_pts(w, h, r, seg=14):
    pts = []
    for cx, cz, a0 in ((w/2-r, h/2-r, 0), (-w/2+r, h/2-r, 90), (-w/2+r, -h/2+r, 180), (w/2-r, -h/2+r, 270)):
        for i in range(seg + 1):
            an = math.radians(a0 + 90 * i / seg); pts.append((cx + r*math.cos(an), cz + r*math.sin(an)))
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

def face(name, w, h, r):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    pts = rrect_pts(w, h, r) if r else [(w/2, h/2), (-w/2, h/2), (-w/2, -h/2), (w/2, -h/2)]
    f = bm.faces.new([bm.verts.new((x, 0, z)) for x, z in pts])
    uv = bm.loops.layers.uv.new()
    for l in f.loops: l[uv].uv = (l.vert.co.x / w + .5, l.vert.co.z / h + .5)
    if f.normal.y > 0: bmesh.ops.reverse_faces(bm, faces=[f])
    bm.to_mesh(me); bm.free(); ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob); return ob

def tex_mat(name, path, emit=0., rough=.45, seq=0):
    m = bpy.data.materials.new(name); m.use_nodes = True; n = m.node_tree.nodes; b = n["Principled BSDF"]
    t = n.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(path); t.extension = 'CLIP'; t.interpolation = 'Cubic'
    if seq:
        t.image.source = 'SEQUENCE'; u = t.image_user; u.frame_duration = seq; u.frame_start = 1; u.frame_offset = 0
        u.use_auto_refresh = True; u.use_cyclic = False
    m.node_tree.links.new(t.outputs["Color"], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = rough
    if emit:
        m.node_tree.links.new(t.outputs["Color"], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = emit
    return m, t

def key(ob, f, loc=None, rot=None, scl=None):
    for attr, v in (("location", loc), ("rotation_euler", rot), ("scale", scl)):
        if v is not None: setattr(ob, attr, v); ob.keyframe_insert(attr, frame=f)

def fcurves(ob):
    act = ob.animation_data.action
    if hasattr(act, "fcurves"): return list(act.fcurves)
    from bpy_extras import anim_utils
    cb = anim_utils.action_get_channelbag_for_slot(act, ob.animation_data.action_slot)
    return list(cb.fcurves) if cb else []

def ease(ob, frames, kind='EXPO', side='EASE_OUT'):
    """the segment that starts on each of these frames gets a fast, premium ease (not the default slow bezier)"""
    for fc in fcurves(ob):
        for kp in fc.keyframe_points:
            if int(round(kp.co.x)) in frames: kp.interpolation = kind; kp.easing = side

R = math.radians
BLUE = srgb("#1f88c9")

# ---------- the phone (x10 scale). Front faces -Y. A cavity in the back holds the battery; the back cover lies on it.
PW, PH, PD, PR = .716, 1.47, .083, .11
ph = bpy.data.objects.new("phone", None); sc.collection.objects.link(ph)
body = slab("body", PW, PH, PD, PR, bevel=.012); body.parent = ph
body.data.materials.append(mat("titanium", (.55, .58, .62), metal=1, rough=.25))
cut = slab("cut", PW - .05, PH - .05, PD * .7, PR - .025); cut.parent = ph; cut.location.y = PD/2; cut.hide_render = True; cut.hide_viewport = True
bo = body.modifiers.new("cav", 'BOOLEAN'); bo.object = cut; bo.operation = 'DIFFERENCE'; bo.solver = 'EXACT'
body.modifiers.move(1, 0)   # cut before the bevel
inner = slab("inner", PW - .05, PH - .05, .004, PR - .025); inner.parent = ph; inner.location.y = PD/2 - PD * .35 + .002
inner.data.materials.append(mat("pcb", srgb("#0f4a2c"), rough=.45))   # green board: reads as "inside", not as a screen
gold = mat("gold", (.8, .6, .25), metal=1, rough=.3); chipm = mat("chip", (.03, .03, .035), rough=.3)
for k, (cx, cz, cw, chh) in enumerate(((-.17, .56, .16, .12), (.05, .58, .1, .08), (.2, .55, .08, .14), (-.05, .5, .3, .03))):
    ch = slab(f"chip{k}", cw, chh, .012, .008); ch.parent = ph; ch.location = (cx, PD/2 - PD * .35 + .01, cz)
    ch.data.materials.append(gold if k == 3 else chipm)
bat = slab("battery", .56, 1.02, .02, .035, bevel=.006); bat.parent = ph; bat.location = (0, PD/2 - PD * .35 + .012, -.12)
bat.data.materials.append(mat("foil", (.62, .65, .7), metal=.85, rough=.3))
bl = face("bat_label", .5, .75, .02); bl.parent = bat; bl.rotation_euler = (0, 0, R(180)); bl.location.y = .0105
bl.data.materials.append(tex_mat("batlab", f"{TEX}/battery.png", rough=.3)[0])
# back cover: PitUp blue frosted glass with the camera block
cov = bpy.data.objects.new("cover", None); sc.collection.objects.link(cov); cov.parent = ph; cov.location.y = PD/2 + .002
cg = slab("cover_glass", PW - .018, PH - .018, .01, PR - .009, bevel=.003); cg.parent = cov
cg.data.materials.append(mat("coverm", BLUE, rough=.32, coat=.8))
cam_blk = slab("cam_blk", .16, .16, .014, .05, bevel=.004); cam_blk.parent = cov; cam_blk.location = (.2, .012, PH/2 - .14)
cam_blk.data.materials.append(mat("blk", srgb("#17699c"), rough=.2, coat=1))
lens_m = mat("lens", (.01, .01, .012), rough=.05, coat=1); ring_m = mat("ring", (.7, .72, .75), metal=1, rough=.2)
# the flat white PitUp icon on the blue back: the brand is on screen from the first frame
ic = face("icon", .3, .3, .0); ic.parent = cov; ic.rotation_euler = (0, 0, R(180)); ic.location = (0, .0056, .05)
im_ = bpy.data.materials.new("iconm"); im_.use_nodes = True; nn = im_.node_tree.nodes; bb = nn["Principled BSDF"]
ti = nn.new("ShaderNodeTexImage"); ti.image = bpy.data.images.load(f"{TEX}/icon_white.png"); ti.extension = 'CLIP'
bb.inputs["Base Color"].default_value = (1, 1, 1, 1); bb.inputs["Roughness"].default_value = .3
im_.node_tree.links.new(ti.outputs["Alpha"], bb.inputs["Alpha"]); ic.data.materials.append(im_)
for i, (lx, lz) in enumerate(((0, 0),)):
    bpy.ops.mesh.primitive_cylinder_add(radius=.052, depth=.022, vertices=48); c = bpy.context.object
    c.rotation_euler = (R(90), 0, 0); c.parent = cam_blk; c.location = (lx, .012, lz); c.data.materials.append(ring_m)
    bpy.ops.mesh.primitive_cylinder_add(radius=.038, depth=.024, vertices=48); c2 = bpy.context.object
    c2.rotation_euler = (R(90), 0, 0); c2.parent = cam_blk; c2.location = (lx, .014, lz); c2.data.materials.append(lens_m)
for k, side in ((0, 1), (1, 1), (2, -1)):
    b_ = slab(f"btn{k}", .012, .11 if k < 2 else .17, .03, .006); b_.parent = ph
    b_.location = (side * (PW/2 + .003), 0, .28 - .16 * k); b_.data.materials.append(body.data.materials[0])
# front: black glass and the real screens
glass = slab("glass", PW - .012, PH - .012, .006, PR - .006); glass.parent = ph; glass.location.y = -PD/2 - .001
glass.data.materials.append(mat("black", (.003, .003, .004), rough=.05, coat=1))
SW, SH = PW - .06, PH - .06
scr_app = face("scr_app", SW, SH, PR - .03); scr_app.parent = ph; scr_app.location.y = -PD/2 - .0046
scr_app.data.materials.append(tex_mat("app", f"{TEX}/app2/001.jpg", emit=1.25, seq=104)[0])
scr_card = face("scr_card", SW, SH, PR - .03); scr_card.parent = ph; scr_card.location.y = -PD/2 - .0049
scr_card.data.materials.append(tex_mat("card", f"{TEX}/card_fit.png", emit=1.25)[0])
isl = slab("island", .2, .058, .004, .029); isl.parent = ph; isl.location = (0, -PD/2 - .0062, SH/2 - .075)
isl.data.materials.append(mat("isl", (0, 0, 0), rough=.15, coat=1))

# ---------- the ore: heterogenite from Katanga (Commons photo, CC BY-SA 3.0), rebuilt in relief
def relief(name, size, fa, ba, N=300):
    img = bpy.data.images.load(f"{TEX}/{name}_h.png"); W, H = img.size
    hp = np.array(img.pixels[:], dtype=np.float32).reshape(H, W, 4)[:, :, 0]
    s_ = size / max(W, H); nx, nz = (N, max(2, round(N * H / W))) if W >= H else (max(2, round(N * W / H)), N)
    xs, zs = np.linspace(0, W - 1, nx), np.linspace(0, H - 1, nz)
    g = hp[np.ix_(zs.round().astype(int), xs.round().astype(int))]; inside = g > .004
    me = bpy.data.meshes.new(name); bm = bmesh.new(); uv = bm.loops.layers.uv.new()
    for side, amp in ((-1, fa), (1, ba)):
        vid = {}
        for j in range(nz):
            for i in range(nx):
                if inside[max(j-1, 0):j+2, max(i-1, 0):i+2].any():
                    vid[j, i] = bm.verts.new(((xs[i] - W/2) * s_, side * g[j, i] * amp * size, (zs[j] - H/2) * s_))
        for j in range(nz - 1):
            for i in range(nx - 1):
                if inside[j, i] and inside[j+1, i] and inside[j, i+1] and inside[j+1, i+1]:
                    q = [vid[j, i], vid[j, i+1], vid[j+1, i+1], vid[j+1, i]]
                    f = bm.faces.new(q if side > 0 else q[::-1])
                    for l in f.loops: l[uv].uv = (l.vert.co.x / (W * s_) + .5, l.vert.co.z / (H * s_) + .5)
    bmesh.ops.remove_doubles(bm, verts=[v for v in bm.verts if abs(v.co.y) < 1e-4], dist=1e-4)
    bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob)
    m = bpy.data.materials.new("m"); m.use_nodes = True; n = m.node_tree.nodes; b = n["Principled BSDF"]
    t = n.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(f"{TEX}/{name}.png"); t.extension = 'CLIP'
    m.node_tree.links.new(t.outputs["Color"], b.inputs["Base Color"]); m.node_tree.links.new(t.outputs["Alpha"], b.inputs["Alpha"])
    b.inputs["Roughness"].default_value = .38; b.inputs["Specular IOR Level"].default_value = .6
    ob.data.materials.append(m); return ob

stone = relief("stone", 1.0, .16, .1)
stone_root = bpy.data.objects.new("stone_root", None); sc.collection.objects.link(stone_root); stone.parent = stone_root

# ---------- the parcel: white box, PitUp blue tape and the PitUp label (the founder's brand: white and blue, not brown)
def make_box(W, D, H):
    root = bpy.data.objects.new("box", None); sc.collection.objects.link(root); T = .008
    white = mat("boxw", srgb("#eef2f6"), rough=.7); tape = mat("tape", BLUE, rough=.35, coat=.4)
    def plate(name, sx, sy, sz, loc, m):
        bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object; o.name = name
        o.scale = (sx, sy, sz); bpy.ops.object.transform_apply(scale=True); o.location = loc; o.parent = root
        bv = o.modifiers.new("b", 'BEVEL'); bv.width = .004; bv.segments = 3; o.data.materials.append(m); return o
    plate("boxbody", W, D, H, (0, 0, H/2), white)
    plate("tape", W + .01, .08, .004, (0, 0, H + .002), tape)
    plate("tape2", .004, .08, .14, (-W/2 - .002, 0, H - .07), tape); plate("tape3", .004, .08, .14, (W/2 + .002, 0, H - .07), tape)
    plate("seam", W - .02, .004, .002, (0, 0, H + .0045), mat("seamm", srgb("#3b4a63"), rough=.6))
    plate("band", .1, .004, H, (-W * .3, -D/2 - .002, H/2), tape)      # a blue band down the front: reads as a shipped parcel
    lab = face("label", .26, .1625, .012); lab.data.materials.append(tex_mat("lab", f"{TEX}/label.jpg")[0])
    lab.parent = root; lab.location = (W * .12, -D/2 - .0045, H * .5)
    return root

# ---------- lights: soft window key, cool rim for the edges, a top fill
def area(name, loc, rot, size, power, col):
    l = bpy.data.lights.new(name, 'AREA'); l.size = size; l.energy = power; l.color = col
    o = bpy.data.objects.new(name, l); o.location = loc; o.rotation_euler = [R(x) for x in rot]
    sc.collection.objects.link(o); return o
area("key", (-2.4, -2.8, 2.0), (60, 0, -40), 2.6, 300, (1, .95, .88))
area("rim", (2.4, 1.2, 1.4), (-70, 0, 125), 1.4, 260, (.8, .9, 1))
area("top", (0, -.6, 3.2), (8, 0, 0), 2.4, 120, (1, 1, 1))

def cam_obj(name, lens, fstop):
    c = bpy.data.cameras.new(name); c.lens = lens; c.dof.use_dof = True; c.dof.aperture_fstop = fstop; c.sensor_width = 36
    o = bpy.data.objects.new(name, c); sc.collection.objects.link(o); return o
def look(o, at):
    d = Vector(at) - o.location; o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
def cam_keys(c, pts):
    for t, loc, at in pts:
        c.location = loc; look(c, at); c.keyframe_insert("location", frame=S(t)); c.keyframe_insert("rotation_euler", frame=S(t))
def vis(ob, f, on):
    for o in [ob] + list(ob.children_recursive):
        o.hide_render = not on; o.keyframe_insert("hide_render", frame=f)

cam = cam_obj("cam", 50, 4.0); sc.camera = cam
focus = bpy.data.objects.new("focus", None); sc.collection.objects.link(focus); cam.data.dof.focus_object = focus
box = make_box(.62, .46, .34); vis(box, 1, False)
bpy.ops.mesh.primitive_plane_add(size=1); floor = bpy.context.object; floor.name = "floor"   # soft contact shadow under the parcel
floor.scale = (1.3, 1.0, 1); floor.location = (0, -.3, -.532); floor.rotation_euler = (0, 0, R(-12)); floor.hide_render = True
fm = bpy.data.materials.new("shadowm"); fm.use_nodes = True; fn = fm.node_tree.nodes; fb = fn["Principled BSDF"]
fb.inputs["Base Color"].default_value = (.02, .04, .07, 1); fb.inputs["Roughness"].default_value = 1
ft = fn.new("ShaderNodeTexImage"); ft.image = bpy.data.images.load(f"{TEX}/shadow.png"); fm.node_tree.links.new(ft.outputs["Alpha"], fb.inputs["Alpha"])
floor.data.materials.append(fm)

if SHOT == "A":
    # 0-2.6 s: the back of the phone turns (-30 -> +8 deg, the edge shows); 2.75 s the blue cover flies off toward us
    # and to the right; 3.3-5.2 the camera pushes in on the battery ("cobalt" 3.78, "batterie" 4.62);
    # 5.2-7.3 the camera pulls back, the phone goes left, the ore rises on the right ("de chez nous" 6.64);
    # 7.35-9.3 the phone leaves, the ore alone in the middle turns ("vendu" 8.68, "pierre" 9.34); 9.4 it slides out.
    for o in (scr_app, scr_card): o.hide_render = True
    key(ph, S(0), loc=(0, 0, -.42), rot=(R(4), 0, R(180 - 30)))
    key(ph, S(1.45), loc=(0, 0, -.38), rot=(R(2), 0, R(180 + 2)))
    key(ph, S(3.4), loc=(0, 0, -.38), rot=(R(1), 0, R(180 + 8)))
    key(ph, S(5.2), loc=(0, 0, -.38), rot=(R(0), 0, R(180 + 14)))
    key(ph, S(7.0), loc=(-.5, .1, -.34), rot=(R(2), 0, R(180 + 26)))
    key(ph, S(7.35), loc=(-.52, .1, -.34), rot=(R(2), 0, R(180 + 27)))
    key(ph, S(8.1), loc=(-1.9, .3, -.3), rot=(R(4), 0, R(180 + 50)))
    ease(ph, {S(7.35)}, 'EXPO', 'EASE_IN')
    key(cov, S(0), loc=(0, PD/2 + .002, 0), rot=(0, 0, 0))
    key(cov, S(1.6), loc=(0, PD/2 + .002, 0), rot=(0, 0, 0))
    key(cov, S(2.15), loc=(1.5, PD/2 + 1.1, .55), rot=(R(-30), R(50), R(-40)))
    ease(cov, {S(1.6)}, 'EXPO', 'EASE_IN'); vis(cov, 1, True); vis(cov, S(2.2), False)
    key(stone_root, S(0), loc=(.55, 0, -2.6), rot=(R(-4), 0, R(-30)), scl=(.85, .85, .85))
    key(stone_root, S(5.3), loc=(.55, 0, -2.6), rot=(R(-4), 0, R(-30)), scl=(.85, .85, .85))
    key(stone_root, S(6.1), loc=(.5, -.1, -.3), rot=(R(-4), 0, R(-12)), scl=(.85, .85, .85))
    key(stone_root, S(7.35), loc=(.42, -.1, -.28), rot=(R(-3), 0, R(-2)), scl=(.85, .85, .85))
    key(stone_root, S(8.2), loc=(0, -.2, -.25), rot=(R(-2), 0, R(10)), scl=(1.15, 1.15, 1.15))
    key(stone_root, S(9.35), loc=(0, -.2, -.22), rot=(R(-2), 0, R(24)), scl=(1.15, 1.15, 1.15))
    key(stone_root, S(9.9), loc=(2.6, .4, -.1), rot=(R(-6), 0, R(60)), scl=(1.15, 1.15, 1.15))
    ease(stone_root, {S(5.3)}, 'EXPO', 'EASE_OUT'); ease(stone_root, {S(9.35)}, 'EXPO', 'EASE_IN')
    cam_keys(cam, ((0, (0, -4.7, .15), (0, 0, -.05)), (1.6, (0, -4.45, .1), (0, 0, -.1)),
                   (2.0, (0, -4.4, .05), (0, 0, -.12)), (3.5, (0, -3.25, -.2), (0, 0, -.27)), (5.2, (0, -3.1, -.22), (0, 0, -.29)),
                   (6.2, (0, -4.9, .1), (0, 0, -.12)), (7.35, (0, -4.95, .1), (0, 0, -.12)),
                   (9.9, (0, -4.4, .05), (0, 0, -.15))))
    ease(cam, {S(2.0)}, 'EXPO', 'EASE_IN_OUT'); ease(cam, {S(5.2)}, 'EXPO', 'EASE_IN_OUT')
    key(focus, S(0), loc=(0, -.05, -.36)); key(focus, S(5.2), loc=(0, -.05, -.4)); key(focus, S(6.2), loc=(0, -.1, -.3))
    key(focus, S(7.6), loc=(0, -.2, -.25))
elif SHOT == "B":
    # local 0 = 15.83 s. 0-2.6: the phone from the front, turning -24 -> +4 deg, the real Marché scroll plays;
    # 2.6 ("commandes" 18.56): a real product page; 3.55 the phone goes up-left, the PitUp parcel drops in ("livre" 19.48);
    # 4.3-5.7 the parcel settles, slowly turning ("tu paies à la livraison" 20.16-21.1)
    for o in (cov, stone_root, stone): vis(o, 1, False)
    sa = scr_app.data.materials[0].node_tree.nodes["Image Texture"].image_user; sa.frame_start = S(0)
    vis(scr_app, 1, True); vis(scr_card, 1, False); vis(scr_app, S(2.6), False); vis(scr_card, S(2.6), True)
    key(ph, S(0), loc=(0, 0, -.2), rot=(R(2), 0, R(-24)))
    key(ph, S(2.5), loc=(0, 0, -.18), rot=(R(1), 0, R(4)))
    key(ph, S(2.6), loc=(0, 0, -.18), rot=(R(1), 0, R(10)))
    key(ph, S(3.4), loc=(0, 0, -.16), rot=(R(1), 0, R(-14)))
    key(ph, S(3.85), loc=(-1.7, .9, .5), rot=(R(6), 0, R(-40)))
    ease(ph, {S(2.6)}, 'EXPO', 'EASE_OUT'); ease(ph, {S(3.4)}, 'EXPO', 'EASE_IN')
    vis(box, 1, False); vis(box, S(3.6), True)
    floor.keyframe_insert("hide_render", frame=1); floor.hide_render = False; floor.keyframe_insert("hide_render", frame=S(3.6))
    key(box, S(3.6), loc=(.35, -.4, 1.9), rot=(R(-40), R(30), R(-80)))
    key(box, S(4.1), loc=(0, -.3, -.53), rot=(R(-2), 0, R(-30)))
    key(box, S(4.3), loc=(0, -.3, -.53), rot=(R(0), 0, R(-26)))
    key(box, S(5.7), loc=(0, -.3, -.53), rot=(R(0), 0, R(-12)))
    ease(box, {S(3.6)}, 'QUAD', 'EASE_IN'); ease(box, {S(4.1)}, 'BACK', 'EASE_OUT')
    cam_keys(cam, ((0, (0, -3.35, .05), (0, 0, -.18)), (3.5, (0, -3.05, 0), (0, 0, -.2)), (4.4, (0, -2.95, -.05), (0, -.3, -.38)),
                   (5.7, (.05, -2.05, -.15), (.03, -.3, -.38))))
    ease(cam, {S(4.4)}, 'SINE', 'EASE_IN_OUT')
    key(focus, S(0), loc=(0, -.05, -.2)); key(focus, S(3.6), loc=(0, -.05, -.2)); key(focus, S(4.1), loc=(0, -.5, -.36))
elif SHOT == "C":
    # local 0 = 21.5 s: the ore on the left, the phone with the app on the right, both turning; a slow push in
    for o in (cov,): vis(o, 1, False)
    vis(scr_card, 1, False); vis(scr_app, 1, True)
    sa = scr_app.data.materials[0].node_tree.nodes["Image Texture"].image_user; sa.frame_start = S(0)
    key(stone_root, S(0), loc=(-.4, -.15, -.3), rot=(R(-3), 0, R(-18)), scl=(.88, .88, .88))
    key(stone_root, S(3.15), loc=(-.38, -.15, -.28), rot=(R(-3), 0, R(8)), scl=(.88, .88, .88))
    key(ph, S(0), loc=(.34, .05, -.3), rot=(R(2), 0, R(22)))
    key(ph, S(3.15), loc=(.33, .05, -.28), rot=(R(1), 0, R(-6)))
    cam_keys(cam, ((0, (0, -5.2, .1), (0, 0, -.12)), (3.15, (0, -4.75, .05), (0, 0, -.14))))
    key(focus, S(0), loc=(0, -.05, -.3)); cam.data.dof.aperture_fstop = 6

elif SHOT == "D":
    # local 0 = 9.8 s ("dans ton téléphone"); 1.25 s ("Tu choisis" 11.04): the real product page
    for o in (cov, stone_root, stone): vis(o, 1, False)
    sa = scr_app.data.materials[0].node_tree.nodes["Image Texture"].image_user; sa.frame_start = S(0) - 30
    vis(scr_app, 1, True); vis(scr_card, 1, False); vis(scr_app, S(1.25), False); vis(scr_card, S(1.25), True)
    key(ph, S(0), loc=(0, .6, -.75), rot=(R(8), 0, R(-26)))
    key(ph, S(.55), loc=(0, 0, -.3), rot=(R(3), 0, R(-10)))
    key(ph, S(1.2), loc=(0, 0, -.29), rot=(R(2), 0, R(2)))
    key(ph, S(1.3), loc=(0, 0, -.29), rot=(R(2), 0, R(6)))
    key(ph, S(2.3), loc=(0, -.05, -.28), rot=(R(1), 0, R(-4)))
    ease(ph, {S(0)}, 'EXPO', 'EASE_OUT'); ease(ph, {S(1.2)}, 'BACK', 'EASE_OUT')
    cam_keys(cam, ((0, (0, -3.5, .15), (0, 0, .02)), (2.3, (0, -3.2, .12), (0, 0, .0))))
    key(focus, S(0), loc=(0, -.05, -.3)); cam.data.dof.aperture_fstop = 8

os.makedirs(OUT, exist_ok=True)
f0, f1 = (int(x) for x in FR.split("-")) if FR else (sc.frame_start, sc.frame_end)
for f in range(f0, f1 + 1):
    sc.frame_set(f); sc.render.filepath = f"{OUT}/{SHOT}_{f:04d}.jpg"; bpy.ops.render.render(write_still=True)
    print("frame", f, flush=True)
