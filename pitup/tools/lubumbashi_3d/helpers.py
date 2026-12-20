import bpy, bmesh, math, sys, os, random
from mathutils import Vector, Matrix

OUT = sys.argv[1]
SAMPLES = int(sys.argv[2]) if len(sys.argv) > 2 else 32
CUT = "/tmp/claude-0/s/190715635837/scratchpad/cat/cut"
PH = os.environ.get("PH", "/tmp/claude-0/s/190715635837/scratchpad/ph")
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
DEPTH = "/tmp/claude-0/s/190715635837/scratchpad/depth"
def relief_item(nm, height, loc, s, N=220):
    """Photo of a product rebuilt as a closed relief (identity-film method): only the pixels inside the cut-out
    become geometry, the front follows the estimated depth, a thinner back closes it. No flat card, no smeared edge."""
    import numpy as np
    path = f"{CUT}/{nm}.png"
    if path not in IMGS: IMGS[path] = bpy.data.images.load(path)
    im = IMGS[path]; W, H = im.size
    px = np.array(im.pixels[:], dtype=np.float32).reshape(H, W, 4)
    di = bpy.data.images.load(DEPTH + f"/d_{nm}.png"); di.colorspace_settings.name = "Non-Color"
    dp = np.array(di.pixels[:], dtype=np.float32).reshape(H, W, 4)[:, :, 0]; bpy.data.images.remove(di)
    sz = height / H
    nx, nz = (N, max(2, round(N * H / W))) if W >= H else (max(2, round(N * W / H)), N)
    xs, zs = np.linspace(0, W - 1, nx), np.linspace(0, H - 1, nz)
    ix, iz = xs.round().astype(int), zs.round().astype(int)
    al = px[np.ix_(iz, ix)][:, :, 3]; g = dp[np.ix_(iz, ix)]
    inside = al > .5
    amp_f = min(.2, .16 * height); amp_b = amp_f * .35
    me = bpy.data.meshes.new("item"); bm = bmesh.new(); uv = bm.loops.layers.uv.new()
    for side, amp in ((-1, amp_f), (1, amp_b)):
        vid = {}
        for j in range(nz):
            for i in range(nx):
                if inside[max(j-1, 0):j+2, max(i-1, 0):i+2].any():
                    vid[j, i] = bm.verts.new(((xs[i] - W/2) * sz, side * float(g[j, i]) * amp, (zs[j] - H/2) * sz))
        for j in range(nz - 1):
            for i in range(nx - 1):
                if inside[j, i] or inside[j+1, i] or inside[j, i+1] or inside[j+1, i+1]:   # one cell wider; the photo's alpha cuts the exact edge
                    q = [vid[j, i], vid[j, i+1], vid[j+1, i+1], vid[j+1, i]]
                    f = bm.faces.new(q if side > 0 else q[::-1])
                    for l in f.loops: l[uv].uv = (l.vert.co.x / (W * sz) + .5, l.vert.co.z / (H * sz) + .5)
    bmesh.ops.remove_doubles(bm, verts=[v for v in bm.verts if abs(v.co.y) < 1e-4], dist=1e-4)
    bm.to_mesh(me); bm.free()
    for p_ in me.polygons: p_.use_smooth = True
    o = _obj("item", me, loc, (0, 0, math.pi / 2 if s > 0 else -math.pi / 2))
    o.rotation_euler.z += s * math.radians(-38)          # turned toward a viewer walking up the street
    m = bpy.data.materials.new("p"); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    t = nt.nodes.new("ShaderNodeTexImage"); t.image = im; t.interpolation = "Cubic"; t.extension = "EXTEND"
    nt.links.new(t.outputs["Color"], b.inputs["Base Color"]); nt.links.new(t.outputs["Alpha"], b.inputs["Alpha"])
    b.inputs["Roughness"].default_value = .8; b.inputs["Sheen Weight"].default_value = .3
    o.data.materials.append(m); o["nm"] = nm; return o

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

