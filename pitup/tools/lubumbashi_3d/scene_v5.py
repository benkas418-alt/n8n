# PitUp v4: one boutique front, three lit windows full of real PitUp articles (the same photos the app shows).
# The camera walks slowly along the glass, then stops on the Air Jordan; SHOT=phone shows the same articles
# in the app on a real 3D phone held in front of that window.
# usage: python scene_v4.py <out> [samples] ; env PCT, FRAME (still) or FRAMES=a-b (animation), SHOT=phone
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(f"{HERE}/helpers.py").read())
CUT = "/tmp/claude-0/s/190715635837/scratchpad/cut4"; DEPTH = "/tmp/claude-0/s/190715635837/scratchpad/depth4"

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.fps = 30
R = random.Random(4)

HGT = {"76_1b": .24, "30_0b": .2, "641_3b": .26, "147_0": .3, "30_0": .34, "76_1": .4, "641_3": .38, "528_0": .32, "529_0": .32, "384_0": .3,
       "382_0": .5, "640_2": .55, "177_3": 1.05, "179_0": .95, "650_0": 1.0, "127_3": .95, "311_0": .8}

def item(nm, x, y, zbase, yaw=0.):
    """A relief product facing the street (-x), photo the right way round, standing on zbase."""
    h = HGT[nm]; o = relief_item(nm, h, (x, y, zbase + h / 2 - .022), 1)
    o.rotation_euler = (0, 0, -math.pi / 2 + math.radians(yaw))   # front (-y of the mesh) to -x, photo not mirrored
    b = o.active_material.node_tree.nodes["Principled BSDF"]
    b.inputs["Sheen Weight"].default_value = 0.; b.inputs["Roughness"].default_value = .55
    nt = o.active_material.node_tree                              # a touch more colour: photos are a bit flat
    t = [n for n in nt.nodes if n.type == "TEX_IMAGE"][0]
    hs = nt.nodes.new("ShaderNodeHueSaturation"); hs.inputs["Saturation"].default_value = 1.12
    hs.inputs["Value"].default_value = 1.03
    nt.links.new(t.outputs["Color"], hs.inputs["Color"]); nt.links.new(hs.outputs["Color"], b.inputs["Base Color"])
    return o

def spot(target, power=70, size=28, frm=None):
    frm = Vector(frm) if frm else Vector(target) + Vector((-.9, 0, 1.9))
    l = _obj("spot", bpy.data.lights.new("spot", "SPOT"), frm)
    l.data.energy = power; l.data.spot_size = math.radians(size); l.data.spot_blend = .6
    l.data.color = (1, .9, .78); l.data.shadow_soft_size = .08
    l.rotation_euler = (Vector(target) - l.location).to_track_quat("-Z", "Y").to_euler(); return l

# ---------- materials ----------
m_floor = pbr("parquet", "herringbone_parquet", tile=1.6, bump=.25, tint="#d9b48a", bright=.95)
m_marble = pbr("marble", "marble_01", tile=1.2, bump=.1)
m_wall = pbr("wall", "beige_wall_001", tile=2.5, bump=.15, tint="#f3e6d6", bright=1.05)
m_side = pbr("pave", "concrete_pavement", tile=1.5, bump=.4)
m_facade = mat("facade", "#1f2a2e", rough=.45, coat=.3)
m_brass = mat("brass", "#c9a25a", rough=.25, metal=1.)
m_white = mat("white", "#f2efe9", rough=.5)
m_plinth = mat("plinthm", "#e9dfd0", rough=.38, coat=.15)
m_dark = mat("dark", "#141414", rough=.4)
m_bulb = mat("bulb", "#ffd9a0", emit="#ffd9a0", estr=float(os.environ.get("BULB", "26")))
m_cable = mat("cable", "#1a1a1a", rough=.6)
m_strip = mat("strip", "#fff1dc", emit="#ffe9cc", estr=4)
glass = bpy.data.materials.new("glass"); glass.use_nodes = True
gb = glass.node_tree.nodes["Principled BSDF"]
gb.inputs["Transmission Weight"].default_value = 1.; gb.inputs["Roughness"].default_value = .0
gb.inputs["IOR"].default_value = 1.06; gb.inputs["Base Color"].default_value = (.96, .98, .98, 1)

# ---------- the shop: windows along y at x = 0, street side at x < 0 ----------
BAYS = [1.0, 5.2, 9.4]; BW = 3.7          # bay centres, glass width
Y0, Y1 = -1.3, 11.7
box("sidewalk", (4.5, Y1 - Y0 + 8, .12), (-2.3, 5.2, -.06), m_side)
box("kerb", (.25, Y1 - Y0 + 8, .18), (-4.6, 5.2, -.03), m_white)
box("floor", (3.6, Y1 - Y0, .1), (1.8, 5.2, .25), m_floor)
box("back", (.1, Y1 - Y0, 3.2), (3.6, 5.2, 1.8), m_wall)
box("ceil", (3.6, Y1 - Y0, .08), (1.8, 5.2, 3.22), m_white)
box("plinthwall", (.15, Y1 - Y0, .3), (0, 5.2, .15), m_facade)
box("fascia", (.35, Y1 - Y0 + .4, 1.0), (-.05, 5.2, 3.75), m_facade)
box("brassline", (.02, Y1 - Y0 + .4, .03), (-.235, 5.2, 3.32), m_brass)
box("brassline2", (.02, Y1 - Y0 + .4, .03), (-.235, 5.2, 4.18), m_brass)
for k, yc in enumerate(BAYS):
    box("glass", (.012, BW, 2.9), (0, yc, 1.75), glass)
    box("frameB", (.08, BW, .06), (-.02, yc, .32), m_brass); box("frameT", (.08, BW, .06), (-.02, yc, 3.2), m_brass)
    box("strip", (.05, BW - .6, .02), (.5, yc, 3.17), m_strip)            # warm light strip in the ceiling
for yp in [BAYS[0] - BW / 2 - .25] + [(BAYS[i] + BAYS[i + 1]) / 2 for i in range(2)] + [BAYS[2] + BW / 2 + .25]:
    box("pier", (.4, .3, 3.4), (-.05, yp, 1.7), m_facade, bevel=.01)
    box("pierb", (.06, .32, .02), (-.31, yp, 3.0), m_brass)
for yy in (Y0 - .5, Y1 + .5):
    box("endwall", (.6, 1.0, 4.3), (-.05, yy, 2.15), m_facade)

# festive bulb string under the fascia, sagging bay by bay
bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=10, v_segments=8, radius=.045)
BULB = bpy.data.meshes.new("bulb"); bm.to_mesh(BULB); bm.free(); BULB.materials.append(m_bulb)
for yc in BAYS:
    ya, yb = yc - BW / 2 - .1, yc + BW / 2 + .1; pts = []
    for k in range(25):
        t = k / 24; y = ya + (yb - ya) * t; z = 3.02 - .3 * 4 * t * (1 - t); pts.append((-.32, y, z))
        if 0 < k < 24:
            o = bpy.data.objects.new("bulb", BULB); sc.collection.objects.link(o); o.location = (-.32, y, z - .055)
    curve("gwire", pts, .005, m_cable)

# ---------- displays: low marble plinths in front, a taller one behind, a brass rail at the back ----------
def plinth(x, y, h, r=.26):
    cyl("plinth", r, h, (x, y, .3 + h / 2), m_plinth, 48); return .3 + h
def rail(yc):
    curve("rail", [(2.75, yc - 1.65, 2.15), (2.75, yc + 1.65, 2.15)], .016, m_brass)
    for dy in (-1.65, 1.65):
        curve("railpost", [(2.75, yc + dy, 2.15), (2.75, yc + dy, 3.18)], .01, m_brass)
def hang(nm, yc_dy, yc):
    h = HGT[nm]; top = 2.08; o = item(nm, 2.75, yc + yc_dy, top - h, R.uniform(-6, 6))
    curve("hook", [(2.75, yc + yc_dy, top - .02), (2.75, yc + yc_dy, 2.16)], .006, m_brass)
    spot((2.75, yc + yc_dy, top - h / 2), 55, 26, (1.3, yc + yc_dy, 3.1)); return o

LAYOUT = [   # per bay: front low plinths (x .7), two taller plinths (x 1.6), the rail at the back (x 2.75)
    ([("147_0", -1.2, .22), ("382_0", 0., .42), ("384_0", 1.2, .3)], [("177_3", -.6, .5), ("641_3b", .65, .78)],
     ["650_0", "127_3", "311_0", "650_0"]),
    ([("641_3b", -1.2, .3), ("529_0", 0., .22), ("30_0b", 1.2, .42)], [("179_0", -.6, .5), ("382_0", .65, .72)],
     ["127_3", "311_0", "650_0", "127_3"]),
    ([("30_0b", -1.2, .3), ("76_1b", 0., .4), ("528_0", 1.2, .24)], [("179_0", -.65, .5), ("177_3", .6, .5)],
     ["311_0", "650_0", "127_3", "311_0"]),
]
HERO = None
for bi, (front, mid, rl) in enumerate(LAYOUT):
    yc = BAYS[bi]
    for nm, dy, ph_ in front:
        top = plinth(.72, yc + dy, ph_); o = item(nm, .72, yc + dy, top, R.uniform(-10, 10))
        spot((.72, yc + dy, top + HGT[nm] / 2), 70, 24, (-.15, yc + dy, 3.05))
        if bi == 2 and nm == "76_1b": HERO = o
    for nm, dy, ph_ in mid:
        top = plinth(1.6, yc + dy, ph_, .3); item(nm, 1.6, yc + dy, top, R.uniform(-6, 6))
        spot((1.6, yc + dy, top + HGT[nm] / 2), 85, 26, (.35, yc + dy, 3.1))
    rail(yc)
    for k, nm in enumerate(rl):
        hang(nm, -1.2 + k * .8, yc)
    for side in (-1, 1):                                    # a wall shelf with stock on each side of the rail
        pass
    a = _obj("fill", bpy.data.lights.new("fill", "AREA"), (1.4, yc, 3.1))
    a.data.energy = 180; a.data.size = 2.6; a.data.color = (1, .92, .82)
    a.rotation_euler = (0, 0, 0); a.visible_camera = False; a.visible_glossy = False; a.visible_transmission = False

# ---------- sky and street ambience: dusk ----------
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
N = w.node_tree.nodes; env = N.new("ShaderNodeTexEnvironment")
env.image = bpy.data.images.load(f"{PH}/hdri/belfast_sunset_puresky.exr")
w.node_tree.links.new(env.outputs["Color"], N["Background"].inputs["Color"])
N["Background"].inputs["Strength"].default_value = float(os.environ.get("SKY", ".35"))
street = _obj("street", bpy.data.lights.new("street", "AREA"), (-4.5, 5.2, 4.2))      # a street lamp across the road
street.data.energy = 300; street.data.size = 6; street.data.color = (1, .82, .6); street.visible_camera = False
street.rotation_euler = (Vector((0, 5.2, 1.0)) - street.location).to_track_quat("-Z", "Y").to_euler()

# ---------- camera: one slow walk along the glass, then a stop on the Air Jordan ----------
cam = _obj("cam", bpy.data.cameras.new("cam"), (0, 0, 0)); sc.camera = cam
cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = float(os.environ.get("FSTOP", "3.2"))
cam.data.sensor_width = 36
tgt = _obj("tgt", None, (0, 0, 0))
tc = cam.constraints.new("TRACK_TO"); tc.target = tgt; tc.track_axis = "TRACK_NEGATIVE_Z"; tc.up_axis = "UP_Y"
cam.data.dof.focus_object = tgt
HY = BAYS[2]
FE = int(os.environ.get("FEND", "252"))
KEYS = [  # frame, camera, target (the focus follows the target), lens
    (0,   (-2.7, -0.4, 1.5), (1.2, 1.0, 1.15), 30),
    (75,  (-2.6, 3.3, 1.48),  (1.2, 4.6, 1.12), 31),
    (150, (-2.5, 7.0, 1.45),  (1.2, 8.3, 1.08), 32),
    (205, (-2.0, 8.7, 1.32),  (.8, HY, .9), 35),
    (FE,  (-1.2, HY - .22, 1.08), (.72, HY + .02, .86), 42),
]
for f, p, t, lens in KEYS:
    cam.location = p; tgt.location = t; cam.data.lens = lens
    cam.keyframe_insert("location", frame=f); tgt.keyframe_insert("location", frame=f); cam.data.keyframe_insert("lens", frame=f)
sc.frame_start, sc.frame_end = 0, FE

# ---------- SHOT=phone: the same articles in the app, phone held in front of the Air Jordan window ----------
if os.environ.get("SHOT") == "phone":
    src = open(f"{HERE}/phone_build.py").read().replace('scratchpad/app"', 'scratchpad/app4"')
    exec(src)
    for o in list(cam.constraints): cam.constraints.remove(o)
    cam.animation_data_clear(); cam.data.animation_data_clear(); tgt.animation_data_clear()
    C0 = Vector((-1.25, HY - .9, 1.3)); LOOK = Vector((.8, HY + .2, 1.0))
    fwd = (LOOK - C0).normalized()
    cam.location = C0; cam.rotation_euler = fwd.to_track_quat("-Z", "Y").to_euler(); cam.data.lens = float(os.environ.get("PLENS", "50"))
    cam.data.dof.focus_object = ph; cam.data.dof.aperture_fstop = float(os.environ.get("PFSTOP", "2.4"))
    rgt = fwd.cross(Vector((0, 0, 1))).normalized()
    P0 = C0 + fwd * .44 + Vector((0, 0, -.01))
    face_yaw = math.atan2(fwd.x, -fwd.y) + math.pi
    def pk(f, dz, yaw_deg, roll_deg=0):
        ph.location = P0 + Vector((0, 0, dz)); ph.rotation_euler = (0, math.radians(roll_deg), face_yaw + math.radians(yaw_deg))
        ph.keyframe_insert("location", frame=f); ph.keyframe_insert("rotation_euler", frame=f)
    PF = int(os.environ.get("PFEND", "135"))
    pk(0, -.07, -30, 4); pk(22, -.004, -22, 2); pk(70, 0, -9, 0); pk(PF, .006, 8, -1)   # gentle entrance: never a blur
    cam.keyframe_insert("location", frame=0); cam.location = C0 + fwd * .06; cam.keyframe_insert("location", frame=PF)
    kl = _obj("pkey", bpy.data.lights.new("pkey", "AREA"), C0 + rgt * -.6 + Vector((0, 0, .5)))
    kl.data.energy = 18; kl.data.size = .5; kl.data.color = (1, .93, .85)
    kl.rotation_euler = (P0 - kl.location).to_track_quat("-Z", "Y").to_euler()
    sc.frame_start, sc.frame_end = 0, PF

exec(open(f"{HERE}/realism.py").read())
# ---------- render ----------
r = sc.render; r.resolution_x, r.resolution_y = 1080, 1920
r.resolution_percentage = int(os.environ.get("PCT", "100"))
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = os.environ.get("LOOK", "AgX - Punchy")
sc.view_settings.exposure = float(os.environ.get("EXPO", "0"))
r.engine = "CYCLES"; cy = sc.cycles; cy.samples = SAMPLES; cy.use_denoising = True; cy.device = "CPU"
cy.max_bounces = 6; cy.diffuse_bounces = 3; cy.glossy_bounces = 3; cy.transmission_bounces = 4
cy.transparent_max_bounces = 8; cy.sample_clamp_indirect = 8
cy.use_adaptive_sampling = True; cy.adaptive_threshold = .02
r.use_persistent_data = True
r.use_motion_blur = os.environ.get("MB", "1") == "1"; r.motion_blur_shutter = .3
if "FRAMES" in os.environ:
    a, b = map(int, os.environ["FRAMES"].split("-"))
    sc.frame_start, sc.frame_end = a, min(b, sc.frame_end)
    r.filepath = OUT; r.image_settings.file_format = "JPEG"; r.image_settings.quality = 93
    r.use_overwrite = False; r.use_placeholder = True
    bpy.ops.render.render(animation=True)
else:
    sc.frame_set(int(os.environ.get("FRAME", "0"))); r.filepath = OUT
    bpy.ops.render.render(write_still=True)
print("RENDER OK", OUT)
