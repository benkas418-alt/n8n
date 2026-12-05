# A real shop product in relief, turning slowly on a transparent background, for the collage posters (5 Dec.).
# The founder's reference (MhdLabss) puts 3D objects inside 2D poster layouts; the HTML page adds paper, type and shadow.
# usage: blender -b -noaudio --python b3d_relief_turn.py -- <depth dir> <name> <out prefix> <frames N> [size front back yaw0 yaw1 px spp]
import bpy, bmesh, math, sys
import numpy as np

a = sys.argv[sys.argv.index("--") + 1:]
DEP, NAME, OUT, N = a[0], a[1], a[2], int(a[3])
SIZE, FA, BA = (float(x) for x in (a[4:7] if len(a) > 6 else (1, .12, .08)))
Y0, Y1 = (float(x) for x in (a[7:9] if len(a) > 8 else (-28, 28)))
PX = int(a[9]) if len(a) > 9 else 900
SPP = int(a[10]) if len(a) > 10 else 24

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = SPP; sc.cycles.use_denoising = True
sc.render.resolution_x = sc.render.resolution_y = PX; sc.render.film_transparent = True
sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'
sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'Medium Contrast'   # keep the photo's own colours

w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (.9, .88, .84, 1); w.node_tree.nodes["Background"].inputs[1].default_value = .25

def relief(name, size, fa, ba, N=360):
    """same closed relief as b3d_produit.py: front and back surfaces meet at the silhouette"""
    img = bpy.data.images.load(f"{DEP}/{name}_h.png"); W, H = img.size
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
    t = n.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(f"{DEP}/{name}.png"); t.extension = 'CLIP'
    m.node_tree.links.new(t.outputs["Color"], b.inputs["Base Color"]); m.node_tree.links.new(t.outputs["Alpha"], b.inputs["Alpha"])
    b.inputs["Roughness"].default_value = .4; b.inputs["Coat Weight"].default_value = .15
    ob.data.materials.append(m); return ob

ob = relief(NAME, SIZE, FA, BA)
def area(loc, rot, size, power, col):
    l = bpy.data.lights.new("l", 'AREA'); l.size = size; l.energy = power; l.color = col
    o = bpy.data.objects.new("l", l); o.location = loc; o.rotation_euler = [math.radians(x) for x in rot]; sc.collection.objects.link(o)
area((-2, -2.4, 1.8), (60, 0, -40), 2.2, 120, (1, .95, .88))   # warm key, like a window
area((2.2, 1.4, 1.0), (-70, 0, 125), 1.2, 110, (.85, .9, 1))   # cool rim for the edge
c = bpy.data.cameras.new("c"); c.lens = 85; co = bpy.data.objects.new("c", c); sc.collection.objects.link(co); sc.camera = co
co.location = (0, -3.4 * SIZE, .15 * SIZE); co.rotation_euler = (math.radians(88), 0, 0)

for f in range(N):   # an eased sway, one frame per output picture
    u = f / max(N - 1, 1); e = .5 - .5 * math.cos(math.pi * u)
    ob.rotation_euler = (math.radians(-6 + 4 * e), 0, math.radians(Y0 + (Y1 - Y0) * e))
    sc.frame_set(1); sc.render.filepath = f"{OUT}_{f:03d}.png"; bpy.ops.render.render(write_still=True)
