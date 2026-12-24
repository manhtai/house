# House 3D model — agent guide

A 3D model of a 3-storey row house in Đà Nẵng, Viet Nam, built from the designer's construction drawings.
Its next use is **planning the solar PV panels and battery pack**: where the panels go, where the
battery and inverter go, and how the cables run between them.

## Files

| Path | What it is |
|---|---|
| `build_house.py` | **Source of truth.** Blender script that builds everything below. Edit this, never the outputs. |
| `check_pergola_frame.py` | Screening check of the PV frame (wind and gravity). Reads the frame from `house_data.json`. |
| `check_roof_beam.py` | Hand check of the roof beam and overhang soffit under the frame's upward push. The results stay out of `frame.md` (owner). |
| `house.blend` | Blender scene. Collections: `Site`, `Floor 1`, `Floor 2`, `Floor 3`, `Roof`, plus the solar, battery, shade and cable layers. Cameras for each preview. |
| `house.glb` | glTF export (Y-up), with custom properties kept as node `extras`. |
| `house_data.json` | Machine-readable facts: levels, grid axes, candidate surfaces, battery locations, electrical points, bounding boxes of every tagged object. **Read this first.** |
| `index.html` | Browser viewer (three.js), published at https://manhtai.github.io/house/. Loads `web/house.glb` and `web/house_data.json`. Open it with `?dims` to start in the rooftop-dimensions view. |
| `web/` | Copies of `house.glb` and `house_data.json` that the viewer loads, plus a redirect from the old viewer URL. |
| `renders/` | PNG previews (street, aerial, rear, roof overhang, cutaway, floor plans). |
| `docs/quotes/` | Installer quotes, one file each: line items, equipment checks against datasheets, gaps and questions to send. |
| `frame.md` | Quote request (Vietnamese) for the rear PV frame: steel quantities, anchors, options. Its numbers come from `house_data.json → sample_pv_layout.frame.quantities`; update it when the frame changes. |
| `draw_frame.py` | Draws the dimensioned sheet `renders/12_rear_frame_dimensions.png` from `house_data.json`. `build_house.py --render` makes `renders/11_rear_frame.png`. |
| `docs/learn/` | Owner's course on the solar + battery system, in English (`en/`) and Vietnamese (`vi/`), with an owner card in `README.md`. It quotes the house facts here; when a system fact changes (equipment, circuits, routes, settings), update both languages. |

The drawings are in `~/Library/Mobile Documents/com~apple~CloudDocs/House/`:
- `1.KT … 14.12.23.pdf`: architecture (plans, elevation, section, door schedule).
- `3.ME … 26.12.23.pdf`: M&E (power, lighting, HVAC, plumbing).
- `2.KC …` is the structural set. Used so far only for the rear-terrace beams (see "Rear terrace concrete"); check it before putting load on a slab or pergola.

None of the PDFs have a usable text layer. Render pages to PNG (PyMuPDF via `uv run --with pymupdf`) and read them as images.

## Rebuild and view

```fish
# rebuild model + glb + json (add --render to also refresh renders/, ~15 s)
/Applications/Blender.app/Contents/MacOS/Blender --background --python build_house.py -- --render

# view in a browser at http://localhost:8765
python3 -m http.server 8765
```

The viewer loads three.js from jsDelivr, so it needs internet access. Clicking an object shows its
extents in house coordinates. Layer toggles, a cutaway and solar overlays are in the panel on the left.
The date and time sliders place the sun with a NOAA approximation for the site and cast real-time
shadows, so you can check panel shading. A red arrow beside the street marks north.
The **Roof & terrace dimensions** toggle draws lengths and widths on the rear terrace, the main roof and the front pergola roof.
Its panel gives overall, clear and fixture-free areas, and a button copies them as text for a quote.

The **Show only the steel frame** toggle (or `?frame` in the URL) hides everything except the rear PV frame's posts, base plates, beams, purlins and bearing pads.
Turn on **Rear terrace concrete** as well to see what the frame stands on.

## Coordinate system (metres)

- **x**: along the lot. `0` = rear boundary, `20` = street boundary. The house faces the street at **+x**.
- **y**: across the lot. `0` = grid line A side, `5` = grid line B side. Looking from the street, A is on the **left**.
- **z**: up. `0` = finished floor level 1 (±0.000). The sidewalk is `-0.45`.
- In `house.glb` (Y-up): glTF `(X, Y, Z)` = house `(x, z, -y)`. The web viewer rotates the model back to house coordinates.
- Grid axes along x: `5`=1.15, `4`=5.40, `3`=7.80, `2`=10.35, `1`=15.50.

**Orientation (given by the owner): the street front (+x) faces N15°E**, i.e. bearing 15°.
Bearings, clockwise from true north:

| Side | Direction | Bearing |
|---|---|---|
| Front / street | +x | 15° (NNE) |
| Rear | −x | 195° (SSW) |
| Grid-A side | −y | 105° (ESE) |
| Grid-B side | +y | 285° (WNW) |

To convert a compass bearing `b` to a house-plane direction, use `θ = −(b − 15°)` (counter-clockwise from +x),
then `(cos θ, sin θ)`. True south is therefore ≈ (−0.97, −0.26): mostly toward the rear, slightly toward the A side.
The location is Đà Nẵng (≈16.0° N, 108.25° E, UTC+7). Because the latitude is low, the noon sun is
north of the house from about early May to early August.
The value is stored in `house_data.json → coordinates.north_bearing_of_plus_x_deg`. It is set by
`NORTH_BEARING_X` in `build_house.py`, and the web viewer reads it from the JSON.

## Key levels

| | z |
|---|---|
| Floor 1 / Floor 2 / Floor 3 | 0.00 / 3.90 / 7.50 |
| Rear and front terrace floors (floor 3) | 7.48 |
| Main roof slab top | 11.10 |
| Roof parapets, top | 12.20 |
| Front-terrace side walls, top | 12.00 |
| Front-terrace pergola (KT-41), polycarbonate | ≈ 10.80 |
| Yard walls and gate frame, top / front-yard pergola | 2.45 / ≈ 2.95 |
| Water tank top (highest object) | 13.40 |

## Massing in one paragraph

The lot is 20 m × 5 m. From the street: a gated front yard (x 15.5–19.85) between 2.8 m yard walls (top 2.45), under a steel pergola
on 0.4 m posts on the wall tops (z ≈ 2.95), with a 12% motorbike ramp on the B side up to the porch, then the porch and front door (x 14.1–15.5). The house body runs back to x 1.15, and behind
it is a 1 m light well with a 2.35 m fence. Floor 2 cantilevers to x 16.9 over the yard, with a
balcony inside a white box frame. On the A side, the front is one flat timber-clad wall at x 16.2–16.4: the WC 02 window wall, continuing up as the floor-3 parapet. In front of it, between the stone fin (wall A) and the side of the white box (y 1.7–1.9), a void (y 0.2–1.7) is open from the porch to the sky. The box is flush with the floor-2 front at x 16.9; its opening is y 1.9–4.8, from the floor up to z 7.1. Floor 3 is set back at both ends: a rear terrace (x 1.3–5.9), an
enclosed core (storage room, stair, altar room; x 6.3–13.45) and a front terrace (x 13.45–16.9)
under a steel pergola hung at z ≈ 10.8, between stone-clad side walls that rise to 12.0. The main roof slab covers x 5.9–13.85. It overhangs the rear
terrace by 0.4 m: the floor-3 back wall is at x 6.3–6.5, and a full-height service shaft fills
the A-side corner (x 5.9–6.5, y 0–0.5).
The side walls at y=0 and y=5 are boundary walls: neighbours are built right up to them. Their heights are unknown, so they are not modelled.

## Solar-relevant facts (details and bounding boxes in `house_data.json`)

**Candidate PV surfaces** (`solar_candidate_surfaces`):
1. `main_roof` (best surface): flat concrete slab at z 11.10, clear area x 6.05–13.7 × y 0.15–4.85, with 1.1 m parapets (150 brick) all round.
   Already occupied (all `kind: "obstruction"`):
   - water tank on two supports, x 6.6–7.8, y 3.2–4.6, up to z 13.4
   - existing solar water heater, x 6.6–8.0, y 1.8–2.95
   - skylight 2 over the stair, x 8.55–9.6, y 2.0–4.05, 1.1 m curb with a small window (STT) in each long side
   - skylight 1, x 7.65–10.5, y 0.2–1.07, 0.9 m curb
   - roof hatch, x 6.6–7.5, y 0.15–1.05
   - vent cap, x ≈ 13.3, y ≈ 0.25
   - two AC outdoor units (bedroom 03 and SHC, `kind: "ac_outdoor_unit"`) along the rear parapet, x 6.15–6.45, y 1.7–3.18

   The largest clear block is roughly x 10.5–13.7 × y 0.15–4.85 (≈ 15 m²), plus strips around the skylights.
   Tilt panels toward −x (azimuth ≈ 195°, SSW). The rear parapet, water tank and solar water heater
   are on the sunny (south) side of the roof, so they shade the area just north (+x) of them.
2. `front_terrace_pergola`: a steel frame roofed with a 10 mm polycarbonate sheet (KT-41) hung at z ≈ 10.8 (section A-A), x 13.85–16.8 × y 0.2–4.8, open towards the street. The stone-clad walls on both sides rise to 12.0. The front-yard canopy (KT-40) has the same polycarbonate roof.
   It sits low on the north side of the roof: the roof parapet (12.2) to its south and the side walls (1.2 m above it) shade it.
3. `front_yard_pergola`: steel pergola at z ≈ 2.95, x 15.5–20 × y 0–5, on 0.4 m posts on the yard walls. It is low and north of the 12 m house, so it is in shadow most of the year. Poor candidate.
4. `rear_terrace`: floor at z 7.48 with 0.92 m parapets. It faces south and is open to the sun. Its own house is to the north, so only the parapets and the unknown rear neighbour shade it.

Both pergolas are light steel frames (KT-40 / KT-41 details). Their load capacity is unverified.

**Electrical** (from 3.ME, sheet "Mặt bằng cấp nguồn tầng 1"):
- Main switchboard **TĐ-T1** (`main_switchboard_TD_T1`): on the grid-A wall of the living room, about 0.4 m inside the front wall, x ≈ 13.75, mounted at H = 1.5 m. Its main is an MCB-2P 50 A (sheet E 11).
- Sub-boards **TĐ-T2** (floor 2, H 1.5) and **TĐ-T3** (floor 3, H 1.4) (`sub_board_TD_T2/T3`): stacked at the front face of the stair core (grid 2, x ≈ 10.6, y ≈ 1.9). Each is fed from TĐ-T1 on a 32 A MCB with CV 2 × 6 mm². This stack is the ME's electrical riser.
- Grid supply: comes in from the street (x = 20) along the A side of the front yard.
- Earthing (existing, and reused for the solar system; `electrical.existing_earthing`):
  - A ring of 4 copper-plated rods (D16, 2.4 m, target ≤ 4 Ω) in the front yard, near x 16.4 / 19.4, y 0.8 / 4.2, joined to TĐ-T1's earth bar by a 10 mm² cable.
  - The solar system adds no rods. The inverter, battery, PV frames and pergola steel reach TĐ-T1's earth bar through a new 10 mm² PE in the feeder conduit.
  - The floor-3 board's earth can't be used: its feeder (P2) has only a 2.5 mm² earth wire.
  - As drawn, circuits P3, P9 and P11 have no earth wire, only P6 has a 30 mA RCBO, and there is no lightning rod system.
  - Measure the electrode and its continuity to TĐ-T1 on site before relying on it; these are design drawings, not as-built.
- Roof: two spare power points (`power_point_*`), for a booster pump and for water treatment.
- AC outdoor unit (`ac_outdoor_unit`), 9000 BTU, in the rear light well, x ≈ 0.9.
  The ME drawings also show one on each floor-3 terrace, but **the owner confirmed they are not there** (Dec 2026), so they are not modelled.

**Battery: chosen location (owner, Dec 2026: 16 kWh, front terrace).** The pack goes on the **floor-3 front terrace, in the grid-B corner** beside the altar-room door (x 13.80–15.21, y 4.5–4.8; `house_data.json → battery_location`).
- **What's there:**
  - the GoodWe GW16.1-BAT-LV-G10 from the SINPOWER quote on a 0.1 m skid: 470 W × 245 D × 895 H mm without its base, 122 kg, at x 13.80–14.27, y 4.515–4.76, flat against wall B with the 40 mm back gap GoodWe asks for
  - the GoodWe GW6000-ES-C10 inverter (560 × 415 × 204 mm) on the B wall, 0.3 m further toward the street (x 14.57–15.13), its bottom 0.8 m above the floor
  - `breaker_box_ip65` on the B wall 0.38 m above the inverter (clear space for its heat): a lockable IP65 polycarbonate/GRP box, about 0.48 × 0.45 × 0.18 m, with its switches about 1.8 m above the terrace floor. It holds the PV DC isolators, the DC surge arrester, the AC isolators for GRID in and LOAD out, and the AC surge arrester. **Every cable enters through glands in its bottom**, with a drip loop. The inverter's tails reach it in a short conduit up its street side (`cable_inverter_to_breaker_box`).
- **Why there:**
  - The B wall (to 12.0) blocks the WNW afternoon sun, so the corner is out of the sun after about 12:15. It is **not** the shadiest spot: from April to August the morning sun reaches it, from the street side and through the clear polycarbonate (see "Sun shade" below).
  - The AC run to TĐ-T1 is 17.0 m, against about 30 m from the rear terrace.
  - It is outdoors, out of the garage, and away from the only exit route and the stair.
  - It is hidden from the street.
- **Why not the A-side corner of the same terrace:** the ME sheets put the terrace water tap there (vòi nước, H=600, x ≈ 14.85), along with the cold, hot and roof-tank water risers, two drain stacks, and a drain line along the wall. That is no place for an inverter.
- **Sun shade (proposal, for the owner's review, Dec 2026):** an opaque, light-coloured solid-aluminium panel under the polycarbonate, x 13.87–16.78 × y 2.30–4.68 (2.91 × 2.38 m), z 10.56–10.58.
  - **Build:** `build_battery_shade()` and the `SHADE` dict; collection and viewer layer `"Battery Shade"`, `kind: "sun_shade"`; render `07_battery_shade.png`. It hangs on 3 rails from the KT-41 frame with a 0.12 m air gap under the frame. Its B edge stops 0.12 m short of wall B so the PV conduits can drop there. Don't use polyethylene-core composite panel above a battery.
  - **Effect** (clear sky, no neighbours, slats ignored, before any loss in the polycarbonate): on 21 June the battery gets 6.5 h of sun and ≈1.3 kWh/day without it, 3.8 h and ≈0.6 kWh/day with it, mostly before 09:00. There is almost no sun from October to February.
  - **Compared (June, no shade):** the A-side corner gets ≈1.6 kWh/day, but from 11:15 to 15:30.
  - **To check:** typhoon uplift and the extra load on the light KT-41 frame (engineer). It also darkens the altar-room door.
- **Rain screen (proposal, for the owner's review, Dec 2026):** fixed, overlapping aluminium louvres on the street side of the corner, just behind the planter, x 16.13–16.19 × y 3.28–4.70 (1.42 m wide), z 8.00–10.20.
  - **Build:** `build_rain_screen()` and the `SCREEN` dict; collection and viewer layer `"Rain Screen"`, `kind: "rain_screen"`; renders `08_rain_screen.png` and `09_rain_screen_inside.png`. The blades fall toward the street. A closer plate fills the gap to wall B above the AC conduit (z 8.16 and up). The only floor post is at the A end, clear of the B-side drains.
  - **Why:** the IP65/IP66 equipment tolerates rain; the screen keeps salty, wind-driven rain off it and off whoever is at the breaker box. Don't close the whole opening: it would trap heat and take the full typhoon wind.
  - **To check:** typhoon wind load, post base and wall fixings (engineer).
- **Order:** battery on the house side, inverter on the street side. Swapped, the battery gets more direct sun.
- **Why beside the door (owner, Dec 2026: less rain):** ray-cast check with the real GoodWe pack, against the spot just past the door's reach (x 14.45, inverter x 15.30), without the rain screen:
  - Wind 5 m/s: almost nothing reaches either unit; at the other spot the inverter gets wet.
  - Wind 8 m/s: ≈30–60% less rain on the battery, and up to 20% less on the inverter.
  - Wind 12 m/s and up: no gain. Only the rain screen helps in a storm. With it, a little NE storm rain still gets round the screen's A end to the battery.
- **Altar-room door D2** (2 leaves, 2000 mm, opens outward; `D2_LEAF`, `battery_door_clearance`): open at 90°, the B-side leaf stands at y ≈ 4.27–4.30 with its tip at x ≈ 14.40, 0.21 m in front of the battery (less the handle). Past about 100° it touches, so fit a door stop at 90°. An open leaf takes up part of GoodWe's 500 mm front clearance: keep it closed when nobody is using it. Measure the 450 mm pier and the leaf on site.
- **GoodWe clearances** (ES Uniq 3–6 kW system manual, p. 94): battery 40 mm back, 300 mm sides and top, 500 mm front; inverter 200 mm sides, 300 mm top and front, 500 mm below.
- **Clearances:** the set stays clear of the floor drain at x ≈ 16.04. The battery stands on its skid, with GoodWe's two anti-tip brackets on wall B beside its top corners (10 mm holes, 80 mm deep). Don't anchor its skid into the floor along the B wall: the floor drain's pipe goes down through the slab, and the terrace rain drains run just under the slab there (y ≈ 4.66, x 13.6–16.4) and drop at x ≈ 15.03. The only pipe in the B wall above the terrace floor is the roof downpipe at x ≈ 13.6, about 0.17 m from the battery's house-side edge: locate it before drilling the brackets.
- **Watch out for:**
  - **Enclosure rating:** the terrace is roofed (10 mm polycarbonate, KT-41), so no rain hood is needed. The street side is still open above the 0.92 m parapet, though, so typhoon and NE-monsoon rain can drive in, and the air near the sea is salty and humid. Use an outdoor-rated unit: at least **IP54/IP55** (IP65 is nice to have), with a coastal-grade (C4/C5) finish. Indoor-only IP20/IP21 units are not suitable. IP65 single 16 kWh packs are on sale in Đà Nẵng (see the shortlist below), so no cabinet is needed. Put the breakers, isolators and surge arresters in a lockable IP65 box with cable entries from below. An indoor pack would need a ventilated IP55 cabinet with a fan, which costs back most of the saving.
  - The pack is carried up three floors.
  - The 122 kg point load on the slab needs an engineer to confirm.
- **Shortlist** (`house_data.json → sample_pv_layout.battery_shortlist`, from `BAT_SHORTLIST` in `build_house.py`). Each outdoor pack is paired with an inverter whose maker approves it, checked against the makers' datasheets and battery lists (Dec 2026). Prices are from Vietnamese sellers. All of them fit the corner and the heaviest is 130 kg.

  | # | Battery | IP | Size (mm), kg | ≈ M VND | Inverter | ≈ M VND | Why / watch |
  |---|---|---|---|---|---|---|---|
  | 1 | Solis IntelliHome-16kWh-OD | IP66 | 470 × 950 × 240, 126 | 55–61 | Solis S6-EH1P8K-L-PLUS (IP66) | 27 | Passes everything, and the cheapest pair. PV limit 500 V vs the string's ≈430 V cold Voc. |
  | 2 | GoodWe GW16.1-BAT-LV-G10 | IP65 (C5-M in the system manual; optional on the datasheet) | 470 × 895 × 245, 122 | 56–58 | GoodWe GW6000-ES-C10 or GW8000-ES-C10, ES Uniq (IP66) | 18.8 (6 kW, SINPOWER) / 34 (8 kW) | 600 V PV and a 60 V MPPT floor, good for the future front string. Both give 40 A of backup output with the grid up. Not the ES G2 (GW6000M-ES), which stops at 27 A. |
  | 3 | Pylontech FB-L-16 | IP65, **C5-M** | 435 × 900 × 240, 130 | 48–52 | Deye SUN-8K-SG05LP1-EU-SM2-P (IP65) | 33 | C5-M stated outright. It's on Deye's approved list, but not on GoodWe's. Deye's 150 V MPPT floor is borderline for the future front string. |
  | 4 | Deye SE-F16 Max | IP65 | 464 × 914 × 245, 118 | n/a | Deye SUN-8K-SG05LP1-EU-SM2-P | 33 | Not named on Deye's approved list yet, and no Vietnamese price. |

  - **Inverter size: 6 kW is enough** (owner, Dec 2026: during outages normally one AC plus the fridge, at most two ACs at once).
    - Check two figures on the datasheet: at least 40 A of backup output with the grid up (the whole house runs through it), and at least 16 A per MPPT.
    - The GoodWe GW6000-ES-C10 meets both (ES Uniq 3–6 kW datasheet, Aug 2026): 40 A / 8.8 kVA with the grid up, 30 A / 6.6 kVA without it (12 kVA for 10 s), and 20 A per MPPT.
    - The 8 kW models don't pass more current to the house: the GW8000-ES-C10's backup output is also 40 A. Its 75 A "from utility grid" includes battery charging.
    - The 6 kW Solis and Deye models are not checked yet.
  - **Not suitable:** Deye RW-F16 (IP20, even though a seller lists it as IP65), Deye SE-F16-E (IP21) and Dyness PowerBrick SC (IP20).
  - **Before buying:** check the official datasheet, that the warranty covers an outdoor coastal install, the warranty years and end-of-warranty capacity, and whether the price includes VAT, delivery and the carry up to floor 3. No inverter datasheet gives a corrosion class.
- **Quotes received** (`docs/quotes/`):
  - **SINPOWER, 21 Dec 2026** (`2026-12-21-sinpower-goodwe-6kw.md`): 126.4 M VND including VAT.
    - **Equipment:** 8 × Jinko Tiger Neo 640 W (5.12 kWp), GoodWe GW6000-ES-C10 and GW16.1-BAT-LV-G10. The equipment suits the house.
    - **Not yet acceptable:** the frame drawing of 23 Dec 2026 (price unchanged) does put the array on the rear terrace, but it has only the two rear posts, hangs the house end on the hollow roof overhang, looks far too light, and comes with no wind design. Its wiring (ATS 100 A, CVV 4 × 10 mm², new earth rods, steel flexible conduit) differs from the plan here.
- **DC run:** 22.6 m from the rear-terrace PV pergola, over the roof and around the street edge of the terrace's polycarbonate roof.
- **Places considered and rejected:**
  - The front yard: it is the garage and the only exit.
  - The rear terrace: afternoon sun, and a 30 m AC run.
  - The floor-3 storage room: hot, beside the only stair.
  - The porch: it would sit on the way out of the only exit.

**Plumbing on the front terrace** (`kind: "plumbing"`, from ME sheets CTN-03 and CTN-07): water risers, the tap, drain stacks, rainwater downpipes, drain lines and floor drains. Most of these are concealed, so they are modelled inside the walls and the slab. Check them before drilling anything on this terrace.

**Rainwater, B side** (ME sheets CTN-05 to CTN-08):
- The main roof has one front outlet, at its B corner. `rain_downpipe_TNM60_B1` (x ≈ 13.6) brings it down inside the B wall, to the terrace slab only.
- Each floor drain drops straight through its slab, and the lines run in the ceiling just below it (z ≈ slab bottom − 0.05). Under the terrace, `drain_line_B_under_floor` carries the roof water toward +x to column 1B. The terrace floor drain (x ≈ 16.04, `floor_drain_front_terrace_2_pipe`) and the planter drain (`planter_drain_front_terrace`, x ≈ 16.44, which joins it) flow the other way into the same point. The A-side floor drain (y ≈ 1.35) runs to the drain stack at column 1A (`floor_drain_front_terrace_1_pipe`).
- From there, `rain_downpipe_TNM60_B2_f2` / `_f1` (x ≈ 15.03) drop through floor 2, where the balcony floor drain (x ≈ 16.54, with a D27 overflow out the front) joins, and down to the yard.
- `rain_drain_TNM90_to_street`: a buried D90 runs under the B side of the ramp to the street (x ≈ 21.8, "chảy tràn").
- So above the terrace floor, the B wall holds a pipe only at x ≈ 13.6; there is none at 15.03 above the floor.

**Service shafts** (`kind: "service_shaft"`, `house_data.json → service_shafts`; taken from the KT dimension plans, where they are drawn as small hollow boxes with a cross). Each is a brick box (0.1 m walls) around a hollow core, against wall A. All of them are plumbing shafts:

| Object | Floor | x | y | Carries |
|---|---|---|---|---|
| `f1_wc1_service_shaft` | 1 | 1.35–1.92 | 0.2–0.4 | WC 01 drops |
| `f2_wc3_service_shaft` | 2 | 1.35–1.92 | 0.2–0.4 | WC 03 drops (over WC 01) |
| `f3_service_shaft` | 3 | 5.9–6.5 | 0–0.5 | rear-terrace corner under the roof overhang, full height to the roof slab; also the floor-2 AC pipes (bedroom 03 and SHC) up to the roof units |
| `f1_porch_service_shaft` | 1 | 14.3–15.4 | 0.2–0.4 | drain stacks from WC 02 and the front terrace, down to the ground drain |
| `f2_wc2_service_shaft` | 2 | 15.0–15.8 | 0.2–0.4 | WC 02 drops and the drain stack at column 1A |
| `f3_front_service_shaft` | 3 | 13.45–13.85 | 0.2–0.5 | front-terrace water risers (cold, hot, roof tank) and a drain stack |

The shafts don't stack in one line: the front chain steps from x 13.45 (floor 3) to 15.0 (floor 2) to 14.3 (floor 1), with pipes crossing in the ceilings.
The ME has no electrical shaft: house power rises in wall conduits through the TĐ-T2 / TĐ-T3 stack at the stair core. The inverter feeder doesn't use them either; it runs on the facade.

**SHC working room, floor 2** (owner, Dec 2026; `house_data.json → shc_working_room`). The SHC (sinh hoạt chung, x 5.4–7.8, about 11 m²) becomes a working room with AC.
- **Enclosure:** a full-height aluminium-framed glass wall on grid 3, against the stair well, with a sliding glass door at the stair landing (y 0.22–1.33). Without it the AC would also cool the stair well up to skylight 2. The room is still the way into bedroom 03, WC 03 and the laundry.
- **AC:** a 9000 BTU wall split, `ac_indoor_SHC_T2`, on the SHC face of the grid-4 wall above the bedroom-03 door, back-to-back with bedroom 03's `ac_indoor_bed3_T2` (ME HVAC T2). The desk is in the B corner.
- **Outdoor units are on the roof** (owner: the ME sheets are out of date for AC). Both `ac_outdoor_bed3_T2` (position approximate: "near the service shaft and the water tank") and `ac_outdoor_SHC_T2` sit along the rear parapet at x 6.15–6.45. Check their front clearance to the solar water heater on site.
- **Pipes and drain are shared with bedroom 03.** Above the WC 03 shaft the route follows the owner, not the ME, and it keeps to the service shafts:
  - `ac_pipe_T2_f2` runs through the wall and in the laundry and WC 03 ceilings to the WC 03 shaft, as on ME HVAC T2.
  - `ac_pipe_T2_terrace` comes up through the terrace slab and runs in a cover along the A parapet, clear of the front PV post. It then goes up `f3_service_shaft`.
  - `ac_pipe_T2_roof` comes out through the roof slab and runs along the rear parapet to both units.
  - Condensate: both units use bedroom 03's D21 drain (`ac_condensate_T2`), which is concealed in the wall and drops through the slab to the floor-1 kitchen drain.
- **Power:** a new circuit from TĐ-T2. It is on backup, so the outage rule (at most two ACs at once) still applies.

**Vertical routes:** the stair core (x 7.8–10.35) runs from floor 1 to the roof. Skylight 2 sits over it, and the roof hatch is beside it at x 6.6–7.5.

## Grid connection and cable routes

**EVN pole and meter (owner, Dec 2026).** The pole stands on the sidewalk in line with wall A, 3.5 m out from the gate (x 23.5, y 0). The EVN meter is on the pole, about 6 m above the ground (z 5.55). In the model the sidewalk is 4.5 m wide to fit it; the real width is assumed.

**Proposed topology** (`house_data.json → electrical.proposed_topology`):
- **Grid in:** pole → EVN meter → TĐ-T1 main breaker → inverter GRID port.
- **Backup out:** the inverter's LOAD/BACKUP port feeds TĐ-T1's busbar (the whole house) through a manual bypass / changeover switch.
- **Grid only:** the hob and the oven move to a small grid-only box ahead of the bypass. The box and the switch are modelled at x 12.98–13.32 on the A wall.
- **Zero export** until EVN approves.

**Grid connection** (`electrical.grid_connection` and `electrical.retrofit`; owner, Dec 2026). The house is finished. Bill savings come first, the whole house except the hob and oven stays on during outages, and visible conduit is OK.
- **Supply:** the existing buried service still feeds TĐ-T1. A smart meter (CT) on TĐ-T1's incoming main lets the inverter offset whole-house use. Zero export until EVN approves.
- **Inverter feeder (17.0 m, surface-mounted on the facade):**
  - From the bottom of the IP65 breaker box (through its AC isolators), down the street side of the inverter.
  - Along the face of wall B just above the planter (z ≈ 8.1).
  - Along the corner between the planter top and the inside of the front parapet, hidden by the plants.
  - Up the terrace face of the white box's reinforced-concrete side wall and over its 0.2 m top (no coring), then down the open void in the right-hand corner (seen from the street) between the flat timber-clad window wall and the box side, to the porch. The box hides it from the street.
  - Under the porch soffit (z ≈ 3.45) to the front wall, along it to the pier.
  - One core hole through the front-wall pier above door D1 (y 0.2–0.7), then down inside to TĐ-T1.
  - Conduit: one heavy-duty PVC D40–50, UV-stable and painted.
- **Backup scope (owner, Dec 2026): the whole house except the hob and oven.** The owner wants internet, the fridge and all three bedrooms on during outages so the family can sleep. Circuit numbers follow ME sheet E 11.
  - **Wiring:** TĐ-T1's main breaker feeds three things: the inverter's GRID breaker, `grid_only_box` (P5 oven, P6 hob) and the bypass path. `bypass_changeover_switch` (1 inverter / 0 off / 2 grid) then feeds TĐ-T1's busbar with every other circuit, P1–P4 and P7–P11.
  - **AC use in an outage (owner, Dec 2026):** normally one bedroom AC plus the fridge; two ACs at once is rare and the most allowed.
  - **Backup time** (14.4 kWh usable, no sun; inverter-type ACs assumed at ≈0.3–0.4 kW each through the night):
    - ≈18–26 h with one AC (0.55–0.8 kW)
    - ≈12–17 h with two (0.85–1.2 kW)
    - ≈1.5–2 days on fans (0.25–0.4 kW)
  - **Inverter:** backup output of at least 5–6 kW (two ACs plus the fridge draw ≈2–3 kW, ≈3.5 kW while starting), and at least 40 A of backup output with the grid up, since the whole house runs through it. A busy evening on the grid (2 ACs, water heater, kettle, rice cooker, washer) is ≈8 kW / 36 A.
  - **Outage rule:** no water heater, kettle or hair dryer while the ACs run. TĐ-T2 has no separate water-heater circuit (ME sheet E 11), so heaters can't be split off at the board.
  - **Rejected:** a separate essentials panel (more circuits to move, and sockets to trace), and the whole house including the hob (overload risk, and it needs a 50 A pass-through).
- **Breaking and making good** (rough Đà Nẵng labour + materials, ±50%; equipment and cable extra):

  | Item | M VND |
  |---|---|
  | Core through the front-wall pier, plus patch | 0.2–0.4 |
  | Facade conduit installed (mostly hidden in the corner by the white box), clips, paint touch-up | 1.5–2.5 |
  | TĐ-T1 rework: bypass switch and grid-only box (electrician) | 1–1.5 |
  | **Total** | **≈3–4.5** |

- **Rejected (don't propose again without new information):**
  - **The front service-shaft chain:** ≈7–12 M plus risk. It opens both shafts, the WC 02 tiles and ceiling, and cores the terrace slab under its waterproofing.
  - **Grid-tie at TĐ-T3:** ≈2–3 M, but outage backup can't reach the fridge on floor 1.
  - **A direct span from the pole meter:** the owner rejected it.
  - **The ME stair-core feeder path:** it needs chasing through finished rooms.

**Cable routes** (collection `"Cables"`, `kind: "cable"`; `house_data.json → cable_routes` lists the polyline points, length, slack length, spec and route note for each):

| Route | Length | What it carries |
|---|---|---|
| `cable_service_meter_to_TD_T1` | 18.2 m | The existing service from the pole cabinet to TĐ-T1. Per ME sheet E 11 it is CVV-1C 2 × 10 mm² in a buried HDPE DN32 duct, into TĐ-T1's MCB-2P 50 A main. It runs down the pole, buried across the sidewalk and along the A side of the yard, then up inside wall A. |
| `cable_ac_TD_T1_to_inverter` | 17.0 m | One painted PVC conduit (D40–50) carrying grid-in and load-out (2 × 16 mm² each), a 10 mm² PE, and the RS485 smart-meter link. Surface-mounted down the front facade (see "Grid connection" above). |
| `cable_pv_dc_array_to_isolator` | 22.6 m | The PV string and its earth bonding in one UV-resistant conduit: 2 × 6 mm² PV1-F plus the 1 × 6 mm² Cu bonding wire for the pergola steel and the module frames, with a DC surge arrester at each end. It goes from the array-end isolator on the floor-3 back wall up under the strip cover, out past the roof overhang, over the rear parapet, along the roof inside the B parapet and over the front parapet. It then stays above the polycarbonate roof along wall B, turns around the roof's street edge with a drip loop, and comes back underneath, down beside the inverter into the bottom of the breaker box. **The roof sheet is not drilled** (owner, Dec 2026). The bonding wire ends on the inverter's earth bar; the feeder's PE takes it on to TĐ-T1 and the earth rods. |
| `cable_inverter_to_breaker_box` | 1.3 m | The inverter's PV, GRID and LOAD tails, from its bottom glands up its street side into the bottom of the breaker box. Nothing enters the box from the top. |
| `cable_battery_to_inverter` | 0.8 m | Battery DC (51.2 V, ~120 A) plus the BMS link. It must stay this short. |
| `cable_earth_TD_T1_to_rods` | 17.4 m | The existing main earth (10 mm²), from TĐ-T1 to the ring of 4 earth rods in the yard. The inverter's PE rides in the AC conduit. |

The routes are concept paths for sizing and quoting. Cable sizes, breakers and loop impedance are for a licensed electrician to confirm. The viewer's "Cables" view turns on the cutaway, and clicking a cable shows its length and spec.

## Sample PV layout (rear terrace)

The model includes a sample layout ported from the owner's **`../rooftop` v3 design** (Option D, `rooftop/scripts/build_pergola.py`). That project is the detailed design record for this terrace. Its README lists the owner's decisions and open items, so read it before proposing changes.
- **Panels:** 8 × 600 Wp modules (2278 × 1134 mm, type TBC) = **4.8 kWp**, 2 rows × 4 in portrait.
- **Pergola:** a steel pergola over the rear terrace, pitched 8° (owner, Dec 2026; was 10°) so the modules fall to the rear and face 195° (SSW).
  - **Low edge:** 150 mm over the light well (x 1.0).
  - **High edge:** the strip cover stops at x 5.85, just short of the roof edge (x 5.9). Above it only a flashing touches the house; there is no wall ledger.
  - **Supports (owner, Dec 2026: posts above the columns):** four posts, SHS 120×120×4, over the C3 columns, all starting on the parapet at z 8.42.
    - Rear (x 1.30): on top of the parapet corner posts, z 8.42. They carry all the rear uplift, up to ≈25 kN each. **Anchors:** a 120 × 8 mm steel strap per post (`pv_base_plate_strap_*`), welded to the post through two gussets, runs down the rear wall face to the grid-5 column below the slab, with four M12 anchors drilled ≈ 110 mm horizontally (z 6.70–7.15, the top one 250 mm below the column top at +7.40, because upward shear breaks out a closer edge; rough use ≈ 40% in pry-out; upward breakout only works with the column's own D18 bars, ≈ 25%, since plain concrete holds ≈ 5.6 kN per bolt against 6.3, so the bars must be confirmed on site). It needs scaffolding in the light well, bar and pipe detection (a plastic pipe stands beside the B corner) and a pull test. The check includes the strap's 0.17 m offset from the post axis. **Rejected:** anchoring in the slab-edge kerb (≈ 10 cm high, edge distance ≈ 5 cm, ≈ 3–4 kN per M12), anchoring only in the parapet posts (a site photo shows the column starter bars ≈ 20–25 cm above the slab, probably two per post inside the 150 mm parapet, so the lap is too short), and M16 rods drilled ≈ 1.4 m down to the column (owner: not feasible).
    - Front (x 5.45): on the parapet cap with locating bolts only. **Owner's rule (Dec 2026): no concrete or parapet is broken out for the front posts.** The cap takes weight and a little sideways load, never uplift.
    - Front uplift: the two main beams run straight on under the overhang (this is why the pitch is 8°). Each ends in a 0.6 m bearing pad (`pv_bearing_pad_A/B`, x 6.24, y 0.79–1.39 and 3.61–4.21, clear of the service shaft) that presses up on the roof overhang's soffit (+10.65) through ≈ 40 mm of non-shrink grout, about 0.1 m or less from roof beam D2TM. They only push; nothing hangs from the overhang. The push is up to ≈41 kN in total and ≈25 kN at one pad (factored). Hand check from the structural set (`check_roof_beam.py`: B22.5, top bars 2D16, simply supported, assumed roof suction): beam D2TM is at ≈33% in bending (≈50% with twice the suction) and ≈40% in shear; the 100 mm soffit is at ≈56% in punching and ≈60% in bending. It relies on the weight of the roof edge, including its 1.1 m brick parapet: don't remove that parapet. It is a hand check on as-drawn bars, not an engineer's design.
  - **Beams (Dec 2026, replacing the trusses):** 16 solid box members. Two main beams (`pv_beam_main_A/B`, 200×100×4) run along the slope at y 1.09 and 3.91, from the rear cross beam (`pv_beam_rear`, 200×100×4), through the front cross beam (`pv_beam_front`, 150×100×4, in three pieces) to the bearing pads. A side tie (`pv_beam_side_A/B`, 100×100×3) joins the post heads on each side. Four purlins (120×60×3) lie on the main beams and overhang them by about 1.0 m at each end, so their moments balance. All four posts are 120×120×4. About 700 kg, or ≈ 800 kg with plates and straps.
    - Why not the trusses it replaced (≈ 633 kg, ≈ 745 kg with plates): they had 143 pieces, mostly 2 mm tube, at up to 100% use, and put ≈26 kN at midspan of roof beam D2TM (61% in bending). The beams have no wall under 3 mm, a highest use of 89%, and push near the ends of the roof beam.
    - Dropped (Dec 2026): front posts anchored in the column tops at +7.40 through a cut in each parapet (≈ 685 kg with plates). Lighter and with a clearer load path, but it needs the breaking out the owner doesn't want.
    - Clear height is ≈ 2.24 m under the rear beam and 2.33 m at x 2.0.
    - Parameters: `PVF` (geometry) and `PVS` (sections). `pv_frame_members()` is the one member list: the model, the check, the quantities and `draw_frame.py` all use it.
    - The purlins sit at 22 / 78 % of the quoted 2382 mm Jinko modules; the drawn modules are still the 2278 mm ones.
    - Dropped (owner, Dec 2026): three plain box beams on the truss lines, with a single bearing beam. ≈ 790 kg with plates, and ≈9 kN sideways on each front post, which stands on the brick parapet's cap (≈5.4 kN now). An older solid version (≈ 890 kg) had different supports.
    - Front post bases must be free to lift about 10 mm (≈ 3 mm in characteristic wind, ≈ 8 mm factored): loose double nuts or sleeved dowels, or the bolts pull on the 100 mm cap before the pads engage.
- **Waterproofing of the frame's fixings:** the rear anchors are in the outer wall face, below the slab, so they don't touch the terrace membrane. Grout behind the straps, seal their top and sides and leave the bottom edge open to drain. The front posts get no strap: they take no uplift, the neighbour's wall blocks the outer face, and an inner strap would cut the terrace membrane. That holds only if the grout between the bearing pads and the soffit has no gap.
- **Module wind rating** (Jinko EU installation manual, V06 2025, table 7; test load = 1.5 × design load), against ≈ 1.3 kPa average and ≈ 1.8 kPa local characteristic uplift here (assumed coefficients), or ≈ 2.6 kPa if the whole lift gathers on half the array:
  - `JKM…N-66HL4M-BDV`, 4 long-side clamps at 20–25%: −2400 Pa test, 1.6 kPa design. Enough on average, not at the edges.
  - Same module, 6 clamps on 3 rails: −3000 Pa, 2.0 kPa.
  - `JKM…N-66HL4M-BDX`, 4 clamps at 25% ± 50 mm: −4000 Pa, 2.7 kPa. Preferred if SINPOWER can supply it; the purlins would move about 70 mm.
  - The quote doesn't say which version it is.
- **Strip cover:** a plain metal sheet from the modules to the roof edge (x 5.53–5.85). The roof overhang covers the rest, and the sheet stops before the service shaft.
- **Rain:** the pergola sheds rain but is not a sealed roof, because its sides are open.
  - Caps close the 20 mm gaps between the modules (`pv_gap_seal_*`), and flashings join the strip cover to the modules and to the wall.
  - A rear gutter hangs under the low edge (x 0.87–1.04), so nothing drips on the light-well AC unit or the rear neighbour.
  - The gutter falls to side A, into one white D90 downpipe (`pv_downpipe`, x 1.355, y 0.205), tight in the A corner inside the parapets. It passes under the rear beam, clears the rear post's base plate by about 10 mm, and ends straight and open 80 mm above the terrace floor, right behind the A-corner floor drain (owner, Dec 2026: side A, close to the corner). This replaces the pipe over the light-well canopy to the sewer.
  - **Floor drains** (`floor_drain_rear_terrace_A/B`, x 1.45, y 0.30 and 4.70, ME sheet CTN-07): the A drain goes to a D90 stack that also takes main-roof water, the B drain to a D60 stack. Each has a D27 overflow through the rear parapet. The terrace overflowed in very heavy rain because indoor-type covers were fitted (owner). **The owner replaces them with outdoor dome grates before the gutter is connected**, and should pour-test the open pipes first. The array covers almost the same area as the terrace, so the total rain on the drains hardly changes, but most of it now arrives at the A drain. The AC pipes come up through the slab at x 1.63, y 0.25, about 0.2 m from that drain: their sleeve needs a raised, sealed collar.
- **String:** one string of 8. The `PV` dict holds typical values for a module of this size (Voc 52.5 V, Vmp 44 V, Isc 14.5 A); replace them with the datasheet's. That gives about 350 V working and about 430 V open-circuit on a cool morning, so the inverter needs a PV input limit of at least 500 V and at least 16 A per MPPT.
- **Protection** (`house_data.json → electrical.retrofit.protection`):
  - `pv_dc_isolator_spd_array_end`: a DC switch and surge arrester on the floor-3 back wall, 1.8 m above the terrace floor, so the string can be switched off at the array.
  - A second DC surge arrester sits in the IP65 breaker box above the inverter, and AC surge arresters at TĐ-T1 and at the inverter.
  - A 6 mm² bonding wire in the PV DC conduit earths the steel and every module frame.
- **Cleaning and repairs:** there is no walkway, and nobody may step on the modules.
  - Wash the array from the main roof, standing behind the 1.1 m rear parapet, with a water-fed pole about 6 m long. The installer adds a hose tap on the roof and a fall-arrest anchor in the reinforced-concrete roof edge.
  - Swapping a module needs a scaffold tower on the terrace.
- **Wind (the main open risk):** a rough screening figure is 4–8 t of uplift on the canopy in a typhoon, against about 0.95 t of steel and modules. The two rear post bases must be tied down to the columns below (the straps), never only into the parapet posts, brick or the cap: up to ≈25 kN each (factored, uneven wind). At the front the uplift goes into the roof (see "Front uplift" above). An engineer must calculate this before any steel is ordered (`sample_pv_layout.wind_uplift_screening`).
- **Battery and inverter:** not on the terrace. `../rooftop` v3 put an outdoor cabinet along the grid-B parapet there, but this model uses the owner's later choice of a 16 kWh pack on the front terrace (see "Battery: chosen location" above). Its parameters are in the `BAT` dict.

How it's built and shown:
- **Code:** `build_sample_pv()` in `build_house.py`. The parameters are in the `PV` dict, in the rooftop project's millimetre frame. `rt(X, Y, Z)` converts rooftop coordinates to house metres: x = 1.15 + X/1000, y = Y/1000, z = 7.48 + Z/1000.
- **Sloped parts:** they use `sloped_box()`, where u runs up the slope and w is normal to it.
- **Collections:** `"Solar"` holds the pergola and modules, and `"Battery"` holds the battery, its skid, the inverter and the isolators.
- **Viewer toggles:** both have their own checkboxes under "Sample solar layout", as does the future front array ("Front PV (later)").
- **Data:** a summary is in `house_data.json → sample_pv_layout`.
- **Steel sizes:** from `check_pergola_frame.py` (run `uv run --with numpy python check_pergola_frame.py` after a rebuild), a 3D frame check with assumed wind coefficients. The highest use is ≈89% (the main beams). It includes an assumed uneven wind across the house (`SKEW`: 1.5× on one half, 0.5× on the other; `SKEW_HALF`: 1.25× / 0.75× when the wind is already concentrated on the front or rear half), which governs most sizes, with every member checked for bending, axial load, torsion and overall buckling. The front posts and the roof contact only push, so they are solved as contacts. Don't thin a section or drop a member without rerunning it. It doesn't cover connections, anchors, module clamps or the concrete, and it isn't an engineer's design.

Two things I left out of the port: rooftop's louvred sun screen on side B, and its cable routes.

The roof edge follows rooftop's (owner-confirmed) geometry. The roof slab overhangs the floor-3 back wall by 0.4 m (x 5.9–6.3), and the deep roof beam (z 10.70) sits only over the wall (x 6.3–6.5). The overhang is a hollow box with its soffit at 10.65 (`roof_overhang_box`). The pergola no longer follows rooftop's supports: that project still has 5 columns and a wall ledger.

## Rear terrace concrete (for the steel frame)

The existing reinforced concrete that the pergola can anchor to. Code: `build_terrace_rc()`; collection and viewer layer **"Terrace RC"**, off by default (button "Terrace concrete" in the viewer, which draws it through the slab and walls); render `10_rear_terrace_concrete.png`; data in `house_data.json → rear_terrace_concrete`.

| Object | x | y | z | Source |
|---|---|---|---|---|
| `rc_beam_D1T3_grid5` (rear edge) | 1.15–1.35 | 0–5 | 7.05–7.40 | KC-33, 37, 39 |
| `rc_beam_D1T3_grid4` (under the slab, 0.9 m from the back wall) | 5.30–5.50 | 0–5 | 7.05–7.40 | same |
| `rc_beam_D2T3_grid4p` (under the back wall) | 6.30–6.50 | 0–5 | 7.05–7.45 | KC-37, 41 |
| `rc_beam_D9T3_side_A` / `rc_beam_D6T3_side_B` | 1.15–6.30 | 0–0.2 / 4.8–5.0 | 7.05–7.40 | KC-37, 40, 41 |
| `rc_beam_D2TM_roof_grid4p` (roof beam over the back wall) | 6.30–6.50 | 0–5 | 10.65–11.05 | KC-45, 46, 49 |
| `rc_post_parapet_5A/5B` (outer corners) | 1.15–1.45 | in the parapets | 7.40–8.32 | **owner, Dec 2026**: cast on short column starter bars (≈ 20–25 cm above the slab, from a site photo) with extra bars added; not on the KC sheets, size assumed from column C3 below |
| `rc_cap_parapet_rear/A/B` (top 100 mm of the parapets) | 1.15–5.9 (A), –6.3 (B) | in the parapets | 8.32–8.42 | **owner, Dec 2026**; also in section KT-10 |
| `rc_post_BT1_4pA/B` (stiffener posts in the back wall) | 6.30–6.50 | 0–0.2 / 4.8–5.0 | 7.45–10.65 | KC-22 |

- Beams are 200 mm wide. The slab is 120 mm, top +7.40, so anchors pass about 80 mm of tiles and waterproofing.
- Columns C3 (200 × 300) stand under grids 5 and 4 on both sides and stop at +7.40. These four points are the strongest supports. Only the two at grid 5 continue up as parapet posts; **there are none at grid 4** (owner). The parapet is brick with a 100 mm concrete cap: don't anchor uplift into the cap between the corner posts.
- The roof overhang (x 5.9–6.3) is a hollow box, soffit **+10.65**, with a 100 mm rib and a 100 mm bottom slab. Don't hang or bolt anything loaded from it. The PV frame's bearing pads only push up on it, right beside the roof beam.
- The pergola posts stand over the four columns (see "Sample PV layout"). The earlier 5-post scheme with a wall ledger was dropped: its bases sat mostly on the slab, and its ledger ran into the overhang box.

## Front PV option (future, layer "Solar Front")

The owner plans to add panels over the front terrace later (Dec 2026). It is modelled in `build_front_pv()` from the `FPV` dict, in the collection and viewer layer **"Solar Front"**. It is a far-future option, so it is off by default in the viewer, hidden in `house.blend` and left out of the renders. A summary is in `house_data.json → front_pv_option`.
- **Panels:** 4 × 600 Wp in portrait = **2.4 kWp**, at y 0.20–4.80, pitched 10° down toward the rear (195°, SSW). The low edge is at z ≈ 12.42 and the high edge at x 16.3. Five don't fit: the clear width is 4.6–5.0 m.
- **Frame:** a separate steel frame, not the KT-41 polycarbonate pergola below. It is made of:
  - a 0.3 m deep rear beam lying on the tops of both side walls (z 12.0) at x 13.95
  - a front beam on two short posts on the wall tops at x 16.2
  - 3 rafters and 2 rails

  The sizes are trial values. The wall-top fixings and typhoon uplift need an engineer.
- **Why raised:** above the side walls (z 12.0) and the main-roof parapet (z 12.2), nothing shades it. At pergola level it would lose about 20–25%.
- **Yield:** about 9–9.5 kWh/day on average, or 3,300–3,500 kWh/yr. With the rear array (7.2 kWp in total) that is ≈29–33 kWh/day in the sunny months and 17–21 in the rainy season, enough to fill the 16 kWh pack most of the year.
- **Electrical:** a separate string into the inverter's second MPPT. `cable_pv_dc_front_array_to_isolator` (9.1 m) follows the existing conduit around the street edge of the polycarbonate roof, so the sheet is not drilled. Choose an inverter with 2 MPPTs whose minimum operating voltage is below ≈150 V.
- **Clearance:** the rear array's DC cable now drops at x 13.88, just behind the new rear beam.

## Adding solar / battery objects

Add them in `build_house.py` near `build_sample_pv()`. Use `box()` (or `rbox()` / `sloped_box()` for rooftop-frame and sloped parts):

```python
box("pv_main_roof_row1", 10.6, 13.6, 0.3, 2.3, LR + 0.3, LR + 0.35, "pv", "Solar", kind="pv_array")
box("battery_1", 14.4, 14.6, 0.25, 0.85, -0.05, 1.05, "battery", "Battery", kind="battery")
```

- **Collections:** put panels and their structure in `"Solar"`, and batteries and inverters in `"Battery"`. The viewer has a toggle for each.
- **`kind` values:**
  - `pv_array` (modules), `pv_frame`, `pv_structure`, `battery`, `inverter` and `plumbing`.
  - With "Highlight equipment" on, the viewer colours `pv_array`, `battery` and `inverter`.
  - `house_data.json → objects` lists every kind except `pergola`.
- **Tilting a single panel:** either use `sloped_box()`, or call `recenter(ob)` and then set `ob.rotation_euler`. The solar water heater collector is an example of the second.
- **After editing:** rebuild with `--render`. Check `renders/` and the web viewer, including the cutaway and roof views, for clashes with the parapets, tank, skylights and pergola edges.

## Known simplifications

- **Stairs**: drawn as an idealised U-stair. The real floor-1 stair has winder steps.
- **Doors**: interior doors are openings only, with no door leaves.
- **Not modelled**: furniture beyond a few boxes, beams and columns, plumbing fixtures.
- **Light-well canopy** (`rear_canopy_*`): the rear steel canopy over the light well ("mái che khung thép 03", KT-07/10/41). The owner confirmed it is there (Dec 2026). Modelled as drawn and flat: x 0–1.15 × y 0–5, z ≈ 3.5–3.6, 10 mm polycarbonate on a light frame (50 × 100 × 1.2, 20 × 40 × 1.2). The KT sheets show no gutter or fall on it; the owner says it drains to the sewer in the 1 m strip behind the house. It lies about 6.5 m below the low edge of the rear PV array.
- **Dimensions**: taken from 1:100 sheets, so small items may be off by about 0.1–0.2 m. The light-well AC unit's mounting height is assumed.
- **Design renders vs drawings**: the designer's 3D renders (KT pages 1–3) differ from the drawings in places (a sloping top on one side wall, which fin is stone). The model follows the dimensioned drawings: KT-01…04 plans, KT-09 elevation, KT-10 section, KT-36 schedule, KT-37/40/41 details.
- **Neighbours and trees**: none modelled. Shading from adjacent buildings is unknown.
  The A side (ESE) neighbour matters most for morning sun, and the B side (WNW) neighbour for afternoon sun.
  Ask the user for their heights, or treat both sides as potentially shaded.
