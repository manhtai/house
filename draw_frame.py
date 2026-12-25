"""Dimensioned sheet of the rear PV frame for quotes: renders/12_rear_frame_dimensions.png, drawn from house_data.json.

Run after a rebuild: uv run --with matplotlib python draw_frame.py
"""
import json
import math
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "house_data.json")) as f:
    FR = json.load(f)["sample_pv_layout"]["frame"]
SEC, FLOOR = FR["sections_h_b_t"], 7.48
(XR, XF), (YA, YB), PX, BX = FR["post_x"], FR["side_y"], FR["purlin_x"], FR["bear_x"]
MEM = {m[0]: m for m in FR["members"]}
MAIN = MEM["pv_beam_main_A"][2]
YM = [MEM[f"pv_beam_main_{s}"][2][0][1] for s in "AB"]
PADS = [MEM[f"pv_bearing_pad_{s}"][2] for s in "AB"]
COLORS = {"post": "#6b7785", "rear_post": "#6b7785", "gutter_bar": "#5b7bd5", "purlin": "#5b7bd5", "main": "#c0504d", "bearing": "#c0504d"}


def bar(ax, a, b, w, color):
    L = math.dist(a, b)
    nx, ny = -(b[1] - a[1]) / L * w / 2, (b[0] - a[0]) / L * w / 2
    ax.fill([a[0] + nx, b[0] + nx, b[0] - nx, a[0] - nx], [a[1] + ny, b[1] + ny, b[1] - ny, a[1] - ny], fc=color, ec="k", lw=0.8)


def dim(ax, p, q, text, rot=0):
    ax.annotate("", p, q, arrowprops=dict(arrowstyle="<->", lw=1, color="#b00"))
    ax.text((p[0] + q[0]) / 2, (p[1] + q[1]) / 2, text, color="#b00", ha="center", va="center", rotation=rot, fontsize=10,
            bbox=dict(fc="w", ec="none", pad=1))


def draw(ax, names, u, v, width):
    for n in names:
        _, g, pts = MEM[n]
        bar(ax, (u(pts[0]), v(pts[0])), (u(pts[-1]), v(pts[-1])), SEC[g][width], COLORS.get(g, "#9aa6b3"))


mm = lambda a: f"{round(a * 1000)}"
sec = lambda g: "×".join(f"{v * 1000:g}" for v in SEC[g])
z_at = lambda x: MAIN[0][2] + (x - MAIN[0][0]) * (MAIN[-1][2] - MAIN[0][2]) / (MAIN[-1][0] - MAIN[0][0]) - FLOOR
COS = math.cos(math.atan((MAIN[-1][2] - MAIN[0][2]) / (MAIN[-1][0] - MAIN[0][0])))
HM = SEC["main"][0]
under = lambda x: z_at(x) - HM / 2 / COS
fig, axes = plt.subplots(3, 1, figsize=(12, 23), gridspec_kw=dict(height_ratios=[1.0, 0.8, 1.15]))
X, Yc, Z = (lambda p: p[0]), (lambda p: p[1]), (lambda p: p[2] - FLOOR)

ax = axes[0]
ax.add_patch(Rectangle((1.15, -0.08), 0.15, 1.02, fc="#eee", ec="#888", hatch="//"))
ax.plot([1.3, 6.3], [0, 0], c="#888"); ax.plot([1.3, 5.9], [0.94, 0.94], "--", c="#888")
ax.plot([5.9, 5.9, 6.3, 6.3], [4.3, 3.17, 3.17, 0], c="#888", lw=2)
ax.add_patch(Rectangle((6.3, 3.17), 0.2, 0.40, fc="#ddd", ec="#888", hatch="//"))
ax.text(6.56, 3.37, "dầm mái", fontsize=9, color="#555", va="center"); ax.text(5.95, 3.75, "hộp mép mái (rỗng)", fontsize=9, color="#555")
draw(ax, ("pv_post_rear_A", "pv_post_front_A", "pv_beam_main_A"), X, Z, 0)
for g, x in (("rear_cross", XR), ("front_cross", XF)):
    h, b = SEC[g][:2]
    ax.add_patch(Rectangle((x - b / 2, z_at(x) + HM / 2 - h), b, h, fc="#9aa6b3", ec="k", zorder=4))
sx, (sz0, sz1) = FR["strap_x"], (z - FLOOR for z in FR["strap_z"])
ax.add_patch(Rectangle((1.15, -0.43), 0.30, 0.35, fc="#ddd", ec="#888", hatch="//")); ax.add_patch(Rectangle((1.15, -1.00), 0.30, 0.57, fc="#ddd", ec="#888", hatch="//"))
ax.add_patch(Rectangle((sx - 0.012, sz0), 0.024, sz1 - sz0, fc="#e08a2e", ec="k", lw=0.6, zorder=7))
ax.add_patch(Rectangle((sx, sz1 - 0.24), XR - sx, 0.24, fc="#e08a2e", ec="k", lw=0.6, zorder=2))
for k in range(4):
    ax.plot([sx - 0.03, 1.26], [sz0 + 0.07 + 0.15 * k] * 2, c="k", lw=1.6, zorder=8)
ax.annotate("bản thép 120×8 ốp mặt sau,\n4 bu lông M12 khoan ngang\nvào cột bê tông dưới sàn", (sx, -0.50), (-0.55, -0.77), fontsize=9, color="#a55a00",
            arrowprops=dict(arrowstyle="->", color="#a55a00"))
bh, bb = SEC["bearing"][:2]
pz = PADS[0][0][2] - FLOOR
ax.add_patch(Rectangle((BX - bb / 2, pz - bh / 2), bb, bh, fc=COLORS["bearing"], ec="k", zorder=6))
ax.add_patch(Rectangle((BX - bb / 2, pz + bh / 2), bb, 3.17 - pz - bh / 2, fc="#ccc", ec="k", zorder=6))
ax.annotate(f"gối tì {sec('bearing')}, dài {mm(PADS[0][-1][1] - PADS[0][0][1])}\n+ vữa chèn ≈ {mm(3.17 - pz - bh / 2)}\nCHỈ ĐẨY LÊN, KHÔNG TREO\ntim cách mặt tường {round((6.3 - BX) * 1000)}", (BX, pz - 0.05), (6.42, 2.25), fontsize=9,
            color="#b00", arrowprops=dict(arrowstyle="->", color="#b00"))
ph, pb = SEC["purlin"][:2]
for i, x in enumerate(PX):
    z = z_at(x) + (HM / 2 + ph / 2) / COS
    ax.add_patch(Rectangle((x - pb / 2, z - ph / 2), pb, ph, fc=COLORS["purlin"], ec="k"))
    ax.text(x, z + 0.14, f"X{i + 1}", ha="center", fontsize=9)
for x, zb in zip((XR, XF), FR["base_z"]):
    ax.add_patch(Rectangle((x - 0.075, zb - FLOOR - 0.012), 0.15, 0.03, fc="k"))
dim(ax, (XR, -1.15), (XF, -1.15), f"{mm(XF - XR)} (tim cột)")
dim(ax, (XR, -1.42), (BX, -1.42), f"{mm(BX - XR)} (chiếu bằng); dầm giữa dài {mm(math.dist(MAIN[0], MAIN[-1]))}")
dim(ax, (0.75, 0), (0.75, 0.94), "940", 90)
dim(ax, (0.75, 0.94), (0.75, z_at(XR)), mm(z_at(XR) - 0.94), 90)
dim(ax, (XF - 0.35, 0.94), (XF - 0.35, z_at(XF)), mm(z_at(XF) - 0.94), 90)
dim(ax, (XF, -1.15), (BX, -1.15), mm(BX - XF))
dim(ax, (2.0, 0), (2.0, under(2.0)), f"thông thủy ≈ {mm(under(2.0))}", 90)
ax.text(3.0, 3.2, "dốc 8°", rotation=8, fontsize=11); ax.text(2.4, 0.08, "sàn hoàn thiện ±0", fontsize=9); ax.text(2.4, 1.0, "mặt lan can +940", fontsize=9, color="#555")
ax.set_title(f"1. MẶT CẮT DỌC qua dầm giữa (2 dầm, hộp {sec('main')}). X1–X4: xà gồ {sec('purlin')}", fontsize=12)
ax.set_xlim(-0.6, 7.4); ax.set_ylim(-1.55, 4.35)

ax = axes[1]
draw(ax, ("pv_post_rear_A", "pv_post_rear_B", "pv_beam_rear"), Yc, Z, 0)
bar(ax, (YA, z_at(PX[0]) + (HM / 2 + ph / 2) / COS), (YB, z_at(PX[0]) + (HM / 2 + ph / 2) / COS), ph, COLORS["purlin"])
for y in YM:
    ax.add_patch(Rectangle((y - SEC["main"][1] / 2, z_at(XR) - HM / 2), SEC["main"][1], HM, fc=COLORS["main"], ec="k", zorder=4))
ax.add_patch(Rectangle((0, -0.08), 5, 1.02, fc="#f4f4f4", ec="#888"))
ax.text(2.5, 0.45, "lan can sau", ha="center", color="#555")
dim(ax, (YA, 0.6), (YB, 0.6), f"{mm(YB - YA)} (tim cột)")
for a, b in zip((YA, *YM), (*YM, YB)):
    dim(ax, (a, z_at(XR) + 0.5), (b, z_at(XR) + 0.5), mm(b - a))
dim(ax, (1.6, 0), (1.6, z_at(XR) - HM / 2), f"thông thủy ≈ {mm(z_at(XR) - HM / 2)}", 90)
ax.text(2.5, z_at(XR) - 0.25, f"dầm ngang sau {sec('rear_cross')}", ha="center", fontsize=9)
ax.set_title(f"2. KHUNG SAU, nhìn từ phía sau nhà vào (đỏ: 2 dầm giữa; xanh: xà gồ X1). Khung trước: dầm ngang {sec('front_cross')}", fontsize=12)
ax.set_xlim(5.9, -0.9); ax.set_ylim(-0.2, 3.2)

ax = axes[2]
ax.add_patch(Rectangle((1.15, 0), 4.75, 5, fill=False, ec="#999", ls="--"))
draw(ax, ("pv_beam_rear", "pv_beam_front", "pv_beam_side_A", "pv_beam_side_B", "pv_beam_gutter_bar", "pv_beam_main_A", "pv_beam_main_B",
          "pv_bearing_pad_A", "pv_bearing_pad_B", *(f"pv_purlin_{i + 1}" for i in range(len(PX)))), X, Yc, 1)
ax.add_patch(Rectangle((5.9, 0), 0.6, 0.5, fc="#eee", ec="#888", hatch="//")); ax.text(6.55, 0.2, "hộp kỹ thuật", fontsize=8, color="#555")
for x in (XR, XF):
    for y in (YA, YB):
        ax.add_patch(Rectangle((x - 0.05, y - 0.05), 0.10, 0.10, fc="k", zorder=5))
for i, x in enumerate(PX):
    ax.text(x, 2.5, f"xà gồ X{i + 1}", rotation=90, ha="center", va="center", fontsize=9, bbox=dict(fc="w", ec="none", pad=1))
for x, t in ((XR, "dầm ngang sau"), (XF, "dầm ngang trước")):
    ax.text(x, 2.5, t, rotation=90, ha="center", va="center", fontsize=9, bbox=dict(fc="w", ec="none", pad=1))
for y, t in ((YA + 0.14, "dầm biên A"), (YM[0] + 0.16, "dầm giữa A"), (YM[1] - 0.16, "dầm giữa B"), (YB - 0.14, "dầm biên B")):
    ax.text(3.38, y, t, ha="center", va="center", fontsize=9)
for p in PADS:
    ax.text(BX + 0.12, p[1][1], "gối tì", fontsize=9, va="center", color="#b00")
xs = [XR, *PX, XF, BX]
for p, q in zip(xs, xs[1:]):
    dim(ax, (p, -0.3), (q, -0.3), mm(q - p))
for a, b in zip((YA, *YM), (*YM, YB)):
    dim(ax, (6.85, a), (6.85, b), mm(b - a), 90)
dim(ax, (7.2, 0), (7.2, 5), "5000 (2 mép ngoài nhà)", 90)
ax.set_title("3. MẶT BẰNG, mm (đen: 4 cột; đỏ: 2 dầm giữa và gối tì dưới mép mái; xanh: 4 xà gồ và thanh đỡ máng xối)", fontsize=12)
ax.set_xlim(0.3, 7.4); ax.set_ylim(-0.6, 5.2)
for ax in axes:
    ax.set_aspect("equal"); ax.axis("off")
plt.tight_layout()
plt.savefig(os.path.join(HERE, "renders", "12_rear_frame_dimensions.png"), dpi=95)
