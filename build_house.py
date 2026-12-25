"""Build a 3D model of the house from drawing set 1.KT (SBS, 14.12.23).

Run: Blender --background --python build_house.py -- [--render] [--new-build] [--out DIR]
--new-build routes the solar cables as if the house were still to be built (concealed conduits) and writes to
dist/new-build, so the outputs for the real, finished house stay untouched.
Coordinates in metres: X runs from the rear boundary (0) to the street (20),
Y from grid A (0) to grid B (5), Z = 0 at finished floor level 1 (±0.000).
"""
import math
import os
import sys

import bpy

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
ARGS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
NEW_BUILD = "--new-build" in ARGS
if "--out" in ARGS:
    OUT_DIR = os.path.abspath(ARGS[ARGS.index("--out") + 1])
elif NEW_BUILD:
    OUT_DIR = os.path.join(OUT_DIR, "dist", "new-build")
os.makedirs(OUT_DIR, exist_ok=True)

L1, L2, L3, LR = 0.0, 3.9, 7.5, 11.1
SLAB = 0.15
TOP = 12.2  # main-roof parapets (KT-04: H 1100 above +11.100)
FT_TOP = 12.0  # front-terrace side walls (KT-04: H 900 above +11.100)

# grid axes along X
X5, X4, X3, X2, X1, XF = 1.15, 5.4, 7.8, 10.35, 15.5, 20.0

# ---------------------------------------------------------------- scene setup
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.unit_settings.system = "METRIC"

COLLS = {}


def coll(name):
    if name not in COLLS:
        c = bpy.data.collections.new(name)
        scene.collection.children.link(c)
        COLLS[name] = c
    return COLLS[name]


# ---------------------------------------------------------------- materials
MATS = {}


def mat(name, color, rough=0.7, metal=0.0, transmission=0.0, alpha=1.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    bsdf = m.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Roughness"].default_value = rough
    bsdf.inputs["Metallic"].default_value = metal
    if transmission:
        bsdf.inputs["Transmission Weight"].default_value = transmission
        bsdf.inputs["IOR"].default_value = 1.45
    if alpha < 1.0:
        bsdf.inputs["Alpha"].default_value = alpha
    m.diffuse_color = (*color, alpha)
    MATS[name] = m
    return m


mat("white", (0.90, 0.90, 0.88), 0.85)
mat("seal_grey", (0.62, 0.63, 0.63), 0.85)
mat("stone", (0.22, 0.22, 0.23), 0.9)
mat("shaft", (0.86, 0.62, 0.70), 0.85)
mat("wood", (0.42, 0.24, 0.11), 0.55)
mat("metal", (0.06, 0.06, 0.07), 0.4, 0.7)
mat("glass", (0.75, 0.85, 0.9), 0.03, 0.0, 1.0, 0.25)
mat("floor", (0.82, 0.80, 0.76), 0.35)
mat("terrace", (0.55, 0.55, 0.54), 0.8)
mat("paver", (0.40, 0.38, 0.36), 0.9)
mat("concrete", (0.58, 0.58, 0.57), 0.95)
mat("grass", (0.18, 0.32, 0.10), 1.0)
mat("asphalt", (0.10, 0.10, 0.11), 0.95)
mat("fabric", (0.55, 0.52, 0.48), 0.9)
mat("furniture", (0.70, 0.62, 0.50), 0.6)
mat("pv", (0.03, 0.06, 0.16), 0.15, 0.3)
mat("aluminium", (0.75, 0.76, 0.78), 0.35, 0.8)
mat("steel", (0.12, 0.12, 0.13), 0.5, 0.6)
mat("sheet", (0.55, 0.57, 0.6), 0.5, 0.4)
mat("cable_service", (0.12, 0.12, 0.13), 0.6)
mat("cable_ac", (0.80, 0.12, 0.10), 0.5)
mat("cable_dc", (0.98, 0.55, 0.05), 0.5)
mat("cable_battery", (0.50, 0.22, 0.75), 0.5)
mat("cable_earth", (0.25, 0.62, 0.22), 0.5)
mat("polycarbonate", (0.82, 0.88, 0.94), 0.1, 0.0, 0.6, 0.35)
mat("shade", (0.88, 0.89, 0.88), 0.6)
mat("battery", (0.62, 0.68, 0.74), 0.4)
mat("inverter", (0.16, 0.17, 0.19), 0.4)
mat("rc_beam", (0.95, 0.20, 0.02), 0.6)
mat("rc_post", (0.60, 0.02, 0.85), 0.6)
mat("rc_cap", (0.60, 0.02, 0.85), 0.6)


# ---------------------------------------------------------------- geometry helpers
def box(name, x0, x1, y0, y1, z0, z1, material, collection, holes=(), tags=(), kind=None):
    """Axis-aligned box; holes are boxes subtracted from it."""
    x0, x1 = sorted((x0, x1))
    y0, y1 = sorted((y0, y1))
    z0, z1 = sorted((z0, z1))
    verts = [(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]
    faces = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.update()
    ob = bpy.data.objects.new(name, me)
    coll(collection).objects.link(ob)
    if holes:
        cutters = []
        for i, h in enumerate(holes):
            c = box(f"{name}_cut{i}", *h, material, collection)
            c.hide_render = True
            mod = ob.modifiers.new(f"cut{i}", "BOOLEAN")
            mod.operation = "DIFFERENCE"
            mod.solver = "EXACT"
            mod.object = c
            cutters.append(c)
        dg = bpy.context.evaluated_depsgraph_get()
        new_me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
        ob.modifiers.clear()
        ob.data = new_me
        bpy.data.meshes.remove(me)
        for c in cutters:
            cm = c.data
            bpy.data.objects.remove(c)
            bpy.data.meshes.remove(cm)
    ob.data.materials.clear()
    ob.data.materials.append(MATS[material])
    for t in tags:
        ob[t] = True
    ob["layer"] = collection
    if kind:
        ob["kind"] = kind
    return ob


def recenter(ob):
    """Move the object origin to its bounding-box centre so it rotates in place."""
    from mathutils import Matrix, Vector
    vs = [v.co for v in ob.data.vertices]
    c = Vector([(min(v[i] for v in vs) + max(v[i] for v in vs)) / 2 for i in range(3)])
    ob.data.transform(Matrix.Translation(-c))
    ob.location = c


def win_x(name, xc, y0, y1, z0, z1, collection, panels=1, depth=0.06, tags=()):
    """Window/door frame with glass in a wall whose normal is X."""
    f = 0.05
    xa, xb = xc - depth / 2, xc + depth / 2
    box(f"{name}_fb", xa, xb, y0, y1, z0, z0 + f, "metal", collection, tags=tags)
    box(f"{name}_ft", xa, xb, y0, y1, z1 - f, z1, "metal", collection, tags=tags)
    box(f"{name}_fl", xa, xb, y0, y0 + f, z0, z1, "metal", collection, tags=tags)
    box(f"{name}_fr", xa, xb, y1 - f, y1, z0, z1, "metal", collection, tags=tags)
    w = (y1 - y0) / panels
    for i in range(1, panels):
        y = y0 + i * w
        box(f"{name}_m{i}", xa, xb, y - f / 2, y + f / 2, z0, z1, "metal", collection, tags=tags)
    box(f"{name}_g", xc - 0.005, xc + 0.005, y0 + f, y1 - f, z0 + f, z1 - f, "glass", collection, tags=tags)


def win_y(name, yc, x0, x1, z0, z1, collection, panels=1, depth=0.06, tags=()):
    """Window/door frame with glass in a wall whose normal is Y."""
    f = 0.05
    ya, yb = yc - depth / 2, yc + depth / 2
    box(f"{name}_fb", x0, x1, ya, yb, z0, z0 + f, "metal", collection, tags=tags)
    box(f"{name}_ft", x0, x1, ya, yb, z1 - f, z1, "metal", collection, tags=tags)
    box(f"{name}_fl", x0, x0 + f, ya, yb, z0, z1, "metal", collection, tags=tags)
    box(f"{name}_fr", x1 - f, x1, ya, yb, z0, z1, "metal", collection, tags=tags)
    w = (x1 - x0) / panels
    for i in range(1, panels):
        x = x0 + i * w
        box(f"{name}_m{i}", x - f / 2, x + f / 2, ya, yb, z0, z1, "metal", collection, tags=tags)
    box(f"{name}_g", x0 + f, x1 - f, yc - 0.005, yc + 0.005, z0 + f, z1 - f, "glass", collection, tags=tags)


def bars_y(name, x0, x1, y0, y1, z0, z1, spacing, bar, collection, material="metal", tags=()):
    """Vertical bars spread along Y, plus top and bottom rails."""
    n = max(1, int((y1 - y0) / spacing))
    for i in range(n + 1):
        y = y0 + i * (y1 - y0) / n
        box(f"{name}_{i}", x0, x1, y - bar / 2, y + bar / 2, z0, z1, material, collection, tags=tags)
    box(f"{name}_top", x0, x1, y0, y1, z1, z1 + 0.04, material, collection, tags=tags)


def stair(name, z0, z1, collection):
    """U-shaped stair in the core between grids 3 and 2: flight A rises along +Y
    at x 9.45-10.35, landing at the B side, flight B returns along -Y at x 7.8-8.7."""
    n = 22
    r = (z1 - z0) / n
    t = 0.25
    ys = 1.35
    th = 0.12
    for i in range(1, 11):
        top = z0 + i * r
        box(f"{name}_a{i}", 9.45, 10.35, ys + (i - 1) * t, ys + i * t, top - r - th, top, "floor", collection)
    zl = z0 + 11 * r
    box(f"{name}_landing", 7.8, 10.35, ys + 10 * t, 4.8, zl - 0.15, zl, "floor", collection)
    for j in range(1, 11):
        top = z0 + (11 + j) * r
        ya = ys + 10 * t - j * t
        box(f"{name}_b{j}", 7.8, 8.7, ya, ya + t, top - r - th, top, "floor", collection)
    # balusters + handrail on the well side of each flight
    for i in range(0, 11):
        top = z0 + i * r
        y = ys + i * t
        box(f"{name}_ra{i}", 9.43, 9.47, y, y + 0.02, top, top + 0.9, "metal", collection)
        topb = z0 + (11 + i) * r
        yb = ys + 10 * t - i * t
        box(f"{name}_rb{i}", 8.68, 8.72, yb - 0.02, yb, topb, topb + 0.9, "metal", collection)
    for i in range(10):
        top = z0 + (i + 1) * r
        box(f"{name}_ha{i}", 9.42, 9.48, ys + i * t, ys + (i + 1) * t, top + 0.88, top + 0.92, "wood", collection)
        topb = z0 + (12 + i) * r
        yb = ys + 10 * t - (i + 1) * t
        box(f"{name}_hb{i}", 8.67, 8.73, yb, yb + t, topb + 0.88, topb + 0.92, "wood", collection)


STAIR_HOLE = (7.8, 10.35, 1.35, 4.8)
LIGHTWELL_HOLE = (7.95, 10.2, 0.2, 0.7)


def slab_holes(z0, z1, holes):
    return [(a, b, c, d, z0 - 0.01, z1 + 0.01) for a, b, c, d in holes]


B = ("side_B",)

# ================================================================= SITE
S = "Site"
box("ground", -10, 40, -15, 20, -0.6, -0.46, "grass", S)
box("sidewalk", XF, 24.5, -15, 20, -0.6, -0.45, "paver", S)
box("road", 24.5, 40, -15, 20, -0.6, -0.55, "asphalt", S)
box("lightwell_floor", 0.15, X5, 0.2, 4.8, -0.46, -0.15, "paver", S)
# KT-01: the porch (-0.050) is L-shaped: a 500 strip along the front wall, widening to grid 1 on the B side,
# where a 12% motorbike ramp runs down to the yard (-0.350); a 250 step joins the two on the A side
box("porch_floor", 14.3, 14.8, 0.2, 4.8, -0.46, -0.05, "floor", S)
box("porch_floor_ramp_head", 14.8, X1, 3.2, 4.8, -0.46, -0.05, "floor", S)
box("porch_step", 14.8, 15.05, 0.2, 3.2, -0.46, -0.20, "floor", S)
box("yard_floor", 15.05, 19.85, 0.15, 4.85, -0.46, -0.35, "paver", S)
box("gate_threshold", 19.85, XF, 0.0, 5.0, -0.46, -0.35, "paver", S)

# KT-01: rear fence H 2500 above the light well (-0.150), with a steel door DTH (910 x 2500)
box("rear_fence", 0, 0.15, 0, 5, -0.45, 2.35, "white", S, holes=[(-0.05, 0.2, 0.55, 1.46, -0.16, 2.35)])
box("rear_fence_door_DTH", 0.05, 0.09, 0.55, 1.46, -0.15, 2.35, "metal", S)
box("lightwell_wall_A", 0.15, X5, 0, 0.2, -0.45, 2.35, "white", S)
box("lightwell_wall_B", 0.15, X5, 4.8, 5.0, -0.45, 2.35, "white", S, tags=B)
# steel canopy over the light well (mái che khung thép 03, KT-07/10/41): 50x100 frame, 20x40 slats, 10 mm polycarbonate
CANOPY3_Z = 3.5
for j, y in enumerate((0.0, 4.95)):
    box(f"rear_canopy_post_{j}", 0.0, 0.1, y, y + 0.05, 2.35, CANOPY3_Z, "metal", S)
for name, x0, x1, y0, y1 in (("rear", 0, 0.05, 0, 5), ("house", X5 - 0.05, X5, 0, 5),
                             ("A", 0.05, X5 - 0.05, 0, 0.05), ("B", 0.05, X5 - 0.05, 4.95, 5)):
    box(f"rear_canopy_beam_{name}", x0, x1, y0, y1, CANOPY3_Z, CANOPY3_Z + 0.1, "metal", S, kind="pergola")
for i in range(48):
    y = 0.15 + i * 0.1
    box(f"rear_canopy_slat_{i}", 0.05, X5 - 0.05, y - 0.01, y + 0.01, CANOPY3_Z + 0.06, CANOPY3_Z + 0.1, "metal", S, kind="pergola")
box("rear_canopy_polycarbonate_10mm", 0, X5, 0, 5, CANOPY3_Z + 0.1, CANOPY3_Z + 0.11, "polycarbonate", S, kind="pergola")
# owner: the sewer runs in the ~1 m strip behind the house; its exact position and level are assumed
box("rear_sewer_strip", -1.0, 0, 0, 5, -0.46, -0.45, "paver", S)

# KT-01 / KT-37: 150 brick yard walls from grid 1 to the street, H 2800 above the yard (-0.350)
YARD_TOP = -0.35 + 2.8
box("yard_wall_A", X1, 19.85, 0, 0.15, -0.45, YARD_TOP, "white", S)
box("yard_wall_B", X1, 19.85, 4.85, 5.0, -0.45, YARD_TOP, "white", S, tags=B)

# street frame + gates (cổng DC, KT-37): 5000 x 2900 frame, main gate DC 3000, a 300 pier, side gate DC' 910,
# leaves 2400 high on a 100 sill, opening out to the sidewalk
GATE_MAIN = (0.3, 3.3)
GATE_SIDE = (3.6, 4.51)
GZ = (-0.35, -0.35 + 2.4)
box("gate_frame", 19.85, XF, 0, 5, -0.45, YARD_TOP, "white", S, holes=[
    (19.8, 20.05, *GATE_MAIN, GZ[0], GZ[1]),
    (19.8, 20.05, *GATE_SIDE, GZ[0], GZ[1]),
])
for gname, (ga, gb) in (("gate_main", GATE_MAIN), ("gate_side", GATE_SIDE)):
    box(f"{gname}_frame_b", 19.9, 19.96, ga, gb, GZ[0], GZ[0] + 0.05, "metal", S)
    box(f"{gname}_frame_t", 19.9, 19.96, ga, gb, GZ[1] - 0.05, GZ[1], "metal", S)
    for k, z in enumerate((0.25, 1.35)):
        box(f"{gname}_rail{k}", 19.9, 19.96, ga, gb, z - 0.025, z + 0.025, "metal", S)
    box(f"{gname}_panel_lo", 19.92, 19.94, ga, gb, GZ[0] + 0.05, 0.25, "metal", S)
    n = int((gb - ga) / 0.22)
    for i in range(n + 1):
        y = ga + i * (gb - ga) / n
        h = GZ[1] - 0.05 - (0.45 if i % 3 == 1 else 0.0)
        box(f"{gname}_slat{i}", 19.89, 19.97, y - 0.04, y + 0.04, 0.25, h, "metal", S)

# steel pergola over the front yard (mái che khung thép 01, KT-40): 4500 x 5000 box-section frame (50x100) on
# four 400 posts standing on the yard-wall tops, 20x40 slats at 80 mm, 10 mm polycarbonate on top
P1 = "Site"
PG1_Z = YARD_TOP + 0.4
for i, x in enumerate((16.1, 19.4)):
    for j, (y0, y1) in enumerate(((0.025, 0.125), (4.875, 4.975))):
        box(f"pergola1_post_{i}{j}", x - 0.025, x + 0.025, y0, y1, YARD_TOP, PG1_Z, "metal", P1)
for name, x0, x1 in (("back", X1, X1 + 0.05), ("mid", 17.05, 17.1), ("front", XF - 0.05, XF)):
    box(f"pergola1_beam_{name}", x0, x1, 0.0, 5.0, PG1_Z, PG1_Z + 0.1, "metal", P1)
for name, y0, y1 in (("A", 0.0, 0.05), ("B", 4.95, 5.0)):
    box(f"pergola1_beam_{name}", X1, XF, y0, y1, PG1_Z, PG1_Z + 0.1, "metal", P1)
for i in range(int(1.45 / 0.08)):
    x = X1 + 0.09 + i * 0.08
    box(f"pergola1_slat_x{i}", x - 0.01, x + 0.01, 0.05, 4.95, PG1_Z + 0.06, PG1_Z + 0.1, "metal", P1, kind="pergola")
for i in range(int(4.85 / 0.08)):
    y = 0.09 + i * 0.08
    box(f"pergola1_slat_y{i}", 17.1, XF - 0.05, y - 0.01, y + 0.01, PG1_Z + 0.06, PG1_Z + 0.1, "metal", P1, kind="pergola")
box("pergola1_polycarbonate_10mm", X1, XF, 0.0, 5.0, PG1_Z + 0.1, PG1_Z + 0.11, "polycarbonate", P1, kind="pergola")

# KT-01: brick planter along the B yard wall, H 300 above the yard
box("yard_planter", X1, 19.85, 4.51, 4.85, -0.35, -0.05, "stone", S)


def wedge(name, x0, x1, y0, y1, z_lo, z_hi, material, collection):
    """Ramp falling from z_hi at x0 to z_lo at x1, on a base at z_lo - 0.1."""
    zb = z_lo - 0.1
    verts = [(x0, y0, zb), (x1, y0, zb), (x1, y1, zb), (x0, y1, zb),
             (x0, y0, z_hi), (x1, y0, z_lo), (x1, y1, z_lo), (x0, y1, z_hi)]
    faces = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (2, 3, 7, 6), (1, 2, 6, 5), (3, 0, 4, 7)]
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.update()
    ob = bpy.data.objects.new(name, me)
    coll(collection).objects.link(ob)
    me.materials.append(MATS[material])
    ob["layer"] = collection
    return ob


wedge("yard_ramp_12pct", X1, 18.0, 3.2, 4.51, -0.35, -0.05, "paver", S)

# ================================================================= FLOOR 1
F = "Floor 1"
box("f1_slab", X5, 14.3, 0.2, 4.8, -0.45, L1, "floor", F)
box("f1_wall_A", X5, X1, 0, 0.2, -0.45, L2, "white", F)
box("f1_wall_B", X5, X1, 4.8, 5.0, -0.45, L2, "white", F, tags=B)
# rear wall: bedroom 01 opens onto the light well through sliding door D3 (2200 x 2700); WC 01 window SW
# (800 x 500, sill 2100)
box("f1_rear_wall", X5, 1.35, 0.2, 4.8, L1, L2 - SLAB, "white", F, holes=[
    (1.1, 1.4, 2.225, 4.425, L1 - 0.01, 2.7),
    (1.1, 1.4, 0.7, 1.5, 2.1, 2.6),
])
win_x("f1_D3", 1.25, 2.225, 4.425, L1, 2.7, F, panels=2)
win_x("f1_rear_win_wc", 1.25, 0.7, 1.5, 2.1, 2.6, F)

# front wall with D1 (3600 x 2700 folding door)
box("f1_front_wall", 14.1, 14.3, 0.2, 4.8, L1, L2 - SLAB, "seal_grey", F, holes=[
    (14.05, 14.35, 0.7, 4.3, L1 - 0.01, 2.7),
])
win_x("f1_D1", 14.2, 0.7, 4.3, L1, 2.7, F, panels=4)

# bedroom 01 (parents) + WC 01
box("f1_bed_wall_x", 5.35, 5.5, 1.85, 4.8, L1, L2 - SLAB, "white", F)
box("f1_bed_wall_y", 1.35, 5.5, 1.7, 1.85, L1, L2 - SLAB, "white", F, holes=[
    (4.39, 5.3, 1.65, 1.9, L1 - 0.01, 2.2),
])
box("f1_wc_wall", 4.05, 4.15, 0.2, 1.7, L1, L2 - SLAB, "white", F, holes=[
    (4.0, 4.2, 0.86, 1.65, L1 - 0.01, 2.2),
])
stair("f1_stair", L1, L2, F)

# furniture (indicative)
box("f1_bed", 2.0, 4.1, 2.6, 4.2, L1, L1 + 0.45, "fabric", F)
box("f1_kitchen_counter", 5.6, 7.6, 0.2, 0.8, L1, L1 + 0.85, "furniture", F)
box("f1_kitchen_upper", 5.6, 7.6, 0.2, 0.55, 1.5, 2.3, "furniture", F)
box("f1_dining_table", 5.9, 7.5, 2.5, 3.4, 0.72, 0.76, "furniture", F)
box("f1_sofa", 11.0, 13.2, 4.0, 4.8, L1, L1 + 0.8, "fabric", F, tags=B)
box("f1_tv_console", 11.0, 13.2, 0.2, 0.6, L1, L1 + 0.5, "furniture", F)

# ================================================================= FLOOR 2
F = "Floor 2"
# KT-02/03/09: on the A side the front is one flat wall at x 16.2-16.4 (WC 02 window wall, then the floor-3
# parapet), with an open void in front of it up to the sky, between the stone fin (wall A) and the white box
# side (y 1.7-1.9); the box opening is y 1.9-4.8
WC2_FRONT = (16.2, 16.4)
RECESS_Y = (0.2, 1.7)
BOX_JAMB_A = (1.7, 1.9)
RECESS_HOLE = (WC2_FRONT[1], 16.95, *RECESS_Y)
box("f2_slab", X5, 16.9, 0.2, 4.8, L2 - SLAB, L2, "floor", F,
    holes=slab_holes(L2 - SLAB, L2, [STAIR_HOLE, LIGHTWELL_HOLE, RECESS_HOLE]))
box("f2_wall_A", X5, 16.9, 0, 0.2, L2, L3, "white", F)
box("f2_wall_B", X5, 16.9, 4.8, 5.0, L2, L3, "white", F, tags=B)
# rear wall: bedroom 03 window S3 (1600 x 1800, sill 900), WC 03 window SW' (800 x 1700, sill 900)
box("f2_rear_wall", X5, 1.35, 0.2, 4.8, L2, L3 - SLAB, "white", F, holes=[
    (1.1, 1.4, 2.8, 4.4, L2 + 0.9, L2 + 2.7),
    (1.1, 1.4, 0.675, 1.475, L2 + 0.9, L2 + 2.6),
])
win_x("f2_S3", 1.25, 2.8, 4.4, L2 + 0.9, L2 + 2.7, F, panels=2)
win_x("f2_rear_win_wc", 1.25, 0.675, 1.475, L2 + 0.9, L2 + 2.6, F)

# bedroom 03 (child), WC 03, laundry
box("f2_bed3_wall_x", 5.3, 5.4, 0.2, 4.8, L2, L3 - SLAB, "white", F, holes=[
    (5.25, 5.45, 1.95, 2.86, L2 - 0.01, L2 + 2.2),
    (5.25, 5.45, 0.9, 1.7, L2 - 0.01, L2 + 2.2),
])
box("f2_bed3_wall_y", 1.35, 5.3, 1.7, 1.85, L2, L3 - SLAB, "white", F)
box("f2_wc3_wall", 4.05, 4.15, 0.2, 1.7, L2, L3 - SLAB, "white", F, holes=[
    (4.0, 4.2, 0.9, 1.65, L2 - 0.01, L2 + 2.2),
])

# master bedroom 02, WC 02, balcony
# KT-02: the wall between the master bedroom / balcony and WC 02 runs on to the front as the box's A side
box("f2_master_wall_x", 10.35, 10.5, BOX_JAMB_A[1], 4.8, L2, L3 - SLAB, "white", F)
box("f2_master_wall_y", 10.35, 16.9, *BOX_JAMB_A, L2, L3 - SLAB, "white", F, holes=[
    (11.15, 12.06, BOX_JAMB_A[0] - 0.05, BOX_JAMB_A[1] + 0.05, L2 - 0.01, L2 + 2.2),
])
box("f2_wc2_wall", 13.7, 13.8, 0.2, BOX_JAMB_A[0], L2, L3 - SLAB, "white", F, holes=[
    (13.65, 13.85, 0.6, 1.35, L2 - 0.01, L2 + 2.2),
])
box("f2_master_front", 15.3, 15.5, BOX_JAMB_A[1], 4.8, L2, L3 - SLAB, "seal_grey", F, holes=[
    (15.25, 15.55, 2.35, 4.35, L2 - 0.01, L2 + 2.7),
])
win_x("f2_D2", 15.4, 2.35, 4.35, L2, L2 + 2.7, F, panels=2)

# WC 02 front wall with window S1 and timber lap-siding over the A-side bay
box("f2_wc2_front", *WC2_FRONT, 0.2, BOX_JAMB_A[0], L2, L3 - SLAB, "white", F, holes=[
    (WC2_FRONT[0] - 0.05, WC2_FRONT[1] + 0.05, 0.5, 1.4, L2 + 0.9, L2 + 2.6),
])
win_x("f2_S1", WC2_FRONT[1] - 0.02, 0.5, 1.4, L2 + 0.9, L2 + 2.6, F)
box("f2_recess_edge", WC2_FRONT[0], WC2_FRONT[1], 0.2, RECESS_Y[1], L2 - 0.4, L2, "white", F)
box("f2_box_jamb_A", WC2_FRONT[1], 16.9, *BOX_JAMB_A, L2 - 0.4, L3 + 0.9, "white", F)
box("f2_wood_cladding", WC2_FRONT[1], WC2_FRONT[1] + 0.04, 0.23, RECESS_Y[1], L2 - 0.4, L3 + 0.9, "wood", F, holes=[
    (WC2_FRONT[1] - 0.05, WC2_FRONT[1] + 0.1, 0.5, 1.4, L2 + 0.9, L2 + 2.6),
])
box("f2_fin_inner_stone", WC2_FRONT[1], 16.9, 0.2, 0.23, L2 - 0.4, FT_TOP, "stone", F)
for i in range(int((L3 + 0.9 - L2 + 0.4) / 0.12)):
    z = L2 - 0.4 + i * 0.12
    if not (L2 + 0.85 < z < L2 + 2.65):
        box(f"f2_wood_lap{i}", WC2_FRONT[1] + 0.04, WC2_FRONT[1] + 0.06, 0.23, RECESS_Y[1], z, z + 0.02, "wood", F)

# white box frame around the balcony (KT-09): flush with the floor-2 front at x 16.9, from +3.500 to the top
# of the floor-3 parapet (+8.400); opening y 1.9-4.8 up to +7.100, timber soffit; railing 855 on a 100 curb
# the side walls over the porch reach down to the bottom of the facade, past the end of the floor-1 walls
box("f2_wall_A_porch_edge", X1, 16.9, 0, 0.2, L2 - 0.4, L2, "white", F)
box("f2_wall_B_porch_edge", X1, 16.9, 4.8, 5.0, L2 - 0.4, L2, "white", F, tags=B)
box("f2_box_bottom", 16.7, 16.9, BOX_JAMB_A[1], 4.8, L2 - 0.4, L2 - SLAB, "white", F)
box("f2_box_head", 16.7, 16.9, BOX_JAMB_A[1], 4.8, 7.1, L3, "white", F)
box("f2_box_beam", 15.5, 16.7, BOX_JAMB_A[1], 4.8, 7.1, L3 - SLAB, "white", F)
box("f2_box_soffit", 15.5, 16.7, BOX_JAMB_A[1], 4.8, 7.06, 7.1, "wood", F)
box("f2_balcony_curb", 16.75, 16.9, BOX_JAMB_A[1], 4.8, L2, L2 + 0.1, "white", F)
bars_y("f2_balcony_rail", 16.8, 16.84, BOX_JAMB_A[1] + 0.05, 4.75, L2 + 0.1, L2 + 0.855, 0.12, 0.03, F)

stair("f2_stair", L2, L3, F)
box("f2_guard", 8.7, 9.45, 1.33, 1.35, L2, L2 + 0.95, "glass", F)
box("f2_bed3", 2.0, 4.1, 2.6, 4.2, L2, L2 + 0.45, "fabric", F)
box("f2_master_bed", 12.0, 14.0, 2.8, 4.6, L2, L2 + 0.45, "fabric", F)

# ================================================================= FLOOR 3
F = "Floor 3"
box("f3_slab", X5, 16.9, 0.2, 4.8, L3 - SLAB, L3, "terrace", F,
    holes=slab_holes(L3 - SLAB, L3, [STAIR_HOLE, LIGHTWELL_HOLE, RECESS_HOLE]))

# rear terrace (sân thượng) with 920 parapets
box("f3_rear_parapet", X5, 1.3, 0, 5, L3, L3 + 0.92, "white", F)
box("f3_rear_parapet_A", 1.3, 5.9, 0, 0.15, L3, L3 + 0.92, "white", F)
box("f3_rear_parapet_B", 1.3, 5.9, 4.85, 5.0, L3, L3 + 0.92, "white", F, tags=B)

box("f3_wall_A", 6.5, 13.45, 0, 0.2, L3, LR - SLAB, "white", F)
box("f3_wall_B", 6.5, 13.45, 4.8, 5.0, L3, LR - SLAB, "white", F, tags=B)
box("f3_wall_B_rear_return", 5.9, 6.3, 4.8, 5.0, L3, 10.65, "white", F, tags=B)  # KT floor-3 plans: 400 x 200 under the overhang
# rear wall sits 400 behind the roof edge (x 5.9), so the roof overhangs the terrace
# D4 to the rear terrace; the storage room has window S4 (800 x 1800, sill 900), not a door (KT-36)
box("f3_rear_wall", 6.3, 6.5, 0.5, 5.0, L3, 10.7, "white", F, holes=[
    (6.25, 6.55, 0.5, 1.46, L3 - 0.01, L3 + 2.7),
    (6.25, 6.55, 3.025, 3.825, L3 + 0.9, L3 + 2.7),
])
win_x("f3_D4", 6.4, 0.5, 1.46, L3, L3 + 2.7, F)
win_x("f3_S4", 6.4, 3.025, 3.825, L3 + 0.9, L3 + 2.7, F)

# storage (kho), door opens onto the rear terrace
box("f3_kho_wall_y", 6.3, 7.65, 1.95, 2.1, L3, LR - SLAB, "white", F, holes=[
    (6.6, 7.4, 1.9, 2.15, L3 - 0.01, L3 + 2.2),
])
box("f3_kho_wall_stair", 7.65, 7.8, 1.95, 4.8, L3, LR - SLAB, "white", F)

# altar room (phòng thờ)
box("f3_altar_wall_x", 10.35, 10.55, 2.1, 4.8, L3, LR - SLAB, "white", F)
box("f3_altar_front", 13.25, 13.45, 0.2, 4.8, L3, LR - SLAB, "white", F, holes=[
    (13.2, 13.5, 0.5, 1.4, L3 + 0.9, L3 + 2.7),
    (13.2, 13.5, 2.35, 4.35, L3 - 0.01, L3 + 2.7),
])
win_x("f3_S2", 13.35, 0.5, 1.4, L3 + 0.9, L3 + 2.7, F)
win_x("f3_D2", 13.35, 2.35, 4.35, L3, L3 + 2.7, F, panels=2)
box("f3_altar", 10.6, 11.1, 2.9, 4.5, L3, L3 + 1.2, "wood", F)

# front terrace: side walls H 900 above the roof slab (+12.000, KT-04), clad in dark grey stone (đá ong xám,
# KT-09 / KT-10); parapet + planter at the front
box("f3_front_wall_A", 13.45, 16.9, 0, 0.2, L3, FT_TOP, "stone", F)
box("f3_front_wall_B", 13.45, 16.9, 4.8, 5.0, L3, FT_TOP, "stone", F, tags=B)
box("f3_stone_fin_face", 16.9, 16.93, 0, 0.2, L2 - 0.4, FT_TOP, "stone", F)
box("f3_front_parapet", 16.7, 16.9, BOX_JAMB_A[1], 4.8, L3, L3 + 0.9, "white", F)
box("f3_front_parapet_A", *WC2_FRONT, 0.2, BOX_JAMB_A[0], L3, L3 + 0.9, "white", F)
box("f3_planter", 16.2, 16.7, BOX_JAMB_A[1], 4.8, L3, L3 + 0.5, "white", F)

box("f3_guard", 8.7, 10.35, 1.33, 1.35, L3, L3 + 0.95, "glass", F)

# ================================================================= MEP equipment (3.ME)
box("ac_outdoor_OD01_T1", 0.75, 1.05, 1.6, 2.4, -0.15, 0.4, "white", "Floor 1", kind="ac_outdoor_unit")
# new build: one larger board also holds the bypass switch and the grid-only section
box("main_switchboard_TD_T1", 13.25 if NEW_BUILD else 13.55, 13.95, 0.2, 0.32, 1.25, 2.05 if NEW_BUILD else 1.85, "metal", "Floor 1",
    kind="electrical_panel")
# ME sheet E 02/03: the floor boards stack at the front face of the stair core, fed from TD-T1 (E 11)
box("sub_board_TD_T2", 10.40, 10.80, 1.73, 1.85, L2 + 1.2, L2 + 1.8, "metal", "Floor 2", kind="electrical_panel")
box("sub_board_TD_T3", 10.35, 10.75, 1.98, 2.10, L3 + 1.1, L3 + 1.7, "metal", "Floor 3", kind="electrical_panel")

# ================================================================= service shafts (hộp gen), KT dimension plans
# Brick boxes with a hollow core; none of them is an electrical riser (the ME runs power in wall conduits
# via the TD-T2 / TD-T3 stack at the stair core).
SHAFTS = []


def shaft(name, x0, x1, y0, y1, z0, z1, collection, hollow, carries):
    box(name, x0, x1, y0, y1, z0, z1, "shaft", collection,
        holes=[(hollow[0], hollow[1], hollow[2], hollow[3], z0 - 0.01, z1 + 0.01)], kind="service_shaft")
    SHAFTS.append({"name": name, "bbox": [[x0, y0, z0], [x1, y1, z1]],
                   "hollow_xy": [round(v, 3) for v in hollow], "carries": carries})


shaft("f1_wc1_service_shaft", 1.35, 1.92, 0.2, 0.4, L1, L2 - SLAB, "Floor 1", (1.45, 1.82, 0.19, 0.3),
      "WC 01 soil / waste drops (rear A corner)")
shaft("f2_wc3_service_shaft", 1.35, 1.92, 0.2, 0.4, L2, L3 - SLAB, "Floor 2", (1.45, 1.82, 0.19, 0.3),
      "WC 03 soil / waste drops, stacked over WC 01")
shaft("f3_service_shaft", 5.9, 6.5, 0.0, 0.5, L3, LR - SLAB, "Floor 3", (6.0, 6.4, 0.2, 0.4),
      "rear-terrace corner under the roof overhang (roof drainage) and the floor-2 AC pipes (bedroom 03, SHC) up to the roof "
      "units; full height to the roof slab")
shaft("f1_porch_service_shaft", 14.3, 15.4, 0.2, 0.4, L1, L2 - SLAB, "Floor 1", (14.4, 15.3, 0.19, 0.3),
      "drain stacks from WC 02 and the front terrace down to the ground drain (porch, wall A)")
shaft("f2_wc2_service_shaft", 15.0, 15.8, 0.2, 0.4, L2, L3 - SLAB, "Floor 2", (15.1, 15.7, 0.19, 0.3),
      "WC 02 drops and the front-terrace drain stack at column 1A")
shaft("f3_front_service_shaft", 13.45, 13.85, 0.2, 0.5, L3, LR - SLAB, "Floor 3", (13.45, 13.75, 0.19, 0.4),
      "front-terrace water risers (cold, hot, roof tank) and drain stack, against the altar-room wall")

def tube(name, pts, radius, material, layer, kind):
    """Round tube along a polyline."""
    cu = bpy.data.curves.new(name, "CURVE")
    cu.dimensions = "3D"
    sp = cu.splines.new("POLY")
    sp.points.add(len(pts) - 1)
    for i, p in enumerate(pts):
        sp.points[i].co = (*p, 1.0)
    cu.bevel_depth = radius
    cu.bevel_resolution = 2
    cu.use_fill_caps = True
    tmp = bpy.data.objects.new(name + "_curve", cu)
    scene.collection.objects.link(tmp)
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(tmp.evaluated_get(dg))
    bpy.data.objects.remove(tmp)
    bpy.data.curves.remove(cu)
    ob = bpy.data.objects.new(name, me)
    coll(layer).objects.link(ob)
    me.materials.clear()
    me.materials.append(MATS[material])
    ob["layer"], ob["kind"] = layer, kind
    return ob


# ================================================================= rear-terrace floor drains (3.ME CTN-07)
# Owner: indoor-type flat covers are fitted and can't keep up; outdoor dome grates will replace them.
RTD = dict(x=1.45, y=(0.30, 4.70), overflow_y=(0.545, 4.53), pipe_x=1.355, pipe_y=0.205)
for side, y, yo, stack in zip("AB", RTD["y"], RTD["overflow_y"], ("D90", "D60")):
    n = f"floor_drain_rear_terrace_{side}"
    box(n, RTD["x"] - 0.075, RTD["x"] + 0.075, y - 0.075, y + 0.075, L3, L3 + 0.005, "metal", "Floor 3", kind="plumbing")["note"] = (
        f"Outdoor dome grate to be fitted by the owner; the ME shows a {stack} rainwater stack below. Position from CTN-07.")
    for k, a in enumerate((0, 45, 90, 135)):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        tube(f"{n}_dome_{k + 1}", [(RTD["x"] + r * c, y + r * s, L3 + h) for r, h in
                                   ((-0.055, 0.005), (-0.045, 0.04), (0, 0.06), (0.045, 0.04), (0.055, 0.005))],
             0.004, "metal", "Floor 3", "plumbing")
    tube(f"overflow_D27_rear_terrace_{side}", [(1.40, yo, L3 + 0.035), (1.06, yo, L3 + 0.035)], 0.0135, "steel", "Floor 3", "plumbing")

# ================================================================= plumbing on the front terrace (3.ME CTN-03 / CTN-07)
# Concealed runs are modelled inside the walls or in the ceiling below the slab, so agents can see where not to drill.
P = "Floor 3"
box("water_risers_CN25_NN20_CM32", 13.47, 13.74, 0.22, 0.31, L3 - SLAB, LR - SLAB, "steel", P, kind="plumbing")
box("water_tap_terrace", 14.80, 14.90, 0.20, 0.30, L3 + 0.55, L3 + 0.65, "aluminium", P, kind="plumbing")
box("tap_supply_in_wall", 13.74, 14.85, 0.08, 0.12, L3 + 0.58, L3 + 0.62, "steel", P, kind="plumbing")
box("drain_stack_TH42_TNM90_corner", 13.47, 13.66, 0.02, 0.18, L2, LR - SLAB, "steel", P, kind="plumbing")
box("drain_stack_TH42_TNM90_col_1A", 15.16, 15.32, 0.02, 0.18, L2, L3, "steel", P, kind="plumbing")
# Drain lines leave each floor drain straight down through the slab and run in the ceiling below it.
ZC3, ZC2 = L3 - SLAB - 0.05, L2 - SLAB - 0.05
B1, B2, YD = (13.59, 4.87), (15.03, 4.87), 4.66
tube("drain_line_A_under_floor", [(13.56, 0.18, ZC3), (13.66, 0.34, ZC3), (15.10, 0.34, ZC3), (15.24, 0.18, ZC3)],
     0.03, "steel", P, "plumbing")
tube("floor_drain_front_terrace_1_pipe", [(16.04, 1.35, L3), (16.04, 1.35, ZC3), (15.32, 1.35, ZC3), (15.24, 0.18, ZC3)],
     0.03, "steel", P, "plumbing")
# Rainwater, B side (CTN-05..08): the roof's only front outlet drops at B1 to the terrace slab, runs under
# it to column 1B and drops at B2 with the terrace and planter drains, through the floor-2 balcony and
# down to the yard, then under the ramp to the street. No pipe in the B wall above the terrace at B2.
tube("rain_downpipe_TNM60_B1", [(*B1, LR), (*B1, ZC3)], 0.03, "steel", P, "plumbing")
tube("drain_line_B_under_floor", [(*B1, ZC3), (13.70, YD, ZC3), (14.92, YD, ZC3), (*B2, ZC3)], 0.03, "steel", P, "plumbing")
for i, y in enumerate((1.35, YD)):
    box(f"floor_drain_front_terrace_{i + 1}", 15.965, 16.115, y - 0.075, y + 0.075, L3, L3 + 0.005, "metal", P, kind="plumbing")
tube("floor_drain_front_terrace_2_pipe", [(16.04, YD, L3), (16.04, YD, ZC3), (15.14, YD, ZC3), (*B2, ZC3)],
     0.03, "steel", P, "plumbing")
tube("planter_drain_front_terrace", [(16.44, YD, L3 + 0.505), (16.44, YD, ZC3), (16.04, YD, ZC3)], 0.04, "metal", P, "plumbing")
tube("rain_downpipe_TNM60_B2_f2", [(*B2, ZC3), (*B2, ZC2)], 0.03, "steel", "Floor 2", "plumbing")
box("floor_drain_balcony_f2", 16.465, 16.615, YD - 0.075, YD + 0.075, L2, L2 + 0.005, "metal", "Floor 2", kind="plumbing")
tube("drain_line_balcony_f2", [(16.54, YD, L2), (16.54, YD, ZC2), (15.14, YD, ZC2), (*B2, ZC2)], 0.03, "steel", "Floor 2", "plumbing")
tube("overflow_D27_balcony_f2", [(16.62, YD, L2 + 0.035), (16.95, YD, L2 + 0.035)], 0.0135, "steel", "Floor 2", "plumbing")
tube("rain_downpipe_TNM60_B2_f1", [(*B2, ZC2), (*B2, -0.6)], 0.03, "steel", "Floor 1", "plumbing")
tube("rain_drain_TNM90_to_street", [(*B2, -0.6), (15.19, 4.21, -0.6), (21.8, 4.21, -0.6)], 0.045, "steel", "Site", "plumbing")

# ================================================================= SAMPLE PV PERGOLA + BATTERY (from ../rooftop v3)
# Ported from rooftop/scripts/build_pergola.py (Option D). That project works in mm with its
# origin at grid 5 / grid A and Z = 0 on the terrace slab (+7.48), so x = 1.15 + X, z = 7.48 + Z.
PV = dict(pitch=8.0, rear_x=-257, ref_x=5050, ref_z=3185,
          pv_long=2382, pv_short=1134, pv_t=30, pv_wp=640, rows=2, cols=4, gap=20, margin=30,
          rail_top=20,
          # Jinko JKM640N-66HL4M-BDV, from SINPOWER's quote
          voc=49.88, vmp=41.30, isc=16.26, imp=15.50, voc_cold_factor=1.025)

# SINPOWER's frame as they sized it (owner, 25 Dec 2026), plus the rear wall straps; layout scaled from the
# contract's top view (25 Dec 2026), using the 2382 x 1134 modules drawn on it; it carries no dimensions. The front posts only rest on the parapet cap, so in uplift the two middle beams run
# on under the roof overhang and press their pads up against its soffit. The purlins lie on the middle and side beams.
# The side beams run on past the rear posts to carry a light bar for the gutter.
PVF = dict(post_x=(1.24, 5.80), side_y=(0.09, 4.91), purlin_n=24, main_k=(8, 16), rear_x=1.06, front_x=5.66,
           base_z=(8.42, 8.42), purlin_x=(1.494, 2.740, 3.880, 5.127), w_beam_top=-0.060, w_purlin=-0.020,
           bear_x=6.24, pad_half=0.15, strap_x=1.126, strap_z=(6.63, 8.68), gutter_x=1.00)
# h, b, t of each member group
PVS = dict(post=(0.10, 0.10, 0.0018), rear_post=(0.10, 0.10, 0.0018), main=(0.10, 0.10, 0.0018),
           rear_cross=(0.10, 0.10, 0.0018), front_cross=(0.10, 0.10, 0.0018), side=(0.10, 0.10, 0.0018),
           purlin=(0.08, 0.04, 0.0018), gutter_bar=(0.08, 0.04, 0.0018), bearing=(0.10, 0.10, 0.0018))

# GoodWe GW16.1-BAT-LV-G10 (470 x 245 x 895 mm, 122 kg) + GW6000-ES-C10 (560 x 204 x 415 mm) on the front terrace, flat
# against wall B and as far from the open street side as the altar-room door allows, to keep driven rain off them.
# Door D2's leaf stands at y ~4.30 when open 90 deg and its tip reaches x ~14.40: the pack fits behind it, the inverter
# sits past the tip. GoodWe's clearances: battery 40 back / 300 sides and top / 500 front; inverter 200 sides, 300 top
# and front, 500 below. x >= 13.80 also keeps the pack's wall brackets off the roof downpipe inside wall B (x ~13.6).
BAT = dict(kwh=16, x=(13.80, 14.27), y=(4.515, 4.76), skid=0.10, h=0.895,
           inverter_x=(14.57, 15.13), inverter_y=(4.596, 4.80), inverter_z=(L3 + 0.80, L3 + 1.215),
           breaker_box_x=(14.65, 15.13), breaker_box_z=(L3 + 1.60, L3 + 2.05))
D2_LEAF = dict(y=(4.27, 4.30), tip_x=14.40)  # B-side leaf open 90 deg, scaled from the KT door plan

# Outdoor-rated 16 kWh packs and their matching single-phase LV hybrid inverters, checked against the makers'
# datasheets and battery lists (Dec 2026); prices from Vietnamese sellers. 6 kW is enough (owner: at most two ACs in an
# outage) if the backup output with the grid up is >= 40 A and each MPPT takes >= 16 A; the GoodWe 8 kW passes no more
# to the house than its 6 kW (both 40 A backup). Not suitable: Deye RW-F16 (IP20, despite a
# seller listing it as IP65), Deye SE-F16-E (IP21), Dyness PowerBrick SC (IP20).
BAT_SHORTLIST = [
    dict(rank=1, battery="Solis IntelliHome-16kWh-OD", ip="IP66", size_mm="470 x 950 x 240 (W x H x D)", kg=126,
         battery_price_m_vnd=(55.0, 61.1),
         inverter="Solis S6-EH1P8K-L-PLUS", inverter_ip="IP66", inverter_price_m_vnd=27.0,
         inverter_specs="2 MPPT, PV max 500 V, MPPT 90-435 V, 32 A per MPPT, backup 8 kW, 50 A pass-through, "
                        "CT/meter zero export",
         pairing="listed in the battery's manual and Solis's matching list",
         note="passes every requirement and is the cheapest pair (~82-88 M VND); only weak point: the 500 V PV limit "
              "against the string's ~430 V cold Voc",
         sellers="Sunny Solar (HCMC) 55.0 M, SinSolar Da Nang 61.1 M; inverter at SinSolar"),
    dict(rank=2, battery="GoodWe GW16.1-BAT-LV-G10 (Lynx Home A)", ip="IP65 (C5-M in the system manual; the datasheet marks C5M as optional)",
         size_mm="470 x 895 x 245 (W x H x D, without base)", kg=122,
         battery_price_m_vnd=(55.8, 58.0),
         inverter="GoodWe GW6000-ES-C10 or GW8000-ES-C10 (ES Uniq)", inverter_ip="IP66",
         inverter_price_m_vnd={"GW6000-ES-C10": 18.82, "GW8000-ES-C10": 34.0},
         inverter_specs={
             "GW6000-ES-C10": "2 MPPT x 1 string, PV max 600 V, MPPT 60-550 V, 20 A per MPPT (Isc 26 A); backup "
                              "6 kVA nominal, 6.6 kVA / 30 A without the grid (12 kVA for 10 s), 8.8 kVA / 40 A with the "
                              "grid; 40 A max from the grid; 140 A battery; natural convection, 15.5 kg, IP66; RS485 meter "
                              "(ES Uniq 3-6 kW datasheet V2.0, Aug 2026)",
             "GW8000-ES-C10": "2 MPPT, PV max 600 V, MPPT 60-550 V, 32 A / 16 A; backup 8 kVA, 8.8 kVA (16 kVA for 10 s), "
                              "40 A output; 75 A max from the grid (includes battery charging); 160 A battery; fan, 27 kg, "
                              "IP66; RS485 meter"},
         pairing="on GoodWe's battery compatibility list (Dec 2026); needs ES Uniq ARM firmware 15 or later",
         note="600 V PV and a 60 V MPPT floor (good for the future front string); both sizes give 40 A backup with the "
              "grid up, so the 6 kW is enough here. SINPOWER quoted the 6 kW pair at ~67.7 M VND (Dec 2026). "
              "Not the ES G2 (GW6000M-ES): it stops at 27 A",
         sellers="EPC Solar, 67 Truong Cong Hy, Ngu Hanh Son, Da Nang 55.8 M; SinSolar 58.0 M; inverter at SinSolar"),
    dict(rank=3, battery="Pylontech FB-L-16 (Fidus Battery Plus)", ip="IP65, C5-M anti-corrosion",
         size_mm="435 x 900 x 240 (W x H x D)", kg=130, battery_price_m_vnd=(47.6, 52.0),
         inverter="Deye SUN-8K-SG05LP1-EU-SM2-P", inverter_ip="IP65", inverter_price_m_vnd=33.2,
         inverter_specs="2 MPPT, PV max 500 V, MPPT 150-425 V, 32 A per MPPT, backup 8 kW, 50 A pass-through, "
                        "zero export with a CT",
         pairing="FB-L-16 is named on Deye's approved battery list DY-LV48-0133 (Dec 2026); not on GoodWe's list; "
                 "Solis lists Pylontech Fidus but not the FB-L-16 by name",
         note="the only pack with a stated coastal (C5-M) rating, and the cheapest (~81-85 M VND); the Deye's 150 V "
              "MPPT floor is borderline for the future 4-module front string (~150-176 V)",
         sellers="Sunrise Solar, 30 Hoa Minh 1, Hoa Khanh, Da Nang 47.6 M and SinSolar 52.0 M (confirm both are the "
                 "FB-L-16); inverter at SinSolar"),
    dict(rank=4, battery="Deye SE-F16 Max", ip="IP65", size_mm="464 x 914 x 245", kg=118, battery_price_m_vnd=None,
         inverter="Deye SUN-8K-SG05LP1-EU-SM2-P", inverter_ip="IP65", inverter_price_m_vnd=33.2,
         inverter_specs="as rank 3",
         pairing="not named on Deye's approved battery list (Dec 2026): get it confirmed in writing",
         note="Deye's outdoor 16 kWh pack; no Vietnamese price found",
         sellers="ask Deye distributors (e.g. SinSolar Da Nang)"),
]

# Installer quotes received; the full review of each is in docs/quotes/.
QUOTES = [
    dict(date="2026-12-21", installer="SINPOWER (Cam Le, Da Nang)", doc="docs/quotes/2026-12-21-sinpower-goodwe-6kw.md",
         total_m_vnd_incl_vat=126.46, status="final contract received 25 Dec 2026, not signed yet",
         equipment="8 x Jinko Tiger Neo 640 W (5.12 kWp, 2382 x 1134 mm, 32.4 kg), GoodWe GW6000-ES-C10, "
                   "GoodWe GW16.1-BAT-LV-G10",
         gaps="the rear straps, anchors, pads and gutter are drawn but not itemised; storm warranty tied to the forecast; ATS 100 A "
              "in place of the manual bypass, no grid-only box or CT; 6 mm2 earth, and no connection to the existing rods "
              "stated; steel flexible conduit; no array-end DC isolator / SPD"),
]


def rt(X, Y, Z):
    return (X5 + X / 1000, Y / 1000, 7.48 + Z / 1000)


def rbox(name, X0, X1, Y0, Y1, Z0, Z1, material, collection, kind):
    a, b = rt(X0, Y0, Z0), rt(X1, Y1, Z1)
    return box(name, a[0], b[0], a[1], b[1], a[2], b[2], material, collection, kind=kind)


def sloped_box(name, u0, u1, y0, y1, w0, w1, material, collection, kind):
    """Box in the pergola plane: u along the slope (up toward the street), w normal to it."""
    p = math.radians(PV["pitch"])
    R = PV["rear_x"]
    zR = pv_zr(R)
    verts = []
    for u in (u0, u1):
        for y in (y0, y1):
            for w in (w0, w1):
                verts.append(rt(R + u * math.cos(p) - w * math.sin(p), y, zR + u * math.sin(p) + w * math.cos(p)))
    faces = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.update()
    ob = bpy.data.objects.new(name, me)
    coll(collection).objects.link(ob)
    me.materials.append(MATS[material])
    ob["layer"] = collection
    ob["kind"] = kind
    return ob


def pv_zr(X):
    """Reference line of the array plane (w = 0) at rooftop X."""
    return PV["ref_z"] - (PV["ref_x"] - X) * math.tan(math.radians(PV["pitch"]))


def pv_z(x, w):
    """House z at house x on the plane w metres above the array plane."""
    return 7.48 + pv_zr((x - X5) * 1000) / 1000 + w / math.cos(math.radians(PV["pitch"]))


def pv_frame_members():
    """[(name, group, axis points)] of the rear frame; the points are the joints, for the frame check."""
    P = PVF
    axis = lambda x, g: pv_z(x, P["w_beam_top"] - PVS[g][0] / 2)
    purlin = lambda x: pv_z(x, P["w_purlin"])
    (xr, xf), px, (y0, y1), n, xb = P["post_x"], P["purlin_x"], P["side_y"], P["purlin_n"], P["bear_x"]
    ys = [y0 + (y1 - y0) * i / n for i in range(n + 1)]
    ym = [ys[k] for k in P["main_k"]]
    out = []
    for side, y in zip("AB", ym):
        out.append((f"pv_beam_main_{side}", "main", [(x, y, axis(x, "main")) for x in (xr, *px, xf, xb)]))
        zb = axis(xb, "main")
        out.append((f"pv_bearing_pad_{side}", "bearing", [(xb, y + dy, zb) for dy in (-P["pad_half"], 0, P["pad_half"])]))
        out += [("cleat", "cleat", [(x, y, axis(x, "main")), (x, y, purlin(x))]) for x in px]
    for end, g, x in (("rear", "rear_cross", xr), ("front", "front_cross", xf)):
        out.append((f"pv_beam_{end}", g, [(x, y, axis(x, "main")) for y in (y0, *ym, y1)]))
    for side, y in zip("AB", (y0, y1)):
        out.append((f"pv_beam_side_{side}", "side", [(x, y, axis(x, "main")) for x in (P["gutter_x"], xr, *px, xf)]))
        out += [("cleat", "cleat", [(x, y, axis(x, "main")), (x, y, purlin(x))]) for x in (P["gutter_x"], *px)]
    xg = P["gutter_x"]
    out.append(("pv_beam_gutter_bar", "gutter_bar", [(xg, y, purlin(xg)) for y in (y0, y1)]))
    for i, x in enumerate(px):
        out.append((f"pv_purlin_{i + 1}", "purlin", [(x, y, purlin(x)) for y in ys]))
    for end, x, zb in (("rear", xr, P["base_z"][0]), ("front", xf, P["base_z"][1])):
        for side, y in (("A", y0), ("B", y1)):
            out.append((f"pv_post_{end}_{side}", "rear_post" if end == "rear" else "post", [(x, y, zb), (x, y, axis(x, "main"))]))
    return out


def bars(name, items, material, collection, kind):
    """One mesh of straight box bars; items are (end a, end b, depth, width)."""
    from mathutils import Vector
    verts, faces = [], []
    for a, b, h, w in items:
        a, b = Vector(a), Vector(b)
        ex = (b - a).normalized()
        ey = (Vector((1, 0, 0)) if abs(ex.z) > 0.98 else Vector((0, 0, 1))).cross(ex).normalized()
        ez, n = ex.cross(ey), len(verts)
        verts += [p + ey * (sy * w / 2) + ez * (sz * h / 2) for p in (a, b) for sy, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        faces += [tuple(n + q for q in f) for f in ((3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7))]
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.update()
    ob = bpy.data.objects.new(name, me)
    coll(collection).objects.link(ob)
    me.materials.append(MATS[material])
    ob["layer"], ob["kind"] = collection, kind
    return ob


PV_MEMBERS = pv_frame_members()


def pv_frame_quantities():
    """Length and weight per section group (nominal sections, joint to joint, without plates)."""
    q = {}
    for _, g, pts in PV_MEMBERS:
        if g in PVS:
            q[g] = q.get(g, 0) + sum(math.dist(a, b) for a, b in zip(pts, pts[1:]))
    kgm = {g: (h * b - (h - 2 * t) * (b - 2 * t)) * 7850 for g, (h, b, t) in PVS.items()}
    return {g: {"section_mm": [round(v * 1000, 1) for v in PVS[g]], "length_m": round(L, 2),
                "kg_per_m": round(kgm[g], 2), "kg": round(L * kgm[g], 1)} for g, L in q.items()}


def build_sample_pv():
    C, D, P = "Solar", PV, PVF
    p = math.radians(D["pitch"])
    S = "pv_structure"
    top = D["rail_top"]
    parts = {}
    for name, g, pts in PV_MEMBERS:
        if g in PVS:
            parts.setdefault(name, []).append((pts[0], pts[-1], *PVS[g][:2]))
    for name, items in parts.items():
        bars(name, items, "steel", C, S)
    for end, x, zb in zip(("rear", "front"), P["post_x"], P["base_z"]):
        for side, y in (("A", 0.075), ("B", 4.925)):
            box(f"pv_base_plate_{end}_{side}", x - 0.075, x + 0.075, y - 0.075, y + 0.075, zb, zb + 0.008, "steel", C, kind=S)
    # the rear uplift goes down a flat strap on the rear wall face into the grid-5 columns (owner: no deep drilling)
    sx, (sz0, sz1), xp = P["strap_x"], P["strap_z"], P["post_x"][0] - 0.05
    for side, y in (("A", 0.09), ("B", 4.91)):
        box(f"pv_base_plate_strap_{side}", sx - 0.004, sx + 0.004, y - 0.06, y + 0.06, sz0, sz1, "steel", C, kind=S)["note"] = (
            "120 x 8 strap, 4 anchors M12 x ~110 mm drilled horizontally into the column below the slab.")
        for k, yg in enumerate((y - 0.046, y + 0.046)):
            box(f"pv_base_plate_strap_{side}_gusset_{k + 1}", sx, xp + 0.06, yg - 0.004, yg + 0.004, sz1 - 0.24, sz1, "steel", C, kind=S)
        for k in range(4):
            z = sz0 + 0.07 + 0.15 * k
            box(f"pv_base_plate_strap_{side}_bolt_{k + 1}", sx - 0.018, sx, y - 0.01, y + 0.01, z - 0.01, z + 0.01, "aluminium", C, kind=S)
    for name, _, pts in PV_MEMBERS:
        if name.startswith("pv_bearing_pad"):
            box(name.replace("pad", "grout"), P["bear_x"] - 0.05, P["bear_x"] + 0.05, pts[0][1], pts[-1][1], pts[0][2] + PVS["bearing"][0] / 2, 10.65,
                "concrete", C, kind=S)["note"] = "Non-shrink grout between the bearing pad and the soffit: the frame pushes up on it and never hangs from it."
    arr_u = D["rows"] * D["pv_long"] + (D["rows"] - 1) * D["gap"]
    arr_y = D["cols"] * D["pv_short"] + (D["cols"] - 1) * D["gap"]
    y_pv0 = (5000 - arr_y) / 2
    u_pv1 = D["margin"] + arr_u
    w0, w1 = top + 10, top + 10 + D["pv_t"]
    n = 0
    for r in range(D["rows"]):
        for c in range(D["cols"]):
            n += 1
            u0 = D["margin"] + r * (D["pv_long"] + D["gap"])
            y0 = y_pv0 + c * (D["pv_short"] + D["gap"])
            u1, y1 = u0 + D["pv_long"], y0 + D["pv_short"]
            sloped_box(f"pv_module_{n:02d}", u0 + 30, u1 - 30, y0 + 30, y1 - 30, w0, w1 - 3, "pv", C, "pv_array")
            for side, (a0, a1, b0, b1) in enumerate(((u0, u1, y0, y0 + 30), (u0, u1, y1 - 30, y1),
                                                     (u0, u0 + 30, y0, y1), (u1 - 30, u1, y0, y1))):
                sloped_box(f"pv_module_{n:02d}_frame{side}", a0, a1, b0, b1, w0, w1, "aluminium", C, "pv_frame")

    # rain: the module gaps and the gap at the house stay open, as in the contract's drawing; a rear gutter with one
    # downpipe to the terrace floor takes what runs down the modules
    R = D["rear_x"]
    gz = pv_zr(R) + w0 - 40
    for k, (X0, X1, Z0, Z1) in enumerate(((R - 130, R - 110, gz - 110, gz), (R - 130, R + 40, gz - 110, gz - 90),
                                          (R + 20, R + 40, gz - 110, gz))):
        rbox(f"pv_gutter_rear_{k + 1}", X0, X1, 60, 4940, Z0, Z1, "aluminium", C, "pv_structure")
    for side, y0, y1 in (("A", 60, 62), ("B", 4938, 4940)):
        rbox(f"pv_gutter_rear_end_{side}", R - 130, R + 40, y0, y1, gz - 110, gz, "aluminium", C, S)
    # one downpipe tucked into the A corner of the parapets, right behind the floor drain, open above the floor
    xg, _, zg = rt(R - 45, 0, gz - 110)
    xp, y = RTD["pipe_x"], RTD["pipe_y"]
    tube("pv_downpipe", [(xg, y, zg), (xg, y, zg - 0.06), (xp, y, zg - 0.06 - (xp - xg)), (xp, y, L3 + 0.08)],
         0.045, "white", C, S)["note"] = (
        "D90 from the PV gutter, painted like the wall, in the A corner inside the parapets. It ends straight and open "
        "80 mm above the terrace floor, behind the A-corner floor drain, whose grate can still be lifted out.")
    # switch-disconnector + surge arrester for the string, reachable from the terrace floor
    box("pv_dc_isolator_spd_array_end", 6.20, 6.30, 4.45, 4.70, L3 + 1.72, L3 + 1.97, "sheet", C, kind="pv_structure")

    B, b = "Battery", BAT
    z0 = L3 + b["skid"]
    box("battery_skid", b["x"][0] + 0.03, b["x"][1] - 0.03, b["y"][0] + 0.03, b["y"][1] - 0.03, L3, z0, "aluminium", B, kind="pv_structure")
    box(f"battery_LFP_{b['kwh']}kWh", *b["x"], *b["y"], z0, z0 + b["h"], "battery", B, kind="battery")
    box("hybrid_inverter", *b["inverter_x"], *b["inverter_y"], *b["inverter_z"], "inverter", B, kind="inverter")
    # 0.38 m above the inverter for its heat; every cable enters through glands in the bottom
    box("breaker_box_ip65", *b["breaker_box_x"], 4.62, 4.80, *b["breaker_box_z"], "sheet", B, kind="electrical_panel")
    return n


N_PV_MODULES = build_sample_pv()

# Existing reinforced concrete the rear-terrace steel frame can anchor to. Beams and stiffener posts are from 2.KC
# (sheets KC-22, 33, 36, 37, 39-41, 45, 46, 49); the parapet corner posts and cap are owner-reported (KT-10 also shows the cap).
RC_LAYER = "Terrace RC"
RC_TOP, RC_BOTTOM = 7.40, 7.05
RC_ROOF_TOP, RC_ROOF_BOTTOM = 11.05, 10.65


def build_terrace_rc():
    def rc(name, x, y, z, kind, note):
        box(name, *x, *y, *z, kind, RC_LAYER, kind=kind)["note"] = note

    drawn = "From the structural drawings (2.KC). "
    z = (RC_BOTTOM, RC_TOP)
    d1 = "200 x 350, top +7.40 (0.08 m under the tiles). Top bars 2D16, plus 2D16 within 1.8 m of each end; bottom 2D16 + 2D16 at midspan; links D6 @100 / @200."
    side = "200 x 350 between grids 5 and 4', top +7.40. Top bars 2D16 (3D16 at grid 4), bottom 2D16 + 1D16 at midspan; links D6 @100 / @200."
    rc("rc_beam_D1T3_grid5", (X5, X5 + 0.2), (0, 5), z, "rc_beam", drawn + d1)
    rc("rc_beam_D1T3_grid4", (X4 - 0.1, X4 + 0.1), (0, 5), z, "rc_beam", drawn + d1)
    rc("rc_beam_D2T3_grid4p", (6.3, 6.5), (0, 5), (RC_BOTTOM, 7.45), "rc_beam",
       drawn + "200 x 400, top +7.45, under the floor-3 back wall. Top bars 2D16, bottom 2D16 + 2D16 at midspan; links D6 @150.")
    rc("rc_beam_D9T3_side_A", (X5, 6.3), (0, 0.2), z, "rc_beam", drawn + side)
    rc("rc_beam_D6T3_side_B", (X5, 6.3), (4.8, 5.0), z, "rc_beam", drawn + side)
    zr = (RC_ROOF_BOTTOM, RC_ROOF_TOP)
    rc("rc_beam_D2TM_roof_grid4p", (6.3, 6.5), (0, 5), zr, "rc_beam",
       drawn + "Roof beam over the floor-3 back wall, 200 x 400, +10.65 to +11.05. Top bars 2D16, bottom 3D16; links D6 @150.")
    rc("rc_beam_D1TM_roof_edge", (5.9, 6.0), (0, 5), zr, "rc_beam",
       drawn + "Roof edge rib, only 100 x 400 with 1D16 top and bottom: not an anchor for uplift.")
    rc("rc_roof_overhang_soffit", (6.0, 6.3), (0.2, 4.8), (RC_ROOF_BOTTOM, RC_ROOF_BOTTOM + 0.10), "rc_beam",
       drawn + "100 mm bottom slab of the hollow roof overhang (foam core above), soffit +10.65: not an anchor for uplift.")
    z_cap = (L3 + 0.82, L3 + 0.92)
    for side_, y in (("A", (0, 0.15)), ("B", (4.85, 5.0))):
        rc(f"rc_post_parapet_5{side_}", (X5, X5 + 0.3), y, (RC_TOP, z_cap[0]), "rc_post",
           "Reported by the owner (outer corner); not on the structural drawings. Cast on short starter bars from the column below "
           "(~20-25 cm above the slab, site photo), so it is no anchor for uplift. Size assumed: the 200 x 300 column C3 below "
           "it, cut to the 150 mm parapet. Check size, height and bars on site (rebar scan).")
    cap = ("Reported by the owner: the top 100 mm of the parapet is reinforced concrete, on brick (section KT-10 shows it too). "
           "Bars unknown. It ties the parapet together; between the corner posts it is not an anchor for uplift.")
    rc("rc_cap_parapet_rear", (X5, 1.3), (0, 5), z_cap, "rc_cap", cap)
    rc("rc_cap_parapet_A", (1.3, 5.9), (0, 0.15), z_cap, "rc_cap", cap)
    rc("rc_cap_parapet_B", (1.3, 5.9), (4.85, 5.0), z_cap, "rc_cap", cap)
    for side_, y in (("A", (0, 0.2)), ("B", (4.8, 5.0))):
        rc(f"rc_post_BT1_4p{side_}", (6.3, 6.5), y, (7.45, RC_ROOF_BOTTOM), "rc_post",
           drawn + "Wall stiffener BT1-T3, 200 x 200, 4D14, links D6 @150, between beams D2T3 and D2TM.")
    coll(RC_LAYER).hide_viewport = coll(RC_LAYER).hide_render = True  # still exported, off by default


build_terrace_rc()

# Opaque shade over the battery corner (proposal). Hung below the KT-41 frame (bottom 10.70) so air passes over it;
# its B edge stops short of wall B to leave the PV conduits (y 4.74-4.77) their drop.
SHADE = dict(x=(13.87, 16.78), y=(2.30, 4.68), z=(10.56, 10.58))
SHADE_LAYER = "Battery Shade"
DOOR_NOTE = (f"altar-room door D2 opens outward; its B-side leaf stands at y {D2_LEAF['y'][0]}-{D2_LEAF['y'][1]} at 90 deg with its tip at "
             f"x ~{D2_LEAF['tip_x']}, {BAT['y'][0] - D2_LEAF['y'][1]:.2f} m in front of the battery (less the handle). It touches the "
             "battery past ~100 deg: fit a door stop at 90. An open leaf takes up part of GoodWe's 500 mm front clearance. "
             "From the drawings: measure the 450 mm pier and the leaf on site")
SUN_STUDY = ("clear sky, no neighbours, pergola slats ignored, before any loss in the polycarbonate; on the battery on 21 June: "
             "6.5 h of sun / ~1.3 kWh a day without the shade, 3.8 h / ~0.6 kWh with it (what is left is mostly before 09:00, "
             "from the street side); almost none from October to February either way")


def build_battery_shade():
    (x0, x1), (y0, y1), (z0, z1) = SHADE["x"], SHADE["y"], SHADE["z"]
    box("battery_shade_panel", x0, x1, y0, y1, z0, z1, "shade", SHADE_LAYER, kind="sun_shade")
    for i, y in enumerate((2.42, 3.258, 4.56)):
        box(f"battery_shade_rail_{i + 1}", x0, x1, y - 0.02, y + 0.02, z1, z1 + 0.04, "aluminium", SHADE_LAYER,
            kind="sun_shade")
        for j, x in enumerate((13.89, 14.692, 15.808, 16.76)):
            box(f"battery_shade_hanger_{i + 1}{j + 1}", x - 0.015, x + 0.015, y - 0.015, y + 0.015, z1 + 0.04, 10.70,
                "steel", SHADE_LAYER, kind="sun_shade")


build_battery_shade()

# Louvred rain screen on the street side of the battery corner (proposal). A closer plate fills the gap to
# wall B above the AC feeder conduit (y 4.77, z 8.10); only the A post stands on the floor, clear of the B-side drains (y ~4.66).
SCREEN = dict(x=(16.13, 16.19), y=(3.28, 4.70), z=(8.00, 10.20), pitch=0.045, drop=0.05, t=0.004)
SCREEN_LAYER = "Rain Screen"


def build_rain_screen():
    (x0, x1), (y0, y1), (z0, z1), L = SCREEN["x"], SCREEN["y"], SCREEN["z"], SCREEN_LAYER
    box("rain_screen_post_A", x0, x1, y0, y0 + 0.04, L3, z1, "steel", L, kind="rain_screen")
    box("rain_screen_stile_B", x0, x1, y1 - 0.04, y1, z0, z1, "steel", L, kind="rain_screen")
    box("rain_screen_rail_top", x0, x1, y0 + 0.04, y1 - 0.04, z1 - 0.04, z1, "steel", L, kind="rain_screen")
    box("rain_screen_rail_bottom", x0, x1, y0 + 0.04, y1 - 0.04, z0, z0 + 0.03, "steel", L, kind="rain_screen")
    box("rain_screen_wall_closer", x0 + 0.02, x1 - 0.02, y1, 4.80, 8.16, z1, "aluminium", L, kind="rain_screen")
    # each blade falls toward the street by more than the pitch, so no level or falling line of sight gets through
    verts, faces, ya, yb = [], [], y0 + 0.04, y1 - 0.04
    n = int((z1 - 0.045 - (z0 + 0.03 + SCREEN["drop"])) / SCREEN["pitch"]) + 1
    for i in range(n):
        z, k = z0 + 0.03 + SCREEN["drop"] + i * SCREEN["pitch"], len(verts)
        for x, zz in ((x0 + 0.005, z), (x1 - 0.005, z - SCREEN["drop"])):
            for y in (ya, yb):
                verts += [(x, y, zz), (x, y, zz + SCREEN["t"])]
        faces += [tuple(k + v for v in f) for f in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4),
                                                    (1, 5, 7, 3))]
    me = bpy.data.meshes.new("rain_screen_blades")
    me.from_pydata(verts, [], faces)
    me.update()
    ob = bpy.data.objects.new("rain_screen_blades", me)
    coll(L).objects.link(ob)
    me.materials.append(MATS["aluminium"])
    ob["layer"], ob["kind"] = L, "rain_screen"


build_rain_screen()

# ================================================================= EVN pole, meter and cable routes
# Owner (Dec 2026): the EVN pole stands on the sidewalk in line with wall A, 3.5 m out from the gate,
# with the meter ~6 m above the ground. Routes are concept paths for sizing and quoting, not a design.
POLE = dict(x=23.5, y=0.0, meter_z=-0.45 + 6.0)
bpy.ops.mesh.primitive_cone_add(vertices=16, radius1=0.17, radius2=0.10, depth=10.5,
                                location=(POLE["x"], POLE["y"], -0.45 + 10.5 / 2))
pole = bpy.context.active_object
pole.name = "evn_pole"
for c in pole.users_collection:
    c.objects.unlink(pole)
coll("Site").objects.link(pole)
pole.data.materials.append(MATS["concrete"])
pole["layer"], pole["kind"] = "Site", "utility_pole"
box("evn_meter_box", POLE["x"] - 0.38, POLE["x"] - 0.14, -0.15, 0.15, POLE["meter_z"] - 0.25, POLE["meter_z"] + 0.25,
    "sheet", "Site", kind="evn_meter")
for i, (x, y) in enumerate(((16.4, 0.8), (19.4, 0.8), (19.4, 4.2), (16.4, 4.2))):
    box(f"earth_rod_{i + 1}", x - 0.015, x + 0.015, y - 0.015, y + 0.015, -2.85, -0.35, "aluminium", "Site", kind="earthing")
if not NEW_BUILD:
    box("grid_only_box", 12.98, 13.32, 0.20, 0.30, 1.45, 1.85, "sheet", "Floor 1", kind="electrical_panel")
    box("bypass_changeover_switch", 12.98, 13.32, 0.20, 0.30, 1.95, 2.25, "metal", "Floor 1", kind="electrical_panel")

CABLES = []

# Routes for --new-build, replacing the retrofit ones by name. Where they sit:
# - DC: z 10.50, under the roof beams (soffit +10.65) and beside wall B; it enters wall B only past the roof
#   downpipe at x 13.59.
# - AC: in wall B at x 14.40, between the battery and the inverter, clear of the downpipe at x 15.03; y 4.90 passes
#   behind the drain line under the terrace slab.
# - The floor-1 crossing at z 3.42 stays below the side beams.
NEW_ROUTES = {
    "cable_service_meter_to_TD_T1": dict(
        note="down the pole from the meter, then in a duct laid with the yard works: under the sidewalk, along the grid-A "
             "side of the yard, and up inside wall A into TD-T1"),
    "cable_ac_TD_T1_to_inverter": dict(
        pts=[(14.97, 4.77, 9.10), (14.97, 4.77, 8.94), (14.97, 4.90, 8.94), (14.40, 4.90, 8.94), (14.40, 4.90, 3.42),
             (13.75, 4.90, 3.42), (13.75, 0.10, 3.42), (13.75, 0.10, 1.75), (13.75, 0.20, 1.75)],
        spec="4 x 10 mm2 Cu (2 cores grid-in, 2 cores load-out; breakers of 40 A at most) + 10 mm2 PE in one heavy-duty PVC "
             "conduit D40, the RS485 smart-meter pair in its own D20, and one empty D40 with a draw wire as a spare",
        note="new-build route, all concealed: from the bottom of the breaker box into wall B, down inside the wall through a "
             "sleeve cast in the terrace edge before waterproofing, past floor 2, across above the floor-1 ceiling with "
             "a pull box at each end, and down inside wall A into TD-T1. Nothing shows on the facade"),
    "cable_pv_dc_array_to_isolator": dict(
        pts=[(6.25, 4.60, 9.47), (6.25, 4.60, 10.50), (6.25, 4.72, 10.50), (13.75, 4.72, 10.50), (13.75, 4.86, 10.50),
             (14.54, 4.86, 10.50), (14.54, 4.86, 9.04), (14.54, 4.74, 9.04), (14.75, 4.74, 9.04), (14.75, 4.74, 9.10)],
        spec="one bonded metal conduit D32 marked 'PV DC': 2 x 4 mm2 solar cable + 1 x 6 mm2 Cu bonding wire for the pergola "
             "steel and module frames; one empty D32 beside it as a spare; DC surge arresters (type 2) at both ends, because the run is "
             "longer than 10 m",
        note="new-build route: from the array-end isolator through a sleeve in the floor-3 back wall under the roof beam, "
             "along wall B just below the roof beams, behind the ceiling or a cornice with a pull box in the altar room, "
             "then inside wall B down to the breaker box. It never goes over the roof, so it needs no hole in the waterproofing or the "
             "polycarbonate sheet, and it cuts no column. Keep it apart from the AC conduits"),
    "cable_earth_TD_T1_to_rods": dict(
        carries="main earth: TD-T1 earth bar to the yard earth-rod ring (the inverter PE rides in the AC conduit)",
        spec="10 mm2 earth cable (16 mm2 if a lightning rod system is fitted), 4 copper-plated rods D16, L = 2.4 m, R <= 4 ohm, "
             "with a test joint",
        note="down inside wall A and under the porch to the rod ring, laid with the foundations; also bond the foundation "
             "reinforcement before the pour"),
    "cable_pv_dc_front_array_to_isolator": dict(
        pts=[(14.05, 4.70, 12.34), (14.62, 4.70, 12.34), (14.62, 4.86, 12.34), (14.62, 4.86, 8.99), (14.62, 4.70, 8.99),
             (14.85, 4.70, 8.99), (14.85, 4.70, 9.10)],
        spec="2 x 6 mm2 solar cable in a bonded metal conduit D25, built in empty now with a draw wire and a sealed cap; needs "
             "an inverter with 2 MPPTs whose minimum operating voltage is below ~150 V",
        note="new-build route: under the rear edge of the front array, into the top of wall B through a weatherproof "
             "downturned entry, and down inside the wall to the bottom of the breaker box"),
}


def cable(name, pts, radius, material, carries, spec, note, slack=0.10, layer="Cables"):
    """Tube along a polyline, plus a record of its length for house_data.json."""
    if NEW_BUILD:
        new = NEW_ROUTES.get(name, {})
        pts, carries, spec, note = (new.get(k, v) for k, v in
                                    (("pts", pts), ("carries", carries), ("spec", spec), ("note", note)))
    ob = tube(name, pts, radius, material, layer, "cable")
    length = sum(math.dist(a, b) for a, b in zip(pts, pts[1:]))
    CABLES.append({"name": name, "layer": layer, "carries": carries, "spec": spec, "note": note,
                   "length_m": round(length, 1), "length_with_slack_m": round(length * (1 + slack), 1),
                   "points": [[round(v, 3) for v in p] for p in pts]})
    return ob


inv_x0, inv_x1 = BAT["inverter_x"]
box_x0 = BAT["breaker_box_x"][0]
STRING_VOC = N_PV_MODULES * PV["voc"]
STRING_VOC_COLD = STRING_VOC * PV["voc_cold_factor"]
STRING_VMP = N_PV_MODULES * PV["vmp"]
inv_zb = BAT["inverter_z"][0]
BOX_Z0 = BAT["breaker_box_z"][0]
TD = (13.75, 0.10)
PV_DC_PTS = [(6.25, 4.60, L3 + 1.97), (6.25, 4.60, 10.62), (5.87, 4.72, 10.62), (5.87, 4.72, 12.30),
             (6.20, 4.72, 12.30), (6.20, 4.65, 11.15), (13.55, 4.65, 11.15), (13.55, 4.65, 12.30),
             (13.88, 4.72, 12.30), (13.88, 4.74, 10.95), (16.85, 4.74, 10.95), (16.85, 4.74, 10.62),
             (inv_x0 - 0.06, 4.74, 10.62), (inv_x0 - 0.06, 4.74, BOX_Z0 - 0.06), (box_x0 + 0.10, 4.74, BOX_Z0 - 0.06),
             (box_x0 + 0.10, 4.74, BOX_Z0)]
cable("cable_service_meter_to_TD_T1",
      [(POLE["x"] - 0.26, 0.0, POLE["meter_z"] - 0.25), (POLE["x"] - 0.2, 0.0, -1.05), (20.0, 0.6, -1.05),
       (19.6, 0.6, -0.75), (14.4, 0.6, -0.75), (TD[0], TD[1], -0.75), (TD[0], TD[1], 1.25)],
      0.025, "cable_service", "EVN supply after the meter (owner's side)",
      "per ME sheet E 11: CVV-1C 2 x 10 mm2 in HDPE DN32 to TD-T1's MCB-2P 50 A main",
      "down the pole from the meter, buried across the sidewalk, along the grid-A side of the yard (ME sheet), "
      "up inside wall A into TD-T1")
cable("cable_ac_TD_T1_to_inverter",
      [(inv_x1 - 0.16, 4.77, BOX_Z0), (inv_x1 - 0.16, 4.77, BOX_Z0 - 0.12), (inv_x1 + 0.08, 4.77, BOX_Z0 - 0.12),
       (inv_x1 + 0.08, 4.77, 8.10),
       (16.67, 4.77, 8.10), (16.67, 1.93, 8.10), (16.49, 1.93, 8.10),
       (16.49, 1.93, 8.425), (16.49, 1.67, 8.425), (16.49, 1.67, 3.45), (14.35, 1.67, 3.45), (14.35, 0.48, 3.45),
       (13.75, 0.48, 3.45), (13.75, 0.30, 3.45), (13.75, 0.30, 1.85)],
      0.025, "cable_ac",
      "GRID in (TD-T1 -> inverter) + LOAD/BACKUP out (inverter -> bypass switch -> TD-T1 busbar) + PE + RS485 smart-meter link",
      "as in SINPOWER's contract: CVV 4 x 10 mm2 (2 cores grid-in, 2 cores load-out; breakers of 40 A at most) and a CV 6 mm2 PE "
      "(10 mm2 recommended), plus a shielded RS485 pair, in one heavy-duty PVC conduit D40-50, UV-stable, painted to match "
      "(the contract has steel flexible conduit, which rusts near the sea)",
      "surface-mounted retrofit route (house finished, visible conduit accepted): from the bottom of the IP65 breaker "
      "box (through the AC isolators), down the street side of the inverter, along the B wall "
      "face and the planter-top / front-parapet corner (hidden by the plants), up the terrace face of the white "
      "box's reinforced-concrete side wall and over its top (no coring), down the open void in the corner "
      "between the flat timber-clad window wall and the white box side, under the porch soffit to the front "
      "wall, one core through the pier above door D1, and down inside to TD-T1")
cable("cable_pv_dc_array_to_isolator",
      PV_DC_PTS, 0.018, "cable_dc",
      f"PV string DC (+/-), 1 string of {N_PV_MODULES} modules, ~{STRING_VMP:.0f} V / ~{PV['imp']:.0f} A working, "
      f"open-circuit ~{STRING_VOC:.0f} V (~{STRING_VOC_COLD:.0f} V on a cool morning)",
      "one UV-resistant conduit ~D25-32: 2 x 4 mm2 solar cable (contract; ~1% drop) + the 1 x 6 mm2 Cu green/yellow bonding wire "
      "for the pergola steel and module frames (16 mm2 if a lightning rod system is ever fitted); DC surge arresters (type 2) at both ends, because the run is longer than 10 m",
      "from the array-end isolator on the floor-3 back wall up through the open gap between the modules and the roof edge, past the "
      "overhang, over the rear parapet, along the roof inside the B parapet (clear of the water-tank stand), "
      "over the front parapet, along the B wall above the polycarbonate roof to its street edge, around the "
      "edge with a drip loop (no hole in the roof sheet), back under the roof and down beside the inverter into the bottom of the IP65 breaker box; the "
      "bonding wire ends on the inverter's earth bar, and the PE in the feeder conduit takes it on to "
      "TD-T1 and the existing yard earth rods")
cable("cable_inverter_to_breaker_box",
      [(inv_x1 - 0.08, 4.68, inv_zb), (inv_x1 - 0.08, 4.68, inv_zb - 0.08), (inv_x1 + 0.07, 4.68, inv_zb - 0.08),
       (inv_x1 + 0.07, 4.68, BOX_Z0 - 0.06), (inv_x1 - 0.08, 4.68, BOX_Z0 - 0.06), (inv_x1 - 0.08, 4.68, BOX_Z0)],
      0.02, "cable_ac", "inverter tails to the breaker box: PV DC in, GRID in and LOAD/BACKUP out",
      "PVC trunking or conduit from the inverter's bottom glands up the street side into the box's bottom glands; "
      "2 x 4 mm2 solar cable per string, 2 x 10 mm2 Cu grid-in, 2 x 10 mm2 Cu load-out",
      "short tails beside the inverter; nothing enters the box from the top")
cable("cable_battery_to_inverter",
      [(BAT["x"][1], 4.64, 8.40), (BAT["x"][1] + 0.14, 4.64, 8.40), (BAT["x"][1] + 0.14, 4.64, inv_zb - 0.12),
       (inv_x0 + 0.12, 4.64, inv_zb - 0.12), (inv_x0 + 0.12, 4.64, inv_zb)],
      0.02, "cable_battery", "battery DC (51.2 V, up to ~120 A) + CAN/RS485 BMS link",
      "2 x 35-50 mm2 as supplied by the battery maker; keep it this short",
      "battery and inverter stand side by side; low voltage / high current, so this run must stay ~1-2 m")
cable("cable_earth_TD_T1_to_rods",
      [(TD[0], TD[1], 1.25), (TD[0], TD[1], -0.65), (16.4, 0.8, -0.65), (19.4, 0.8, -0.65), (19.4, 4.2, -0.65),
       (16.4, 4.2, -0.65), (16.4, 0.8, -0.65)],
      0.01, "cable_earth", "existing main earth, reused for the solar system: TD-T1 earth bar to the yard earth-rod ring "
      "(the inverter PE rides in the AC conduit)",
      "existing, per the ME quantities: 10 mm2 earth cable (cap tiep dia M10, 15 m), 4 copper-plated rods D16, "
      "L = 2.4 m, R <= 4 ohm",
      "down inside wall A, buried under the porch to the rod ring in the front yard")

# ================================================================= FRONT PV (future option, own layer)
# A separate steel frame bearing on the tops of the two front-terrace side walls (z 12.0), clear of the
# KT-41 polycarbonate pergola below (+10.8); 4 x 600 Wp portrait, pitched 10 deg down toward the rear (south).
FPV = dict(n=4, wp=600, long=2.278, short=1.134, gap=0.02, t=0.035, pitch=10.0,
           x_rear=13.95, x_front=16.30, z_rear=12.30, rafter=0.08, rail=0.04, rafter_y=(0.35, 2.50, 4.65))
FRONT_PV = "Solar Front"


def tilted_box(name, u0, u1, y0, y1, w0, w1, material, kind):
    """Box in the front-PV plane: u up the slope toward the street from (x_rear, z_rear), w normal to it."""
    p = math.radians(FPV["pitch"])
    verts = []
    for u in (u0, u1):
        for y in (y0, y1):
            for w in (w0, w1):
                verts.append((FPV["x_rear"] + u * math.cos(p) - w * math.sin(p), y,
                              FPV["z_rear"] + u * math.sin(p) + w * math.cos(p)))
    faces = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.update()
    ob = bpy.data.objects.new(name, me)
    coll(FRONT_PV).objects.link(ob)
    me.materials.append(MATS[material])
    ob["layer"], ob["kind"] = FRONT_PV, kind
    return ob


def build_front_pv():
    p = math.radians(FPV["pitch"])
    run = (FPV["x_front"] - FPV["x_rear"]) / math.cos(p)
    z_front = FPV["z_rear"] + (FPV["x_front"] - 0.05 - FPV["x_rear"]) * math.tan(p)
    box("fpv_rear_beam", FPV["x_rear"], FPV["x_rear"] + 0.10, 0.02, 4.98, FT_TOP, FPV["z_rear"], "metal", FRONT_PV,
        kind="pv_structure")
    box("fpv_front_beam", FPV["x_front"] - 0.10, FPV["x_front"], 0.02, 4.98, z_front - 0.10, z_front, "metal",
        FRONT_PV, kind="pv_structure")
    for i, y in enumerate((0.10, 4.90)):
        box(f"fpv_post_{i + 1}", FPV["x_front"] - 0.09, FPV["x_front"] - 0.01, y - 0.04, y + 0.04, FT_TOP, z_front - 0.10,
            "metal", FRONT_PV, kind="pv_structure")
    for i, y in enumerate(FPV["rafter_y"]):
        tilted_box(f"fpv_rafter_{i + 1}", 0.0, run, y - 0.03, y + 0.03, 0.0, FPV["rafter"], "metal", "pv_structure")
    w_rail = FPV["rafter"] + FPV["rail"]
    for i, u in enumerate((0.45, 1.85)):
        tilted_box(f"fpv_rail_{i + 1}", u, u + 0.04, 0.10, 4.90, FPV["rafter"], w_rail, "aluminium", "pv_structure")
    width = FPV["n"] * FPV["short"] + (FPV["n"] - 1) * FPV["gap"]
    y0 = 2.5 - width / 2
    for i in range(FPV["n"]):
        ya = y0 + i * (FPV["short"] + FPV["gap"])
        tilted_box(f"fpv_module_{i + 1}", 0.04, 0.04 + FPV["long"], ya, ya + FPV["short"], w_rail,
                   w_rail + FPV["t"], "pv", "pv_array")
        tilted_box(f"fpv_module_{i + 1}_frame", 0.04, 0.04 + FPV["long"], ya, ya + FPV["short"], w_rail - 0.005,
                   w_rail, "metal", "pv_frame")
    return y0, width


if NEW_BUILD:
    for name, *b in (("pull_box_dc_altar_room", 12.90, 13.10, 4.64, 4.80, 10.42, 10.58),
                     ("pull_box_ac_ceiling_B", 13.65, 13.85, 4.45, 4.65, 3.34, 3.50),
                     ("pull_box_ac_ceiling_A", 13.65, 13.85, 0.25, 0.45, 3.34, 3.50)):
        box(name, *b, "sheet", "Cables", kind="conduit_fitting")["note"] = "Pull box: keep an access panel in the ceiling or cornice."
    for name, pts, rad in (("sleeve_ac_terrace_edge", [(14.40, 4.90, 7.62), (14.40, 4.90, 6.95)], 0.032),
                           ("sleeve_dc_back_wall", [(6.28, 4.72, 10.50), (6.52, 4.72, 10.50)], 0.026)):
        tube(name, pts, rad, "metal", "Cables", "conduit_fitting")["note"] = (
            "Sleeve set before the pour and the waterproofing. The structural engineer confirms its place in the beam or wall.")

FPV_Y0, FPV_WIDTH = build_front_pv()
coll(FRONT_PV).hide_viewport = coll(FRONT_PV).hide_render = True  # far-future option: still exported, off by default
cable("cable_pv_dc_front_array_to_isolator",
      [(FPV["x_rear"] + 0.10, 4.70, FPV["z_rear"] + 0.04), (14.10, 4.77, FPV["z_rear"] + 0.04), (14.10, 4.77, 10.96),
       (16.87, 4.77, 10.96), (16.87, 4.77, 10.60), (inv_x0 - 0.11, 4.77, 10.60), (inv_x0 - 0.11, 4.77, BOX_Z0 - 0.10),
       (box_x0 + 0.20, 4.77, BOX_Z0 - 0.10), (box_x0 + 0.20, 4.77, BOX_Z0)],
      0.018, "cable_dc", "PV string 2 DC (+/-): 4 front modules into the inverter's second MPPT",
      "2 x 6 mm2 PV1-F (UV-rated) in UV-resistant conduit ~D25; needs an inverter with 2 MPPTs whose minimum "
      "operating voltage is below ~150 V (4 x 600 Wp in hot weather)",
      "from the rear edge of the front array over the B wall top, down its inside face, then beside the existing "
      "PV conduit around the street edge of the polycarbonate roof and back into the bottom of the IP65 breaker box above the inverter", layer=FRONT_PV)

# ================================================================= ROOF
F = "Roof"
SKY2 = (8.7, 9.45, 2.15, 3.9)
SKY1 = (7.8, 10.35, 0.2, 0.95)
# KT-04: 150 brick parapets, H 1100 above the slab
box("roof_slab", 5.9, 13.85, 0.15, 4.85, LR - SLAB, LR, "concrete", F,
    holes=slab_holes(LR - SLAB, LR, [SKY1, SKY2]), kind="roof_surface")
box("roof_wall_A_below_slab", 5.9, 13.45, 0, 0.2, LR - SLAB, LR, "white", F)
box("roof_wall_B_below_slab", 5.9, 13.45, 4.8, 5.0, LR - SLAB, LR, "white", F, tags=B)
box("roof_parapet_A", 5.9, 13.85, 0, 0.15, LR, TOP, "white", F, kind="parapet")
box("roof_parapet_B", 5.9, 13.85, 4.85, 5.0, LR, TOP, "white", F, tags=B, kind="parapet")
box("roof_parapet_rear", 5.9, 6.05, 0.15, 4.85, LR, TOP, "white", F, kind="parapet")
# hollow overhang box, soffit +10.65 (KC-45, KT-10)
box("roof_overhang_box", 5.9, 6.3, 0.5, 5.0, RC_ROOF_BOTTOM, LR - SLAB, "white", F)
box("roof_edge_beam", 6.3, 6.5, 0.5, 5.0, 10.7, LR - SLAB, "white", F)
box("roof_parapet_front", 13.7, 13.85, 0.15, 4.85, LR, TOP, "white", F, kind="parapet")

# skylight curbs (ô lấy sáng) with glass tops; skylight 2 is 1100 high with a top-hung window STT
# (600 x 500, sill 500) in each long side (KT-04 / KT-36)
box("sky2_curb", 8.55, 9.6, 2.0, 4.05, LR, LR + 1.1, "white", F,
    holes=[(SKY2[0], SKY2[1], SKY2[2], SKY2[3], LR - 0.1, LR + 1.2),
           (8.5, 9.65, 2.725, 3.325, LR + 0.5, LR + 1.0)], kind="obstruction")
box("sky2_glass", 8.55, 9.6, 2.0, 4.05, LR + 1.1, LR + 1.12, "glass", F, kind="obstruction")
for i, xc in enumerate((8.625, 9.525)):
    win_x(f"sky2_STT_{i + 1}", xc, 2.725, 3.325, LR + 0.5, LR + 1.0, F)
box("sky1_curb", 7.65, 10.5, 0.2, 1.07, LR, LR + 0.9, "white", F,
    holes=[(SKY1[0], SKY1[1], SKY1[2], SKY1[3], LR - 0.1, LR + 1.0)], kind="obstruction")
box("sky1_glass", 7.65, 10.5, 0.2, 1.07, LR + 0.9, LR + 0.92, "glass", F, kind="obstruction")

# water tank on two support beams (bồn nước mái)
box("water_tank_support_1", 6.6, 7.8, 3.2, 3.5, LR, LR + 0.3, "concrete", F, kind="obstruction")
box("water_tank_support_2", 6.6, 7.8, 4.3, 4.6, LR, LR + 0.3, "concrete", F, kind="obstruction")
box("water_tank", 6.6, 7.8, 3.3, 4.5, LR + 0.3, 13.4, "white", F, kind="obstruction")

# existing solar water heater: tilted collector + horizontal storage cylinder
collector = box("solar_water_heater_collector", 6.6, 7.75, 1.8, 2.95, LR + 0.3, LR + 0.36, "metal", F,
                kind="obstruction")
recenter(collector)
collector.rotation_euler.y = math.radians(-25)
box("solar_water_heater_tank", 7.75, 8.0, 1.8, 2.95, LR + 0.55, LR + 0.85, "white", F, kind="obstruction")

box("roof_hatch", 6.6, 7.5, 0.15, 1.05, LR, LR + 0.3, "metal", F, kind="obstruction")
box("vent_cap_wc2", 13.25, 13.35, 0.2, 0.3, LR, LR + 0.5, "metal", F, kind="obstruction")
box("power_point_booster_pump", 6.33, 6.43, 1.49, 1.59, LR, LR + 0.4, "metal", F, kind="power_point")
box("power_point_water_treatment", 10.15, 10.25, 4.35, 4.45, LR, LR + 0.4, "metal", F, kind="power_point")

# ================================================================= SHC working room (floor 2, owner Dec 2026)
# The SHC (x 5.4-7.8) is open to the stair well, which rises to skylight 2, so it is closed off on grid 3 with
# a framed glass wall and a sliding glass door at the stair landing. It stays the way into bedroom 03, WC 03
# and the laundry. Its AC goes back-to-back with bedroom 03's (ME HVAC T2: ID.03.T2 on the grid-4 wall above
# the bedroom door) and shares its D21 drain and pipe route: the floor-2 ceiling to
# the foot of the terrace-corner service shaft, then straight up it to the roof. The ME is out of date here: the
# owner says the outdoor units are on the roof and the pipes follow the service shaft.
OFF = dict(x=(X4, X3), y=(0.2, 4.8), glass_x=(7.74, 7.78), door_y=(0.22, 1.33), door_h=2.2,
           idu_y=(2.0, 2.8), idu_z=(L2 + 2.6, L2 + 2.88), riser_xy=(6.2, 0.3),
           odu_x=(6.15, 6.45), odu_bed3_y=(1.70, 2.38), odu_shc_y=(2.50, 3.18), odu_h=0.55)
F2, CEIL2 = "Floor 2", L3 - SLAB
gx0, gx1 = OFF["glass_x"]
box("f2_shc_glass_fixed", gx0, gx1, 1.35, 4.8, L2 + 0.03, CEIL2 - 0.03, "glass", F2, kind="partition")
box("f2_shc_glass_transom", gx0, gx1, 0.2, 1.35, L2 + OFF["door_h"] + 0.05, CEIL2 - 0.03, "glass", F2, kind="partition")
box("f2_shc_frame_floor", 7.72, 7.8, 0.2, 4.8, L2, L2 + 0.03, "aluminium", F2)
box("f2_shc_frame_head", 7.72, 7.8, 0.2, 4.8, CEIL2 - 0.03, CEIL2, "aluminium", F2)
box("f2_shc_frame_door_head", 7.66, 7.8, 0.2, 2.45, L2 + OFF["door_h"], L2 + OFF["door_h"] + 0.05, "aluminium", F2)
for i, y in enumerate((1.35, 2.5, 3.65)):
    box(f"f2_shc_mullion{i}", 7.72, 7.8, y - 0.02, y + 0.02, L2, CEIL2, "aluminium", F2)
dy0, dy1 = OFF["door_y"]
box("f2_shc_sliding_door", 7.68, 7.71, dy0, dy1, L2 + 0.01, L2 + OFF["door_h"] - 0.01, "glass", F2, kind="door")
for i, y in enumerate((dy0, dy1 - 0.03)):
    box(f"f2_shc_door_stile{i}", 7.675, 7.715, y, y + 0.03, L2 + 0.01, L2 + OFF["door_h"] - 0.01, "aluminium", F2)

box("f2_shc_desk", 5.45, 6.85, 4.2, 4.8, L2 + 0.71, L2 + 0.75, "furniture", F2)
box("f2_shc_desk_pedestal", 6.45, 6.85, 4.25, 4.8, L2, L2 + 0.71, "furniture", F2)
box("f2_shc_chair", 5.9, 6.4, 3.6, 4.1, L2, L2 + 0.5, "fabric", F2)

iy0, iy1 = OFF["idu_y"]
iz0, iz1 = OFF["idu_z"]
box("ac_indoor_bed3_T2", 5.07, 5.3, iy0, iy1, iz0, iz1, "white", F2, kind="ac_indoor_unit")
box("ac_indoor_SHC_T2", X4, X4 + 0.23, iy0, iy1, iz0, iz1, "white", F2, kind="ac_indoor_unit")
rx, ry = OFF["riser_xy"]
ox0, ox1 = OFF["odu_x"]
sy0, sy1 = OFF["odu_shc_y"]
by0, by1 = OFF["odu_bed3_y"]
zc, xw = CEIL2 - 0.12, X4 + 0.16
AC_PTS = [(5.2, iy0 + 0.08, iz0 + 0.06), (xw, iy0 + 0.08, iz0 + 0.06), (xw, iy0 - 0.08, iz0 + 0.06), (xw, iy0 - 0.08, zc),
          (xw, ry, zc), (rx, ry, zc), (rx, ry, L3), (rx, ry, LR + 0.15), (6.09, ry, LR + 0.15),
          (6.09, sy0 + 0.3, LR + 0.15), (ox0, sy0 + 0.3, LR + 0.3)]
tube("ac_pipe_T2_f2", AC_PTS[:7], 0.035, "white", F2, "ac_pipe")
tube("ac_pipe_T2_shaft", AC_PTS[6:8], 0.035, "white", "Floor 3", "ac_pipe")
tube("ac_pipe_T2_roof", AC_PTS[7:], 0.035, "white", F, "ac_pipe")
tube("ac_pipe_bed3_roof_branch", [(6.09, by0 + 0.3, LR + 0.15), (ox0, by0 + 0.3, LR + 0.3)], 0.03, "white", F, "ac_pipe")
tube("ac_condensate_T2", [(5.2, iy0 + 0.02, iz0 + 0.02), (5.45, iy0 + 0.02, iz0 + 0.02), (5.45, 1.8, iz0),
                          (5.45, 1.8, L2 - SLAB - 0.05)], 0.012, "white", F2, "ac_pipe")

for tag, (y0, y1) in (("bed3", OFF["odu_bed3_y"]), ("SHC", OFF["odu_shc_y"])):
    box(f"ac_outdoor_{tag}_stand", ox0 - 0.03, ox1 + 0.03, y0, y1, LR, LR + 0.1, "steel", F)
    box(f"ac_outdoor_{tag}_T2", ox0, ox1, y0, y1, LR + 0.1, LR + 0.1 + OFF["odu_h"], "white", F,
        kind="ac_outdoor_unit")

# steel pergola over the front terrace (mái che khung thép 02, KT-41): 2950 x 4600 frame of 50x100 boxes
# between the side walls, hung at +10.800 (section A-A: 1300 below the wall tops), some bays filled with
# 20x40 slats, the whole frame under one 10 mm polycarbonate sheet
PG2 = dict(x=(13.85, 16.8), y=(0.2, 4.8), z=10.8)
pz = PG2["z"]
for name, x0, x1, y0, y1 in (("back", 13.85, 13.9, 0.2, 4.8), ("mid", 15.783, 15.833, 0.2, 4.8),
                             ("front", 16.75, 16.8, 0.2, 4.8), ("A", 13.85, 16.8, 0.2, 0.25),
                             ("B", 13.85, 16.8, 4.75, 4.8), ("row1", 13.9, 15.783, 1.717, 1.767),
                             ("row2", 14.667, 16.75, 3.233, 3.283), ("col", 14.667, 14.717, 1.767, 4.75)):
    box(f"pergola2_frame_{name}", x0, x1, y0, y1, pz - 0.1, pz, "metal", F)
slat_bays = (("e", 13.9, 15.783, 0.25, 1.717, "x"), ("c", 14.717, 15.783, 1.767, 3.233, "y"),
             ("b", 14.717, 16.75, 3.283, 4.75, "x"))
for bay, x0, x1, y0, y1, along in slat_bays:
    if along == "x":
        for i in range(int((y1 - y0) / 0.08)):
            y = y0 + 0.04 + i * 0.08
            box(f"pergola2_slat_{bay}{i}", x0, x1, y - 0.01, y + 0.01, pz - 0.04, pz, "metal", F, kind="pergola")
    else:
        for i in range(int((x1 - x0) / 0.08)):
            x = x0 + 0.04 + i * 0.08
            box(f"pergola2_slat_{bay}{i}", x - 0.01, x + 0.01, y0, y1, pz - 0.04, pz, "metal", F, kind="pergola")
box("pergola2_polycarbonate_10mm", *PG2["x"], *PG2["y"], pz, pz + 0.01, "polycarbonate", F, kind="pergola")

# ================================================================= data for solar / battery planning
def bbox(ob):
    pts = [ob.matrix_world @ v.co for v in ob.data.vertices]
    return {k: [round(min(p[i] for p in pts), 3), round(max(p[i] for p in pts), 3)]
            for i, k in enumerate("xyz")}


NORTH_BEARING_X = 15  # street front (+x) faces N15°E, per the owner


def write_house_data():
    import json
    items = []
    for ob in scene.objects:
        if ob.type == "MESH" and ob.get("kind") and ob.get("kind") not in ("pergola", "cable"):
            items.append({"name": ob.name, "kind": ob["kind"], "layer": ob["layer"], "bbox": bbox(ob)})
    data = {
        "units": "metres",
        "coordinates": {
            "x": "length of lot, 0 = rear boundary, 20 = street boundary (front faces +x)",
            "y": "width of lot, 0 = grid A side, 5 = grid B side",
            "z": "height, 0 = finished floor level 1 (±0.000); street sidewalk is -0.45",
            "gltf": "house.glb is Y-up: gltf (X, Y, Z) = house (x, z, -y)",
            "north_bearing_of_plus_x_deg": NORTH_BEARING_X,
            "facing_bearings_deg": {
                "front_street_+x": NORTH_BEARING_X,
                "rear_-x": (NORTH_BEARING_X + 180) % 360,
                "side_A_-y": (NORTH_BEARING_X + 90) % 360,
                "side_B_+y": (NORTH_BEARING_X + 270) % 360,
            },
            "note": "bearings clockwise from true north; the front faces NNE, the rear faces SSW",
        },
        "location": {"city": "Da Nang, Viet Nam", "lat_approx": 16.0, "lon_approx": 108.25},
        "levels": {"floor_1": L1, "floor_2": L2, "floor_3": L3, "roof_slab_top": LR,
                   "parapet_top": TOP, "front_terrace_wall_top": FT_TOP, "front_yard": -0.35, "sidewalk": -0.45},
        "grid_axes_x": {"5": X5, "4": X4, "3": X3, "2": X2, "1": X1, "street": XF},
        "solar_candidate_surfaces": [
            {"name": "main_roof", "type": "flat RC slab", "top_z": LR,
             "usable_bbox": {"x": [6.05, 13.7], "y": [0.15, 4.85]},
             "outer_bbox": {"x": [5.9, 13.85], "y": [0.0, 5.0]},
             "edges": "parapets 1.1 m high (top z 12.2) on all four sides",
             "note": "best surface; tilt panels toward -x (SSW, azimuth ~195°). The rear parapet and water tank are on the sunny (south) side, so they shade the strip just north of them; subtract obstructions listed below"},
            {"name": "front_terrace_pergola", "type": "steel frame with a 10 mm polycarbonate roof sheet (mái che khung thép 02, KT-41)",
             "top_z": PG2["z"] + 0.01, "usable_bbox": {"x": list(PG2["x"]), "y": list(PG2["y"])},
             "outer_bbox": {"x": [13.85, 16.9], "y": [0.0, 5.0]},
             "edges": f"hung at z {PG2['z']} between stone-clad side walls that rise to z {FT_TOP} on y=0 and y=5; open to the street side",
             "note": f"on the north side of the roof mass: the roof parapet (z {TOP}) is {TOP - PG2['z']:.1f} m above it to the south and the side walls {FT_TOP - PG2['z']:.1f} m on both sides; panels would replace or sit on the polycarbonate; light steel frame (50x100x1.2 box), structural capacity unverified"},
            {"name": "front_yard_pergola", "type": "steel frame with a 10 mm polycarbonate roof sheet (mái che khung thép 01, KT-40)",
             "top_z": round(PG1_Z + 0.11, 2), "usable_bbox": {"x": [X1, XF], "y": [0.0, 5.0]},
             "edges": f"on 400 posts on the yard walls (top z {YARD_TOP:.2f}); the first 1.4 m (x < 16.9) is under the floor-2 overhang; the 3-storey house mass stands directly behind",
             "note": "north of a 12 m building, in its shadow most of the year; poor candidate"},
            {"name": "rear_terrace", "type": "tiled terrace floor (sân thượng)", "top_z": 7.48,
             "usable_bbox": {"x": [1.3, 5.9], "y": [0.15, 4.85]},
             "outer_bbox": {"x": [1.15, 6.3], "y": [0.0, 5.0]},
             "parapet_height": 0.92,
             "edges": "parapets 0.92 m; roof mass up to z 12.2 directly on the +x (north) side",
             "note": "south-facing and open to the sun, except for the parapets and whatever stands on the neighbouring rear lot (unknown)"},
        ],
        "front_pv_option": {
            "status": "far-future option (owner, Dec 2026); collection / viewer layer 'Solar Front', off by "
                      "default in the viewer, hidden in house.blend and left out of the renders",
            "modules": f"{FPV['n']} x {FPV['wp']} Wp portrait ({FPV['long'] * 1000:.0f} x {FPV['short'] * 1000:.0f} mm) = "
                       f"{FPV['n'] * FPV['wp'] / 1000:.1f} kWp, pitched {FPV['pitch']:.0f} deg down to the rear (195 deg SSW)",
            "array_extent": {"x": [FPV["x_rear"], FPV["x_front"]], "y": [round(FPV_Y0, 3), round(FPV_Y0 + FPV_WIDTH, 3)],
                             "z_low_edge": round(FPV["z_rear"] + FPV["rafter"] + FPV["rail"], 2)},
            "structure": f"own steel frame bearing on the tops of both front-terrace side walls (z {FT_TOP}): rear beam on "
                         "the wall tops, front beam on two short posts, 3 rafters, 2 rails; it does not load the "
                         "KT-41 polycarbonate pergola below. Trial sizes only; wall-top fixing and typhoon uplift "
                         "need an engineer",
            "why_raised": f"above the side walls (z {FT_TOP}) and the main-roof parapet (z {TOP}), so they no longer shade it",
            "yield_estimate": "~9-9.5 kWh/day average, ~3,300-3,500 kWh/yr; with the rear array (7.5 kWp total) "
                              "~30-35 kWh/day in the sunny months and ~18-22 in the rainy season",
            "electrical": "own string into the inverter's 2nd MPPT; DC run ~3 m down the B wall "
                          "(cable_pv_dc_front_array_to_isolator)",
            "load": "~160 kg modules + frame, ~12 kg/m2 over the terrace",
        },
        "sample_pv_layout": {
            "source": "../rooftop v3 (Option D), scripts/build_pergola.py",
            "modules": N_PV_MODULES, "module_wp": PV["pv_wp"], "kwp": N_PV_MODULES * PV["pv_wp"] / 1000,
            "module_size_mm": f"{PV['pv_long']} x {PV['pv_short']} x {PV['pv_t']} (Jinko JKM640N-66HL4M-BDV)",
            "arrangement": "2 rows x 4, portrait, on a steel pergola over the rear terrace",
            "pitch_deg": PV["pitch"], "faces_bearing_deg": (NORTH_BEARING_X + 180) % 360,
            "high_edge": f"the modules stop at x {PVF['front_x']}, leaving an open gap of ~0.24 m to the roof edge (x 5.9), as in the "
                         "contract's drawing. Below it, the two middle beams run on under the overhang and press their pads up against its soffit",
            "frame": {
                "type": "SINPOWER's frame as they sized it (owner, 25 Dec 2026) plus the 1.8 m rear straps: 100 x 100 x 1.8 posts and "
                        "beams, 40 x 80 x 1.8 purlins. Four posts, rear and front cross beams, a side beam on each side, two middle "
                        "beams running on to bearing pads under the roof overhang, four purlins, a light bar for the gutter. Layout scaled from the contract's top view, which carries no dimensions",
                **{k: list(v) if isinstance(v, tuple) else v for k, v in PVF.items()},
                "sections_h_b_t": {k: list(v) for k, v in PVS.items()},
                "quantities": pv_frame_quantities(),
                "members": [[n, g, [[round(c, 4) for c in q] for q in pts]] for n, g, pts in PV_MEMBERS],
                "rear_posts": "stand on the parapet corner posts (top +8.42), over the grid-5 columns",
                "front_posts": "stand on the parapet cap (+8.42) with locating bolts only: no concrete or parapet is broken out (owner, "
                               "Dec 2026). The cap carries weight, not uplift",
                "roof_contact": "in uplift the two bearing pads (x 6.24, y 1.55-1.85 and 3.15-3.45) push up on the soffit (+10.65) "
                                "through non-shrink grout, within ~0.1 m of the roof beam; they never hang from it. Factored push ~42 kN "
                                "in total, ~25 kN at one pad. Hand check: check_roof_beam.py (as-drawn bars, not an engineer's design)",
                "check": "check_pergola_frame.py (screening only, assumed wind coefficients)",
            },
            "battery": (f"{BAT['kwh']} kWh LFP floor-standing pack (GoodWe GW16.1-BAT-LV-G10, 470 x 245 x 895 mm, 122 kg) on a skid "
                        "+ wall-mounted GW6000-ES-C10 hybrid inverter and isolators, on the front terrace in the grid-B corner "
                        "(x 13.80-15.21, y 4.5-4.8, floor +7.48)"),
            "battery_door_clearance": DOOR_NOTE,
            "battery_rain_check": ("why beside the door (owner: less rain). Ray-cast, same GoodWe units, no rain screen, against x 14.45 / "
                                   "inverter x 15.30: at 5 m/s wind almost nothing reaches either unit; at 8 m/s ~30-60% less on the "
                                   "battery and up to 20% less on the inverter; from 12 m/s no gain, only the rain screen helps"),
            "battery_why": ("no sun after about 12:15: the B wall (to 12.0) blocks the WNW afternoon sun. April-August morning sun "
                            "does reach it, from the street side and through the polycarbonate, so it needs the opaque shade "
                            "(battery_shade); 17.0 m AC run to TD-T1; out of the garage (front yard) and the only "
                            "exit route; the A-side wall has the terrace tap and water risers, so the electrics stay off it; set back "
                            "beside the altar-room door to keep driven rain off it; clear of the floor and planter drains; "
                            "behind grid 1"),
            "battery_fixing": ("battery is floor-standing on a skid, with GoodWe's two anti-tip brackets on wall B (10 mm holes, 80 mm deep, "
                               "beside its top corners); no floor anchors along the B wall, where the "
                               "terrace rain drains run just under the slab (x 13.6-16.4, y ~4.66) and drop at x ~15.03. The only "
                               "B-wall pipe above the terrace is the roof downpipe at x ~13.6, ~0.17 m from the battery's house-side edge; locate it and other "
                               "pipes with the ME drawing and a detector before drilling"),
            "battery_enclosure": ("sheltered outdoor: the front terrace has a 10 mm polycarbonate roof (KT-41), but the street side "
                                  "is open above the 0.92 m parapet, so typhoon / NE-monsoon rain can drive in, and the air is "
                                  "salty and humid near the sea. Use an outdoor-rated unit, at least IP54/IP55 (IP65 if little extra "
                                  "cost), coastal-grade (C4/C5) finish; indoor-only IP20/IP21 units are not suitable. "
                                  "IP65 single 16 kWh packs are on sale in Da Nang (battery_shortlist), so no cabinet is "
                                  "needed: put the breakers, isolators and SPDs in a lockable IP65 box with bottom cable "
                                  "entries. An indoor pack (IP20/IP21, e.g. Deye RW-F16, Deye SE-F16-E, Dyness PowerBrick SC) would need "
                                  "a ventilated IP55 outdoor cabinet with a fan, which costs back most of the saving"),
            "battery_shade": {
                "status": "proposal for the owner's review (Dec 2026)", "layer": SHADE_LAYER,
                "bbox": {k: list(SHADE[k]) for k in "xyz"},
                "size_m": [round(SHADE[k][1] - SHADE[k][0], 2) for k in "xy"],
                "what": ("light-coloured opaque solid-aluminium sheet on 3 rails, hung from the KT-41 steel frame with a 0.12 m "
                         "air gap under the frame; not a polyethylene-core composite panel, because it is above a battery"),
                "sun_study": SUN_STUDY,
                "to_check": ("typhoon uplift and the extra load on the light KT-41 frame need an engineer; it also darkens "
                             "the B side of the terrace and the altar-room door"),
            },
            "rain_screen": {
                "status": "proposal for the owner's review (Dec 2026)", "layer": SCREEN_LAYER,
                "bbox": {k: list(SCREEN[k]) for k in "xyz"},
                "what": ("fixed overlapping aluminium louvres falling toward the street, coastal-grade finish, in a frame "
                         "fixed to wall B through a closer plate (open below z 8.16 for the AC conduit) and to one floor-standing post at the A end; open to air"),
                "why": ("the IP65/IP66 equipment tolerates rain; the screen keeps salty wind-driven rain off it and off "
                        "whoever is at the breaker box"),
                "to_check": ("typhoon wind load, post base and wall fixings need an engineer; the planter behind it is "
                             "reached from the A side"),
            },
            "battery_shortlist": BAT_SHORTLIST,
            "quotes": QUOTES,
            "battery_shortlist_checks": ("before buying: the official datasheet (IP rating, charging up to >= 50 C), "
                                         "whether the warranty covers an outdoor coastal install and the case finish "
                                         "(C4/C5; no inverter datasheet states one), warranty years and end-of-warranty "
                                         "capacity, that the battery is on the inverter maker's approved list, and "
                                         "whether the price includes VAT, "
                                         "delivery and carrying it up to floor 3"),
            "battery_watch": ("carried up three floors ; ~122 kg point load on the floor-3 slab near wall B: "
                              "engineer to confirm; keep the 0.1 m skid so terrace water never reaches it"),
            "dc_route": "the PV string runs ~23 m from the rear-terrace pergola over the roof to the front terrace",
            "string_electrical": (
                f"Jinko {PV['pv_wp']} Wp module, values from the quote: Voc ~{PV['voc']} V, "
                f"Vmp ~{PV['vmp']:.0f} V, Isc ~{PV['isc']} A, Imp ~{PV['imp']} A. String of {N_PV_MODULES}: Vmp ~{STRING_VMP:.0f} V, "
                f"Voc ~{STRING_VOC:.0f} V, ~{STRING_VOC_COLD:.0f} V at 15 C. The inverter needs a PV input limit of at least "
                "500 V (550-600 V gives margin) and at least 16 A per MPPT"),
            "rain": ("open 20 mm gaps between the modules and an open gap at the roof edge, as in the contract's drawing, so rain comes "
                     "through onto the terrace; a rear gutter under the low edge (x 0.76-0.93) falling to side A, and "
                     "one D90 downpipe (pv_downpipe) tight in the A corner inside the parapets (x 1.355, y 0.205). It ends open above the "
                     "terrace floor right behind the A-corner floor drain (floor_drain_rear_terrace_A; owner, Dec 2026). The owner first replaces the indoor-type drain covers, which can't keep up, with outdoor "
                     "dome grates. It is no rain roof. "
                     "Gutter size and drain capacity to be checked"),
            "maintenance_access": (
                "no walkway: the array runs wall to wall and nobody may step on the modules. Wash it from the main "
                "roof, standing behind the 1.1 m rear parapet, with a ~6 m water-fed pole (high edge is 0.4 m out and "
                "1.5 m below the parapet top); the installer adds a hose tap on the roof and a fall-arrest anchor in "
                "the RC roof edge. Module swaps need a scaffold tower on the terrace (2.1-2.7 m clear underneath); "
                "the gutter is cleared from the terrace side"),
            "wind_uplift_screening": (
                "order of magnitude only, not a design: ~24 m2 open mono-pitch canopy at 10 m in the Da Nang typhoon "
                "zone -> net uplift roughly 40-80 kN (4-8 t) against ~5.5 kN of steel and modules. The two rear post "
                "bases must be tied down to the columns below by the wall straps (never only the parapet posts, brick or cap); at the front the "
                "bearing beam pushes up on the roof overhang, which the engineer must check, with the terrace waterproofing made good; module clamps and rails to the "
                "maker's typhoon-zone spacing. Engineer's calculation and anchor pull-out tests before ordering steel"),
            "status": "concept only. The chosen frame does not pass the screening check: the owner accepts that risk (docs/quotes, 25 Dec 2026)",
        },
        "shc_working_room": {
            "status": "owner's choice, Dec 2026 (concept; not on the KT/ME drawings)",
            "bbox": {"x": list(OFF["x"]), "y": list(OFF["y"]), "z": [L2, CEIL2]},
            "area_m2": round((OFF["x"][1] - OFF["x"][0]) * (OFF["y"][1] - OFF["y"][0]), 1),
            "enclosure": "full-height aluminium-framed tempered glass on grid 3 (x 7.74-7.78) against the stair well, "
                         "with a 1.1 m sliding glass door at the stair landing (y 0.22-1.33, parks over the fixed "
                         "glass); the room is still the way into bedroom 03, WC 03 and the laundry",
            "ac": {
                "indoor": "ac_indoor_SHC_T2, 9000 BTU inverter wall split on the SHC face of the grid-4 wall, "
                          "above the bedroom-03 door, back-to-back with bedroom 03's ac_indoor_bed3_T2 (ME HVAC T2)",
                "outdoor": "ac_outdoor_SHC_T2 on the main roof along the rear parapet, beside bedroom 03's unit "
                           "(ac_outdoor_bed3_T2, position approximate: owner says near the service shaft and the "
                           "water tank). Check the front clearance to the solar water heater on site",
                "pipes": "shared with bedroom 03: two sets of Cu 6.4/9.5 + CV 5 x 2.5 mm2 (ME HVAC T2). "
                         "ac_pipe_T2_f2 through the wall and along the SHC ceiling to the foot of f3_service_shaft; "
                         "ac_pipe_T2_shaft straight up inside that shaft; ac_pipe_T2_roof through the roof slab and along "
                         "the rear parapet to both units (~10 m). Nothing crosses the rear terrace (owner, Dec 2026)",
                "condensate": "ac_condensate_T2: the existing D21 drain of bedroom 03 (concealed in the wall, "
                              "through the slab to the floor-1 kitchen drain); the SHC unit joins it",
                "power": "new 16-20 A circuit from TD-T2 (x ~10.6, same floor); it is on backup, so the outage "
                         "rule (at most two ACs at once) still applies",
            },
            "rough_cost_m_vnd": {"glass wall and slider": "20-28", "9000 BTU inverter split installed": "10-14"},
        },
        "battery_location": {"name": "front_terrace_grid_B_corner", "bbox": {"x": [13.8, 15.23], "y": [4.5, 4.8], "z": [7.48, 9.55]}},
        "battery_candidate_locations": [
            {"name": "porch", "bbox": {"x": [14.3, 15.5], "y": [0.2, 4.8], "z": [-0.05, 3.75]},
             "note": "covered outdoor porch right outside the front door, ~0.5 m from the main switchboard"},
            {"name": "living_room_wall_near_switchboard", "bbox": {"x": [12.5, 14.1], "y": [0.2, 0.6], "z": [0.0, 3.75]},
             "note": "indoor, same wall as TD-T1"},
            {"name": "floor3_storage_room", "bbox": {"x": [6.5, 7.65], "y": [2.1, 4.8], "z": [7.5, 10.95]},
             "note": "kho; close to the roof for short PV DC runs, far from the switchboard"},
            {"name": "rear_terrace", "bbox": {"x": [1.3, 5.9], "y": [0.15, 4.85], "z": [7.48, 8.4]},
             "note": "outdoor, needs weather enclosure"},
        ],
        "electrical": {
            "main_switchboard": "TD-T1 on the grid-A wall of the living room, ~0.4 m inside the front wall, mounted at H=1.5 m",
            "grid_supply": "street cable enters from x=20 along the grid-A side of the front yard",
            "earthing": "4 earth rods (D16, L=2.4 m, R<=4 ohm) in the front yard near x 16.4 / 19.4, y 0.8 / 4.2",
            "existing_earthing": {
                "source": "ME sheets E 01 (rod ring), E 11 (single-line diagrams) and the electrical quantities table",
                "electrode": "ring of 4 copper-plated rods D16 x 2.4 m in the front yard, target R <= 4 ohm, joined to "
                             "TD-T1's earth bar by a 10 mm2 earth cable (15 m in the quantities)",
                "reuse_for_solar": "yes: the solar system uses this electrode and TD-T1's earth bar; no new rods. The "
                                   "inverter, battery, PV frames and pergola steel reach it through a new PE in the "
                                   "feeder conduit (6 mm2 in the contract, 10 mm2 recommended)",
                "not_reusable": "the floor-3 board's earth: feeder P2 has only a 2.5 mm2 earth wire, too small for the "
                                "inverter and the PV steel, so they do not earth through TD-T3",
                "circuits_drawn_without_earth_wire": ["P3 living-room sockets", "P9 living + kitchen lighting",
                                                      "P11 low-voltage"],
                "rcd_as_drawn": "only P6 (hob) has a 30 mA RCBO",
                "lightning_rod_system": "none in the ME set",
                "check_on_site": "measure the electrode (<= 4 ohm) and the continuity from TD-T1's earth bar to the rods "
                                 "before relying on it; confirm what was really built, since these are design drawings",
            },
            "roof_spare_power": "two spare power points on the roof (booster pump, water treatment)",
            "evn_pole": (f"on the sidewalk in line with wall A, 3.5 m out from the gate (x {POLE['x']}, y {POLE['y']}); "
                         f"EVN meter on the pole ~6 m above the ground (z {POLE['meter_z']:.2f}) (owner, Dec 2026)"),
            "proposed_topology": ("pole -> EVN meter -> TD-T1 main breaker -> inverter GRID port; inverter LOAD/BACKUP port -> "
                                  "TD-T1 busbar (the whole house) via a manual bypass / changeover switch (the contract has a 100 A ATS instead); the hob and oven move to "
                                  "a small grid-only box ahead of the bypass; zero export until EVN approves"),
            "grid_connection": ("keep the existing buried service to TD-T1; the inverter feeder runs surface-mounted down "
                                "the front facade (17.0 m) into TD-T1; a smart meter (CT) on TD-T1's incoming main lets "
                                "the inverter offset whole-house use (zero export until EVN approves); the LOAD port "
                                "feeds TD-T1's busbar through the bypass / changeover switch"),
            "retrofit": {
                "context": "house finished (Dec 2026): bill savings first; the whole house except the hob and oven kept on in outages; visible conduit OK",
                "route": "facade: inverter -> front parapet -> down the open void in the corner between the flat "
                         "window wall and the white box side -> under the porch soffit -> core through the front-wall "
                         "pier above door D1 -> TD-T1",
                "backup_scope": "whole house except the hob and oven (owner, Dec 2026): TD-T1's busbar is fed from the inverter's "
                                "LOAD port through the bypass switch; P5 and P6 move to grid_only_box ahead of the bypass",
                "essential_circuits": ["P1 floor-2 feeder (TD-T2: master bedroom, bedroom 3, their ACs, common room)",
                                       "P2 floor-3 feeder (altar room, terrace)", "P3 living-room sockets", "P4 fridge",
                                       "P7 / P8 bedroom 1 + its AC", "P9 living + kitchen lighting", "P10 pump",
                                       "P11 low-voltage (wifi, cameras)"],
                "grid_only_circuits": ["P5 oven", "P6 hob"],
                "outage_ac_use": "owner, Dec 2026: normally one bedroom AC plus the fridge; two ACs at once is rare "
                                 "and the most allowed",
                "backup_estimate": "14.4 kWh usable, no sun, inverter-type ACs at ~0.3-0.4 kW each overnight: ~18-26 h "
                                   "with one AC (0.55-0.8 kW), ~12-17 h with two (0.85-1.2 kW), ~1.5-2 days on fans "
                                   "(0.25-0.4 kW)",
                "inverter_requirements": "backup output >= 5-6 kW (two ACs + fridge ~2-3 kW, ~3.5 kW starting); backup "
                                         "output with the grid up >= 40 A, since the whole house runs through it (a busy "
                                         "evening on the grid is ~8 kW / 36 A); >= 16 A per MPPT. The GoodWe "
                                         "GW6000-ES-C10 meets all three",
                "outage_rule": "no water heater, kettle or hair dryer while the ACs run: TD-T2 has no separate "
                               "water-heater circuit, so the inverter can overload",
                "protection": {
                    "pv_dc": "switch-disconnector + type 2 DC surge arrester at the array end (pv_dc_isolator_spd_array_end, "
                             "floor-3 back wall, 1.8 m above the terrace) and again in the IP65 breaker box above the inverter",
                    "ac": "type 2 AC surge arrester at TD-T1 and at the inverter's AC isolator (the feeder is longer than 10 m)",
                    "breaker_box": ("breaker_box_ip65 on the B wall 0.38 m above the inverter (~0.48 x 0.45 x 0.18 m, "
                                    "handles ~1.8 m above the terrace floor, out of children's reach): a lockable IP65 "
                                    "polycarbonate or GRP enclosure, UV-stable, with a clear door and ~24 DIN modules. It "
                                    "holds the PV DC isolators (one per string), the DC SPD, the AC isolators for GRID in "
                                    "and LOAD out, and the AC SPD. All cables enter through glands in the bottom, with a "
                                    "drip loop; keep a breather/drain plug at the lowest point against condensation. "
                                    "The battery's own DC breaker stays on the battery"),
                    "bonding": "pergola steel and every module frame bonded to the inverter earth bar "
                               "(the 6 mm2 bonding wire in the PV DC conduit, cable_pv_dc_array_to_isolator); PE in the feeder conduit to TD-T1 and the existing earth rods",
                    "backup_circuits": "30 mA RCDs on TD-T1 that still trip in backup mode (P3, P9 and P11 are drawn "
                                       "without an earth wire, so the RCD is their only shock protection); neutral-earth "
                                       "link in backup mode set up as the inverter manual says",
                    "note": "for the licensed electrician to confirm",
                },
                "breaking_costs_vnd_million": {
                    "core through the front-wall pier + patch": [0.2, 0.4],
                    "facade conduit installed (mostly hidden in the corner by the white box), clips, paint touch-up": [1.5, 2.5],
                    "TD-T1 rework: bypass switch + grid-only box for the hob and oven (electrician)": [1.0, 1.5],
                },
                "breaking_costs_note": "rough Da Nang labour + materials, +/-50%; equipment and cable extra; total ~3-4.5 M VND",
                "rejected": {
                    "front service-shaft chain": "~7-12 M VND + risk: opens both shafts, WC 02 tiles and ceiling, "
                                                 "and cores the terrace slab under its waterproofing",
                    "grid-tie at TD-T3": "~2-3 M VND, but outage backup cannot reach the floor-1 fridge",
                    "direct span from the pole meter": "rejected by the owner",
                    "ME stair-core feeder path": "needs wall and slab chasing through finished rooms",
                },
            },
        },
        "cable_routes": CABLES,
        "service_shafts": SHAFTS,
        "rear_terrace_concrete": {
            "layer": RC_LAYER,
            "elements": [{"name": ob.name, "kind": ob["kind"], "bbox": bbox(ob), "note": ob["note"]}
                         for ob in coll(RC_LAYER).objects],
            "columns_below": "C3, 200 x 300, 6D18, at grid 5 (x 1.15-1.45) and grid 4 (x 5.30-5.60) on both sides; they stop at +7.40",
            "slab": "120 mm, top +7.40; the tiled floor is +7.48, so anchors pass ~80 mm of finishes and waterproofing",
            "frame_supports": [
                "rear posts: on the owner-reported corner posts, for weight only; the uplift goes down a steel strap on the rear wall face into "
                "the grid-5 columns, because the starter bars into the parapet posts are short",
                "front posts: on the parapet cap, for weight and sideways load only, never uplift",
                "front uplift: the bearing beam pushes up on the overhang soffit next to roof beam D2TM; nothing hangs from it",
                "nothing is fixed to the slab alone, the brick or the back wall",
            ],
            "status": "design drawings, not as-built; the parapet corner posts (assumed size) and the 100 mm parapet cap are owner-reported; there are no parapet posts at grid 4 (owner). Engineer to design the anchors",
        },
        "objects": items,
        "sources": ["1.KT ... 14.12.23.pdf (architecture)", "2.KC ... 3.4.24.pdf (structure, rear terrace only)",
                    "3.ME ... 26.12.23.pdf (M&E)"],
    }
    if NEW_BUILD:
        e = data["electrical"]
        del e["retrofit"]
        e["grid_connection"] = ("buried service to TD-T1; the inverter feeder runs concealed in wall B and above the floor-1 "
                                "ceiling. TD-T1 also holds the bypass switch and the grid-only section (hob, oven)")
        e["proposed_topology"] = ("meter -> TD-T1 main breaker -> inverter GRID port; inverter LOAD port -> TD-T1 busbar through the "
                                  "bypass switch; hob and oven on the grid-only section")
    with open(os.path.join(OUT_DIR, "house_data.json"), "w") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    with open(os.path.join(OUT_DIR, "web", "house_data.json"), "w") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


# ================================================================= lights, world, cameras
world = bpy.data.worlds.new("World")
scene.world = world
world.use_nodes = True
bg = world.node_tree.nodes.get("Background")
bg.inputs["Color"].default_value = (0.62, 0.74, 0.92, 1.0)
bg.inputs["Strength"].default_value = 0.55

sun_data = bpy.data.lights.new("Sun", "SUN")
sun_data.energy = 5.0
sun_data.angle = math.radians(2)
sun = bpy.data.objects.new("Sun", sun_data)
from mathutils import Vector
sun.rotation_euler = Vector((-1.0, 0.7, -1.3)).to_track_quat("-Z", "Y").to_euler()
coll("Site").objects.link(sun)


def camera(name, loc, target, lens=24, ortho=None):
    cd = bpy.data.cameras.new(name)
    cd.lens = lens
    cd.clip_end = 500
    if ortho:
        cd.type = "ORTHO"
        cd.ortho_scale = ortho
    cam = bpy.data.objects.new(name, cd)
    cam.location = loc
    d = [t - l for t, l in zip(target, loc)]
    from mathutils import Vector
    cam.rotation_euler = Vector(d).to_track_quat("-Z", "Y").to_euler()
    scene.collection.objects.link(cam)
    return cam


cams = {
    "street": camera("Cam_Street", (31.5, -5.5, 2.2), (17.0, 2.6, 6.2), lens=22),
    "aerial": camera("Cam_Aerial", (33.0, -15.0, 24.0), (10.0, 2.5, 4.5), lens=30),
    "rear": camera("Cam_Rear", (-12.0, -9.0, 16.0), (7.0, 2.5, 5.0), lens=30),
    "rear_close": camera("Cam_RearClose", (-4.0, -5.0, 12.5), (6.0, 2.5, 9.5), lens=28),
    "cutaway": camera("Cam_Cutaway", (10.0, 24.0, 9.0), (9.5, 2.5, 4.5), lens=24),
    "terrace": camera("Cam_Terrace", (18.6, -0.6, 10.3), (14.9, 4.2, 9.2), lens=20),
    "terrace_in": camera("Cam_TerraceIn", (13.6, 0.9, 9.3), (16.0, 4.4, 8.9), lens=18),
    "terrace_rc": camera("Cam_TerraceRC", (-3.2, -4.6, 13.2), (4.1, 2.6, 8.3), lens=30),
    "frame": camera("Cam_Frame", (-5.5, -6.5, 15.2), (3.5, 2.5, 8.4), ortho=11.6),
    "plan": camera("Cam_Plan", (10.0, 2.5, 30.0), (10.0, 2.5, 0.0), ortho=21.0),
}
scene.camera = cams["street"]

bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT_DIR, "house.blend"))
os.makedirs(os.path.join(OUT_DIR, "web"), exist_ok=True)
for path in (os.path.join(OUT_DIR, "house.glb"), os.path.join(OUT_DIR, "web", "house.glb")):
    bpy.ops.export_scene.gltf(filepath=path, export_format="GLB", export_extras=True,
                              export_cameras=False, export_lights=False)
write_house_data()

# ================================================================= renders
if "--render" in ARGS:
    for eng in ("BLENDER_EEVEE", "BLENDER_EEVEE_NEXT"):
        try:
            scene.render.engine = eng
            break
        except TypeError:
            continue
    scene.view_settings.view_transform = "AgX"
    try:
        scene.view_settings.look = "AgX - Medium High Contrast"
    except TypeError:
        pass
    scene.render.resolution_x = 1600
    scene.render.resolution_y = 1000
    try:
        scene.eevee.taa_render_samples = 32
    except AttributeError:
        pass
    rdir = os.path.join(OUT_DIR, "renders")
    os.makedirs(rdir, exist_ok=True)

    def set_hidden(pred):
        for ob in scene.objects:
            if ob.type == "MESH":
                ob.hide_render = bool(pred(ob))

    def shoot(key, fname):
        scene.camera = cams[key]
        scene.render.filepath = os.path.join(rdir, fname)
        bpy.ops.render.render(write_still=True)

    set_hidden(lambda ob: False)
    shoot("street", "01_street.png")
    shoot("aerial", "02_aerial.png")
    shoot("rear", "03_rear.png")
    shoot("rear_close", "06_rear_roof_overhang.png")

    wall_A = ("f3_front_wall_A", "f3_stone_fin_face")
    set_hidden(lambda ob: ob.name in wall_A or ob.get("layer") == SCREEN_LAYER)
    shoot("terrace", "07_battery_shade.png")
    set_hidden(lambda ob: ob.name in wall_A)
    shoot("terrace", "08_rain_screen.png")
    shoot("terrace_in", "09_rain_screen_inside.png")

    rc_hides = ("f3_slab", "f3_rear_parapet", "f3_rear_wall", "f3_wall_B_rear_return", "pv_module", "pv_gutter", "pv_downpipe")
    coll(RC_LAYER).hide_render = False
    # 8 mm proud of the walls they sit in, so shared faces don't flicker (the .blend and .glb are already saved)
    for ob in coll(RC_LAYER).objects:
        mid = sum((v.co for v in ob.data.vertices), Vector()) / len(ob.data.vertices)
        for v in ob.data.vertices:
            v.co += Vector([math.copysign(0.008, a - b) for a, b in zip(v.co, mid)])
    set_hidden(lambda ob: ob.name.startswith(rc_hides) or ob.get("layer") in ("Roof", "Cables"))
    shoot("terrace_rc", "10_rear_terrace_concrete.png")
    coll(RC_LAYER).hide_render = True

    set_hidden(lambda ob: not ob.name.startswith(("pv_post", "pv_base_plate", "pv_beam", "pv_purlin", "pv_bearing")))
    shoot("frame", "11_rear_frame.png")

    set_hidden(lambda ob: ob.get("side_B"))
    shoot("cutaway", "04_cutaway.png")

    scene.render.resolution_y = 470
    for lvl, keep in (("f1", {"Site", "Floor 1"}), ("f2", {"Site", "Floor 1", "Floor 2"}),
                      ("f3", {"Site", "Floor 1", "Floor 2", "Floor 3"})):
        set_hidden(lambda ob: not ({c.name for c in ob.users_collection} & keep)
                   or (ob.name.startswith("pergola1") and lvl != "f1"))
        shoot("plan", f"05_plan_{lvl}.png")

# ================================================================= hero renders (Cycles)
if "--hero" in ARGS:
    scene.render.engine = "CYCLES"
    try:
        prefs = bpy.context.preferences.addons["cycles"].preferences
        prefs.compute_device_type = "METAL"
        prefs.get_devices()
        for d in prefs.devices:
            d.use = True
        scene.cycles.device = "GPU"
    except Exception as e:
        print("GPU unavailable, using CPU:", e)
    scene.cycles.samples = 96
    scene.cycles.use_denoising = True
    scene.view_settings.view_transform = "AgX"
    scene.view_settings.look = "AgX - Medium High Contrast"
    scene.render.resolution_x, scene.render.resolution_y = 2400, 1350
    # early-summer morning sun (az ~70°, alt ~25°) lights the NNE-facing street front
    az, alt = math.radians(70), math.radians(25)
    t = -(az - math.radians(NORTH_BEARING_X))
    from mathutils import Vector
    to_house = -Vector((math.cos(alt) * math.cos(t), math.cos(alt) * math.sin(t), math.sin(alt)))
    sun.rotation_euler = to_house.to_track_quat("-Z", "Y").to_euler()
    sun_data.energy = 4.5
    sun_data.angle = math.radians(1.5)
    bg.inputs["Strength"].default_value = 0.7
    scene.render.film_transparent = True  # the web page supplies the sky
    for ob in scene.objects:
        if ob.type == "MESH":
            ob.hide_render = False
    hero_cams = {
        "hero_street": (camera("Cam_HeroStreet", (30.0, -8.0, 2.4), (16.5, 2.4, 6.3), lens=26), False),
        "hero_aerial": (camera("Cam_HeroAerial", (31.0, -17.0, 22.0), (10.0, 2.5, 5.0), lens=32), False),
        "hero_rear": (cams["rear"], False),
        "hero_overhang": (cams["rear_close"], False),
        "hero_cutaway": (cams["cutaway"], True),
    }
    rdir = os.path.join(OUT_DIR, "renders")
    os.makedirs(rdir, exist_ok=True)
    for key, (cam, cut) in hero_cams.items():
        for ob in scene.objects:
            if ob.type == "MESH":
                ob.hide_render = bool(cut and ob.get("side_B"))
        scene.camera = cam
        scene.render.filepath = os.path.join(rdir, f"{key}.png")
        bpy.ops.render.render(write_still=True)
