"""Hand check of roof beam D2TM and the overhang soffit under the upward push of the PV frame's bearing beam.

Run: uv run --with numpy python check_roof_beam.py
Not a design. Section, bars and strengths are from the structural set (KC-01, 43, 45, 49), as drawn, not as built. The beam is
taken as simply supported between the wall posts BT1; slab bars beside it are ignored. Roof suction coefficients are ASSUMED.
Units: kN, m.
"""
import numpy as np

import check_pergola_frame as frame

RB, RBT, RS, RS_SLAB = 13e3, 0.95e3, 260e3, 210e3  # B22.5; D16 AII; D10 taken as AI
B, H0, AS_TOP = 0.20, 0.361, 2 * 201e-6
SPAN = (0.1, 4.9)
# permanent load on the beam, kN/m: beam, half the slab to grid 3, overhang box, edge rib, 1.1 m rear parapet, finishes
DEAD = 0.2 * 0.4 * 25 + 0.55 * 0.12 * 25 + 0.3 * 0.18 * 25 + 0.1 * 0.4 * 25 + 1.1 * 0.15 * 18 + 0.9 * 0.7
SUCTION = 1.2 * 1.15 + 0.6 * 0.4  # 1.2 up over the 1.15 m tributary width, 0.6 more under the 0.4 m overhang


def worst(net, pushes):
    y0, span, out = SPAN[0], SPAN[1] - SPAN[0], (0, 0)
    ys = np.linspace(*SPAN, 481)
    for pts in pushes:
        ra = sum(p * (SPAN[1] - y) for y, p in pts) / span - net * span / 2
        m = ra * (ys - y0) + net * (ys - y0) ** 2 / 2 - sum(p * np.clip(ys - y, 0, None) for y, p in pts)
        v = ra + net * (ys - y0) - sum(p * (ys > y) for y, p in pts)
        out = max(out[0], m.max()), max(out[1], abs(v).max())
    return out


if __name__ == "__main__":
    ys = [p[1] for p in next(pts for _, g, pts in frame.FR["members"] if g == "bearing")]
    pushes = [[(y, -r) for y, r in zip(ys, roof)] for _, _, roof in frame.run(verbose=False)[1]]
    mu = AS_TOP * RS * (H0 - AS_TOP * RS / (RB * B) / 2)
    vc = 0.5 * RBT * B * H0
    for k in (1, 1.5, 2):
        up = k * SUCTION * frame.Q * frame.GW
        m, v = worst(0.9 * DEAD - up, pushes)
        print(f"roof suction x{k}: net weight {0.9 * DEAD - up:.1f} kN/m, moment {m:.1f} / {mu:.1f} kNm = {m / mu:.0%}, shear {v:.1f} / {vc:.1f} kN = {v / vc:.0%}")
    p, h = max(v for pts in pushes for _, v in pts), 0.08
    punch = RBT * h * (0.2 + h + 2 * (0.08 + h / 2))
    bend, cap = p * 0.06 / 0.32, 78.5e-6 / 0.17 * RS_SLAB * 0.9 * h
    print(f"soffit at the middle truss, 80 x 200 mm contact: {p:.1f} kN, punching {p / punch:.0%}, bending {bend / cap:.0%}")
