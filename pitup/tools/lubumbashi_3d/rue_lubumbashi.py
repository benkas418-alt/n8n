# PitUp: a Lubumbashi avenue at golden hour, built in Blender.
# Low colonial/art-deco shop buildings with arcades, flame trees, red laterite, and at the end of the
# avenue the slag heap and the smelter chimney. Real catalogue items (cut-out photos) in the shop windows.
# usage: python lushi.py <out> [samples] ; env PCT (resolution %), FRAME (still) or FRAMES=a-b (animation)
import bpy, bmesh, math, sys, os, random
from mathutils import noise
from mathutils import Vector

OUT = sys.argv[1]
SAMPLES = int(sys.argv[2]) if len(sys.argv) > 2 else 32
CUT = "/tmp/claude-0/s/190715635837/scratchpad/cat/cut"
random.seed(7)

def srgb(h):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple((v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4) for v in c) + (1,)

def mat(name, col, rough=.6, metal=0., emit=None, estr=0., bump=None):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = srgb(col)
    b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    if emit:
        b.inputs["Emission Color"].default_value = srgb(emit); b.inputs["Emission Strength"].default_value = estr
    if bump == "wave":            # corrugated metal sheets
        w = nt.nodes.new("ShaderNodeTexWave"); w.inputs["Scale"].default_value = 14
        bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = .5
        nt.links.new(w.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    elif bump == "noise":         # plaster, dust, earth
        n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = 40; n.inputs["Detail"].default_value = 8
        bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = .15
        nt.links.new(n.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    return m

# Objects are built from mesh data, not bpy.ops: ops slow down with every object in the scene.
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
        bv = o.modifiers.new("bv", "BEVEL"); bv.width = bevel; bv.segments = 2
    o.data.materials.append(m); return o

def cyl(name, r, d, loc, m, verts=24, r2=None):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=verts, radius1=r,
                          radius2=r if r2 is None else r2, depth=d)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = len(p.vertices) == 4
    o = _obj(name, me, loc); o.data.materials.append(m); return o

CROWNS = {}
def crown_mesh(m, variant):
    key = (m.name, variant)
    if key not in CROWNS:
        bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=3, radius=1.0)
        off = Vector((variant * 7.3, variant * 3.1, 0))
        for v in bm.verts:
            v.co *= 1 + .28 * noise.noise(v.co * 1.8 + off) + .1 * noise.noise(v.co * 5 + off)
        me = bpy.data.meshes.new("crown"); bm.to_mesh(me); bm.free()
        for p in me.polygons: p.use_smooth = True
        me.materials.append(m); CROWNS[key] = me
    return CROWNS[key]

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

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.fps = 30

# ---------- materials ----------
FACADES = ["#efe6d6", "#e6d3ad", "#d9b98a", "#c7cdb6", "#b7cfc9", "#f2eee6", "#e8c9a0"]
m_fac = [mat(f"fac{i}", c, .85, bump="noise") for i, c in enumerate(FACADES)]
m_white = mat("white", "#f4f1ea", .7)
m_trim = mat("trim", "#0d1b2a", .45)
m_road = mat("road", "#3b3936", .75, bump="noise")
m_laterite = mat("laterite", "#a4552f", .95, bump="noise")
m_curb = mat("curb", "#cfc8bb", .8)
m_tile = mat("tile", "#b9a48a", .35)
m_tin = mat("tin", "#9aa0a3", .35, metal=.8, bump="wave")
m_rust = mat("rust", "#8a5a3c", .6, metal=.3, bump="wave")
m_awn = mat("awning", "#1f88c9", .6)
m_awn2 = mat("awning2", "#efe9dd", .7)
m_glass = mat("shopglass", "#1a2633", .05, metal=.0)
m_inside = mat("inside", "#1b2d40", .7)
m_pod = mat("pod", "#f7f3ec", .45)
m_bark = mat("bark", "#4a3a2e", .9)
m_flame = mat("flame", "#b8321e", .7)
m_flame2 = mat("flame2", "#35552a", .8)
m_jac = mat("jac", "#a33a7e", .7)   # bougainvillea magenta mixed in a few crowns
m_slag = mat("slag", "#34302d", .7, bump="noise")
m_brick = mat("brick", "#8e4b33", .8, bump="noise")
m_band = mat("band", "#d8d0c2", .7)
m_pole = mat("pole", "#2a2d30", .4, metal=.6)
m_red = mat("redpaint", "#b5241e", .45)
m_redw = mat("stripe", "#f1ede6", .6)
m_taxi = mat("taxi", "#e9ad0c", .22)
m_tyre = mat("tyre", "#151515", .8)
m_cglass = mat("carglass", "#222c33", .08)
m_shutter = mat("shutter", "#a9aeb1", .4, metal=.7, bump="wave")
m_iron = mat("iron", "#1c1c1c", .5, metal=.5)
m_roofR = mat("roofR", "#a8432f", .5, metal=.4, bump="wave")
m_roofG = mat("roofG", "#4f7a5a", .5, metal=.4, bump="wave")
m_roofB = mat("roofB", "#4d7ea6", .5, metal=.4, bump="wave")
m_palm = mat("palm", "#3f6b33", .7)
m_bougain = mat("bougain", "#b8388a", .7)
m_lampg = mat("lampglow", "#fff1d6", .3, emit="#ffe2b0", estr=4)

ROAD_HALF = 4.5      # asphalt half width
SIDE = 3.2           # laterite + pavement strip
ARC = 2.6            # arcade depth
FRONT = ROAD_HALF + SIDE   # x of arcade columns
L = 160              # avenue length (m)

# ---------- ground ----------
box("road", (2 * ROAD_HALF, L + 40, .1), (0, L / 2 - 10, -.05), m_road)
for s in (-1, 1):
    box(f"lat{s}", (SIDE, L + 40, .08), (s * (ROAD_HALF + SIDE / 2), L / 2 - 10, -.04), m_laterite)
    box(f"curb{s}", (.25, L + 40, .16), (s * (ROAD_HALF + .12), L / 2 - 10, .0), m_curb)
    box(f"walk{s}", (ARC + .2, L + 40, .18), (s * (FRONT + ARC / 2), L / 2 - 10, .0), m_tile)
for k in range(-10, L + 20, 2):   # central median: concrete barriers painted red and white
    box(f"med{k}", (.6, 1.0, .8), (0, k + .5, .4), m_red if (k // 2) % 2 else m_redw, bevel=.04)
    box(f"med{k}b", (.6, 1.0, .8), (0, k + 1.5, .4), m_redw if (k // 2) % 2 else m_red, bevel=.04)
for s in (-1, 1):
    for k in range(-10, L + 20, 6):
        box(f"lane{s}{k}", (.12, 2.5, .01), (s * ROAD_HALF / 2 + s * .3, k, .005), m_white)
box("farground", (900, 900, .1), (0, 450, -.15), m_laterite)

# ---------- shop buildings ----------
ITEMS = sorted(os.listdir(CUT))
HERO = ["o_polos", "o_samba", "o_cardigans", "o_nb9060", "650_0", "o_am95olive", "529_0", "640_2", "147_0", "179_0"]
HGT = {"o_polos": 1.1, "o_samba": .5, "o_cardigans": 1.45, "o_nb9060": .5, "650_0": 1.0, "o_am95olive": .5,
       "529_0": .45, "640_2": .9, "147_0": .45, "179_0": .85, "o_am95black": .5, "30_0": .45, "311_0": .85,
       "177_3": 1.0, "382_0": .55, "641_3": .5, "76_1": .5, "127_3": .9, "384_0": .4, "528_0": .45}
ITEM_OBJS = []
hero_i = 0

def shopfront(s, y0, w, m_f, items):
    """Arcade (columns + slab), recessed lit shop window, 1-2 items on podiums."""
    xb = s * (FRONT + ARC)                     # shop facade line
    for zz in (.35, 2.6):                                                       # thin dark frame, open glazing
        box("winf", (.08, w - 1.0, .06), (xb - s * .02, y0, zz), m_trim)
    box("inside", (.05, w - .6, 3.0), (xb + s * 2.6, y0, 1.5), m_inside)      # lit back wall of the shop
    box("sceil", (2.6, w - .6, .08), (xb + s * 1.3, y0, 3.0), m_white)
    box("sfloor", (2.6, w - .6, .05), (xb + s * 1.3, y0, .36), m_tile)
    for dy in (-(w - .6) / 2, (w - .6) / 2):
        box("sside", (2.6, .08, 3.0), (xb + s * 1.3, y0 + dy, 1.5), m_inside)
    for k in range(3):                                  # pendant lamps
        yy = y0 + (k - 1) * (w - 1.6) / 3
        cyl("pend", .2, .18, (xb + s * 1.6, yy, 2.55), m_lampg, 24, r2=.06)
    for dy in (-(w - 1.0) / 2, (w - 1.0) / 2):
        box("jamb", (.3, .3, 2.6), (xb, y0 + dy, 1.3), m_white)
    # window opening: cut the facade by leaving the window area open (facade built around it)
    box("sill", (.5, w - 1.0, .35), (xb, y0, .17), m_trim, bevel=.01)
    n = len(items)
    for k, it in enumerate(items):
        yy = y0 + (k - (n - 1) / 2) * (w - 1.6) / max(n, 1)
        cyl("pod", .38, .5, (xb + s * 1.0, yy, .25), m_pod, 48)
        h = HGT.get(it, .6) * 1.35
        o = img_plane(f"{CUT}/{it}.png", h, (xb + s * 1.0, yy, .5 + h / 2))
        ITEM_OBJS.append(o)
    a = _obj("shoplight", bpy.data.lights.new("shoplight", "AREA"), (xb + s * .3, y0, 2.6)); a.data.energy = 120; a.data.size = w - 1.2; a.data.color = (1, .93, .84)
    a.rotation_euler = (Vector((xb + s * .6, y0, .8)) - a.location).to_track_quat("-Z", "Y").to_euler()
    a.visible_camera = False

def building(s, y0, w, style):
    global hero_i
    m_f = m_fac[style % len(m_fac)]
    floors = 2 if style % 3 != 1 else 1
    H = 3.6 + (floors - 1) * 3.2
    xb = s * (FRONT + ARC)
    # facade pieces around the shop window (left/right piers + band above)
    box("facL", (.4, .5, 3.1), (xb, y0 - w / 2 + .25, 1.55), m_f)
    box("facR", (.4, .5, 3.1), (xb, y0 + w / 2 - .25, 1.55), m_f)
    box("facTop", (.4, w, H - 2.6), (xb, y0, 2.6 + (H - 2.6) / 2), m_f)
    box("body", (8, w, H), (xb + s * 6.7, y0, H / 2), m_f)
    # upper floor windows with shutters
    if floors == 2:
        for k in range(max(1, int(w // 2.4))):
            yy = y0 - w / 2 + 1.2 + k * 2.4
            box("uw", (.06, 1.0, 1.5), (xb - s * .21, yy, 5.0), m_glass)
            box("ush", (.05, .3, 1.6), (xb - s * .23, yy - .65, 5.0), m_trim)
            box("ush", (.05, .3, 1.6), (xb - s * .23, yy + .65, 5.0), m_trim)
    # art-deco parapet: stepped top with a centre block
    box("par", (.45, w, .5), (xb, y0, H + .25), m_f)
    if style % 2 == 0:
        box("parC", (.45, w * .4, .9), (xb, y0, H + .45), m_f)
        box("parC2", (.45, w * .2, 1.3), (xb, y0, H + .65), m_f)
    box("cornice", (.6, w + .1, .12), (xb - s * .05, y0, H - .05), m_white)
    # arcade: columns at the walkway edge and a slab on top
    box("slab", (ARC + .4, w, .25), (s * (FRONT + ARC / 2), y0, 3.3), m_white)
    for dy in (-w / 2 + .2, w / 2 - .2):
        box("col", (.32, .32, 3.2), (s * FRONT, y0 + dy, 1.6), m_white, bevel=.02)
    box("shut", (.25, w - 1.0, .45), (xb - s * .15, y0, 2.85), m_shutter)        # rolled-up metal shutter
    if floors == 2 and style % 2 == 1:      # balcony with a wrought-iron railing
        box("balc", (1.0, w - .4, .12), (xb - s * .5, y0, 3.9), m_white)
        box("rail", (.03, w - .4, .04), (xb - s * .98, y0, 4.85), m_iron)
        for k in range(int((w - .4) / .18)):
            box("bar", (.02, .02, .9), (xb - s * .98, y0 - (w - .4) / 2 + .09 + k * .18, 4.4), m_iron)
    if style % 4 == 3:      # some shops have a blue canvas awning instead of a slab edge
        box("awn", (1.2, w - .6, .05), (s * (FRONT - .4), y0, 3.0), m_awn, rot=(0, s * .35, 0))
    items = []
    for _ in range(1 if w < 6 else 2):
        items.append(HERO[hero_i % len(HERO)] if hero_i < 14 else random.choice(ITEMS).removesuffix(".png"))
        hero_i += 1
    shopfront(s, y0, w, m_f, items)
    # roof: corrugated tin, slightly sloped
    box("roof", (11, w + .2, .08), (xb + s * 5.4, y0, H + .1), [m_tin, m_roofR, m_roofG, m_roofB][style % 4], rot=(s * 0, .04 * s, 0))

for s in (-1, 1):
    y = -6 + (3 if s < 0 else 0)
    k = 0
    while y < L:
        w = random.choice([6.4, 7.2, 8.0, 5.6])
        building(s, y + w / 2, w, k + (3 if s < 0 else 0))
        y += w; k += 1

# ---------- trees: flame trees and jacarandas along the avenue ----------
def tree(x, y, kind, sc_=1.0):
    h = 4.2 * sc_
    t = cyl("trunk", .16 * sc_, h, (x, y, h / 2), m_bark, 10, r2=.09 * sc_)
    t.rotation_euler = (random.uniform(-.05, .05), random.uniform(-.05, .05), 0)
    m1, m2 = {0: (m_flame, m_flame2), 1: (m_flame2, m_flame2), 2: (m_jac, m_flame2)}[kind]
    for j in range(9):        # wide umbrella crown typical of flamboyants
        a = random.uniform(0, 2 * math.pi); r = random.uniform(0, 2.4) * sc_
        rr = random.uniform(1.0, 1.6) * sc_
        o = _obj("crown", crown_mesh(m1 if random.random() < .5 else m2, random.randint(0, 3)),
                 (x + r * math.cos(a), y + r * math.sin(a), h + random.uniform(-.2, .6) * sc_), (0, 0, random.uniform(0, 6.3)))
        o.scale = (rr, rr, rr * .55)
for s in (-1, 1):
    for k, y in enumerate(range(4, L, 13)):
        tree(s * (ROAD_HALF + 1.4), y + (6 if s < 0 else 0), [1, 0, 1, 1, 2, 1, 0][(k + 2 * (s > 0)) % 7], random.uniform(.9, 1.15))

# street lamps
for y in range(6, L + 10, 22):
    cyl("pole", .11, 10, (0, y, 5), m_red, 16, r2=.07)
    for s in (-1, 1):       # two curved arms, one over each carriageway
        cd = bpy.data.curves.new("arm", "CURVE"); cd.dimensions = "3D"; spl = cd.splines.new("BEZIER")
        spl.bezier_points.add(1); cv = _obj("arm", cd, (0, y, 0)); sp = spl.bezier_points
        sp[0].co = (0, 0, 9.0); sp[0].handle_left = (0, 0, 8.6); sp[0].handle_right = (0, 0, 10.2)
        sp[1].co = (s * 2.6, 0, 10.6); sp[1].handle_left = (s * 1.4, 0, 11.2); sp[1].handle_right = (s * 3.4, 0, 10.2)
        cv.data.bevel_depth = .055; cv.data.materials.append(m_red)
        box("lamp", (.7, .3, .12), (s * 2.9, y, 10.45), m_lampg)

# ---------- skyline: slag heap and smelter chimney at the end of the avenue ----------
bpy.ops.mesh.primitive_cone_add(radius1=72, radius2=5, depth=56, vertices=96, location=(-40, 430, 37.5 - 2))
terril = bpy.context.object; terril.scale.x = 1.35; terril.data.materials.append(m_slag)
dm = terril.modifiers.new("d", "DISPLACE"); tx2 = bpy.data.textures.new("tn", "CLOUDS"); tx2.noise_scale = 25
dm.texture = tx2; dm.strength = 6
bpy.ops.object.shade_smooth()
CH_X, CH_Y = 38, 370
ch = cyl("chimney", 4.2, 140, (CH_X, CH_Y, 70), m_brick, 48, r2=2.4)
for zz in (20, 70, 118, 136):
    r = 4.2 - (4.2 - 2.4) * zz / 140 + .2
    cyl("band", r, 2.0, (CH_X, CH_Y, zz), m_band, 48)
box("plant", (60, 30, 18), (CH_X + 10, CH_Y + 25, 9), m_rust)
box("plant2", (35, 20, 26), (CH_X - 25, CH_Y + 30, 13), m_brick)

# far city: low blocks with tin roofs between the avenue and the skyline (seen in the crane shot)
for gx in range(-12, 13):
    for gy in range(-2, 30):
        x = gx * 16 + random.uniform(-2, 2); y = gy * 14 + random.uniform(-2, 2)
        if abs(x) < 26 and y < L + 8: continue
        if (x + 40) ** 2 / 1.35 ** 2 + (y - 430) ** 2 < 78 ** 2: continue
        w, d, h = random.uniform(7, 12), random.uniform(7, 11), random.choice([3.4, 3.8, 6.6])
        b = box("blk", (w, d, h), (x, y, h / 2), random.choice(m_fac))
        box("bro", (w + .4, d + .4, .1), (x, y, h + .05), random.choice([m_tin, m_roofR, m_roofR, m_roofG, m_roofB, m_rust]))
        for _ in range(random.choice([0, 1, 2, 3])):
            tree(x + random.choice([-1, 1]) * (w / 2 + 2), y + random.uniform(-4, 4), random.choice([1, 1, 1, 0, 2]), random.uniform(.9, 1.3))

# ---------- sky and sun: late afternoon ----------
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
nt = w.node_tree; sky = nt.nodes.new("ShaderNodeTexSky"); sky.sky_type = "MULTIPLE_SCATTERING"
for k, v in (("sun_elevation", math.radians(38)), ("sun_rotation", math.radians(235)), ("altitude", 1300),
             ("air_density", 1.0), ("dust_density", 2.5), ("sun_intensity", .5)):
    try: setattr(sky, k, v)
    except Exception: pass
nt.links.new(sky.outputs["Color"], nt.nodes["Background"].inputs["Color"])
nt.nodes["Background"].inputs["Strength"].default_value = .22
bpy.ops.object.light_add(type="SUN")
sun = bpy.context.object; sun.data.energy = 4.0; sun.data.color = (1, .95, .86); sun.data.angle = math.radians(1.2)
sun.rotation_euler = (math.radians(90 - 38), 0, math.radians(235 - 180))

def palm(x, y, h=8):
    cyl("ptrunk", .2, h, (x, y, h / 2), m_bark, 10, r2=.14)
    for k in range(9):
        a = k * 2 * math.pi / 9
        box("frond", (3.2, .55, .04), (x + 1.4 * math.cos(a), y + 1.4 * math.sin(a), h - .3),
            m_palm, rot=(0, .45, a))
for s in (-1, 1):
    for y in range(11, L, 31):
        palm(s * (ROAD_HALF + 1.8), y + (9 if s < 0 else 0), random.uniform(7, 9))


def taxi(x, y, heading):
    e = bpy.data.objects.new("taxi", None); sc.collection.objects.link(e); e.location = (x, y, 0); e.rotation_euler.z = heading
    parts = [box("tb", (1.75, 4.5, .62), (0, 0, .62), m_taxi, bevel=.12),
             box("tc", (1.55, 2.3, .52), (0, -.25, 1.18), m_taxi, bevel=.1),
             box("tw", (1.57, 2.0, .36), (0, -.25, 1.2), m_cglass, bevel=.05)]
    for wx in (-.8, .8):
        for wy in (-1.4, 1.45):
            o = cyl("wh", .33, .22, (wx, wy, .33), m_tyre, 20); o.rotation_euler = (0, math.pi / 2, 0); parts.append(o)
    for p in parts: p.parent = e
    return e
TAXIS = []
for k, y in enumerate(range(8, L, 17)):
    s = 1 if k % 2 else -1
    t = taxi(s * (ROAD_HALF / 2 + random.uniform(-.4, .4)), y + random.uniform(-3, 3), 0 if s > 0 else math.pi)
    TAXIS.append((t, s))

# ---------- items face the camera ----------
bpy.ops.object.camera_add(); cam = bpy.context.object; sc.camera = cam
cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 24
for po in ITEM_OBJS:
    c = po.constraints.new("TRACK_TO"); c.target = cam; c.track_axis = "TRACK_Z"; c.up_axis = "UP_Y"
    lk = po.constraints.new("LIMIT_ROTATION"); lk.use_limit_x = True; lk.min_x = lk.max_x = math.pi / 2

# ---------- camera path (30 fps) ----------
tgt = bpy.data.objects.new("tgt", None); sc.collection.objects.link(tgt)
c = cam.constraints.new("TRACK_TO"); c.target = tgt; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
def first_shop_y(s, n):
    ys = sorted({round(o.location.y, 2) for o in ITEM_OBJS if (o.location.x > 0) == (s > 0)})
    return ys[n]
R0, R1, R2 = first_shop_y(1, 1), first_shop_y(1, 3), first_shop_y(-1, 4)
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
show(R0, 1, ["o_polos", "o_cardigans"]); show(R1, 1, ["o_samba", "o_nb9060"]); show(R2, -1, ["650_0", "529_0"])
def clear_y(y):            # keep the camera 4 m away from the lamp poles on the median
    k = round((y - 6) / 22); p = 6 + 22 * k
    return y if abs(y - p) >= 4 else p + (4 if y >= p else -4)
YM = clear_y((R1 + R2) / 2)
KEYS = [  # frame, camera position, look-at point, focal length
    (0,   (0.0, -14, 1.6),  (2, 300, 28), 32),     # hook: the avenue, chimney and slag heap at the end
    (75,  (1.6, R0 - 9, 1.6), (FRONT + ARC, R0, 1.3), 30),
    (130, (3.8, R0 - 3.2, 1.6), (FRONT + ARC + 1.0, R0 + .1, 1.15), 34),    # first window
    (185, (3.6, R1 - 2.4, 1.6), (FRONT + ARC + 1.0, R1 + .6, 1.0), 34),    # second window
    (215, (0.0, YM, 3.2), (-(FRONT + ARC), R2, 1.4), 32),                  # crosses above the traffic
    (245, (-3.8, R2 - 3.2, 1.6), (-(FRONT + ARC + 1.0), R2 + .1, 1.1), 34),  # left-side window
    (275, (-.8, clear_y(R2 + 3), 3.4), (0, R2 + 80, 8), 30),
    (335, (0.0, R2 - 18, 36), (4, 300, 14), 30),   # crane up: the whole city of shops, chimney, slag heap
    (375, (0.0, R2 - 24, 42), (4, 300, 16), 30),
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
for t, s in TAXIS:          # right lane drives away from camera, left lane towards it (about 30 km/h)
    y0 = t.location.y
    t.keyframe_insert("location", frame=0); t.location.y = y0 + s * 105; t.keyframe_insert("location", frame=375)
    for fc in getattr(t.animation_data.action, "fcurves", []):
        for kp in fc.keyframe_points: kp.interpolation = "LINEAR"

# taxis that would pass right under the lens while it crosses the avenue are left out
for f in range(0, 376, 5):
    sc.frame_set(f); cp = cam.matrix_world.translation
    for t, sd in TAXIS:
        if (t.matrix_world.translation - cp).length < 7.5 and cp.z < 12:
            for ch in [t] + list(t.children): ch.hide_render = True
sc.frame_set(0)

# ---------- render ----------
r = sc.render; r.resolution_x, r.resolution_y = 1080, 1920
r.resolution_percentage = int(os.environ.get("PCT", "100"))
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"; sc.view_settings.exposure = -.7
r.engine = "CYCLES"; cy = sc.cycles; cy.samples = SAMPLES; cy.use_denoising = True; cy.device = "CPU"
cy.max_bounces = 4; cy.diffuse_bounces = 2; cy.glossy_bounces = 2; cy.transmission_bounces = 2
cy.use_adaptive_sampling = True; cy.adaptive_threshold = .03
try: cy.use_light_tree = True
except AttributeError: pass
r.use_persistent_data = True
r.use_motion_blur = os.environ.get("MB", "0") == "1"
if "FRAMES" in os.environ:
    a, b = map(int, os.environ["FRAMES"].split("-"))
    sc.frame_start, sc.frame_end = a, b; sc.frame_step = int(os.environ.get("STEP", "1"))
    r.filepath = OUT; r.image_settings.file_format = "JPEG"; r.image_settings.quality = 92
    r.use_overwrite = False; r.use_placeholder = True     # resumable: frames already on disk are skipped
    bpy.ops.render.render(animation=True)
else:
    sc.frame_set(int(os.environ.get("FRAME", "0"))); r.filepath = OUT
    bpy.ops.render.render(write_still=True)
print("RENDER OK", OUT)
