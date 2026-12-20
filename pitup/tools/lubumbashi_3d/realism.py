# Realism layer (v5): scanned props from Poly Haven, real street reflections in the glass,
# smudged glass, pendant lamps, and a photographic finish in the compositor.
MOD = f"{PH}/models"
def ph_model(name, height, loc, yaw=0.):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=f"{MOD}/{name}/{name}.gltf")
    new = [o for o in bpy.data.objects if o not in before]
    root = bpy.data.objects.new(name + "_root", None); sc.collection.objects.link(root)
    for o in new:
        if o.parent is None: o.parent = root
    bpy.context.view_layer.update()
    pts = [o.matrix_world @ Vector(c) for o in new if o.type == "MESH" for c in o.bound_box]
    lo = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
    hi = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    s = height / (hi.z - lo.z)
    for o in new:
        if o.parent is root: o.location = (o.location - Vector(((lo.x + hi.x) / 2, (lo.y + hi.y) / 2, lo.z))) * 1 if False else o.location
    root.scale = (s, s, s)
    root.location = Vector(loc) - Vector(((lo.x + hi.x) / 2, (lo.y + hi.y) / 2, lo.z)) * s
    root.rotation_euler = (0, 0, math.radians(yaw))
    return root

if os.environ.get("REAL", "1") == "1":
    plants = ["calathea_orbifolia_01", "anthurium_botany_01", "calathea_orbifolia_01"]
    for bi, yc in enumerate(BAYS):
        ph_model(plants[bi], .95, (3.05, yc + 1.45, .3), R.uniform(0, 360))          # potted plant, back corner
        lamp = ph_model("modern_ceiling_lamp_01", .45, (1.35, yc, 2.72), 0)       # pendant over the plinths
        bl = _obj("pend", bpy.data.lights.new("pend", "POINT"), (1.35, yc, 2.78))
        bl.data.energy = 25; bl.data.shadow_soft_size = .05; bl.data.color = (1, .82, .6)
        curve("pcord", [(1.35, yc, 3.18), (1.35, yc, 3.17 - .0)], .004, m_cable)
    ph_model("ceramic_vase_02", .34, (2.95, BAYS[0] - 1.45, .3), 20)
    ph_model("brass_vase_01", .3, (2.95, BAYS[1] - 1.45, .3), 0)
    ph_model("ceramic_vase_04", .36, (2.95, BAYS[2] - 1.45, .3), 0)
    ph_model("Ottoman_01", .42, (2.2, BAYS[1] - 1.3, .3), 30)

    # glass: real IOR, faint smudges so it reads as glass, the night street reflected in it
    nt = bpy.data.materials["glass"].node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["IOR"].default_value = 1.5
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 6; nz.inputs["Detail"].default_value = 8
    mr = nt.nodes.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = .55; mr.inputs["From Max"].default_value = .8
    mr.inputs["To Min"].default_value = 0.; mr.inputs["To Max"].default_value = .06
    nt.links.new(nz.outputs["Fac"], mr.inputs["Value"]); nt.links.new(mr.outputs["Result"], b.inputs["Roughness"])
    env.image = bpy.data.images.load(f"{PH}/hdri/blaubeuren_night_2k.exr")
    N["Background"].inputs["Strength"].default_value = float(os.environ.get("SKY", ".45"))
    warm = w.node_tree.nodes.new("ShaderNodeMix"); warm.data_type = "RGBA"; warm.blend_type = "MULTIPLY"
    warm.inputs["Factor"].default_value = 1.; warm.inputs["B"].default_value = (1., .8, .62, 1)   # warm the night street
    w.node_tree.links.new(env.outputs["Color"], warm.inputs["A"]); w.node_tree.links.new(warm.outputs["Result"], N["Background"].inputs["Color"])

    # photographic finish: soft bloom on the bulbs, a touch of lens dispersion
    sc.use_nodes = True; ct = sc.compositing_node_group if hasattr(sc, "compositing_node_group") else None
    if ct is None:
        ct = bpy.data.node_groups.new("comp", "CompositorNodeTree"); sc.compositing_node_group = ct
        ct.interface.new_socket("Image", in_out="OUTPUT", socket_type="NodeSocketColor")
        rl = ct.nodes.new("CompositorNodeRLayers"); out = ct.nodes.new("NodeGroupOutput")
    else:
        rl = [n for n in ct.nodes if n.type == "R_LAYERS"][0]; out = [n for n in ct.nodes if n.type in ("GROUP_OUTPUT", "COMPOSITE")][0]
    gl = ct.nodes.new("CompositorNodeGlare")
    for k, v in (("Type", "Fog Glow"), ("Quality", "High")):
        if k in gl.inputs: gl.inputs[k].default_value = v
    for k, v in (("Threshold", 1.2), ("Strength", .35), ("Size", .5)):
        if k in gl.inputs: gl.inputs[k].default_value = v
    ld = ct.nodes.new("CompositorNodeLensdist")
    for k, v in (("Distortion", -.008), ("Dispersion", .012)):
        if k in ld.inputs: ld.inputs[k].default_value = v
    ct.links.new(rl.outputs["Image"], gl.inputs["Image"]); ct.links.new(gl.outputs["Image"], ld.inputs["Image"])
    ct.links.new(ld.outputs["Image"], out.inputs[0])
