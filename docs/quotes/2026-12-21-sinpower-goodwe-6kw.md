# Quote 1: SINPOWER, 6 kW GoodWe package (21 Dec 2026)

**From:** CÔNG TY TNHH SINPOWER, 108 Hoàng Dư Khương, Khuê Trung, Cẩm Lệ, Đà Nẵng.
**Document:** "BG Trọn gói 6kw Goodwe.pdf" (báo giá trọn gói), dated 21 Dec 2026, valid 15 days.
**Total:** **126,371,900 VND including 8% VAT.** The line items add up to this total.
**Payment:** 30% deposit at signing, 50% when all materials are on site, 20% at the end.
**Status:** under review; not accepted.

## What it offers

| Group | Item | Qty | Unit price | Total (VND) |
|---|---|---|---|---|
| A | Jinko Tiger Neo 640 W (N-type TOPCon, bifacial, glass-glass), 2382 × 1134 × 30 mm, 32.4 kg; Voc 49.88 V, Vmp 41.30 V, Isc 16.26 A, Imp 15.50 A; warranty 12 years product, 30 years power | 8 | 2,420,000 | 19,360,000 |
| A | GoodWe GW6000-ES-C10 (ES Uniq) 6 kW hybrid inverter, IP66; warranty 10 years with a GoodWe battery, otherwise 5 | 1 | 18,820,000 | 18,820,000 |
| A | GoodWe GW16.1-BAT-LV-G10, 16.1 kWh LFP, 51.2 V, IP65, 90% DoD, 122 kg; warranty 10 years with a GoodWe inverter | 1 | 48,890,000 | 48,890,000 |
| B | "Flat-roof frame": M12 stainless anchors set in Ramset, galvanised 90 box posts (1.8 mm) on 150 × 150 × 8 base plates, trusses, 40 × 80 × 1.8 purlins, a technical walkway, Taiwanese zinc screws, 2-pack paint | 24 m² | 600,000 | 14,400,000 |
| B | Stainless "typhoon" module clamps | 24 | 60,000 | 1,440,000 |
| C | Solar cable 4 mm², red + black | 40 + 40 m | 20,000 | 1,600,000 |
| C | Cadivi CVV 4 × 10 mm² (AC) | 20 m | 256,500 | 5,130,000 |
| C | Cadivi CV 6 mm² | 40 m | 30,000 | 1,200,000 |
| C | Trunking, steel flexible conduit, clips | lot | | 630,000 |
| C | Distribution box: glass-front enclosure, **ATS 100 A**, type II surge arrester, AC and DC breakers, busbars, labels, terminations | 1 | 4,000,000 | 4,000,000 |
| D | Signal cable, lugs, sealant, clips, screws, silicone, MC4 | lot | | 1,250,000 |
| D* | Earthing: 3 × D16 2.4 m rods (India), 2 couplers, 1 clamp, a borehole down to groundwater (2,000,000), 30 m Cadivi CV 10 mm² | | | 4,531,900 |
| E | Installation, transport, 2 services a year, 5-year warranty against gusts up to Beaufort level 12, remote monitoring | 5.12 kWp | 1,000,000 | 5,120,000 |

It claims 537.6 kWh/month (5.12 kWp × 3.5 kWh per kWp per day) and savings of 1.38–2.15 M VND/month.

## Equipment check

- **Battery:** this is shortlist #2 (`BAT_SHORTLIST`), at 48.89 M against the 56–58 M other sellers asked. It is on GoodWe's approved list for the ES Uniq. The quote leaves out its size: 470 × 895 × 245 mm without the base (GoodWe manual). It goes beside the altar-room door. Ask SINPOWER to confirm in writing that the C5-M coastal finish is included: the manual states it, the datasheet marks it as optional.
- **Inverter: the GW6000-ES-C10 is enough for this house.** Checked against GoodWe's ES Uniq 3–6 kW datasheet (V2.0, 20 Aug 2026):
  - **Backup output, grid down:** 6.0 kVA nominal, 6.6 kVA max (30 A), 12 kVA for 10 s.
  - **Backup output, grid up:** 8.8 kVA (40 A).
  - **Max current from the grid:** 40 A.
  - **PV input:** 600 V max, MPPT 60–550 V, start-up 58 V, 2 MPPTs with 1 string each, 20 A per MPPT (26 A short-circuit). Above 490 V of PV input, battery charging is gradually limited.
  - **Battery:** 140 A charge/discharge (6 kW). The enclosure is IP66 with natural convection (no fan), 15.5 kg, 560 × 415 × 204 mm.
  - **How the owner uses it (Dec 2026):** normally one AC plus the fridge during an outage, at most two ACs at once. That is ≈2–3 kW with start-up surges inside 12 kVA. A busy evening with the grid up (2 ACs, water heater, kettle, rice cooker, washer) is ≈8 kW / 36 A, under the 40 A limit.
  - **The 8 kW model is no better here:** the GW8000-ES-C10's datasheet gives 40 A backup output. Its 75 A "from utility grid" includes battery charging, so the house gets no more current through it.
- **String:** 8 × 640 W gives Voc ≈ 400 V (≈ 415 V on a cold morning) and Vmp ≈ 330 V, inside the inverter's limits. The panel's Imp of 15.5 A sits under the inverter's 16 A per-string limit, so the panels' back-side gain will be clipped a little on bright days. A future front string of 4 × 640 W (Vmp ≈ 150–165 V) fits MPPT 2.
- **Fit on the rear pergola:** each module is 104 mm longer than the model's 2278 mm. Two rows push the array ≈ 0.2 m toward the wall, so the array ends at x ≈ 5.74, about 0.11 m before the steel stops (x 5.85) and 0.16 m before the roof edge. It fits, with only a narrow strip cover left. The rails must move to the module's clamp zones. The panels add 35 kg in total (259 kg), to include in the wind and structure checks. The model still uses 600 W modules.

## Gaps to resolve before signing

1. **The frame as drawn can't be accepted.** SINPOWER's drawing (23 Dec 2026) puts the array on the rear terrace, at the same price. See "Frame drawing" below: the house end hangs on the hollow roof overhang, and the steel looks far too light. For comparison, the `../rooftop` estimate for a real pergola was 62–115 M before VAT, for an earlier 5-post design.
2. **No structural design.** Typhoon uplift on the canopy screens at 4–8 t. The anchors must go into RC, never brick or the parapet. A warranty against gusts up to level 12 for 5 years is not a design. Ask for the TCVN 2737 wind load and the anchor calculation.
3. **The wiring doesn't match the house plan.**
   - **ATS:** the quote's 100 A ATS can stand in for the manual bypass if it is 2-pole (switching L and N) and mechanically interlocked. A lockable manual maintenance bypass is still needed.
   - **Not included:** the grid-only box for the hob and oven (P5, P6), the TĐ-T1 rework, and the CT/meter on the incoming main for zero export.
   - **Protection missing:** the DC isolator and surge arrester at the array end (the DC run is 22.6 m) and the AC surge arrester at TĐ-T1.
4. **Feeder size:** 20 m of CVV 4 × 10 mm² covers the 17.0 m route (18.7 m with slack). The plan is 2 × 16 mm² for grid-in and 2 × 16 mm² for load-out. With the inverter capped at 40 A, 10 mm² can work if the GRID and LOAD breakers are 40 A and the 4-core cable's rating holds in a sun-heated conduit. The electrician confirms this. The earth should be 10 mm², not 6 mm².
5. **Earthing (4.53 M):** the house already has a ring of 4 rods tied to TĐ-T1. Measure it first. If it reads ≤ 4 Ω, drop this line. Any new rods must be bonded to the existing earth.
6. **Conduit:** the quote has steel flexible conduit (630k), which rusts near the sea. Use UV-stable PVC D40–50, painted, on the facade route in `AGENTS.md`, plus one core hole through the pier above D1.
7. **DC cable:** 4 mm² gives ≈ 1% drop over 22.6 m, which is acceptable. 6 mm² is the plan, and it carries the bonding wire in the same conduit.
8. **Not mentioned:** carrying the 122 kg battery to floor 3, scaffolding, the roof hose tap and fall-arrest anchor, the EVN paperwork, and a layout drawing.
9. **Payment:** ask to hold the last 20% until commissioning, a measured earth test, a backup changeover test and the EVN paperwork.

## Frame drawing (received 23 Dec 2026, quote unchanged)

Three images (not kept in this repo): the bare frame, the frame with panels, and a top view. They carry no dimensions, steel sizes or connection details. The figures below are scaled from the images (±0.1 m).

**What it shows**
- 8 modules on the rear terrace, 2 rows × 4 in portrait, falling to the rear at about 8–9°. The array covers x ≈ 0.95–5.7, with a gap of about 0.24 m down the middle.
- **Two posts only**, on the rear parapet corners. There are no front posts.
- Two side trusses and one rear truss, about 0.28 m deep, with verticals but **no diagonals**. One single middle beam, 4 purlins, and two thin rails (a walkway?) along the middle gap.
- The side trusses and the middle beam end on the house at z ≈ 10.8–11.1. No fixing is drawn.
- A ladder (green) on the B side, standing on the parapet at the house end.

**What works:** the location, the 8-module layout, the fall to the rear, the headroom (≈ 2.6 m under the rear truss), and the rear posts over the grid-5 columns.

**What doesn't**
1. **The house end has no sound support.** At that height the house face is the hollow overhang box (x 5.9–6.3, 100 mm rib and bottom slab) and, on side A, the brick service shaft. The real roof beam is 0.4 m further in. The drawing shows a plain solid wall, so SINPOWER probably doesn't know this. Fix: two front posts at x 5.45 on the parapet cap, plus a beam that only pushes up under the overhang beside the roof beam, as in our frame.
2. **The steel is far too light, even with diagonals added.** Screened with the full set of load cases in `check_pergola_frame.py`, taking the quote's sizes as correct (posts 90 × 90 × 1.8, chords and purlins 40 × 80 × 1.8) and 40 × 40 × 1.8 for the truss members it doesn't size. "Use" is load over strength:

   | Variant | Steel | Highest use |
   |---|---|---|
   | As drawn | ≈ 190 kg | ≈ 6.9 (truss verticals); posts ≈ 2.2 |
   | + diagonals, middle beam also a truss | ≈ 250 kg | ≈ 3.4; pulls up to ≈ 48 kN on the roof edge |
   | + two front posts | ≈ 320–355 kg | ≈ 3.6–3.8 (posts); no pull on the roof edge |
   | Our beam frame (`frame.md`) | ≈ 700 kg | ≈ 0.89, also with uneven wind (the rows above were not checked for it) |

   This is a screening, not a design.
3. **1.8 mm steel near the sea** leaves little margin for rust, above all at site welds and inside the boxes.
4. **Rain:** no gutter, and the low edge drips past the rear parapet into the light well. The middle gap and the gap at the house are open.
5. **The ladder** stands on a 150 mm parapet at the lot edge, three floors up. Ask what it is for. The panels can be washed from the main roof, so neither it nor a walkway is needed.

## Second frame drawing (received Dec 2026, unit price unchanged)

One 3D image (not kept in this repo), again without dimensions, steel sizes, anchors or a calculation.

**Better:** four posts on the parapet (two front posts added), a gutter on the low edge, plain box beams instead of the trusses without diagonals, no ladder or walkway.

**Still open**
1. **No front cross beam.** The middle beam's house end runs to the house face, where the overhang is a hollow box. Either it hangs there (up to ≈ 15 kN of pull) or it is free.
2. **Nothing takes the front uplift.** There are no bearing pads under the overhang, so the front posts pull up to ≈ 18 kN each (≈ 28 kN with a front beam or a free middle beam) on a 100 mm cap over brick.
3. **The rear posts are drawn on base plates only**, with no straps to the columns: ≈ 25 kN each.
4. **No sizes.** Screened with `check_pergola_frame.py`'s load cases, all posts taken as bolted down:

   | Variant | Steel | Highest use |
   |---|---|---|
   | As drawn, sizes from the quote (90 × 90 × 1.8 posts and beams, 40 × 80 × 1.8 purlins), middle beam fixed to the house | ≈ 190 kg | ≈ 4.7 |
   | Same, middle beam's end free | ≈ 190 kg | ≈ 7.4 |
   | + front beam, same sizes | ≈ 215 kg | ≈ 5.7 |
   | + front beam, 100 × 100 × 3 and 100 × 50 × 2 purlins | ≈ 365 kg | ≈ 2.8 |
   | Our beam frame (`frame.md`) | ≈ 700 kg | ≈ 0.89 |

   Beam sizes are assumed equal to the quoted posts; this is a screening, not a design.
5. No downpipe is shown for the gutter.

**Their reply (Dec 2026), not accepted as it stands**
- "The two side beams carry the load; the middle one only stops the purlins sagging." Then the purlins span ≈ 4.8 m and the side beams take everything: ≈ 7.4 and ≈ 5.5 times their strength with the quoted sizes.
- "The frame is small and airy, so uplift is no concern." The modules are a ≈ 22 m² closed surface. Lift passes the ≈ 4.4 kN of steel and modules at a gust of ≈ 16 m/s (58 km/h), and reaches ≈ 34 kN at 42 m/s (assumed coefficient 1.4, no load factor).
- "Anchors down to the columns if the base proves insufficient, decided on site." It has to be decided and priced before signing.
- The downpipe will be added; no route given. Steel sizes, weight, calculation and module version were not answered.

## Questions to send

- Add two front posts on the parapet cap (nothing broken out) and take the front uplift with the main beams pressing up under the roof overhang, beside the roof beam; hang nothing from it. Have your engineer check the roof beam for this. Price our 4-post beam frame (`frame.md`), or send your own sizes with a signed calculation.
- Send a dimensioned drawing: steel sizes, base plates, anchors, joints, corrosion protection, gutter and flashings.
- Gutter: fall to side A, with one white D90 downpipe tight in the corner inside the parapets, ending above the terrace floor behind the A-corner drain.
- Which exact Jinko version is quoted, `66HL4M-BDV` or `-BDX`? The BDX is rated for more uplift (−4000 Pa test against −2400 Pa); price it if you can supply it.
- What are the ladder and the two middle rails for?
- Send the distribution-box spec and single-line diagram: ATS poles and interlock, surge arresters, the grid-only box for the hob and oven, the CT/meter.
- Can the feeder be 2 × (2 × 16 mm²), or 10 mm² on 40 A breakers, with a 10 mm² earth, in UV-stable PVC conduit along our facade route?
- Will you measure the existing earth before adding rods?
- Can the wind warranty be stated as a TCVN 2737 wind load, and can it run longer than 5 years?
- Does the price include the carry to floor 3 and the EVN registration?
