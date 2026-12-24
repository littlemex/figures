"""gen_sparse_attn_pptx.py - one query row through Rubin's 2:4 compressed attention score path, with real numbers.

    /usr/bin/python3 gen_sparse_attn_pptx.py <out.pptx>

Steps follow the NVIDIA Rubin GPU architecture blog: dense QK^T, load into a structured 2:4 sparse compressed
form with nonzero values and metadata, softmax on the nonzeros, sparse MMA with dense V, dense output.
Which two of four are kept is not stated by NVIDIA; the figure keeps the two largest as an example and says so.
Numbers: scores 2.1 0.3 -1.0 1.4 | 0.2 3.0 -0.5 0.8, kept 0 3 | 1 3, softmax of exp(2.1, 1.4, 3.0, 0.8).
"""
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
OUT = sys.argv[1] if len(sys.argv) > 1 else "sparse-attn.pptx"

GRN = RGBColor(36, 160, 70)
GRN_HI = RGBColor(59, 209, 111)
GRN_DK = RGBColor(18, 64, 34)
CHIP = RGBColor(22, 26, 30)
EDGE = RGBColor(90, 94, 100)
GREY = RGBColor(52, 56, 64)
YEL = RGBColor(251, 211, 50)
YEL_DK = RGBColor(80, 66, 14)
MUTED = RGBColor(170, 170, 178)
DIM = RGBColor(110, 110, 118)
WHITE = RGBColor(245, 245, 248)
ROLE_PATTERN = {GRN_DK: "diagonal", YEL_DK: "grid"}

d = Deck(TPL, check_layout=False)
t = d.theme


def label(s, x, y, w, h, body, size=16, color=WHITE, bold=False, align="center"):
    return sh.textbox(s, t, x, y, w, h, body, size=size, color=color, bold=bold, align=align, anchor="middle")


def cell(s, x, y, w, h, text, kind, size=17):
    if kind == "dense":
        sp = sh.rect(s, t, x, y, w, h, fill=GREY, stroke=EDGE, sw=1.25, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.15)
        color = WHITE
    elif kind == "kept":
        sp = sh.rect(s, t, x, y, w, h, fill=GRN_DK, stroke=GRN_HI, sw=2.5, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.15)
        pattern_fill(sp, "diagonal", GRN_DK, GRN_HI)
        color = WHITE
    elif kind == "meta":
        sp = sh.rect(s, t, x, y, w, h, fill=YEL_DK, stroke=YEL, sw=1.25, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.15)
        pattern_fill(sp, "grid", YEL_DK, YEL)
        color = WHITE
    else:
        sp = sh.rect(s, t, x, y, w, h, fill=None, stroke=DIM, sw=1.25, dash=MSO_LINE_DASH_STYLE.DASH,
                     shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.15)
        color = DIM
    sh._write(sp.text_frame, t, text, size, color, True, "center", "middle")
    tf = sp.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = sh.U(1)
    return sp


CW, CH, GAP, GG = 66, 42, 6, 26
X0 = 430


def xs(n=8):
    out, x = [], X0
    for i in range(n):
        out.append(x)
        x += CW + GAP + (GG if i == 3 else 0)
    return out


def step(s, y, num, head, sub=""):
    label(s, 43, y, 370, 30, f"{num}  {head}", size=18, bold=True, align="left")
    if sub:
        label(s, 43, y + 28, 370, 26, sub, size=14, color=MUTED, align="left")


s = d.slide().s
label(s, 43, 14, 1194, 44, "One query row through 2:4 compressed attention", size=28, bold=True, align="left")
label(s, 43, 58, 1194, 26,
      "Grey: every value kept.   Green with diagonal and thick edge: kept value.   Dashed: dropped.   Yellow with grid: metadata",
      size=14, color=MUTED, align="left")

X = xs()
scores = ["2.1", "0.3", "-1.0", "1.4", "0.2", "3.0", "-0.5", "0.8"]
kept = {0, 3, 5, 7}

# group captions
label(s, X[0], 92, 4 * CW + 3 * GAP, 22, "group of 4", size=13, color=MUTED)
label(s, X[4], 92, 4 * CW + 3 * GAP, 22, "group of 4", size=13, color=MUTED)

# 1 dense scores
y1 = 118
step(s, y1, 1, "Score = query · key", "one query, 8 keys, all values")
for i, v in enumerate(scores):
    cell(s, X[i], y1, CW, CH, v, "dense")
    label(s, X[i], y1 + CH, CW, 20, f"k{i}", size=12, color=MUTED)

# 2 keep 2 of 4
y2 = 214
step(s, y2, 2, "Keep 2 of every 4", "2:4 sparse: half of each group")
for i, v in enumerate(scores):
    cell(s, X[i], y2, CW, CH, v, "kept" if i in kept else "dropped")
y2b = 284
label(s, 43, y2b, 370, 42, "    stored as kept scores + positions", size=15, color=WHITE, align="left")
vals = ["2.1", "1.4", "3.0", "0.8"]
pos = ["0", "3", "1", "3"]
VX = X0
for j, v in enumerate(vals):
    cell(s, VX + j * (CW + GAP), y2b, CW, CH, v, "kept")
label(s, VX, y2b + CH, 4 * CW + 3 * GAP, 20, "kept scores", size=12, color=MUTED)
PX = X[4]
for j, p in enumerate(pos):
    cell(s, PX + j * (CW + GAP), y2b, CW, CH, p, "meta")
label(s, PX, y2b + CH, 4 * CW + 3 * GAP, 20, "position inside each group", size=12, color=MUTED)

# 3 softmax
y3 = 380
step(s, y3, 3, "Softmax on the kept values", "4 values instead of 8")
probs = ["0.24", "0.12", "0.58", "0.06"]
for j, v in enumerate(probs):
    cell(s, VX + j * (CW + GAP), y3, CW, CH, v, "kept")
label(s, X[4], y3, 4 * CW + 3 * GAP, CH, "sum = 1.00", size=16, color=MUTED, align="left")

# 4 sparse MMA with V
y4 = 476
step(s, y4, 4, "Multiply with V", "V: the value rows. Positions pick 4 of 8")
for i in range(8):
    cell(s, X[i], y4, CW, CH, f"v{i}", "kept" if i in kept else "dropped", size=16)
label(s, X[0], y4 + CH, 4 * CW + 3 * GAP, 20, "positions 0, 3 \u2192 v0, v3", size=12, color=MUTED)
label(s, X[4], y4 + CH, 4 * CW + 3 * GAP, 20, "positions 1, 3 \u2192 v5, v7", size=12, color=MUTED)

# output
y5 = 572
label(s, 43, y5, 370, 46, "    dense output row", size=15, color=WHITE, align="left")
out = sh.rect(s, t, X0, y5, X[7] + CW - X0, 46, fill=GREY, stroke=EDGE, sw=1.25,
              shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.2)
sh._write(out.text_frame, t, "0.24 · v0  +  0.12 · v3  +  0.58 · v5  +  0.06 · v7", 18, WHITE, True, "center", "middle")

# arrows down the left of the cells
for ya, yb in ((y1 + CH + 20, y2), (y2 + CH, y2b), (y2b + CH + 20, y3), (y3 + CH, y4), (y4 + CH, y5)):
    sh.arrow(s, t, X0 - 24, ya, X0 - 24, yb, color=WHITE, width=2)

label(s, X[7] + CW + 30, y3 - 10, 1237 - (X[7] + CW + 30), 160,
      "Steps 3 and 4:\n4 values, not 8", size=16, color=WHITE, align="left")
label(s, 43, 640, 1194, 48,
      "Example only: here the 2 largest in each group are kept.  NVIDIA does not say how the kept values are chosen.",
      size=14, color=MUTED, align="left")

d.save(OUT)
import strip_branding  # noqa: E402
strip_branding.main(OUT, OUT)
print(OUT)
