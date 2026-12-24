"""gen_descriptor_pptx.py - per-expert TMA descriptor handling, Blackwell vs Rubin, as one native-shape pptx slide.

    /usr/bin/python3 gen_descriptor_pptx.py <out.pptx>

Blackwell side follows CUTLASS at commit 12e371a: kernel/sm100_gemm_array_tma_warpspecialized.hpp
(four TensorMapUpdater warps when IsTensorMapUpdateAsync, i.e. grouped GEMM without the dynamic persistent
scheduler) and collective/sm100_mma_array_warpspecialized.hpp (NumTmaDescriptorsPerSm copies per SM,
tensormaps_perform_update, tensormaps_cp_fence_release). The load warp takes each tile through
tensor_map_ready_pipeline (fetch_next_work), which the updater warps commit after the update.
Rubin side follows the NVIDIA Rubin GPU architecture blog, Figure 3 and the inline descriptor update text.
"""
import os
import sys

TPLDIR = "/Users/akazawt/works/data-science/claudecode/.claude/skills/review-html/packs/zenn-doc/templates"
sys.path.insert(0, "/Users/akazawt/works/data-science/tools/pptxkit")
sys.path.insert(0, TPLDIR)
from pptx.dml.color import RGBColor  # noqa: E402
from pptx.enum.shapes import MSO_SHAPE  # noqa: E402
from pptx.enum.dml import MSO_LINE_DASH_STYLE  # noqa: E402
from pptxkit import Deck, shapes as sh  # noqa: E402
from patterns import pattern_fill  # noqa: E402

TPL = "/Users/akazawt/works/data-science/tools/pptxkit/templates/aws-dark-2024.pptx"
OUT = sys.argv[1] if len(sys.argv) > 1 else "descriptor.pptx"

GRN = RGBColor(36, 160, 70)
GRN_HI = RGBColor(59, 209, 111)
GRN_DK = RGBColor(18, 64, 34)
CHIP = RGBColor(22, 26, 30)
EDGE = RGBColor(70, 74, 80)
YEL = RGBColor(251, 211, 50)
YEL_DK = RGBColor(80, 66, 14)
MUTED = RGBColor(170, 170, 178)
GREY = RGBColor(52, 56, 64)
WHITE = RGBColor(245, 245, 248)
ROLE_PATTERN = {GRN_DK: "diagonal", YEL_DK: "grid"}

d = Deck(TPL, check_layout=False)
t = d.theme


def label(s, x, y, w, h, body, size=16, color=WHITE, bold=False, align="center"):
    return sh.textbox(s, t, x, y, w, h, body, size=size, color=color, bold=bold, align=align, anchor="middle")


def box(s, x, y, w, h, fill, stroke=None, body="", size=15, color=WHITE, radius=0.12, dash=None, sw=1.25):
    sp = sh.rect(s, t, x, y, w, h, fill=fill, stroke=stroke, sw=sw, dash=dash,
                 shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=radius)
    if fill in ROLE_PATTERN:
        pattern_fill(sp, ROLE_PATTERN[fill], fill, stroke)
    if body:
        sh._write(sp.text_frame, t, body, size, color, True, "left", "middle")
        tf = sp.text_frame
        tf.margin_left = tf.margin_right = sh.U(12)
        tf.margin_top = tf.margin_bottom = sh.U(2)
    return sp


def bookkeeping(s, x, y, w, h, body):
    return box(s, x, y, w, h, YEL_DK, stroke=YEL, body=body)


def load(s, x, y, w, h, body):
    return box(s, x, y, w, h, GRN_DK, stroke=GRN_HI, body=body, sw=2.25)


s = d.slide().s
label(s, 43, 16, 1194, 44, "Switching to the next expert", size=30, bold=True, align="left")
label(s, 43, 66, 1194, 26,
      "Yellow with grid: descriptor bookkeeping.   Green with diagonal and thick edge: loading the expert's weights",
      size=15, color=MUTED, align="left")

PW, PY_, PH = 582, 104, 500
for x, head in ((43, "Blackwell: CUTLASS grouped GEMM"), (655, "Rubin: one shared descriptor")):
    box(s, x, PY_, PW, PH, CHIP, stroke=EDGE, radius=0.03)
    label(s, x + 18, PY_ + 10, PW - 36, 32, head, size=18, bold=True, align="left")

L = 43 + 22
BW = PW - 44
label(s, L, 152, BW, 26, "Updater warps, working ahead", size=15, color=WHITE, bold=True, align="left")
bookkeeping(s, L, 182, BW, 40, "1  Once: copy the descriptor to shared memory")
box(s, L - 8, 234, BW + 16, 136, None, stroke=EDGE, dash=MSO_LINE_DASH_STYLE.DASH, radius=0.05)
label(s, L + 4, 236, 300, 24, "for each expert", size=13, color=MUTED, align="left")
bookkeeping(s, L, 264, BW, 40, "2  Replace the address, sizes and stride")
bookkeeping(s, L, 318, BW, 40, "3  Write the next copy in GPU memory, then fence")
sh.arrow(s, t, L + 40, 304, L + 40, 318, color=WHITE, width=2)
box(s, L + 90, 384, BW - 180, 36, GREY, stroke=EDGE, body="A ring of descriptor copies per SM", size=14, color=WHITE)
sh.arrow(s, t, L + BW / 2, 358, L + BW / 2, 384, color=WHITE, width=2)
label(s, L + 30, 430, BW - 30, 26, "Load warp, for each tile after the first", size=15, color=WHITE, bold=True, align="left")
box(s, L - 8, 460, BW + 16, 128, None, stroke=EDGE, dash=MSO_LINE_DASH_STYLE.DASH, radius=0.05)
bookkeeping(s, L, 474, BW, 40, "4  Wait for the handoff: next tile and which copy")
load(s, L, 528, BW, 46, "5  Load this expert's weights")
sh.arrow(s, t, L + BW - 90, 402, L + BW + 14, 402, color=WHITE, width=2, head=False)
sh.arrow(s, t, L + BW + 14, 402, L + BW + 14, 551, color=WHITE, width=2, head=False)
sh.arrow(s, t, L + BW + 14, 551, L + BW, 551, color=WHITE, width=2)
sh.arrow(s, t, L + 16, 370, L + 16, 474, color=WHITE, width=2)
label(s, L + 22, 386, 64, 22, "signal", size=13, color=WHITE, align="left")
sh.arrow(s, t, L + 40, 514, L + 40, 528, color=WHITE, width=2)

R = 655 + 22
RW = PW - 44 - 46
bookkeeping(s, R, 182, RW, 40, "1  One descriptor for same-layout weights")
box(s, R - 8, 234, RW + 16, 136, None, stroke=EDGE, dash=MSO_LINE_DASH_STYLE.DASH, radius=0.05)
label(s, R + 4, 236, 300, 24, "for each expert", size=13, color=MUTED, align="left")
load(s, R, 266, RW, 80, "2  Load this expert's weights,\n    address and stride set in the instruction")
RX2 = R + RW + 22
sh.arrow(s, t, R + RW, 326, RX2, 326, color=WHITE, width=2, head=False)
sh.arrow(s, t, RX2, 326, RX2, 286, color=WHITE, width=2, head=False)
sh.arrow(s, t, RX2, 286, R + RW, 286, color=WHITE, width=2)
label(s, R, 400, RW + 30, 150, "The descriptor in memory is not\nrewritten between experts", size=17, color=WHITE)

label(s, 43, 616, 1194, 26, "What this CUTLASS kernel spends on Blackwell to keep steps 2 and 3 off the load path", size=15, color=MUTED, align="left")
for i, txt in enumerate(("4 extra warps per thread block", "A ring of copies per SM", "The handoff in step 4")):
    bookkeeping(s, 43 + i * 402, 646, 390, 42, txt)

d.save(OUT)
import strip_branding  # noqa: E402
strip_branding.main(OUT, OUT)
print(OUT)
