"""D146: shared look for the sign-in mascot: anime two-tone materials and the football.

Imported by build_mpfb.py inside Blender.
"""

import math

import bmesh
import bpy


def srgb(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c)


def facets(nt, base, dark):
    """Black diagonal shards over the kit colour, like a modern printed jersey."""
    tc = nt.nodes.new("ShaderNodeTexCoord")
    waves = []
    for angle, scale, phase in ((35, 2.4, 0.0), (-50, 1.9, 1.7), (80, 1.4, 0.6)):
        mp = nt.nodes.new("ShaderNodeMapping")
        mp.inputs["Rotation"].default_value = (math.radians(20), math.radians(10), math.radians(angle))
        nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
        w = nt.nodes.new("ShaderNodeTexWave")
        w.wave_type = "BANDS"
        w.bands_direction = "X"
        w.wave_profile = "SAW"
        w.inputs["Scale"].default_value = scale
        w.inputs["Phase Offset"].default_value = phase
        nt.links.new(mp.outputs["Vector"], w.inputs["Vector"])
        waves.append(w)
    m1 = nt.nodes.new("ShaderNodeMath")
    m1.operation = "MULTIPLY"
    nt.links.new(waves[0].outputs["Fac"], m1.inputs[0])
    nt.links.new(waves[1].outputs["Fac"], m1.inputs[1])
    m2 = nt.nodes.new("ShaderNodeMath")
    m2.operation = "MAXIMUM"
    nt.links.new(m1.outputs[0], m2.inputs[0])
    m3 = nt.nodes.new("ShaderNodeMath")
    m3.operation = "MULTIPLY"
    m3.inputs[1].default_value = 0.55
    nt.links.new(waves[2].outputs["Fac"], m3.inputs[0])
    nt.links.new(m3.outputs[0], m2.inputs[1])
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.interpolation = "CONSTANT"
    ramp.color_ramp.elements[0].position = 0.0
    ramp.color_ramp.elements[0].color = (*base, 1)
    ramp.color_ramp.elements[1].position = 0.5
    ramp.color_ramp.elements[1].color = (*dark, 1)
    nt.links.new(m2.outputs[0], ramp.inputs["Fac"])
    return ramp.outputs["Color"]


def toon(name, hexcol, fill=0.45, gloss=0.0, size=0.6, dark=None):
    """Two-tone anime material: a hard light/shadow step plus a flat fill, optional sheen."""
    rgb = srgb(hexcol)
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    t = nt.nodes.new("ShaderNodeBsdfToon")
    t.component = "DIFFUSE"
    t.inputs["Size"].default_value = size
    t.inputs["Smooth"].default_value = 0.03
    t.inputs["Color"].default_value = (*rgb, 1)
    e = nt.nodes.new("ShaderNodeEmission")
    e.inputs["Color"].default_value = (*rgb, 1)
    e.inputs["Strength"].default_value = fill
    if dark:
        col = facets(nt, rgb, srgb(dark))
        nt.links.new(col, t.inputs["Color"])
        nt.links.new(col, e.inputs["Color"])
    add = nt.nodes.new("ShaderNodeAddShader")
    nt.links.new(t.outputs[0], add.inputs[0])
    nt.links.new(e.outputs[0], add.inputs[1])
    last = add
    if gloss:
        g = nt.nodes.new("ShaderNodeBsdfToon")
        g.component = "GLOSSY"
        g.inputs["Size"].default_value = 0.1
        g.inputs["Smooth"].default_value = 0.02
        g.inputs["Color"].default_value = (gloss, gloss, gloss, 1)
        add2 = nt.nodes.new("ShaderNodeAddShader")
        nt.links.new(add.outputs[0], add2.inputs[0])
        nt.links.new(g.outputs[0], add2.inputs[1])
        last = add2
    nt.links.new(last.outputs[0], out.inputs[0])
    return m


def ball_mesh(link, white, black):
    """A real football: 12 black pentagons and 20 white hexagons, rounded."""
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=1, radius=1.0)
    bmesh.ops.bevel(bm, geom=list(bm.verts), offset=0.333, offset_type="OFFSET", affect="VERTICES", segments=1)
    me = bpy.data.meshes.new("ball")
    bm.to_mesh(me)
    bm.free()
    obj = link(bpy.data.objects.new("ball", me))
    me.materials.append(white)
    me.materials.append(black)
    for p in me.polygons:
        p.material_index = 1 if len(p.vertices) == 5 else 0
        p.use_smooth = True
    sub = obj.modifiers.new("sub", "SUBSURF")
    sub.levels = sub.render_levels = 2
    cast = obj.modifiers.new("round", "CAST")
    cast.factor = 1.0
    obj.scale = (0.11, 0.11, 0.11)
    return obj
