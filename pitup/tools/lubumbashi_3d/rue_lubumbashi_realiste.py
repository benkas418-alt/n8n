# PitUp: a Lubumbashi avenue, photoreal pass (v2).
# Same layout and camera path as the v1 scene (so the voice timing holds), rebuilt with scanned
# Poly Haven materials (CC0), real tree / barrier / plant models, an HDRI sky, cables, AC units,
# window bars, roof tanks, dust at the foot of the walls, depth of field and motion blur.
# usage: python lushi_real.py <out> [samples] ; env PCT, FRAME (still) or FRAMES=a-b (animation), MB
import bpy, bmesh, math, sys, os, random
from mathutils import Vector, Matrix

OUT = sys.argv[1]
SAMPLES = int(sys.argv[2]) if len(sys.argv) > 2 else 32
CUT = os.environ.get("CUT", "/home/user/ext/pitup_cut")   # cut-out catalogue photos, never committed
PH = os.environ.get("PH", "/home/user/ext/polyhaven")   # Poly Haven files (CC0), downloaded outside the repo
random.seed(7)                 # layout stream: identical to v1 so shop and camera positions match
R2 = random.Random(11)         # detail stream: everything new draws from here

def srgb(h):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple((v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4) for v in c) + (1,)

def mat(name, col, rough=.6, metal=0., emit=None, estr=0., coat=0.):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = srgb(col)
    b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    if coat: b.inputs["Coat Weight"].default_value = coat
    if emit:
        b.inputs["Emission Color"].default_value = srgb(emit); b.inputs["Emission Strength"].default_value = estr
    return m

IMC = {}
def teximg(path, noncolor):
    if path not in IMC:
        im = bpy.data.images.load(path)
        if noncolor: im.colorspace_settings.name = "Non-Color"
        IMC[path] = im
    return IMC[path]

def pbr(name, tid, tile=2.0, tint=None, bright=1.0, bump=.5, grime=0., metal=0., rough_add=0., road_dust=False):
    """Scanned PBR material on box projection (object coordinates are metres: meshes are built at size).
    tint multiplies the colour; grime adds red laterite dust at the foot of walls (world height)."""
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; N = nt.nodes; Lk = nt.links.new; b = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord"); mp = N.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (1 / tile, 1 / tile, 1 / tile)
    Lk(tc.outputs["Object"], mp.inputs["Vector"])
    def T(fn, nc):
        t = N.new("ShaderNodeTexImage"); t.image = teximg(f"{PH}/tex/{tid}/{fn}.jpg", nc)
        t.projection = "BOX"; t.projection_blend = .3; Lk(mp.outputs["Vector"], t.inputs["Vector"]); return t
    d, r, h = T("diff", False), T("rough", True), T("disp", True)
    col = d.outputs["Color"]
    if tint or bright != 1.0:
        mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "MULTIPLY"; mx.inputs[0].default_value = 1
        tc_ = srgb(tint) if tint else (1, 1, 1, 1)
        mx.inputs[7].default_value = tuple(min(4, c * bright) for c in tc_[:3]) + (1,)
        Lk(col, mx.inputs[6]); col = mx.outputs[2]
    if grime:      # dust and splashes of red earth near the ground, broken up by noise
        geo = N.new("ShaderNodeNewGeometry"); sp = N.new("ShaderNodeSeparateXYZ"); Lk(geo.outputs["Position"], sp.inputs[0])
        mr = N.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = 1.4; mr.inputs["From Max"].default_value = 0.
        Lk(sp.outputs["Z"], mr.inputs["Value"])
        nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 3.0; nz.inputs["Detail"].default_value = 6
        Lk(geo.outputs["Position"], nz.inputs["Vector"])
        mu = N.new("ShaderNodeMath"); mu.operation = "MULTIPLY"; Lk(mr.outputs[0], mu.inputs[0]); Lk(nz.outputs["Fac"], mu.inputs[1])
        mu2 = N.new("ShaderNodeMath"); mu2.operation = "MULTIPLY"; mu2.inputs[1].default_value = grime * 1.6; mu2.use_clamp = True
        Lk(mu.outputs[0], mu2.inputs[0])
        g = N.new("ShaderNodeMix"); g.data_type = "RGBA"; g.blend_type = "MULTIPLY"
        g.inputs[7].default_value = srgb("#b0664a"); Lk(mu2.outputs[0], g.inputs[0]); Lk(col, g.inputs[6]); col = g.outputs[2]
    if road_dust:  # red dust blown over the asphalt edges and the lane centre
        sp = N.new("ShaderNodeSeparateXYZ"); Lk(tc.outputs["Object"], sp.inputs[0])
        ab = N.new("ShaderNodeMath"); ab.operation = "ABSOLUTE"; Lk(sp.outputs["X"], ab.inputs[0])
        mr = N.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = 3.0; mr.inputs["From Max"].default_value = 4.6
        mr.inputs["To Max"].default_value = .75; Lk(ab.outputs[0], mr.inputs["Value"])
        nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = .7; nz.inputs["Detail"].default_value = 8
        Lk(tc.outputs["Object"], nz.inputs["Vector"])
        mu = N.new("ShaderNodeMath"); mu.operation = "MULTIPLY"; Lk(mr.outputs[0], mu.inputs[0]); Lk(nz.outputs["Fac"], mu.inputs[1])
        mu2 = N.new("ShaderNodeMath"); mu2.operation = "MULTIPLY"; mu2.inputs[1].default_value = 1.8; mu2.use_clamp = True
        Lk(mu.outputs[0], mu2.inputs[0])
        g = N.new("ShaderNodeMix"); g.data_type = "RGBA"
        g.inputs[7].default_value = srgb("#9a5a3c"); Lk(mu2.outputs[0], g.inputs[0]); Lk(col, g.inputs[6]); col = g.outputs[2]
    Lk(col, b.inputs["Base Color"])
    if rough_add:
        ad = N.new("ShaderNodeMath"); ad.operation = "ADD"; ad.use_clamp = True; ad.inputs[1].default_value = rough_add
        Lk(r.outputs["Color"], ad.inputs[0]); Lk(ad.outputs[0], b.inputs["Roughness"])
    else:
        Lk(r.outputs["Color"], b.inputs["Roughness"])
    bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = bump; bp.inputs["Distance"].default_value = .03
    Lk(h.outputs["Color"], bp.inputs["Height"]); Lk(bp.outputs["Normal"], b.inputs["Normal"])
    b.inputs["Metallic"].default_value = metal
    return m

def _obj(name, me, loc, rot=(0, 0, 0)):
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    o.location = loc; o.rotation_euler = rot; return o

def box(name, size, loc, m, bevel=0.0, rot=(0, 0, 0)):
    x, y, z = (v / 2 for v in size)
    V = [(-x, -y, -z), (x, -y, -z), (x, y, -z), (-x, y, -z), (-x, -y, z), (x, -y, z), (x, y, z), (-x, y, z)]
    F = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    me = bpy.data.meshes.new(name); me.from_pydata(V, [], F); me.update()
    o = _obj(name, me, loc, rot)
    if bevel:
        bv = o.modifiers.new("bv", "BEVEL"); bv.width = bevel; bv.segments = 2; bv.limit_method = "NONE"
    o.data.materials.append(m); return o

def cyl(name, r, d, loc, m, verts=24, r2=None):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=verts, radius1=r,
                          radius2=r if r2 is None else r2, depth=d)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = len(p.vertices) == 4
    o = _obj(name, me, loc); o.data.materials.append(m); return o

IMGS = {}
def img_plane(path, height, loc):
    if path not in IMGS: IMGS[path] = bpy.data.images.load(path)
    im = IMGS[path]; w, h = im.size; wd = height * w / h
    me = bpy.data.meshes.new("item")
    me.from_pydata([(-.5, -.5, 0), (.5, -.5, 0), (.5, .5, 0), (-.5, .5, 0)], [], [(0, 1, 2, 3)])
    uv = me.uv_layers.new()
    for i, c in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)]): uv.data[i].uv = c
    o = _obj("item", me, loc, (math.pi / 2, 0, 0)); o.scale = (wd, height, 1)
    m = bpy.data.materials.new("p"); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    t = nt.nodes.new("ShaderNodeTexImage"); t.image = im; t.interpolation = "Cubic"
    nt.links.new(t.outputs["Color"], b.inputs["Base Color"]); nt.links.new(t.outputs["Alpha"], b.inputs["Alpha"])
    b.inputs["Roughness"].default_value = .6
    o.data.materials.append(m); return o

def curve(name, pts, depth, m):
    cd = bpy.data.curves.new(name, "CURVE"); cd.dimensions = "3D"; sp = cd.splines.new("POLY")
    sp.points.add(len(pts) - 1)
    for p, c in zip(sp.points, pts): p.co = (*c, 1)
    cd.bevel_depth = depth; cd.bevel_resolution = 2
    o = _obj(name, cd, (0, 0, 0)); o.data.materials.append(m); return o

def cable(a, b, sag, m, depth=.012, n=14):
    a, b = Vector(a), Vector(b)
    pts = [tuple(a.lerp(b, t / n) - Vector((0, 0, sag * 4 * (t / n) * (1 - t / n)))) for t in range(n + 1)]
    return curve("cable", pts, depth, m)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.fps = 30
VL = bpy.context.view_layer

# ---------- imported models first (operators get slow once the scene is full) ----------
def import_gltf(mid):
    col = bpy.data.collections.new("src_" + mid); sc.collection.children.link(col)
    VL.active_layer_collection = VL.layer_collection.children[col.name]
    bpy.ops.import_scene.gltf(filepath=f"{PH}/mdl/{mid}/{mid}.gltf")
    VL.active_layer_collection = VL.layer_collection
    VL.layer_collection.children[col.name].exclude = True
    return col

def inst(col, loc, rotz=0., s=1.):
    e = bpy.data.objects.new("i_" + col.name, None); e.instance_type = "COLLECTION"; e.instance_collection = col
    sc.collection.objects.link(e); e.location = loc; e.rotation_euler.z = rotz; e.scale = (s, s, s); return e

TREES = {k: import_gltf(k) for k in ("island_tree_01", "island_tree_02", "island_tree_03", "tree_small_02", "jacaranda_tree")}
C_GRASS = import_gltf("grass_medium_01"); C_POT = import_gltf("potted_plant_01")
C_BARRIER = import_gltf("concrete_road_barrier")
for gid in ("rollershutter_door", "rollershutter_window_01"):
    pass
C_SHUT = import_gltf("rollershutter_door")
for o in list(C_SHUT.all_objects):                       # no graffiti: the street must look cared for
    if "graffiti" in o.name: bpy.data.objects.remove(o)

# flamboyant (flame tree) colour on part of the island trees: a per-instance random picks red crowns
def flame_leaves(col):
    for o in col.all_objects:
        for slot in getattr(o, "material_slots", []):
            m = slot.material
            if not m or "leaves" not in m.name or m.get("flame"): continue
            m["flame"] = 1; nt = m.node_tree; N = nt.nodes; b = next(n for n in N if n.type == "BSDF_PRINCIPLED")
            lk = next((l for l in nt.links if l.to_socket == b.inputs["Base Color"]), None)
            if not lk: continue
            src = lk.from_socket
            bw = N.new("ShaderNodeRGBToBW"); nt.links.new(src, bw.inputs[0])
            red = N.new("ShaderNodeMix"); red.data_type = "RGBA"; red.blend_type = "MULTIPLY"; red.inputs[0].default_value = 1
            nt.links.new(bw.outputs[0], red.inputs[6]); red.inputs[7].default_value = (5.0, 1.0, .32, 1)
            oi = N.new("ShaderNodeObjectInfo")
            gt = N.new("ShaderNodeMath"); gt.operation = "GREATER_THAN"; gt.inputs[1].default_value = .55
            nt.links.new(oi.outputs["Random"], gt.inputs[0])
            nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 2.5
            mu = N.new("ShaderNodeMath"); mu.operation = "MULTIPLY"; nt.links.new(gt.outputs[0], mu.inputs[0])
            mr = N.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = .35; mr.inputs["From Max"].default_value = .55
            mr.inputs["To Min"].default_value = .55; nt.links.new(nz.outputs["Fac"], mr.inputs["Value"]); nt.links.new(mr.outputs[0], mu.inputs[1])
            mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; nt.links.new(mu.outputs[0], mx.inputs[0])
            nt.links.new(src, mx.inputs[6]); nt.links.new(red.outputs[2], mx.inputs[7])
            nt.links.new(mx.outputs[2], b.inputs["Base Color"])
for k in ("island_tree_01", "island_tree_02"): flame_leaves(TREES[k])

# the median barriers: repaint the scanned concrete in red and white, keeping its wear
bar_src = next(o for o in C_BARRIER.all_objects if o.type == "MESH")
def painted(name, hexcol, f):
    m = bar_src.material_slots[0].material.copy(); m.name = name; nt = m.node_tree
    b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    lk = next(l for l in nt.links if l.to_socket == b.inputs["Base Color"])
    mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "MULTIPLY"; mx.inputs[0].default_value = f
    nt.links.new(lk.from_socket, mx.inputs[6]); mx.inputs[7].default_value = srgb(hexcol)
    nt.links.new(mx.outputs[2], b.inputs["Base Color"]); return m
m_bar_red = painted("bar_red", "#e0281c", 1.0)
m_bar_wht = painted("bar_white", "#ffffff", 0.0)
for mm, bright in ((m_bar_wht, 1.9),):     # white paint: lift the grey concrete
    b = next(n for n in mm.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    mx = next(n for n in mm.node_tree.nodes if n.type == "MIX")
    mx.inputs[0].default_value = 1; mx.inputs[7].default_value = (bright, bright, bright * .97, 1)
BAR_M = bar_src.matrix_world.copy()

# ---------- materials ----------
FAC = [("beige_wall_001", "#f3ead8", 1.05), ("damaged_plaster", "#e9c690", 1.15), ("painted_concrete", "#dcbc8e", 1.1),
       ("painted_concrete", "#b9d2dc", 1.15), ("beige_wall_001", "#c4dccb", 1.05), ("concrete_wall_008", "#f4efe6", 1.35),
       ("damaged_plaster", "#eab79a", 1.1)]
m_fac = [pbr(f"fac{i}", t, 2.2, tint, br, .6, grime=.9) for i, (t, tint, br) in enumerate(FAC)]
m_white = pbr("white", "painted_concrete", 2.0, "#fbf7ef", 1.25, .4, grime=.8)
m_trim = mat("trim", "#0d1b2a", .45)
m_road = pbr("road", "asphalt_02", 3.0, None, .85, .8, road_dust=True)
m_laterite = pbr("laterite", "cracked_red_ground", 2.5, "#e0a080", 1.0, 1.0)
m_far = pbr("farground", "brown_mud_dry", 6.0, "#d48c68", 1.0, .8)
m_curb = pbr("curb", "concrete_pavement", 1.0, "#e8e4dc", 1.1, .6, grime=.6)
m_tile = pbr("tile", "concrete_pavement", 1.6, "#e8dccb", 1.0, .5)
m_tin = pbr("tin", "corrugated_iron", 2.0, "#c9ccce", 1.1, .9, metal=.6)
m_rust = pbr("rust", "corrugated_iron_02", 2.0, None, 1.0, .9, metal=.3)
m_roofR = pbr("roofR", "corrugated_iron", 2.0, "#b5452f", 1.3, .9, metal=.3)
m_roofG = pbr("roofG", "corrugated_iron", 2.0, "#4f8a62", 1.3, .9, metal=.3)
m_roofB = pbr("roofB", "corrugated_iron", 2.0, "#4d83b0", 1.3, .9, metal=.3)
m_shutter = pbr("shutter", "corrugated_iron", .6, "#c4c8ca", 1.1, .5, metal=.7)
m_awn = mat("awning", "#1f88c9", .6)
m_glass = mat("shopglass", "#1a2633", .04)
m_uglass = mat("upglass", "#2a3a48", .03, metal=.2)
m_inside = pbr("inside", "painted_concrete", 3.0, "#efe6d8", 1.25, .15)
m_pod = mat("pod", "#f7f3ec", .35, coat=.4)
m_slag = pbr("slag", "dirt", 8.0, "#4a4442", .9, 1.0)
m_brick = pbr("brick", "concrete_wall_008", 2.0, "#9a4c34", 1.3, .6)
m_band = pbr("band", "painted_concrete", 2.0, "#e8e0d2", 1.1, .4)
m_red = mat("redpaint", "#b5241e", .38, coat=.3)
m_lane = mat("lane", "#e9e6df", .7)
m_iron = mat("iron", "#1c1c1c", .5, metal=.5)
m_cable = mat("cable", "#111111", .6)
m_cpole = pbr("cpole", "concrete_wall_008", 1.0, "#d7d2c8", 1.2, .5, grime=.7)
m_ac = mat("ac", "#e9e7e2", .45)
m_grille = mat("grille", "#3a3d40", .6, metal=.4)
m_tank = mat("tank", "#141414", .55)
m_dish = mat("dish", "#dcdcdc", .4, metal=.3)
m_lampg = mat("lampglow", "#fff1d6", .3, emit="#ffe2b0", estr=4)
m_fascia = [mat(f"fascia{i}", c, .5) for i, c in enumerate(["#0d1b2a", "#1f88c9", "#efe9dd", "#7a1f1a", "#264d3a", "#3b3b3b"])]
m_ledbar = mat("ledbar", "#ffffff", .3, emit="#fff4e2", estr=6)
m_taxi = mat("taxi", "#f0ad06", .28, coat=.8)
m_tyre = mat("tyre", "#141414", .85)
m_rim = mat("rim", "#9a9ea2", .3, metal=1.)
m_cglass = mat("carglass", "#10161b", .02, metal=.3)
m_chrome = mat("chrome", "#c8c8c8", .15, metal=1.)
m_bumper = mat("bumper", "#202020", .5)
m_head = mat("head", "#ffffff", .1, emit="#fff6e8", estr=2)
m_tail = mat("tail", "#7a0d0d", .2, emit="#ff2a1a", estr=1.5)
m_plate = mat("plate", "#e8e4d8", .4)

ROAD_HALF = 4.5
SIDE = 3.2
ARC = 2.6
FRONT = ROAD_HALF + SIDE
L = 160

# ---------- ground ----------
box("road", (2 * ROAD_HALF, L + 40, .1), (0, L / 2 - 10, -.05), m_road)
for s in (-1, 1):
    box(f"lat{s}", (SIDE, L + 40, .08), (s * (ROAD_HALF + SIDE / 2), L / 2 - 10, -.04), m_laterite)
    box(f"curb{s}", (.25, L + 40, .16), (s * (ROAD_HALF + .12), L / 2 - 10, .0), m_curb, bevel=.02)
    box(f"walk{s}", (ARC + .2, L + 40, .18), (s * (FRONT + ARC / 2), L / 2 - 10, .0), m_tile)
    box(f"step{s}", (.12, L + 40, .2), (s * (FRONT - .05), L / 2 - 10, -.0), m_curb, bevel=.02)
# central median: real concrete barriers, alternately painted red and white (Lubumbashi avenues)
bl = 1.6
for k in range(int((L + 30) / bl)):
    y = -10 + k * bl
    o = bpy.data.objects.new("bar", bar_src.data); sc.collection.objects.link(o)
    o.matrix_world = Matrix.Translation((0, y, 0)) @ Matrix.Rotation(math.pi / 2, 4, "Z") @ BAR_M
    o.material_slots[0].link = "OBJECT"; o.material_slots[0].material = m_bar_red if k % 2 else m_bar_wht
for s in (-1, 1):
    for k in range(-10, L + 20, 6):
        box(f"lane{s}{k}", (.12, 2.5, .01), (s * ROAD_HALF / 2 + s * .3, k, .005), m_lane)
box("farground", (900, 900, .1), (0, 450, -.15), m_far)

# ---------- shop buildings ----------
ITEMS = sorted(os.listdir(CUT))
HERO = ["o_polos", "o_samba", "o_cardigans", "o_nb9060", "650_0", "o_am95olive", "529_0", "640_2", "147_0", "179_0"]
HGT = {"o_polos": 1.1, "o_samba": .5, "o_cardigans": 1.45, "o_nb9060": .5, "650_0": 1.0, "o_am95olive": .5,
       "529_0": .45, "640_2": .9, "147_0": .45, "179_0": .85, "o_am95black": .5, "30_0": .45, "311_0": .85,
       "177_3": 1.0, "382_0": .55, "641_3": .5, "76_1": .5, "127_3": .9, "384_0": .4, "528_0": .45}
ITEM_OBJS = []
hero_i = 0

def shopfront(s, y0, w, items):
    xb = s * (FRONT + ARC)
    for zz in (.35, 2.6):
        box("winf", (.08, w - 1.0, .06), (xb - s * .02, y0, zz), m_trim)
    for k in range(1, 3):                                    # mullions: two thin uprights
        box("mull", (.06, .05, 2.25), (xb - s * .02, y0 - (w - 1.0) / 2 + k * (w - 1.0) / 3, 1.48), m_trim)
    box("inside", (.05, w - .6, 3.0), (xb + s * 2.6, y0, 1.5), m_inside)
    box("sceil", (2.6, w - .6, .08), (xb + s * 1.3, y0, 3.0), m_white)
    box("ceil_led", (.25, w - 1.2, .02), (xb + s * 1.9, y0, 2.95), m_ledbar)
    box("sfloor", (2.6, w - .6, .05), (xb + s * 1.3, y0, .36), m_tile)
    for dy in (-(w - .6) / 2, (w - .6) / 2):
        box("sside", (2.6, .08, 3.0), (xb + s * 1.3, y0 + dy, 1.5), m_inside)
        for zz in (1.1, 1.8):                               # wall shelves with folded stock
            box("shelf", (.35, .06, .03), (xb + s * 1.6, y0 + dy - math.copysign(.2, dy), zz), m_white)
    for k in range(3):
        yy = y0 + (k - 1) * (w - 1.6) / 3
        cyl("pend", .2, .18, (xb + s * 1.6, yy, 2.55), m_lampg, 24, r2=.06)
        curve("wire", [(xb + s * 1.6, yy, 2.64), (xb + s * 1.6, yy, 3.0)], .006, m_cable)
    for dy in (-(w - 1.0) / 2, (w - 1.0) / 2):
        box("jamb", (.3, .3, 2.6), (xb, y0 + dy, 1.3), m_white)
    box("sill", (.5, w - 1.0, .35), (xb, y0, .17), m_trim, bevel=.01)
    n = len(items)
    for k, it in enumerate(items):
        yy = y0 + (k - (n - 1) / 2) * (w - 1.6) / max(n, 1)
        cyl("pod", .38, .5, (xb + s * 1.0, yy, .25), m_pod, 48)
        h = HGT.get(it, .6) * 1.35
        ITEM_OBJS.append(img_plane(f"{CUT}/{it}.png", h, (xb + s * 1.0, yy, .5 + h / 2)))
    a = _obj("shoplight", bpy.data.lights.new("shoplight", "AREA"), (xb + s * .3, y0, 2.6))
    a.data.energy = 420; a.data.size = w - 1.2; a.data.color = (1, .93, .84)
    a.rotation_euler = (Vector((xb + s * .6, y0, .8)) - a.location).to_track_quat("-Z", "Y").to_euler()
    a.visible_camera = False

def building(s, y0, w, style):
    global hero_i
    hero_shop = y0 < 75
    m_f = m_fac[style % len(m_fac)]
    floors = 2 if style % 3 != 1 else 1
    H = 3.6 + (floors - 1) * 3.2
    xb = s * (FRONT + ARC)
    box("facL", (.4, .5, 3.1), (xb, y0 - w / 2 + .25, 1.55), m_f)
    box("facR", (.4, .5, 3.1), (xb, y0 + w / 2 - .25, 1.55), m_f)
    box("facTop", (.4, w, H - 2.6), (xb, y0, 2.6 + (H - 2.6) / 2), m_f)
    box("body", (8, w, H), (xb + s * 6.7, y0, H / 2), m_f)
    # fascia board above the arcade: plain colour, a light bar, no lettering
    box("fascia", (.08, w - 1.2, .55), (s * (FRONT - .02), y0, 3.72), m_fascia[R2.randrange(len(m_fascia))])
    box("led", (.06, w - 1.6, .04), (s * (FRONT - .08), y0, 3.43), m_ledbar)
    if floors == 2:
        for k in range(max(1, int(w // 2.4))):
            yy = y0 - w / 2 + 1.2 + k * 2.4
            box("uw", (.06, 1.0, 1.5), (xb - s * .17, yy, 5.0), m_uglass)
            box("uwf", (.1, 1.12, .08), (xb - s * .2, yy, 4.22), m_white)        # sill
            box("uwf", (.1, 1.12, .08), (xb - s * .2, yy, 5.78), m_white)        # lintel
            box("ush", (.05, .3, 1.6), (xb - s * .23, yy - .65, 5.0), m_trim)
            box("ush", (.05, .3, 1.6), (xb - s * .23, yy + .65, 5.0), m_trim)
            if R2.random() < .7:                                                   # burglar bars
                for j in range(6):
                    box("wbar", (.02, .02, 1.5), (xb - s * .26, yy - .42 + j * .168, 5.0), m_iron)
                box("wbarh", (.02, 1.0, .02), (xb - s * .26, yy, 4.6), m_iron)
                box("wbarh", (.02, 1.0, .02), (xb - s * .26, yy, 5.4), m_iron)
            if R2.random() < .3:                                                   # AC unit under the window
                box("ac", (.32, .8, .55), (xb - s * .38, yy + .1, 3.85), m_ac, bevel=.02)
                box("acg", (.02, .5, .4), (xb - s * .55, yy + .1, 3.85), m_grille)
    box("par", (.45, w, .5), (xb, y0, H + .25), m_f)
    if style % 2 == 0:
        box("parC", (.45, w * .4, .9), (xb, y0, H + .45), m_f)
        box("parC2", (.45, w * .2, 1.3), (xb, y0, H + .65), m_f)
    box("cornice", (.6, w + .1, .12), (xb - s * .05, y0, H - .05), m_white)
    box("slab", (ARC + .4, w, .25), (s * (FRONT + ARC / 2), y0, 3.3), m_white)
    for dy in (-w / 2 + .2, w / 2 - .2):
        box("col", (.32, .32, 3.2), (s * FRONT, y0 + dy, 1.6), m_white, bevel=.02)
        box("colb", (.38, .38, .3), (s * FRONT, y0 + dy, .15), m_white, bevel=.02)
    cyl("downpipe", .045, H, (xb - s * .26, y0 + w / 2 - .5, H / 2), m_iron, 10)
    box("shut", (.25, w - 1.0, .45), (xb - s * .15, y0, 2.85), m_shutter)
    if floors == 2 and style % 2 == 1:
        box("balc", (1.0, w - .4, .12), (xb - s * .5, y0, 3.9), m_white)
        box("rail", (.03, w - .4, .04), (xb - s * .98, y0, 4.85), m_iron)
        for k in range(int((w - .4) / .18)):
            box("bar", (.02, .02, .9), (xb - s * .98, y0 - (w - .4) / 2 + .09 + k * .18, 4.4), m_iron)
    if style % 4 == 3:
        box("awn", (1.2, w - .6, .05), (s * (FRONT - .4), y0, 3.0), m_awn, rot=(0, s * .35, 0))
    items = []
    for _ in range(1 if w < 6 else 2):
        items.append(HERO[hero_i % len(HERO)] if hero_i < 14 else random.choice(ITEMS).removesuffix(".png"))
        hero_i += 1
    shopfront(s, y0, w, items)
    box("roof", (11, w + .2, .08), (xb + s * 5.4, y0, H + .1), [m_tin, m_roofR, m_roofG, m_roofB][style % 4])
    if R2.random() < .45:                                   # black water tank on the roof
        cyl("tank", .65, 1.4, (xb + s * R2.uniform(3, 7), y0 + R2.uniform(-1.5, 1.5), H + .85), m_tank, 24)
    if R2.random() < .35:                                   # satellite dish
        d = cyl("dish", .45, .08, (xb + s * R2.uniform(2, 5), y0 + R2.uniform(-2, 2), H + 1.1), m_dish, 24, r2=.3)
        d.rotation_euler = (math.radians(55), 0, R2.uniform(0, 6.28))
    if R2.random() < .4 and not hero_shop:                  # potted plant (never in front of a featured window) in the arcade
        inst(C_POT, (s * (FRONT + .55), y0 - w / 2 + .9, .09), R2.uniform(0, 6.28), R2.uniform(.9, 1.3))

for s in (-1, 1):
    y = -6 + (3 if s < 0 else 0)
    k = 0
    while y < L:
        w = random.choice([6.4, 7.2, 8.0, 5.6])
        building(s, y + w / 2, w, k + (3 if s < 0 else 0))
        y += w; k += 1

# ---------- trees: real models (flame trees, jacarandas, smaller street trees) ----------
TREE_KINDS = [("island_tree_01", 1.45), ("island_tree_02", 1.55), ("tree_small_02", 1.35), ("island_tree_01", 1.5),
              ("jacaranda_tree", .33), ("island_tree_02", 1.5), ("island_tree_03", 1.8)]
def street_tree(x, y, k):
    nm, sca = TREE_KINDS[k % len(TREE_KINDS)]
    inst(TREES[nm], (x, y, 0), R2.uniform(0, 6.28), sca * R2.uniform(.9, 1.1))
for s in (-1, 1):
    for k, y in enumerate(range(4, L, 13)):
        street_tree(s * (ROAD_HALF + 1.6), y + (6 if s < 0 else 0), k + 3 * (s > 0))
# grass tufts on the laterite strips, kept away from the camera path
for s in (-1, 1):
    for k in range(90):
        y = R2.uniform(-8, L + 10)
        inst(C_GRASS, (s * (ROAD_HALF + R2.uniform(1.0, 2.9)), y, 0), R2.uniform(0, 6.28), R2.uniform(.25, .45))

# street lamps on the median: tall red poles with two curved arms
for y in range(6, L + 10, 22):
    cyl("pole", .13, 10, (0, y, 5), m_red, 20, r2=.08)
    cyl("polebase", .26, .7, (0, y, .35), m_red, 20, r2=.2)
    for s in (-1, 1):
        cd = bpy.data.curves.new("arm", "CURVE"); cd.dimensions = "3D"; spl = cd.splines.new("BEZIER")
        spl.bezier_points.add(1); cv = _obj("arm", cd, (0, y, 0)); sp = spl.bezier_points
        sp[0].co = (0, 0, 9.0); sp[0].handle_left = (0, 0, 8.6); sp[0].handle_right = (0, 0, 10.2)
        sp[1].co = (s * 2.6, 0, 10.6); sp[1].handle_left = (s * 1.4, 0, 11.2); sp[1].handle_right = (s * 3.4, 0, 10.2)
        cv.data.bevel_depth = .055; cv.data.materials.append(m_red)
        box("lamphead", (.9, .38, .16), (s * 2.95, y, 10.5), m_red, bevel=.05)
        box("lamp", (.7, .28, .03), (s * 2.95, y, 10.41), m_lampg)

# electricity: concrete poles along both pavements, three sagging wires, drops to the buildings
for s in (-1, 1):
    ys = list(range(-4 + (9 if s < 0 else 0), L + 10, 28))
    tops = []
    for y in ys:
        x = s * (ROAD_HALF + .55)
        cyl("epole", .14, 9, (x, y, 4.5), m_cpole, 12, r2=.09)
        box("xarm", (1.4, .1, .1), (x, y, 8.4), m_cpole)
        for dx in (-.55, 0, .55):
            cyl("insul", .05, .14, (x + dx, y, 8.52), m_dish, 8)
        tops.append((x, y))
    for (xa, ya), (xb_, yb) in zip(tops, tops[1:]):
        for dx in (-.55, 0, .55):
            cable((xa + dx, ya, 8.6), (xb_ + dx, yb, 8.6), .45, m_cable)
    for x, y in tops:
        for dy in (R2.uniform(4, 10), R2.uniform(14, 22)):
            cable((x, y, 8.0), (s * (FRONT + ARC - .2), y + dy, 6.4 if R2.random() < .5 else 3.9), .25, m_cable, .008)

# ---------- skyline: slag heap and smelter chimney ----------
bm = bmesh.new()
bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=128, radius1=72, radius2=5, depth=56)
bmesh.ops.subdivide_edges(bm, edges=[e for e in bm.edges if abs(e.verts[0].co.z - e.verts[1].co.z) > 1], cuts=12)
me = bpy.data.meshes.new("terril"); bm.to_mesh(me); bm.free()
for p in me.polygons: p.use_smooth = True
terril = _obj("terril", me, (-40, 430, 35.5)); terril.scale.x = 1.35; me.materials.append(m_slag)
dm = terril.modifiers.new("d", "DISPLACE"); tx2 = bpy.data.textures.new("tn", "CLOUDS"); tx2.noise_scale = 18
dm.texture = tx2; dm.strength = 5
CH_X, CH_Y = 38, 370
cyl("chimney", 4.2, 140, (CH_X, CH_Y, 70), m_brick, 64, r2=2.4)
for zz in (20, 70, 118, 136):
    r = 4.2 - (4.2 - 2.4) * zz / 140 + .2
    cyl("band", r, 2.0, (CH_X, CH_Y, zz), m_band, 64)
box("plant", (60, 30, 18), (CH_X + 10, CH_Y + 25, 9), m_rust)
box("plant2", (35, 20, 26), (CH_X - 25, CH_Y + 30, 13), m_brick)
box("plant3", (22, 14, 34), (CH_X + 30, CH_Y + 5, 17), m_tin)

# far city: low houses with coloured tin roofs and real trees (seen in the crane shot)
FAR_TREES = ["island_tree_01", "island_tree_02", "island_tree_03", "tree_small_02", "island_tree_01"]
for gx in range(-12, 13):
    for gy in range(-2, 30):
        x = gx * 16 + random.uniform(-2, 2); y = gy * 14 + random.uniform(-2, 2)
        if abs(x) < 26 and y < L + 8: continue
        if (x + 40) ** 2 / 1.35 ** 2 + (y - 430) ** 2 < 78 ** 2: continue
        w, d, h = random.uniform(7, 12), random.uniform(7, 11), random.choice([3.4, 3.8, 6.6])
        box("blk", (w, d, h), (x, y, h / 2), random.choice(m_fac))
        rm = random.choice([m_tin, m_roofR, m_roofR, m_roofG, m_roofB, m_rust])
        rf = box("bro", (w + .6, d + .6, .1), (x, y, h + .3), rm, rot=(R2.uniform(-.08, .08), R2.uniform(-.08, .08), 0))
        box("wall", (w + 1.2, .2, 1.8), (x, y - d / 2 - 1.8, .9), m_fac[R2.randrange(len(m_fac))])   # compound wall
        if R2.random() < .3:
            cyl("tank", .6, 1.3, (x + R2.uniform(-2, 2), y + R2.uniform(-2, 2), h + .95), m_tank, 16)
        for _ in range(random.choice([0, 1, 2, 3])):
            random.uniform(-4, 4); random.random(); random.uniform(.9, 1.3)       # keep the v1 random stream
            nm = FAR_TREES[R2.randrange(len(FAR_TREES))]
            sca = {"tree_small_02": 1.8}.get(nm, 2.1)
            inst(TREES[nm], (x + R2.choice([-1, 1]) * (w / 2 + 2.2), y + R2.uniform(-4, 4), 0), R2.uniform(0, 6.28), sca * R2.uniform(.85, 1.3))

# ---------- sky: clear-sky HDRI (CC0), sun turned to light the right-hand shopfronts ----------
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
nt = w.node_tree; N = nt.nodes
env = N.new("ShaderNodeTexEnvironment"); env.image = bpy.data.images.load(f"{PH}/hdri/kloofendal_43d_clear_puresky.exr")
tc = N.new("ShaderNodeTexCoord"); mp = N.new("ShaderNodeMapping")
SUN_U_IMG = .6005; S = Vector((-.55, -.55, .63)).normalized()
u_s = math.atan2(S.y, -S.x) / (2 * math.pi) + .5
mp.inputs["Rotation"].default_value = (0, 0, 2 * math.pi * (u_s - SUN_U_IMG))
nt.links.new(tc.outputs["Generated"], mp.inputs["Vector"]); nt.links.new(mp.outputs["Vector"], env.inputs["Vector"])
nt.links.new(env.outputs["Color"], N["Background"].inputs["Color"])
N["Background"].inputs["Strength"].default_value = float(os.environ.get("SKY", ".9"))

# ---------- taxis: yellow saloons with glass, lights, bumpers, plates ----------
def taxi(x, y, heading):
    e = bpy.data.objects.new("taxi", None); sc.collection.objects.link(e); e.location = (x, y, 0); e.rotation_euler.z = heading
    P = [box("tb", (1.76, 4.45, .58), (0, 0, .64), m_taxi, bevel=.16),
         box("tc", (1.5, 2.25, .5), (0, -.2, 1.16), m_taxi, bevel=.14),
         box("tw", (1.53, 1.95, .34), (0, -.2, 1.17), m_cglass, bevel=.06),
         box("tws", (1.4, .05, .36), (0, .92, 1.1), m_cglass, rot=(-.6, 0, 0)),
         box("bf", (1.8, .18, .2), (0, 2.25, .42), m_bumper, bevel=.05),
         box("br", (1.8, .18, .2), (0, -2.25, .42), m_bumper, bevel=.05),
         box("plf", (.5, .02, .12), (0, 2.35, .42), m_plate), box("plr", (.5, .02, .12), (0, -2.35, .45), m_plate),
         box("sign", (.5, .2, .16), (0, -.2, 1.5), m_plate, bevel=.03)]
    for sx in (-.62, .62):
        P += [box("hl", (.36, .04, .14), (sx, 2.23, .72), m_head, bevel=.02),
              box("tl", (.3, .04, .16), (sx, -2.23, .74), m_tail, bevel=.02),
              box("mir", (.16, .08, .1), (sx * 1.48, .55, 1.0), m_taxi, bevel=.02)]
    for wx in (-.8, .8):
        for wy in (-1.4, 1.45):
            o = cyl("wh", .33, .22, (wx, wy, .33), m_tyre, 24); o.rotation_euler = (0, math.pi / 2, 0); P.append(o)
            o = cyl("rim", .2, .23, (wx, wy, .33), m_rim, 16); o.rotation_euler = (0, math.pi / 2, 0); P.append(o)
    for p in P: p.parent = e
    return e
TAXIS = []
for k, y in enumerate(range(8, L, 17)):
    s = 1 if k % 2 else -1
    t = taxi(s * (ROAD_HALF / 2 + random.uniform(-.4, .4)), y + random.uniform(-3, 3), 0 if s > 0 else math.pi)
    TAXIS.append((t, s))

# ---------- camera (identical path to v1) ----------
cdata = bpy.data.cameras.new("cam"); cam = _obj("cam", cdata, (0, 0, 0)); sc.camera = cam
cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 24
for po in ITEM_OBJS:
    c = po.constraints.new("TRACK_TO"); c.target = cam; c.track_axis = "TRACK_Z"; c.up_axis = "UP_Y"
    lk = po.constraints.new("LIMIT_ROTATION"); lk.use_limit_x = True; lk.min_x = lk.max_x = math.pi / 2
tgt = bpy.data.objects.new("tgt", None); sc.collection.objects.link(tgt)
c = cam.constraints.new("TRACK_TO"); c.target = tgt; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
cam.data.dof.use_dof = True; cam.data.dof.focus_object = tgt; cam.data.dof.aperture_fstop = float(os.environ.get("FSTOP", "4"))
def first_shop_y(s, n):
    ys = sorted({round(o.location.y, 2) for o in ITEM_OBJS if (o.location.x > 0) == (s > 0)})
    return ys[n]
R0, R1, RL = first_shop_y(1, 1), first_shop_y(1, 3), first_shop_y(-1, 4)
def show(yw, side, names):
    objs = sorted([o for o in ITEM_OBJS if (o.location.x > 0) == (side > 0) and abs(o.location.y - yw) < 4.5],
                  key=lambda o: abs(o.location.y - yw))[:len(names)]
    objs.sort(key=lambda o: o.location.y)
    for o, nm in zip(objs, names):
        path = f"{CUT}/{nm}.png"
        if path not in IMGS: IMGS[path] = bpy.data.images.load(path)
        im = IMGS[path]; h = HGT.get(nm, .6) * 1.35
        o.active_material.node_tree.nodes["Image Texture"].image = im
        o.scale = (h * im.size[0] / im.size[1], h, 1); o.location.z = .5 + h / 2
show(R0, 1, ["o_polos", "o_cardigans"]); show(R1, 1, ["o_samba", "o_nb9060"]); show(RL, -1, ["650_0", "529_0"])
def clear_y(y):
    k = round((y - 6) / 22); p = 6 + 22 * k
    return y if abs(y - p) >= 4 else p + (4 if y >= p else -4)
YM = clear_y((R1 + RL) / 2)
KEYS = [
    (0,   (0.0, -14, 1.6),  (2, 300, 28), 32),
    (75,  (1.6, R0 - 9, 1.6), (FRONT + ARC, R0, 1.3), 30),
    (130, (3.8, R0 - 3.2, 1.6), (FRONT + ARC + 1.0, R0 + .1, 1.15), 34),
    (185, (3.6, R1 - 2.4, 1.6), (FRONT + ARC + 1.0, R1 + .6, 1.0), 34),
    (215, (0.0, YM, 3.2), (-(FRONT + ARC), RL, 1.4), 32),
    (245, (-3.8, RL - 3.2, 1.6), (-(FRONT + ARC + 1.0), RL + .1, 1.1), 34),
    (275, (-.8, clear_y(RL + 3), 3.4), (0, RL + 80, 8), 30),
    (335, (0.0, RL - 18, 36), (4, 300, 14), 30),
    (375, (0.0, RL - 24, 42), (4, 300, 16), 30),
]
for f, p, t, lens in KEYS:
    cam.location = p; tgt.location = t; cam.data.lens = lens
    cam.keyframe_insert("location", frame=f); tgt.keyframe_insert("location", frame=f)
    cam.data.keyframe_insert("lens", frame=f)
for o in (cam, tgt, cam.data):
    if o.animation_data and o.animation_data.action:
        for fc in getattr(o.animation_data.action, "fcurves", []):
            for kp in fc.keyframe_points: kp.interpolation = "BEZIER"; kp.easing = "AUTO"
sc.frame_start, sc.frame_end = 0, 375
for t, s in TAXIS:
    y0 = t.location.y
    t.keyframe_insert("location", frame=0); t.location.y = y0 + s * 105; t.keyframe_insert("location", frame=375)
    for fc in getattr(t.animation_data.action, "fcurves", []):
        for kp in fc.keyframe_points: kp.interpolation = "LINEAR"
for f in range(0, 376, 5):
    sc.frame_set(f); cp = cam.matrix_world.translation
    for t, sd in TAXIS:
        if (t.matrix_world.translation - cp).length < 7.5 and cp.z < 12:
            for ch in [t] + list(t.children): ch.hide_render = True
sc.frame_set(0)

# ---------- render ----------
r = sc.render; r.resolution_x, r.resolution_y = 1080, 1920
r.resolution_percentage = int(os.environ.get("PCT", "100"))
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"
sc.view_settings.exposure = float(os.environ.get("EXPO", "-0.35"))
r.engine = "CYCLES"; cy = sc.cycles; cy.samples = SAMPLES; cy.use_denoising = True; cy.device = "CPU"
cy.max_bounces = 6; cy.diffuse_bounces = 3; cy.glossy_bounces = 3; cy.transmission_bounces = 4
cy.transparent_max_bounces = 10; cy.sample_clamp_indirect = 8
cy.use_adaptive_sampling = True; cy.adaptive_threshold = .02
try: cy.use_light_tree = True
except AttributeError: pass
r.use_persistent_data = True
r.use_motion_blur = os.environ.get("MB", "1") == "1"; r.motion_blur_shutter = .5
if "FRAMES" in os.environ:
    a, b = map(int, os.environ["FRAMES"].split("-"))
    sc.frame_start, sc.frame_end = a, b; sc.frame_step = int(os.environ.get("STEP", "1"))
    r.filepath = OUT; r.image_settings.file_format = "JPEG"; r.image_settings.quality = 93
    r.use_overwrite = False; r.use_placeholder = True
    bpy.ops.render.render(animation=True)
else:
    sc.frame_set(int(os.environ.get("FRAME", "0"))); r.filepath = OUT
    bpy.ops.render.render(write_still=True)
print("RENDER OK", OUT)
