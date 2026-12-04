# The PitUp figurine (4 Dec.): a young man drawn after the founder's reference (afro, cream polo, black baggy jeans),
# built as a vinyl toy: rigid parts on pivots, so the walk reads like a collectible figure that comes alive.
# 1 unit = 10 cm, the figure is about 1.05 high (the phone is 1.47). It faces -Y; its origin is between the feet.
import bpy, math
from mathutils import Vector

def srgb(r, g, b):
    f = lambda c: (c / 255) / 12.92 if c / 255 <= .04045 else ((c / 255 + .055) / 1.055) ** 2.4
    return (f(r), f(g), f(b))

def build(sc, mat):
    POLO = mat("polo", srgb(238, 226, 200), rough=.82)   # a touch warmer than the image so the cream survives the render          # the cream of the founder's image, measured
    POLO.node_tree.nodes["Principled BSDF"].inputs["Sheen Weight"].default_value = .15
    POLO_D = mat("polo_btn", srgb(214, 204, 184), rough=.4)
    JEAN = mat("jean", srgb(13, 13, 16), rough=.8)              # black baggy jeans
    JEAN.node_tree.nodes["Principled BSDF"].inputs["Sheen Weight"].default_value = .06
    SKIN = mat("skin", srgb(92, 58, 38), rough=.42, coat=.25)    # vinyl toy finish
    HAIR = mat("hair", srgb(16, 12, 10), rough=.95)
    SHOE = mat("shoe", srgb(238, 236, 230), rough=.5)
    SOLE = mat("sole", srgb(205, 200, 190), rough=.7)
    EYE = mat("eye", (0.002, 0.002, 0.002), rough=.08, coat=1)

    def empty(name, parent=None, loc=(0, 0, 0)):
        o = bpy.data.objects.new(name, None); sc.collection.objects.link(o); o.parent = parent; o.location = loc; return o

    def prim(kind, name, parent, loc, scale, m, rot=(0, 0, 0), sub=2, bw=0, **kw):
        if kind == "sphere": bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=1)
        elif kind == "ico": bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=5, radius=1)
        elif kind == "cyl": bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=1, depth=1)
        elif kind == "cone": bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=kw["r1"], radius2=kw["r2"], depth=1)
        elif kind == "cube": bpy.ops.mesh.primitive_cube_add(size=1)
        elif kind == "torus": bpy.ops.mesh.primitive_torus_add(major_radius=1, minor_radius=kw["minor"], major_segments=40, minor_segments=12)
        o = bpy.context.object; o.name = name; o.scale = scale; o.rotation_euler = rot
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
        o.parent = parent; o.location = loc
        if bw:   # squared-off part with soft edges ("tout carré")
            bv = o.modifiers.new("bv", 'BEVEL'); bv.width = bw; bv.segments = 6; bv.limit_method = 'NONE'
        elif sub and kind in ("cube", "cyl", "cone"):
            if kind != "cube":
                bv = o.modifiers.new("bv", 'BEVEL'); bv.width = .012; bv.segments = 2
            s = o.modifiers.new("s", 'SUBSURF'); s.levels = s.render_levels = sub
        for p in o.data.polygons: p.use_smooth = True
        o.data.materials.append(m); return o

    root = empty("fig")
    hips = empty("hips", root, (0, 0, .47))
    prim("cube", "pelvis", hips, (0, 0, -.01), (.3, .18, .12), JEAN, bw=.04)
    legs = {}
    for side, x in (("L", -.08), ("R", .08)):
        th = empty("thigh" + side, hips, (x, 0, 0))
        prim("cone", "thighm" + side, th, (0, 0, -.105), (1, 1, .23), JEAN, r1=.088, r2=.094)
        kn = empty("knee" + side, th, (0, 0, -.21))
        prim("sphere", "kneem" + side, kn, (0, 0, 0), (.09, .09, .07), JEAN)
        prim("cone", "shinm" + side, kn, (0, 0, -.1), (1, 1, .2), JEAN, r1=.1, r2=.09)
        for k, z in enumerate((-.165, -.188)):   # the jeans stack on the sneakers: two soft folds
            prim("torus", f"fold{side}{k}", kn, (0, 0, z), (.094, .094, .094), JEAN, minor=.15)
        an = empty("ankle" + side, kn, (0, 0, -.2))
        prim("cube", "shoe" + side, an, (0, -.03, -.022), (.112, .205, .075), SHOE)
        prim("cube", "sole" + side, an, (0, -.03, -.052), (.118, .212, .022), SOLE, sub=1)
        legs[side] = (th, kn, an)
    chest = empty("chest", hips, (0, 0, .03))
    prim("cube", "torso", chest, (0, 0, .14), (.3, .19, .33), POLO, bw=.075)
    prim("torus", "collar", chest, (0, -.004, .305), (.05, .048, .05), POLO, minor=.22)
    prim("cube", "placket", chest, (0, -.096, .245), (.036, .01, .085), POLO, bw=.004)
    for k, z in enumerate((.27, .225)):
        prim("sphere", f"btn{k}", chest, (0, -.102, z), (.008, .004, .008), POLO_D)
    prim("cyl", "neck", chest, (0, 0, .315), (.046, .046, .05), SKIN, sub=1)
    arms = {}
    for side, x in (("L", -.175), ("R", .175)):
        sh = empty("shoulder" + side, chest, (x, 0, .25))
        prim("cone", "sleeve" + side, sh, (0, 0, -.045), (1, 1, .12), POLO, r1=.064, r2=.054, rot=(0, 0, 0))
        prim("cyl", "uarm" + side, sh, (0, 0, -.12), (.034, .034, .12), SKIN, sub=1)
        el = empty("elbow" + side, sh, (0, 0, -.175))
        prim("sphere", "elb" + side, el, (0, 0, 0), (.033, .033, .033), SKIN)
        prim("cyl", "farm" + side, el, (0, 0, -.07), (.031, .031, .14), SKIN, sub=1)
        prim("sphere", "hand" + side, el, (0, 0, -.155), (.038, .032, .044), SKIN)
        arms[side] = (sh, el)
    head = empty("head", chest, (0, 0, .325))
    prim("sphere", "skull", head, (0, 0, .105), (.11, .104, .116), SKIN)
    for x in (-.108, .108):
        prim("sphere", "ear", head, (x, .005, .1), (.02, .013, .028), SKIN)
    for x in (-.036, .036):
        prim("sphere", "eye", head, (x, -.097, .113), (.014, .008, .017), EYE)
    prim("sphere", "nose", head, (0, -.106, .085), (.015, .012, .013), SKIN)
    sm = prim("torus", "smile", head, (0, -.1, .06), (.026, .026, .026), EYE, rot=(math.radians(90), 0, 0), minor=.13)
    bm_ = sm.modifiers.new("half", 'BOOLEAN')   # keep only the lower half of the ring: a smile
    cut = prim("cube", "smile_cut", head, (0, -.1, .075), (.08, .08, .03), EYE, sub=0); cut.hide_render = True; cut.hide_viewport = True
    bm_.object = cut; bm_.operation = 'DIFFERENCE'
    for x, r in ((-.038, 8), (.038, -8)):
        prim("cube", "brow", head, (x, -.099, .148), (.03, .008, .008), HAIR, rot=(0, math.radians(r), 0), bw=.003)
    # the afro: a big round crown sitting high and behind, so the face stays open; displaced for the curls
    afro = prim("ico", "afro", head, (0, .05, .215), (.175, .162, .155), HAIR)
    tx = bpy.data.textures.new("curls", 'CLOUDS'); tx.noise_scale = .045; tx.noise_depth = 2
    d = afro.modifiers.new("d", 'DISPLACE'); d.texture = tx; d.strength = .028; d.mid_level = .5; d.texture_coords = 'GLOBAL'
    return dict(root=root, hips=hips, chest=chest, head=head, legs=legs, arms=arms)


def rad(*a): return [math.radians(v) for v in a]


def animate(F, f0, f1, path, face_cam_from, turn_end, pose_at, end, fps=30, cycle=26):
    """F: the rig from build(). Walk from path[0] to path[1] (x,y on the ground) between frames f0 and f1,
    then turn to face the camera (heading 0 = facing -Y) until turn_end, settle into the pose at pose_at, hold to end."""
    root, hips, chest, head = F["root"], F["hips"], F["chest"], F["head"]
    (thL, knL, anL), (thR, knR, anR) = F["legs"]["L"], F["legs"]["R"]
    (shL, elL), (shR, elR) = F["arms"]["L"], F["arms"]["R"]
    p0, p1 = Vector((*path[0], 0)), Vector((*path[1], 0)); dvec = p1 - p0
    walk_head = math.atan2(dvec.x, -dvec.y)   # rotation about Z that turns -Y toward the walk direction
    def K(o, f, loc=None, rot=None):
        if loc is not None: o.location = loc; o.keyframe_insert("location", frame=f)
        if rot is not None: o.rotation_euler = rot; o.keyframe_insert("rotation_euler", frame=f)
    smooth = lambda u: u * u * (3 - 2 * u)
    n = f1 - f0
    # walk amplitude: up fast, down over the last 10 frames; the distance follows the amplitude so the feet do not skate
    amp = [min(1, (i + 4) / 8) * min(1, (n - i) / 10) for i in range(n + 1)]
    cum = [0]
    for i in range(1, n + 1): cum.append(cum[-1] + (amp[i] + amp[i - 1]) / 2)
    for i in range(n + 1):
        f = f0 + i; a = amp[i]; p = 2 * math.pi * i / cycle
        K(root, f, loc=p0 + dvec * (cum[i] / cum[-1]), rot=(0, 0, walk_head))
        K(hips, f, loc=(0, 0, .47 + .012 * a * math.cos(2 * p)), rot=rad(0, 2.5 * a * math.sin(p), 4 * a * math.sin(p)))
        K(chest, f, rot=rad(-3 * a, 0, -7 * a * math.sin(p)))
        K(head, f, rot=rad(3 * a, 0, 4 * a * math.sin(p)))
        for th, kn, an, ph in ((thL, knL, anL, p), (thR, knR, anR, p + math.pi)):
            t = -24 * a * math.sin(ph); k = a * (6 + 48 * max(0, math.cos(ph)) ** 2)
            K(th, f, rot=rad(t, 0, 0)); K(kn, f, rot=rad(k, 0, 0)); K(an, f, rot=rad(-(t + k) * .85, 0, 0))
        for sh, el, ph, sgn in ((shL, elL, p, 1), (shR, elR, p, -1)):
            K(sh, f, rot=rad(20 * a * sgn * math.sin(ph), sgn * 5, 0)); K(el, f, rot=rad(-14 - 12 * a * max(0, -sgn * math.sin(ph)), 0, 0))
    # turn to face the camera: the head leads, the body follows
    tgt = face_cam_from
    K(head, f1 + 2, rot=rad(0, 0, 0)); K(head, f1 + 8, rot=rad(4, 0, -(math.degrees(walk_head) - tgt) * .6))
    for o in (thL, knL, anL, thR, knR, anR):
        K(o, f1, rot=(0, 0, 0))
    K(root, f1 + 3, rot=(0, 0, walk_head)); K(root, turn_end, rot=rad(0, 0, tgt))
    # a small step in place while turning: the right leg lifts once
    m = (f1 + turn_end) // 2
    K(thR, m, rot=rad(-14, 0, 0)); K(knR, m, rot=rad(28, 0, 0)); K(anR, m, rot=rad(-14, 0, 0))
    for o in (thR, knR, anR): K(o, turn_end, rot=(0, 0, 0))
    K(head, turn_end, rot=rad(0, 0, 0))
    # the pose, after the founder: he settles next to the phone and looks at the camera.
    # his left hand (toward the phone, -X) reaches out and rests on the phone's edge; the right hand goes into the front pocket
    for o, r0 in ((shL, (0, 5, 0)), (shR, (0, -5, 0)), (elL, (-14, 0, 0)), (elR, (-14, 0, 0)), (hips, (0, 0, 0)), (chest, (0, 0, 0))):
        K(o, turn_end, rot=rad(*r0))
    K(hips, turn_end, loc=(0, 0, .47))
    K(shL, pose_at, rot=rad(-6, 30, 0)); K(elL, pose_at, rot=rad(-22, 0, 0))
    K(shR, pose_at, rot=rad(-8, 4, 0)); K(elR, pose_at, rot=rad(-44, 0, -15))
    K(hips, pose_at, loc=(.008, 0, .462), rot=rad(0, -3, 0)); K(chest, pose_at, rot=rad(0, 4, 4))
    K(thL, pose_at, rot=rad(-6, 0, -4)); K(knL, pose_at, rot=rad(10, 0, 0)); K(anL, pose_at, rot=rad(-4, 0, 4))
    K(head, pose_at, rot=rad(-2, -8, -6))
    nod = pose_at + 14
    K(head, nod, rot=rad(6, -8, -6)); K(head, nod + 8, rot=rad(-1, -8, -6)); K(head, end, rot=rad(-1, -9, -7))
    K(chest, end, rot=rad(0, 4, 4)); K(hips, end, loc=(.008, 0, .462), rot=rad(0, -3, 0))
