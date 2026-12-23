"""Screening check of the rear-terrace PV frame: 3D elastic frame, gravity + typhoon wind.

Reads the frame from house_data.json, so rebuild the model first.
Run: uv run --with numpy python check_pergola_frame.py
Not a design. The engineer must replace the wind coefficients, connections and anchors.
Wind basis (as ../rooftop/scripts/wind_loads.py): W0 1.25 kPa, 10-year factor 0.852, terrain B, Gf 0.85,
load factor 2.1. The net canopy coefficients are ASSUMED round values for an open mono-pitch roof
against a wall (blocked on one side).
Units: kN, m.
"""
import json
import math
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "house_data.json")) as f:
    PVL = json.load(f)["sample_pv_layout"]
FR = PVL["frame"]
PITCH = math.radians(PVL["pitch_deg"])
X_REAR, X_FRONT, X_POSTS, Y_BEAMS = FR["rear_x"], FR["front_x"], FR["post_x"], FR["beam_y"]
Z_REAR_AXIS, Z_BASE, RAILS_X = FR["axis_z_at_rear_x"], FR["base_z"], FR["rails_x"]
MODULE_X, MODULE_Y = (1.03, X_FRONT), 4.60  # wind area includes the cover strip
SECTIONS = {k: tuple(FR[k]) for k in ("post", "side", "rail", "tie")}
E, G, FD = 210e6, 81e6, 235e3 / 1.05
Q = 1.25 * 0.852 * 2.01 * (11.0 / 274.32) ** (2 / 9.5) * 0.85
GW = 2.1


def props(h, b, t):
    hi, bi = h - 2 * t, b - 2 * t
    am = (h - t) * (b - t)
    return dict(A=h * b - hi * bi, Iy=(b * h ** 3 - bi * hi ** 3) / 12, Iz=(h * b ** 3 - hi * bi ** 3) / 12,
                J=2 * am ** 2 * t / (h + b - 2 * t), h=h, b=b)


def z_at(x):
    return Z_REAR_AXIS + (x - X_REAR) * math.tan(PITCH)


class Frame:
    def __init__(self, sections, base):
        self.P = {k: props(*v) for k, v in sections.items()}
        self.nodes, self.el, self.base = [], [], base
        xs = sorted({X_REAR, X_FRONT, *X_POSTS, *RAILS_X})
        for y in Y_BEAMS:
            self.line([(x, y, z_at(x)) for x in xs], "side", 2)
        for x in RAILS_X:
            self.line([(x, y, z_at(x)) for y in np.linspace(*Y_BEAMS, 9)], "rail")
        for x in X_POSTS:
            self.line([(x, y, z_at(x)) for y in np.linspace(*Y_BEAMS, 9)], "tie")
        self.sup = []
        for x, zb in zip(X_POSTS, Z_BASE):
            for y in Y_BEAMS:
                self.line([(x, y, z) for z in np.linspace(zb, z_at(x), 5)], "post")
                self.sup.append(self.n((x, y, zb)))

    def n(self, p):
        for i, q in enumerate(self.nodes):
            if max(abs(a - b) for a, b in zip(p, q)) < 1e-6:
                return i
        self.nodes.append(tuple(map(float, p)))
        return len(self.nodes) - 1

    def line(self, pts, group, sub=1):
        for a, b in zip(pts, pts[1:]):
            q = [tuple(np.array(a) + (np.array(b) - np.array(a)) * i / sub) for i in range(sub + 1)]
            self.el += [(self.n(u), self.n(v), group) for u, v in zip(q, q[1:])]

    def matrices(self, e):
        i, j, g = e
        p, a, b = self.P[g], np.array(self.nodes[i]), np.array(self.nodes[j])
        L = np.linalg.norm(b - a)
        ex = (b - a) / L
        up = np.array([1.0, 0, 0]) if g == "post" else np.array([-math.sin(PITCH), 0, math.cos(PITCH)])
        ey = np.cross(up, ex); ey /= np.linalg.norm(ey)
        ez = np.cross(ex, ey)
        T = np.kron(np.eye(4), np.array([ex, ey, ez]))
        k = np.zeros((12, 12))
        for d, s in ((0, E * p["A"] / L), (3, G * p["J"] / L)):
            k[np.ix_((d, d + 6), (d, d + 6))] = s * np.array([[1, -1], [-1, 1]])
        for (v, r, I, s) in ((1, 5, p["Iz"], 1), (2, 4, p["Iy"], -1)):
            c = E * I / L ** 3
            k[np.ix_((v, r, v + 6, r + 6), (v, r, v + 6, r + 6))] = c * np.array(
                [[12, 6 * L * s, -12, 6 * L * s], [6 * L * s, 4 * L * L, -6 * L * s, 2 * L * L],
                 [-12, -6 * L * s, 12, -6 * L * s], [6 * L * s, 2 * L * L, -6 * L * s, 4 * L * L]])
        return T, k, L

    def solve(self, area, gsteel, sway):
        """area(x) -> (vertical kPa on plan, wind kPa normal to the slope), both + = up."""
        N = len(self.nodes); K = np.zeros((6 * N, 6 * N)); F = np.zeros(6 * N)
        for e in self.el:
            T, k, L = self.matrices(e)
            d = [6 * e[0] + i for i in range(6)] + [6 * e[1] + i for i in range(6)]
            K[np.ix_(d, d)] += T.T @ k @ T
            w = self.P[e[2]]["A"] * 78.5 * 1.1 * L * gsteel / 2
            F[6 * e[0] + 2] -= w; F[6 * e[1] + 2] -= w
        edges = [MODULE_X[0]] + [(a + b) / 2 for a, b in zip(RAILS_X, RAILS_X[1:])] + [MODULE_X[1]]
        nrm = np.array([-math.sin(PITCH), 0, math.cos(PITCH)])
        for x, a, b in zip(RAILS_X, edges, edges[1:]):
            ids = [self.n((x, y, z_at(x))) for y in np.linspace(*Y_BEAMS, 9)]
            xm = np.linspace(a, b, 21)
            pv, pw = np.mean([area(t)[0] for t in xm]), np.mean([area(t)[1] for t in xm])
            tot = np.array([0, 0, pv]) * (b - a) * MODULE_Y + nrm * pw * (b - a) / math.cos(PITCH) * MODULE_Y
            for m, i in enumerate(ids):
                F[6 * i:6 * i + 3] += tot * (0.5 if m in (0, 8) else 1) / 8
        for x in X_POSTS:
            for y in Y_BEAMS:
                i = self.n((x, y, z_at(x)))
                F[6 * i] += sway[0] / 4; F[6 * i + 1] += sway[1] / 4
        fix = [6 * s + i for s in self.sup for i in range(6 if self.base == "fixed" else 3)]
        free = np.setdiff1d(np.arange(6 * N), fix)
        u = np.zeros(6 * N); u[free] = np.linalg.solve(K[np.ix_(free, free)], F[free])
        R = K @ u - F
        util = {}
        for e in self.el:
            T, k, L = self.matrices(e); p = self.P[e[2]]
            d = [6 * e[0] + i for i in range(6)] + [6 * e[1] + i for i in range(6)]
            f = k @ T @ u[d]
            for o in (0, 6):
                s = abs(f[o]) / p["A"] + abs(f[o + 4]) / (p["Iy"] / (p["h"] / 2)) + abs(f[o + 5]) / (p["Iz"] / (p["b"] / 2))
                util[e[2]] = max(util.get(e[2], 0), s / FD)
        return u.reshape(-1, 6), {s: R[6 * s:6 * s + 6] for s in self.sup}, util


def run(sections=SECTIONS, base="pinned", verbose=True):
    fr = Frame(sections, base)
    dead, live, q = 0.17, 0.30, Q * GW
    mid = (MODULE_X[0] + MODULE_X[1]) / 2
    up = lambda c: (lambda x: (-0.9 * dead, c * q))
    half = lambda c, rear: (lambda x: (-0.9 * dead, 2 * c * q if (x < mid) == rear else 0.0))
    cases = {"gravity": (lambda x: (-1.1 * dead - 1.3 * live, 0), 1.05, (0, 0)),
             "wind down": (lambda x: (-1.1 * dead - 0.9 * 1.3 * live, -0.5 * q), 1.05, (5, 0))}
    for s, n in (((5, 0), "+x"), ((-5, 0), "-x"), ((0, 5), "+y")):
        cases[f"uplift 1.4 {n}"] = (up(1.4), 0.9, s)
    cases["uplift 1.4 rear half"] = (half(1.4, True), 0.9, (5, 0))
    cases["uplift 1.4 front half"] = (half(1.4, False), 0.9, (-5, 0))
    cases["local uplift 2.0"] = (up(2.0), 0.9, (0, 0))
    best = {}; react = []
    for name, (a, gs, sw) in cases.items():
        u, R, util = fr.solve(a, gs, sw)
        for g, v in util.items():
            if v > best.get(g, (0,))[0]: best[g] = (v, name)
        react.append((name, [tuple(round(float(v), 1) for v in r) for r in R.values()]))
    u, _, _ = fr.solve(lambda x: (-dead, 1.4 * Q), 1.0, (5 / GW, 0))
    u2, _, _ = fr.solve(lambda x: (-dead, 1.4 * Q), 1.0, (0, 5 / GW))
    sag = {}
    for g in ("rail", "side"):
        ids = {i for e in fr.el if e[2] == g for i in e[:2]}
        sag[g] = max(abs(u[i][2]) for i in ids) * 1000
    drift = [max(abs(v[:, k])) * 1000 for v, k in ((u, 0), (u2, 1))]
    kg = sum(fr.P[e[2]]["A"] * 7850 * fr.matrices(e)[2] for e in fr.el)
    if verbose:
        print(f"base {base}: q {Q:.2f} kPa characteristic, x{GW} = {q:.2f} kPa; steel {kg:.0f} kg (no plates)")
        for g, (v, n) in best.items(): print(f"  {g:5s} {sections[g]} utilisation {v:.2f} ({n})")
        print(f"  characteristic wind: vertical movement mm {({k: round(float(v), 1) for k, v in sag.items()})}, drift x/y mm {[round(float(d), 1) for d in drift]}")
        print("  support reactions on the steel (Fx Fy Fz Mx My Mz), order rear A, rear B, front A, front B; Fz < 0 = holds down")
        for n, r in react: print("   ", n, r)
    return best, react, kg


if __name__ == "__main__":
    for b in ("pinned", "fixed"):
        run(base=b)
