# Facade Feeder + Essentials Panel Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Re-route the inverter feeder along the front facade, and record the essentials circuits and the retrofit (breaking) costs in the model data and docs.

**Architecture:** `build_house.py` is the single source of truth. It builds the cable tube and writes `house_data.json` and `web/house_data.json`. The viewer reads the JSON, so it needs no code change.

**Tech Stack:** Blender 5.3 Python (`--background`), three.js viewer (unchanged), plain Python for the checks.

**Spec:** `docs/superpowers/specs/2026-12-19-facade-feeder-design.md`

## Global Constraints

- Coordinates are house metres: x is rear → street (0–20), y is A → B (0–5), z = 0 at floor 1.
- Conduit: one heavy-duty PVC D40–50, UV-stable, painted. It carries 2 × 16 mm² grid-in, 2 × 16 mm² load-out, PE and the shielded RS485 pair.
- Costs are in VND, ±50%:
  - pier core + patch 0.2–0.4 M
  - facade conduit 2–3 M
  - TĐ-T1 / backup-panel rework 1–1.5 M
  - total ~3–5 M
- Essentials: P3, P4, P9, P11, P2.
- Grid only: P1, P5, P6, P7, P8, P10.
- Rejected options:
  - shaft route ~7–12 M + risk
  - TĐ-T3 tie ~2–3 M (no fridge backup)
  - direct meter span (owner rejected)

## Review Focus

- **Clash:** the conduit must not pass through the porch shaft (x 14.3–15.4, y 0.2–0.4, z 0–3.75) or door D1's opening (front wall x 14.1–14.3, y 0.7–4.3, z 0–2.7). Covered by the Task 1 check.
- **Pergola:** the conduit must stay below the yard pergola (z 3.3) along the porch, and outside the stone fin face (x > 16.93) on the way down. Covered by the Task 1 check.
- **Stale route text:** nothing in AGENTS.md may still describe the shaft route as the current one. Covered by the Task 2 grep.

---

### Task 1: Re-route the feeder and record the retrofit in the data

**Files:**
- Modify: `build_house.py`: the `cable("cable_ac_TD_T1_to_inverter", ...)` call, and `"grid_connection"` in `write_house_data()`
- Test: `scratch check` (inline python below, not committed)

**Interfaces:**
- Produces: `house_data.json → electrical.grid_connection` (str) and `electrical.retrofit` (dict) with these keys:
  - `route` (str)
  - `essential_circuits` (list of str)
  - `grid_only_circuits` (list of str)
  - `breaking_costs_vnd_million` (dict: item → [low, high])
  - `rejected` (dict: option → str)

- [ ] **Step 1: Rewrite the cable's points** to the spec path. Waypoints:
  1. Inverter right side (15.78, 4.70, 8.50).
  2. Along the B wall to (16.60, 4.70, 8.50).
  3. Along the parapet face to (16.60, 0.30, 8.50).
  4. Up to 8.55, then out to (16.97, 0.30, 8.55).
  5. To (16.97, 0.12, 8.55), then down to (16.97, 0.12, 2.90).
  6. Back to (16.88, 0.25, 2.90).
  7. To (15.50, 0.25, 2.90), then (15.50, 0.48, 2.90).
  8. To (13.75, 0.48, 2.90), then (13.75, 0.30, 2.90).
  9. Down to (13.75, 0.30, 1.85).

  Update the spec and note strings to the facade description.

- [ ] **Step 2: Add `"retrofit"`** under `"electrical"` with the Global Constraints values. Replace the `"grid_connection"` text with the facade route.

- [ ] **Step 3: Rebuild:** `/Applications/Blender.app/Contents/MacOS/Blender --background --python build_house.py -- --render`. Expected: no `Error` or `Traceback` lines.

- [ ] **Step 4: Run the check**

```python
import json; d = json.load(open("web/house_data.json"))
c = {r["name"]: r for r in d["cable_routes"]}["cable_ac_TD_T1_to_inverter"]
assert 15 <= c["length_m"] <= 18
pts = c["points"]
def seg_hits(a, b, box, n=200):
    return any(all(box[0][k] < a[k] + (b[k]-a[k])*t/n < box[1][k] for k in range(3)) for t in range(n+1))
porch = ((14.3, 0.2, 0.0), (15.4, 0.4, 3.75)); door = ((14.1, 0.7, 0.0), (14.3, 4.3, 2.7))
assert not any(seg_hits(a, b, porch) or seg_hits(a, b, door) for a, b in zip(pts, pts[1:]))
assert all(p[2] < 3.3 for p in pts if 14.3 < p[0] < 16.9)
r = d["electrical"]["retrofit"]
assert r["essential_circuits"][:1] and sorted(r["breaking_costs_vnd_million"]) and "shaft" in str(r["rejected"]).lower()
print("ok", c["length_m"])
```

Expected: `ok` followed by a length between 15 and 18.

- [ ] **Step 5: Commit:** `git add build_house.py house.blend house.glb house_data.json web/ renders/ && git commit -m "Route the inverter feeder down the facade; record essentials circuits and retrofit costs"`

### Task 2: Docs and live check

**Files:**
- Modify: `AGENTS.md`: the "Grid connection" section and the `cable_ac_TD_T1_to_inverter` row of the routes table, plus the shaft-paragraph sentence about the inverter feeder
- Add: this plan and the spec (already written)

- [ ] **Step 1:** Rewrite "Grid connection" to cover:
  - the facade route
  - the essentials panel circuits and backup time (~15–25 h at 0.5–1 kW)
  - the breaking-cost table
  - a "Rejected" list: the shafts, TĐ-T3, the direct span, and the ME stair-core path kept as a note

  Update the table row to the new length. Fix the shaft paragraph: no power goes through the shafts.
- [ ] **Step 2: Verify:** `grep -n "shaft-chain\|front service-shaft chain" AGENTS.md` prints nothing. The routes-table length matches the Task 1 length.
- [ ] **Step 3: Visual check:** serve, then open the viewer in Playwright with a cache-busting query. In the Street view, the conduit runs down the stone fin and along the porch with no clash.
- [ ] **Step 4: Commit and push:** `git add AGENTS.md docs/ && git commit -m "Document the facade feeder, essentials panel and retrofit costs" && git push`. Then `gh api repos/manhtai/house/pages/builds/latest --jq '.status+" "+.commit[0:7]'` should print `built <sha>`.
