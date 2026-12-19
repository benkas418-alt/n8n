"""D148: the mascot's motion, run inside build_mpfb.py (same globals: RIG, B, BALL, LOCS, scene...).

Built from the owner's reference videos of real juggling: the ball stays low (shin to waist),
touches come about twice a second, the knee barely rises, the standing leg hops, the arms stay
loose, the head follows the ball and the ball carries backspin. Ball flights use real gravity
between touches, so heights and timings match. Clips:
  idle    48 frames  R foot, L foot, R foot (higher), R knee, back to R foot (loop)
  drop    48 frames  starts like idle frame 40; the ball comes off the outside of the foot,
                     bounces away; hands on the head
  recover 40 frames  left sole on the ball, roll it back, toe lift, two touches, joins idle 0
  win     48 frames  starts like idle frame 0; pops the ball high, bicycle kick, lands
"""

G = 9.81
FPS = 24

# Mixamo axes (probed): thigh +X = forward, knee -X = bend, foot -X = toes down,
# thigh +Z on the right leg (−Z on the left) = toward the other leg, head/spine +X = forward,
# right arm +Z / left arm −Z = down toward the body, Hips local +Y = up.


def pose(bone, x=0.0, y=0.0, z=0.0, frame=None):
    pb = B(bone)
    pb.rotation_euler = (math.radians(x), math.radians(y), math.radians(z))
    if frame is not None:
        pb.keyframe_insert("rotation_euler", frame=frame)


def hips(dz=0.0, dy=0.0, x=0.0, frame=None, sway=0.0):
    pb = B("Hips")
    pb.location = (0.0, dz, dy)
    pb.rotation_euler = (math.radians(x), 0.0, math.radians(sway))
    if frame is not None:
        pb.keyframe_insert("location", frame=frame)
        pb.keyframe_insert("rotation_euler", frame=frame)


SIDE = {"r": "Right", "l": "Left"}
IN = {"r": 1, "l": -1}  # sign of "toward the other leg" on Z


def leg(t, thigh, shin, foot, frame=None, inward=4.0, twist=0.0):
    s = SIDE[t]
    pose(s + "UpLeg", thigh, twist * IN[t], inward * IN[t], frame)
    pose(s + "Leg", shin, 0, 0, frame)
    pose(s + "Foot", foot, 0, 0, frame)


STAND = (3, -6, 3)
SUPPORT = (7, -16, 9)
WIND = (16, -44, 2)
TOUCH = (30, -36, -6)
FOLLOW = (22, -20, -12)
KNEE_WIND = (48, -80, -6)
KNEE = (84, -98, -10)
KNEE_DOWN = (58, -78, -8)


def arms(frame, r=24, l=24, fr=16, fl=16, x=0.0):
    pose("RightArm", x, 0, r, frame)
    pose("LeftArm", x, 0, -l, frame)
    pose("RightForeArm", fr, 0, 0, frame)
    pose("LeftForeArm", fl, 0, 0, frame)


def torso(frame, head=24, turn=0.0, spine=7, tilt=0.0):
    pose("Spine", spine, 0, tilt, frame)
    pose("Spine1", 2, 0, 0, frame)
    pose("Neck", 5, turn * 0.4, 0, frame)
    pose("Head", head, turn * 0.6, 0, frame)


def neutral():
    for pb in RIG.pose.bones:
        pb.rotation_euler = (0, 0, 0)
        pb.location = (0, 0, 0)
    leg("r", *STAND)
    leg("l", *STAND)
    arms(None)
    torso(None)


def world(bone, at=0.5):
    bpy.context.view_layer.update()
    pb = B(bone)
    return (RIG.matrix_world @ pb.head).lerp(RIG.matrix_world @ pb.tail, at)


def instep(t):
    return world(SIDE[t] + "Foot", 0.55) + Vector((0, 0, 0.045))


def thigh_top(t):
    return world(SIDE[t] + "UpLeg", 0.82) + Vector((0, -0.02, 0.075))


def contact(kind, t):
    """Ball centre at a touch, from the touch pose itself."""
    neutral()
    other = "l" if t == "r" else "r"
    leg(other, *SUPPORT)
    if kind == "foot":
        leg(t, *TOUCH)
        return instep(t) + Vector((0, -0.01, BALL_R))
    leg(t, *KNEE)
    return thigh_top(t) + Vector((0, 0, BALL_R))


def key_ball(frame, co):
    BALL.location = co
    BALL.keyframe_insert("location", frame=frame)


def ballistic(f0, f1, a, b):
    """Gravity flight from a (frame f0) to b (frame f1); returns the peak height."""
    T = (f1 - f0) / FPS
    vz = (b.z - a.z + 0.5 * G * T * T) / T
    peak = a.z
    for i in range(f1 - f0 + 1):
        t = i / FPS
        u = i / (f1 - f0)
        p = a.lerp(b, u)
        p.z = a.z + vz * t - 0.5 * G * t * t
        peak = max(peak, p.z)
        key_ball(f0 + i, p)
    return peak


def spin(f0, f1, turns):
    BALL.rotation_euler = (0, 0, 0)
    BALL.keyframe_insert("rotation_euler", frame=f0)
    BALL.rotation_euler = (-2 * math.pi * turns, 0, 0)  # negative X = backspin toward the player
    BALL.keyframe_insert("rotation_euler", frame=f1)


LOC_BASE = {}


def sway_locs(f0, f1, amp=4.0, period=12):
    for pivot, r in LOCS:
        base = LOC_BASE.setdefault(pivot.name, pivot.rotation_euler.copy())
        for f in range(f0, f1 + 1, 2):
            ph = 2 * math.pi * ((f - f0) / period + r)
            pivot.rotation_euler = (base.x + math.radians(amp * math.sin(ph)), base.y + math.radians(amp * 0.5 * math.cos(ph)), base.z)
            pivot.keyframe_insert("rotation_euler", frame=f)


def head_track(f0, f1):
    """The head follows the ball: low ball, head down; high ball, head up."""
    for f in range(f0, f1 + 1, 2):
        scene.frame_set(f)
        z = BALL.matrix_world.translation.z
        pose("Head", max(-25.0, min(36.0, 36 - 42 * (z - 0.3))), 0, 0, f)


# ---------------------------------------------------------------- pose lab (MODE lab)
LAB = {
    "touch_foot": lambda: (leg("r", *TOUCH), leg("l", *SUPPORT)),
    "touch_knee": lambda: (leg("r", *KNEE), leg("l", *SUPPORT)),
    "hands_head": lambda: (pose("RightArm", -40, 0, -70), pose("LeftArm", -40, 0, 70),
                           pose("RightForeArm", 0, 0, -120), pose("LeftForeArm", 0, 0, 120), torso(None, head=18, spine=4)),
    "hands_head_b": lambda: (pose("RightArm", 60, 0, -60), pose("LeftArm", 60, 0, 60),
                             pose("RightForeArm", 120, 0, 0), pose("LeftForeArm", 120, 0, 0), torso(None, head=18, spine=4)),
    "bicycle": lambda: (hips(0.45, 0.0, -110), leg("r", 120, -10, -20), leg("l", 40, -60, -10),
                        arms(None, r=-30, l=-30, fr=0, fl=0), torso(None, head=-30, spine=-10)),
}

if MODE == "lab":
    for name, fn in LAB.items():
        neutral()
        fn()
        bpy.context.view_layer.update()
        BALL.location = (0.6, 0.0, 0.0)
        scene.render.filepath = f"{OUT}/lab_{name}.png"
        bpy.ops.render.render(write_still=True)
    raise SystemExit(0)


# ---------------------------------------------------------------- touches
def touch_keys(f, kind, t, hop=True):
    """Keys for one touch at frame f by leg t: prepare, touch, follow, settle; the other leg supports."""
    other = "l" if t == "r" else "r"
    if kind == "foot":
        leg(t, *WIND, f - 4)
        leg(t, *TOUCH, f)
        leg(t, *FOLLOW, f + 3)
        leg(t, *STAND, f + 7)
    else:
        leg(t, *KNEE_WIND, f - 4)
        leg(t, *KNEE, f)
        leg(t, *KNEE_DOWN, f + 4)
        leg(t, *STAND, f + 9)
    leg(other, *SUPPORT, f)
    if hop:  # a little hop on the standing leg around each touch
        hips(-0.018, frame=f, sway=4 * (1 if t == "r" else -1))
        hips(0.006, frame=f + 5, sway=0)
    swing = 10 if t == "r" else -10
    arms(f, r=24 + swing, l=24 - swing, fr=18, fl=18)


def juggle(base, beats, end_frame, end_point):
    """beats: [(offset, kind, leg)], flights between them, the last one to end_point at end_frame."""
    pts = [(base + o, contact(k, t)) for o, k, t in beats]
    neutral()
    for o, k, t in beats:
        touch_keys(base + o, k, t)
    torso(base, head=26)
    for (f0, a), (f1, b) in zip(pts, pts[1:] + [(end_frame, end_point)]):
        ballistic(f0, f1, a, b)
    spin(base, end_frame, (end_frame - base) / 12)
    return pts


IDLE, DROP, RECOVER, WIN = (1, 48), (101, 148), (201, 240), (301, 348)
BEATS = [(0, "foot", "r"), (10, "foot", "l"), (20, "foot", "r"), (32, "knee", "r")]
CR = contact("foot", "r")

rest = neutral()
b = IDLE[0]
pts = juggle(b, BEATS, b + 48, CR)
touch_keys(b + 48, "foot", "r")  # closes the loop on the same pose as frame 1
head_track(b, b + 48)
sway_locs(b, b + 48, amp=4, period=12)
IDLE_BALL = {f - b: BALL.location.copy() for f in range(b, b + 49) if not scene.frame_set(f)}

# ---------------------------------------------------------------- drop (starts like idle frame 41)
b = DROP[0]
start = IDLE_BALL[40]
leg("r", *STAND, b)
leg("l", *SUPPORT, b)
arms(b)
torso(b, head=20)
miss = CR + Vector((0.05, 0.02, -0.02))
leg("r", *WIND, b + 3)
leg("r", 24, -30, -4, b + 8, inward=-10, twist=22)  # turned foot: outside of the boot
for i in range(9):
    key_ball(b + i, start.lerp(miss, i / 8) + Vector((0, 0, 0.0)))
bounce1 = Vector((0.42, -0.62, BALL_R))
ballistic(b + 8, b + 20, miss, bounce1)
bounce2 = Vector((0.55, -0.74, BALL_R))
ballistic(b + 20, b + 28, bounce1, bounce2)
REST = Vector((0.32, -0.5, BALL_R))
for i in range(1, 15):
    u = i / 14
    key_ball(b + 28 + i, bounce2.lerp(REST, 1 - (1 - u) ** 2))
key_ball(b + 47, REST)
spin(b, b + 42, -2.5)
leg("r", *STAND, b + 14)
leg("l", *STAND, b + 14)
hips(0, frame=b)
hips(0, frame=b + 14)
torso(b + 12, head=22, turn=30, spine=6)
arms(b + 12, r=30, l=30)
# hands behind the head: the "no!" of a missed touch
for f in (b + 22, b + 40):
    pose("RightArm", -40, 0, -70, f)
    pose("LeftArm", -40, 0, 70, f)
    pose("RightForeArm", 0, 0, -120, f)
    pose("LeftForeArm", 0, 0, 120, f)
torso(b + 22, head=-6, turn=10, spine=-4)
torso(b + 32, head=4, turn=-8, spine=-2)
torso(b + 40, head=24, turn=20, spine=10)
arms(b + 47, r=26, l=26)
torso(b + 47, head=26, turn=16, spine=10)
sway_locs(b, b + 47, amp=6, period=10)

# ---------------------------------------------------------------- recover (ends like idle frame 48)
b = RECOVER[0]
key_ball(b, REST)
leg("l", *STAND, b)
leg("r", *STAND, b)
arms(b, r=26, l=26)
torso(b, head=26, turn=16, spine=10)
SOLE = (34, -40, 8)
leg("l", *SOLE, b + 8, inward=-14)
leg("r", *SUPPORT, b + 8)
torso(b + 8, head=30, turn=6, spine=10)
key_ball(b + 8, REST)
PULLED = Vector((0.14, -0.3, BALL_R))
leg("l", 14, -30, 6, b + 15, inward=-6)
for i in range(1, 8):
    key_ball(b + 8 + i, REST.lerp(PULLED, i / 7))
leg("l", 6, -44, -24, b + 18, inward=-4)  # toe under the ball
key_ball(b + 18, PULLED)
leg("l", 26, -26, -14, b + 21)
CL = contact("foot", "l")
ballistic(b + 18, b + 28, PULLED, CL)
touch_keys(b + 28, "foot", "l")
ballistic(b + 28, b + 39, CL, IDLE_BALL[47])  # last frame = idle frame 48
leg("r", *WIND, b + 36)
leg("r", *TOUCH, b + 40)
leg("l", *SUPPORT, b + 40)
spin(b, b + 40, 3)
head_track(b + 18, b + 40)
sway_locs(b, b + 40, amp=5)

# ---------------------------------------------------------------- win: pop it high, bicycle kick, land
b = WIN[0]
touch_keys(b, "foot", "r", hop=False)
TOP = Vector((-0.02, -0.12, 1.9))  # stays inside the frame
peak_t = b + 16
ballistic(b, peak_t, CR, TOP)
# crouch, then jump and lay back
leg("r", *STAND, b + 8)
leg("l", *STAND, b + 8)
hips(0, frame=b + 8)
hips(-0.12, frame=b + 16)
leg("r", 30, -70, 10, b + 16)
leg("l", 30, -70, 10, b + 16)
arms(b + 16, r=-10, l=-10, fr=30, fl=30, x=30)
torso(b + 16, head=-20, spine=14)
hips(0.4, 0.0, -60, frame=b + 21)
leg("l", 70, -50, -10, b + 21)
leg("r", 10, -30, -10, b + 21)
arms(b + 21, r=-40, l=-40, fr=0, fl=0)
torso(b + 21, head=-35, spine=-8)
hips(0.3, 0.05, -100, frame=b + 25)  # contact: body flat in the air
leg("r", 125, -6, -24, b + 25)
leg("l", 30, -70, -10, b + 25)
torso(b + 25, head=-30, spine=-10)
scene.frame_set(b + 25)  # read the foot from the keyed pose of the contact frame
strike = world("RightFoot", 0.6) + Vector((0, 0, BALL_R))
ballistic(peak_t, b + 25, TOP, strike)
out = strike + Vector((0.3, 3.2, 1.1))  # over his head, away from the camera
for i in range(1, 11):
    key_ball(b + 25 + i, strike.lerp(out, i / 10))
hips(0.0, 0.2, -92, frame=b + 31)  # falls flat, never head down
leg("r", 40, -30, -10, b + 31)
leg("l", 30, -50, -10, b + 31)
arms(b + 31, r=-20, l=-20)
hips(-0.62, 0.35, -88, frame=b + 37)  # lands on the back, arms out
leg("r", 40, -50, 0, b + 37)
leg("l", 20, -70, 0, b + 37)
arms(b + 37, r=-50, l=-50, fr=0, fl=0)
torso(b + 37, head=10, spine=0)
# sits up and celebrates, arms high
hips(-0.78, 0.3, -18, frame=b + 43)
leg("r", 85, -105, 0, b + 43)
leg("l", 70, -80, 0, b + 43)
arms(b + 43, r=-80, l=-80, fr=-15, fl=-15)
torso(b + 43, head=-10, spine=4)
hips(-0.78, 0.3, -14, frame=b + 47)
arms(b + 47, r=-86, l=-86, fr=-25, fl=-25)
torso(b + 47, head=-16, spine=6)
spin(b, b + 35, 4)
sway_locs(b, b + 47, amp=8, period=8)

if BALL.animation_data:
    for fc in BALL.animation_data.action.fcurves:
        if fc.data_path == "location":
            for kp in fc.keyframe_points:
                kp.interpolation = "LINEAR"

bpy.ops.wm.save_as_mainfile(filepath=f"{OUT}/mascot_mpfb.blend")
CLIPS = {"idle": (IDLE[0], IDLE[1]), "drop": DROP, "recover": RECOVER, "win": WIN}
if MODE == "still":
    for name, f in (("idle", 1), ("idle", 6), ("idle", 33), ("drop", 109), ("drop", 125), ("recover", 210), ("win", 317), ("win", 326), ("win", 340)):
        scene.frame_set(f)
        scene.render.filepath = f"{OUT}/still_{f:03d}_{name}.png"
        bpy.ops.render.render(write_still=True)
elif MODE == "winstills":
    for f in (316, 321, 326, 332, 338, 344, 348):
        scene.frame_set(f)
        scene.render.filepath = f"{OUT}/win_{f:03d}.png"
        bpy.ops.render.render(write_still=True)
elif MODE == "win":
    os.makedirs(f"{OUT}/win", exist_ok=True)
    for f in range(WIN[0], WIN[1] + 1):
        scene.frame_set(f)
        scene.render.filepath = f"{OUT}/win/{f - WIN[0]:03d}.png"
        bpy.ops.render.render(write_still=True)
elif MODE == "clips":
    for name, (f0, f1) in CLIPS.items():
        os.makedirs(f"{OUT}/{name}", exist_ok=True)
        for f in range(f0, f1 + 1):
            scene.frame_set(f)
            scene.render.filepath = f"{OUT}/{name}/{f - f0:03d}.png"
            bpy.ops.render.render(write_still=True)
