# The validated 3D phone of build_launch3.py (CSS layers: titanium band, back with 3 lenses, buttons, black front, screen, glass, island),
# packed as one DOM block so other scenes can reuse it. Same sizes, colours and layers as phone() in build_launch3.py.
# In a three.js scene, wrap phone_html() in a CSS3DObject and scale it by (height in metres) / PH (see motion3d2_scene.js).
import math

PW, PH, PR, DZ, BZ = 430, 900, 70, 38, 16   # size, corner radius, thickness, bezel (px)
NL = 20                                      # number of layers in the titanium band


def _tone(j):   # bright in the middle of the edge, darker toward the glass and the back
    v = int(120 + 95 * math.sin(math.pi * j / (NL - 1)))
    return f"rgb({v},{v + 2},{v + 6})"


def phone_css():
    return f"""
.p3{{position:relative;width:{PW}px;height:{PH}px;transform-style:preserve-3d}}
.p3 .ly{{position:absolute;inset:0;border-radius:{PR}px}}
.p3 .bk{{position:absolute;inset:0;border-radius:{PR}px;background:linear-gradient(160deg,#5a5d63,#2f3136 60%,#45474c)}}
.p3 .bk .cam{{position:absolute;left:28px;top:28px;width:170px;height:170px;border-radius:44px;background:#3a3c41;box-shadow:inset 0 0 0 2px #6b6e74}}
.p3 .bk .cam i{{position:absolute;width:62px;height:62px;border-radius:50%;background:radial-gradient(circle at 40% 35%,#3b4a63,#05070b 60%);box-shadow:0 0 0 6px #1b1c20}}
.p3 .bk .cam i:nth-child(1){{left:16px;top:16px}} .p3 .bk .cam i:nth-child(2){{left:16px;top:92px}} .p3 .bk .cam i:nth-child(3){{left:92px;top:54px}}
.p3 .btn{{position:absolute;left:0;width:{DZ * .6:.0f}px;height:60px;border-radius:4px;background:linear-gradient(#9fa2a8,#d9dbdf,#8c8f95);transform-origin:0 50%}}
.p3 .fr{{position:absolute;inset:0;border-radius:{PR}px;background:#050506;box-shadow:inset 0 0 0 4px #c9ccd1,inset 0 0 0 6px #6d7076,inset 0 0 0 8px #0a0a0c}}
.p3 .scr3,.p3 .g3{{position:absolute;left:{BZ}px;top:{BZ}px;width:{PW - 2 * BZ}px;height:{PH - 2 * BZ}px;border-radius:{PR - BZ}px;overflow:hidden}}
.p3 .scr3{{background:#fff}}
.p3 .g3{{background:linear-gradient(115deg,rgba(255,255,255,0) 30%,rgba(255,255,255,.22) 42%,rgba(255,255,255,0) 55%);background-size:300% 100%}}
.p3 .g3 .isl{{position:absolute;left:50%;top:16px;width:126px;height:36px;margin-left:-63px;border-radius:18px;background:#050506}}
"""


def phone_html(screen='<div class="scr3"></div>'):
    """screen: the element shown on the glass; it must carry class scr3 (a canvas, an img, a video)."""
    lay = "".join(f'<i class="ly" style="transform:translateZ({-DZ / 2 + DZ * j / (NL - 1):.2f}px);background:{_tone(j)}"></i>' for j in range(NL))
    z = DZ / 2
    return (f'<div class="p3" id="phone3d">{lay}'
            f'<div class="bk" style="transform:translateZ({-z - .5}px) rotateY(180deg)"><b class="cam"><i></i><i></i><i></i></b></div>'
            f'<b class="btn" style="top:200px;transform:translateX(-3px) rotateY(-90deg)"></b><b class="btn" style="top:300px;height:80px;transform:translateX(-3px) rotateY(-90deg)"></b>'
            f'<b class="btn" style="top:270px;height:130px;transform:translateX({PW - DZ * .6 + 3}px) rotateY(90deg)"></b>'
            f'<div class="fr" style="transform:translateZ({z + .5}px)"></div>'
            f'<div style="position:absolute;inset:0;transform:translateZ({z + 1}px)">{screen}</div>'
            f'<div class="g3" id="glass3d" style="transform:translateZ({z + 1.5}px)"><b class="isl"></b></div></div>')
