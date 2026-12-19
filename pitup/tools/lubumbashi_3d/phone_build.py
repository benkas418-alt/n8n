APP = "/tmp/claude-0/s/190715635837/scratchpad/app"
def _srgb3(h): return srgb(h)[:3]
def pmat(name, col, metal=0., rough=.4, coat=0.):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Metallic"].default_value = metal
    b.inputs["Roughness"].default_value = rough; b.inputs["Coat Weight"].default_value = coat; return m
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
    for p_ in me.polygons: p_.use_smooth = True
    return ob
def face(name, w, h, r):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    f = bm.faces.new([bm.verts.new((x, 0, z)) for x, z in rrect_pts(w, h, r)])
    uv = bm.loops.layers.uv.new()
    for l in f.loops: l[uv].uv = (l.vert.co.x / w + .5, l.vert.co.z / h + .5)
    if f.normal.y > 0: bmesh.ops.reverse_faces(bm, faces=[f])
    bm.to_mesh(me); bm.free(); ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob); return ob
PW, PH_, PD, PR = .716, 1.47, .083, .11          # identity-film phone, built x10 then scaled to a real phone
ph = bpy.data.objects.new("phone", None); sc.collection.objects.link(ph)
body = slab("body", PW, PH_, PD, PR, bevel=.012); body.parent = ph
body.data.materials.append(pmat("titanium", (.55, .58, .62), metal=1, rough=.25))
back = slab("back", PW - .018, PH_ - .018, .01, PR - .009, bevel=.003); back.parent = ph; back.location.y = PD/2 + .002
back.data.materials.append(pmat("backm", _srgb3("#1f88c9"), rough=.32, coat=.8))
for k, side in ((0, 1), (1, 1), (2, -1)):
    b_ = slab(f"btn{k}", .012, .11 if k < 2 else .17, .03, .006); b_.parent = ph
    b_.location = (side * (PW/2 + .003), 0, .28 - .16 * k); b_.data.materials.append(body.data.materials[0])
glass = slab("glass", PW - .012, PH_ - .012, .006, PR - .006); glass.parent = ph; glass.location.y = -PD/2 - .001
glass.data.materials.append(pmat("black", (.003, .003, .004), rough=.05, coat=1))
SW, SH = PW - .06, PH_ - .06
scr = face("scr", SW, SH, PR - .03); scr.parent = ph; scr.location.y = -PD/2 - .0046
sm_ = bpy.data.materials.new("screen"); sm_.use_nodes = True; nn = sm_.node_tree.nodes; bb = nn["Principled BSDF"]
ti = nn.new("ShaderNodeTexImage"); ti.image = bpy.data.images.load(f"{APP}/scr/001.jpg"); ti.extension = 'CLIP'; ti.interpolation = 'Cubic'
ti.image.source = 'SEQUENCE'; u = ti.image_user; u.frame_duration = 150; u.frame_start = 0; u.frame_offset = 1; u.use_auto_refresh = True
sm_.node_tree.links.new(ti.outputs["Color"], bb.inputs["Base Color"]); sm_.node_tree.links.new(ti.outputs["Color"], bb.inputs["Emission Color"])
bb.inputs["Emission Strength"].default_value = float(os.environ.get("SCRE", ".5")); bb.inputs["Roughness"].default_value = .12; bb.inputs["Coat Weight"].default_value = .6
scr.data.materials.append(sm_)
isl = slab("island", .2, .058, .004, .029); isl.parent = ph; isl.location = (0, -PD/2 - .0062, SH/2 - .075)
isl.data.materials.append(pmat("isl", (0, 0, 0), rough=.15, coat=1))
ph.scale = (.1, .1, .1)
