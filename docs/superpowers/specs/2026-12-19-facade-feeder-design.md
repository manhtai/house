# Inverter feeder on the facade + essentials panel (retrofit)

## Why

The house is finished. The owner wants the solar + battery system mainly to **cut the EVN bill**, and secondly to **keep essential circuits on during outages**. Breaking finished work (tiles, ceilings, waterproofing) should be kept to a minimum. **Visible conduit is acceptable.**

## Approaches considered

| | Breaking / making good (VND, ±50%) | Verdict |
|---|---|---|
| **1. Facade route + essentials panel at TĐ-T1** | ~3–4.5 M: one hole through the front-wall pier, TĐ-T1 rework | **Chosen** |
| 2. Shaft route (the model as of 9e9e110) | ~7–12 M, plus risk: opens both shafts and the WC 02 tiles and ceiling, and cores the terrace slab | Dropped: hiding the cable is no longer worth it |
| 3. Grid-tie at TĐ-T3 | ~2–3 M | Dropped: backup can't reach the fridge on floor 1 |

## Design

### Feeder route (~16 m, replacing the 20 m shaft route)
The run uses one heavy-duty PVC conduit (D40–50), UV-stable and painted to match the wall. It carries:
- grid-in, 2 × 16 mm² Cu
- load-out, 2 × 16 mm² Cu
- PE
- the shielded RS485 smart-meter pair

Path:
1. From the inverter's lower right side, along the face of wall B just above the planter (z ≈ 8.1), then along the corner between the planter top and the inside of the front parapet, hidden by the plants.
2. Up the terrace face of the white box's reinforced-concrete side wall and over its 0.1 m top (no coring), then down the open void in the right-hand corner (seen from the street) between the flat timber-clad window wall and the box side, to the porch. The box hides it from the street; the owner picked this corner.
3. Under the porch soffit (z ≈ 3.45) to the front wall.
4. Through the solid pier of the front wall above door D1 (y 0.2–0.7), with one core hole.
5. Down into TĐ-T1.

### Essentials panel
Use the existing `backup_loads_panel` + `bypass_changeover_switch` at x 12.9–13.4 on wall A. The essential circuits move there from TĐ-T1, using sheet E 11 numbering:
- P3 living-room sockets
- P4 fridge
- P9 living + kitchen lighting
- P11 low-voltage (wifi, cameras)
- P2 floor-3 feeder (altar room, terrace)

**Stays on the grid side:**
- P1 floor 2 (bedroom ACs, water heater)
- P5 oven
- P6 hob
- P7 / P8 bedroom 1 + its AC
- P10 pump. The roof tank gravity-feeds during an outage.

**Estimated essential load:** ~0.5–1 kW average, so the 16 kWh pack runs about 15–25 h with no sun.

### Bill savings
- A smart meter (CT) on TĐ-T1's incoming main lets the inverter offset whole-house consumption.
- Zero export until EVN approves.

### Breaking items and costs to record (rough, VND)
| Item | Cost |
|---|---|
| Core through the front-wall pier, plus patch | 0.2–0.4 M |
| Facade conduit installed (mostly hidden in the corner by the white box), with clips and paint touch-up | 1.5–2.5 M |
| TĐ-T1 / backup-panel rework (electrician) | 1–1.5 M |

Equipment and cable are extra.

## In the model
- Re-route `cable_ac_TD_T1_to_inverter` along the facade path, and update its spec and route note.
- Update `electrical.grid_connection` and add an `electrical.retrofit` record to `house_data.json`. It holds:
  - the chosen route
  - the essentials circuit list
  - the breaking costs
  - the rejected options with their costs
- Update AGENTS.md (the grid-connection section and the routes table). Keep the shaft route and the ME stair-core route only as rejected / fallback notes.

## Left to the builder
- Exact clip spacing and bend positions on the facade.
- The colour of the conduit.
- Whether the floor-3 feeder (P2) is worth keeping on backup. It's cheap to include.
