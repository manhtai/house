# 07 · Maintenance schedule

[← 06 Daily use](06-daily-use.md) · [Course index](../README.md) · Next: [08 Alarms and faults →](08-alarms.md) · [Tiếng Việt](../vi/07-bao-tri.md)

A solar system has no moving parts, so maintenance is mostly **looking, cleaning, tightening and measuring**. Near the sea in Đà Nẵng, salt and humidity are the main enemies: they corrode connectors and fixings and leave a film on the glass.

You won't do these jobs yourself. For each one, this lesson tells you **what the electrician does, why, what a good result looks like, and what to ask.** Keep the results in a logbook (a page per visit): readings only mean something when compared with earlier ones.

## The schedule at a glance

```mermaid
flowchart LR
  W["Weekly<br/>2-min app check<br/>(you)"] --> M["Monthly<br/>walk-round look<br/>(you)"]
  M --> Q["Every 3–6 months<br/>panel cleaning"]
  Q --> Y["Yearly<br/>electrician inspection<br/>+ tests"]
  T["After every typhoon<br/>or big storm"] --> Y
```

## Monthly: your own walk-round (look, don't touch)

- **Inverter and battery:** no alarm lights, no burning smell, no unusual buzzing, vents clear, nothing stored on or against the battery.
- **Terrace:** no water pooling near the battery skid; the polycarbonate roof above is intact.
- **Conduits and cables:** no cracked conduit on the facade, no cable sagging out of its clips, no chewed insulation (rats).
- **Isolators and SPDs:** handles in the normal position, SPD windows green (not red).
- **Panels** (from the rear terrace and the front terrace): no cracked glass, no heavy bird droppings, no leaves trapped along the low edge or in the rear gutter, and the gutter downpipe and the two rear-terrace floor drains run freely in rain (clear leaves off the dome grates).

## Every 3–6 months: cleaning the panels

| | |
|---|---|
| **What** | Rinse with plain or soft water, a soft brush or squeegee. No detergent, no high-pressure washer, no walking on panels. |
| **When** | Early morning or late afternoon, when the glass is cool (cold water on hot glass can crack it). More often in the dry season and after dusty roadworks. |
| **Why** | Dust and salt film cost 5–15 %; droppings cause hot spots. The 8° tilt does not let rain wash them well. |
| **Good result** | After cleaning, a clear day's kWh goes back to what similar days gave before. |
| **How, here** | The rear array has no walkway. The cleaner stands on the main roof behind the 1.1 m rear parapet and washes downhill with a water-fed pole about 6 m long, from a hose tap on the roof. The gutter is cleared from the rear terrace. |
| **Safety** | The rear array is above the light well; the future front array is at ~12.4 m above the house floor, over open edges. Nobody steps on the modules. Anyone who leans over or climbs past a parapet is harnessed to the anchor point on the roof edge. |

## Yearly: the electrician's inspection

Ask for these tests and write down the numbers.

| Task | Why | Good result | Ask them |
|---|---|---|---|
| **Visual + thermal camera** on panels, isolators, breakers and terminals under load | Loose or corroded connections heat up long before they fail | No spot more than ~10 °C hotter than similar parts nearby | "Show me the thermal photos." |
| **Re-torque terminals** (inverter, isolators, battery, TĐ-T1 and the grid-only box) to the maker's figure | Heating and cooling loosen screws over time; loose = heat = fire risk | Torque values from the datasheet, marked with paint | "Which terminals did you tighten, to what torque?" |
| **Insulation resistance (ISO / Riso) test** of each PV string with an insulation tester (500 V or 1,000 V) | Finds damaged cable insulation or water in a connector before it causes a fault or a shock | ≥ 1 MΩ is the minimum; healthy systems read tens to hundreds of MΩ. A falling trend matters. | "What's the reading for each string, and last year's?" |
| **Voc and Isc test** of each string | Shows a dead panel, a bad connector, or a broken bypass diode | Voc within ~5 % of the datasheet value × panel count (corrected for temperature); Isc in proportion to the light at the time | "Does Voc match 8 panels? Both strings?" |
| **MC4 connectors** check | Salt air corrodes them; mismatched brands overheat | Same brand on both halves, no discolouring, fully clicked | "Are all the connectors the same brand?" |
| **SPD status** (DC and AC) | They wear out by absorbing surges | All windows green | "Any red windows? Replaced?" |
| **Earth resistance** test of the 4 earth rods, and continuity of bonding to the panel frames, pergolas, inverter and battery | Earthing is what makes faults safe | ≤ 4 Ω (the ME target), every frame bonded | "Earth resistance number? Frames bonded?" |
| **RCD test** with the test button and a tester, including **in backup mode** | RCDs must trip even when power comes from the inverter | Trips at ≤ 30 mA within ~40 ms (household RCDs) | "Do the RCDs trip during an outage too?" |
| **Battery health** in the app: cell voltage spread, temperature, cycle count, SOH | Catches a weak cell early | Spread between cells < ~30–50 mV at rest, SOH falling slowly | "What's the SOH and cell spread? Any warnings in the log?" |
| **Firmware** of inverter and battery | Fixes bugs; sometimes needed for compatibility | Updated **only** to versions the maker approves for this inverter + battery pair | "Did you update? Which versions?" |
| **Fixings and frames**: pergola bolts, rails, clamps, wall-top fixings of the front frame, conduit clips on the facade | Rust and typhoon loads loosen them | No rust streaks, no loose clamps; touch-up paint where needed | "Any rust? Anything re-tightened?" |
| **Fan and heatsink** of the inverter | Dust and insects block cooling | Clean, fan quiet | — |

## After every typhoon or big storm

1. From a safe distance: is any panel cracked, lifted or missing? Is the frame bent? Any conduit torn?
2. Is there water inside the isolator boxes, or near the battery?
3. If **any** damage: shut down in the safe order (lesson 00) and call the installer before restarting.
4. If no damage, check the app: is the ISO reading normal (no "insulation fault" alarm)? Water in a connector shows up there first.

## Questions for the installer at handover

- Labelled single-line diagram, isolator and SPD positions, and the as-built cable routes.
- Datasheets of the panels, inverter and battery; warranty papers and serial numbers registered.
- The commissioning test results (Voc, Isc, ISO, earth resistance, RCD): your baseline for every later visit.
- A demonstration of shutdown, start-up and the bypass switch.
- Who to call, and the response time.

## Self-check

1. Why compare this year's ISO reading with last year's, not just with the 1 MΩ minimum?
2. Why clean panels in the early morning?
3. What test checks that a tightened connection is not overheating?

<details><summary>Answers</summary>

1. A reading falling year after year shows insulation slowly failing, long before it reaches the minimum.
2. The glass is cool; cold water on hot glass can crack it, and the panel is producing little then.
3. A thermal camera scan under load.
</details>
