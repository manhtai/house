"""Screening check of the rear-terrace PV frame: 3D elastic frame and linear buckling, gravity + typhoon wind.

Reads the member list and sections from house_data.json, so rebuild the model first.
Run: uv run --with numpy python check_pergola_frame.py
Not a design. The engineer must replace the wind coefficients, connections and anchors.
Wind basis (as ../rooftop/scripts/wind_loads.py): W0 1.25 kPa, 10-year factor 0.852, terrain B, Gf 0.85,
load factor 2.1. The net canopy coefficients are ASSUMED round values for an open mono-pitch roof
against a wall (blocked on one side). Joints are rigid, post bases pinned, the rear ones at the strap on the wall face. The front posts rest on the parapet cap and
the bearing beam under the roof overhang; both are contacts that only push, so they are solved by iteration.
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
SECTIONS = {**{k: tuple(v) for k, v in FR["sections_h_b_t"].items()}, "cleat": (0.10, 0.05, 0.005), "bracket": (0.20, 0.20, 0.02)}
PURLINS = FR["purlin_x"]
ARRAY_X, ARRAY_Y = (0.92, FR["front_x"]), 4.60  # low to high edge of the modules
E, G, FD = 210e6, 81e6, 235e3 / 1.05
Q = 1.25 * 0.852 * 2.01 * (11.0 / 274.32) ** (2 / 9.5) * 0.85
GW = 2.1
GUST = 41.7 * 3.6  # km/h at 10 m that goes with Q
DEAD, LIVE = 0.17, 0.30
# ASSUMED uneven wind across the width: 1.5 x on one half and 0.5 x on the other; 1.25 / 0.75 when the wind is already
# concentrated on the front or rear half, since both extremes together would double-count the same gust
SKEW, SKEW_HALF = 0.5, 0.25


def props(h, b, t):
    hi, bi = h - 2 * t, b - 2 * t
    am = (h - t) * (b - t)
    return dict(A=h * b - hi * bi, Iy=(b * h ** 3 - bi * hi ** 3) / 12, Iz=(h * b ** 3 - hi * bi ** 3) / 12,
                J=2 * am ** 2 * t / (h + b - 2 * t), Wt=2 * am * t, h=h, b=b)


class Frame:
    def __init__(self, sections=SECTIONS, members=FR["members"]):
        self.P = {k: props(*v) for k, v in sections.items()}
        self.nodes, self.index, self.el, self.tops, self.sup, self.purlin = [], {}, [], [], [], {}
        for name, g, pts in members:
            if g.endswith("post"):
                (x, y, z0), (_, _, z1) = pts[0], pts[1]
                pts = [(x, y, z) for z in np.linspace(z0, z1, 6)] + pts[2:]
                self.sup.append(self.n(pts[0])); self.tops.append(self.n(pts[-1]))
                if g == "rear_post":  # held at the strap on the rear wall face, off the post's axis
                    self.sup[-1] = self.n((FR["strap_x"], y, z0))
                    self.el.append((self.sup[-1], self.n(pts[0]), "bracket"))
            ids = [self.n(p) for p in pts]
            if g == "purlin":
                self.purlin[pts[0][0]] = ids
            self.el += [(a, b, g) for a, b in zip(ids, ids[1:])]
        N = 6 * len(self.nodes)
        self.K, self.m = np.zeros((N, N)), []
        for e in self.el:
            T, k, kg, L, d = self.matrices(e)
            self.K[np.ix_(d, d)] += T.T @ k @ T
            self.m.append((T, k, kg, L, d))
        self.rear = [s for s in self.sup if self.nodes[s][0] < 3]
        self.front = [s for s in self.sup if s not in self.rear]
        self.roof = [self.n(p) for _, g, pts in members if g == "bearing" for p in pts]
        self.inv = {}
        self.kg = sum(self.P[e[2]]["A"] * 7850 * m[3] for e, m in zip(self.el, self.m) if e[2] not in ("cleat", "bracket"))

    def hold(self, down, up):
        """Free DOFs and flexibility with the front posts in `down` standing and the roof points in `up` pressing."""
        key = (frozenset(down), frozenset(up))
        if key not in self.inv:
            fixed = [6 * s + i for s in self.rear for i in range(3)] + [6 * s + i for s in self.front for i in (0, 1)]
            free = np.setdiff1d(np.arange(len(self.K)), fixed + [6 * s + 2 for s in (*down, *up)])
            self.inv[key] = free, np.linalg.inv(self.K[np.ix_(free, free)])
        return self.inv[key]

    def n(self, p):
        key = tuple(round(float(v), 3) for v in p)
        if key not in self.index:
            self.index[key] = len(self.nodes)
            self.nodes.append(tuple(map(float, p)))
        return self.index[key]

    def matrices(self, e):
        i, j, g = e
        p, a, b = self.P[g], np.array(self.nodes[i]), np.array(self.nodes[j])
        L = np.linalg.norm(b - a)
        ex = (b - a) / L
        up = np.array([1.0, 0, 0]) if abs(ex[2]) > 0.98 else np.array([0, 0, 1.0])
        ey = np.cross(up, ex); ey /= np.linalg.norm(ey)
        T = np.kron(np.eye(4), np.array([ex, ey, np.cross(ex, ey)]))
        k, kg = np.zeros((12, 12)), np.zeros((12, 12))
        for d, s in ((0, E * p["A"] / L), (3, G * p["J"] / L)):
            k[np.ix_((d, d + 6), (d, d + 6))] = s * np.array([[1, -1], [-1, 1]])
        for v, r, I, s in ((1, 5, p["Iz"], 1), (2, 4, p["Iy"], -1)):
            f, l = np.ix_((v, r, v + 6, r + 6), (v, r, v + 6, r + 6)), L * s
            k[f] = E * I / L ** 3 * np.array([[12, 6 * l, -12, 6 * l], [6 * l, 4 * L * L, -6 * l, 2 * L * L],
                                              [-12, -6 * l, 12, -6 * l], [6 * l, 2 * L * L, -6 * l, 4 * L * L]])
            kg[f] = 1 / (30 * L) * np.array([[36, 3 * l, -36, 3 * l], [3 * l, 4 * L * L, -3 * l, -L * L],
                                             [-36, -3 * l, 36, -3 * l], [3 * l, -L * L, -3 * l, 4 * L * L]])
        return T, k, kg, L, np.array([6 * n + t for n in (i, j) for t in range(6)])

    def solve(self, area, gsteel, sway, skew=0.0):
        """area(x) -> (vertical kPa on plan, wind kPa normal to the slope), both + = up; skew: more on the B half, less on A."""
        F = np.zeros(len(self.K))
        for e, m in zip(self.el, self.m):
            w = self.P[e[2]]["A"] * 78.5 * 1.1 * m[3] * gsteel / 2
            F[6 * e[0] + 2] -= w; F[6 * e[1] + 2] -= w
        edges = [ARRAY_X[0]] + [(a + b) / 2 for a, b in zip(PURLINS, PURLINS[1:])] + [ARRAY_X[1]]
        nrm = np.array([-math.sin(PITCH), 0, math.cos(PITCH)])
        for ids, a, b in zip(self.purlin.values(), edges, edges[1:]):
            xm = np.linspace(a, b, 21)
            pv, pw = np.mean([area(t)[0] for t in xm]), np.mean([area(t)[1] for t in xm])
            dead, wind = (np.array([0, 0, pv]) * (b - a) * ARRAY_Y, nrm * pw / math.cos(PITCH) * (b - a) * ARRAY_Y)
            for m, i in enumerate(ids):
                side = np.sign(2 * m - len(ids) + 1)
                F[6 * i:6 * i + 3] += (dead + wind * (1 + skew * side)) * (0.5 if m in (0, len(ids) - 1) else 1) / (len(ids) - 1)
        for i in self.tops:
            F[6 * i] += sway[0] / 4; F[6 * i + 1] += sway[1] / 4
        down, press = set(self.front), set(self.roof)
        z = lambda s: 6 * s + 2
        for turn in range(200):
            free, Ki = self.hold(down, press)
            u = np.zeros(len(F)); u[free] = Ki @ F[free]
            R = self.K @ u - F
            # wrong contacts: pulling while closed (kN) or overlapping while open (0.1 mm); one is flipped per turn
            wrong = [(abs(R[z(s)]) if s in on else abs(u[z(s)]) * 1e4, s, on) for sign, on, group in
                     ((1, down, self.front), (-1, press, self.roof)) for s in group
                     if (sign * R[z(s)] < -1e-5 if s in on else sign * u[z(s)] < -1e-6)]
            if not wrong:
                break
            _, s, on = (max if turn < 100 else min)(wrong, key=lambda w: w[0])
            on ^= {s}
        else:
            raise RuntimeError("contacts did not settle")
        util, Kg = {}, np.zeros_like(self.K)
        for e, (T, k, kg, L, d) in zip(self.el, self.m):
            p, f = self.P[e[2]], k @ T @ u[d]
            Kg[np.ix_(d, d)] += T.T @ (kg * f[6]) @ T
            s = max(abs(f[o]) / p["A"] + abs(f[o + 4]) * p["h"] / 2 / p["Iy"] + abs(f[o + 5]) * p["b"] / 2 / p["Iz"] for o in (0, 6))
            s = math.hypot(s, math.sqrt(3) * f[3] / p["Wt"])
            if s / FD > util.get(e[2], (0,))[0]:
                util[e[2]] = (s / FD, self.nodes[e[0]])
        ev = np.linalg.eigvals(-Ki @ Kg[np.ix_(free, free)]).real.max()
        return u.reshape(-1, 6), [R[6 * s:6 * s + 3] for s in self.sup], [R[6 * s + 2] for s in self.roof], util, 1 / ev if ev > 1e-9 else math.inf


def run(sections=SECTIONS, members=FR["members"], verbose=True, wind=1.0, fr=None, skip_unsettled=False, live=LIVE):
    """wind scales the factored wind load, sway included.

    skip_unsettled drops a case whose contacts keep flipping. That happens where the lift just balances the weight, so
    the case is nearly unloaded there; a slightly stronger wind settles it."""
    fr = fr or Frame(sections, members)
    q, mid = Q * GW * wind, sum(ARRAY_X) / 2
    up = lambda c: (lambda x: (-0.9 * DEAD, c * q))
    half = lambda c, rear: (lambda x: (-0.9 * DEAD, 2 * c * q if (x < mid) == rear else 0.0))
    cases = {"gravity": (lambda x: (-1.1 * DEAD - 1.3 * live, 0), 1.05, (0, 0)),
             "wind down": (lambda x: (-1.1 * DEAD - 0.9 * 1.3 * live, -0.5 * q), 1.05, (5, 0)),
             **{f"uplift 1.4 {n}": (up(1.4), 0.9, s) for s, n in (((5, 0), "+x"), ((-5, 0), "-x"), ((0, 5), "+y"), ((0, -5), "-y"))},
             "uplift 1.4 rear half": (half(1.4, True), 0.9, (5, 0)),
             "uplift 1.4 front half": (half(1.4, False), 0.9, (-5, 0)),
             "uplift 1.4 front half, +y": (half(1.4, False), 0.9, (0, 5)),
             "wind down, +y": (lambda x: (-1.1 * DEAD - 0.9 * 1.3 * live, -0.5 * q), 1.05, (0, 5)),
             "local uplift 2.0": (up(2.0), 0.9, (0, 0))}
    cases |= {f"{n}, skew": (*cases[n], SKEW_HALF if "half" in n else SKEW) for n in cases if n.startswith(("uplift 1.4 +x", "uplift 1.4 rear", "uplift 1.4 front", "wind down"))}
    best, lam, react = {}, (math.inf, ""), []
    for name, c in cases.items():
        area, gsteel, sway, *skew = c
        try:
            _, R, roof, util, l = fr.solve(area, gsteel, tuple(wind * v for v in sway), *skew)
        except RuntimeError:
            if not skip_unsettled:
                raise
            react.append((name, None, None))
            continue
        lam = min(lam, (l, name))
        amp = 1 / (1 - 1 / l) if 1 < l < math.inf else 1 if l == math.inf else math.inf
        for g, (v, at) in util.items():
            if v * amp > best.get(g, (0,))[0]:
                best[g] = (v * amp, name, at)
        react.append((name, [tuple(round(float(v), 1) for v in r) for r in R], [round(float(v), 1) + 0.0 for v in roof]))
    if verbose:
        print(f"q {Q:.2f} kPa characteristic, x{GW} = {q:.2f} kPa; steel {fr.kg:.0f} kg (no plates); lowest buckling factor {lam[0]:.1f} ({lam[1]})")
        for g, (v, n, at) in best.items():
            print(f"  {g:12s} {tuple(round(s * 1000, 1) for s in sections[g])} use {v:.2f} ({n}, near {tuple(round(a, 2) for a in at)})")
        for s in ((5 / GW, 0), (0, 5 / GW)):
            u = fr.solve(lambda x: (-DEAD, 1.4 * Q), 1.0, s)[0]
            print(f"  characteristic wind, sway {'x' if s[0] else 'y'}: movement x/y/z mm {[round(float(abs(u[:, k]).max()) * 1000, 1) for k in range(3)]}")
        print("  support reactions on the steel (Fx Fy Fz), order rear A, rear B, front A, front B; Fz < 0 = holds down;\n  then the push up on the roof soffit: total [each front-truss joint, A to B]")
        for n, r, roof in react:
            print("   ", n, r, "| roof", round(-sum(roof), 1), [-v for v in roof])
    return best, react, fr.kg


def gust_limit(members=FR["members"], live=LIVE):
    """Gust (km/h, 10 m) at which the first member reaches its design strength: with the load factor, and with none left."""
    fr, lo, hi = Frame(SECTIONS, members), 0.05, 2.0
    for _ in range(8):
        w = (lo + hi) / 2
        ok = max(v[0] for v in run(members=members, verbose=False, wind=w, fr=fr, skip_unsettled=True, live=live)[0].values()) < 1
        lo, hi = (w, hi) if ok else (lo, w)
    return GUST * lo ** 0.5, GUST * (lo * GW) ** 0.5


if __name__ == "__main__":
    run()
    for what, live in (("nobody on the roof (a storm)", 0), (f"{LIVE} kPa maintenance load on the roof", LIVE)):
        print("{}: first member at its design strength at a gust of {:.0f} km/h with the wind load factor, {:.0f} km/h without".format(what, *gust_limit(live=live)))
