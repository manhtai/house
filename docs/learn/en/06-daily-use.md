# 06 · Daily use and monitoring

[← 05 This house's wiring](05-house-wiring.md) · [Course index](../README.md) · Next: [07 Maintenance →](07-maintenance.md) · [Tiếng Việt](../vi/06-van-hanh-hang-ngay.md)

A healthy system needs nothing from you day to day. Your job is to **notice when it stops looking normal**, and for that you need to know what normal looks like.

## The app and the screen

The inverter sends its data over wifi to the maker's cloud, and you read it in an app (which app depends on the brand: TBC). The inverter's own screen shows the same live numbers. Look for these five:

| Reading | Means | Sign |
|---|---|---|
| **PV power** | What the panels make now | always ≥ 0 |
| **Load** | What the house uses now (whole house, thanks to the CT) | always ≥ 0 |
| **Battery power** | Charging or discharging | + charging / − discharging (or the reverse: check the brand) |
| **SOC** | Battery level | 0–100 % |
| **Grid power** | Buying from EVN | should be ~0 most of the day; never exporting |

At every moment: **PV + grid + battery discharge = load + battery charge + losses.** If the numbers don't add up, the CT may be misplaced.

In self-use mode, the inverter spends solar power in this order:

```mermaid
flowchart LR
  PV["Solar power"] --> H["1 · House load"]
  H -->|"surplus"| B["2 · Battery charge"]
  B -->|"battery full"| C["3 · Turn PV down<br/>(zero export)"]
  N["Evening / night"] --> D["Battery → house<br/>down to the reserve"] --> G["Then grid"]
```

The app also shows daily totals: **kWh produced**, **kWh used**, **kWh bought from the grid**. The one to watch for your bill is *bought from the grid*.

## What "normal" looks like

Sketches of a typical day. Your real curves will be more ragged, especially with clouds.

**Sunny day (dry season)**
```
kW
 4 |         ___PV____
 3 |       _/         \___        PV rises 7–9 am, flattens at midday
 2 |      /   batt charging \     (curtailed once the battery is full),
 1 | ___ /                   \___ falls after 3–4 pm
 0 +-----------------------------
   0   6   9   12   15   18   21  24 h
     SOC: 30% → 100% by ~1 pm → down to the reserve by morning
     Grid: ~0 all day; small spikes when the hob or oven runs past the inverter's limit
```

**Rainy day (Sep–Dec)**
```
 PV: low and spiky, peak 1–2 kW
 SOC: barely rises; may hit the reserve in the evening
 Grid: buys in the evening and night; this is normal, not a fault
```

**Power cut**
```
 Grid: 0, alarm "grid lost"; the house keeps running
 Battery: feeds the house (~0.3 kW by day, 1.1–1.6 kW at night with the ACs); PV recharges it by day
 Oven and hob: off until EVN returns
```

## Checking it: 2 minutes a week

1. Open the app. Is the inverter **online** with no active alarm?
2. Did last week's daily kWh look like the weather? A sunny day far below its neighbours, with no clouds, deserves a look.
3. Did the SOC reach 100 % at least once this week (in the dry season)?
4. Is "grid bought" in line with last month's?

Once a month, write the meter readings down (EVN meter kWh, inverter's total PV kWh). Comparing month with month and year with year is the best way to spot slow problems, like dirty panels.

## Settings worth knowing

| Setting | Recommended | Why |
|---|---|---|
| Working mode | Self-use | Daily bill savings (lesson 03) |
| Reserve SOC (backup SOC) | 20–30 %; 80–100 % before a typhoon | Keeps energy for outages (lesson 04) |
| Export limit | 0 W (zero export) | Until EVN approves export |
| Grid-charge power | Off, or ≤ ~3 kW if you use TOU | Keeps TĐ-T1 under its 50 A main |
| Time-of-use windows | Off on the household tariff | Saves nothing on a tiered tariff |

**Leave these alone** (installer only): grid code / country standard (Viet Nam), grid voltage and frequency limits, battery type and BMS protocol, CT direction and ratio, PV string configuration, and firmware updates. A wrong value here can damage the battery, break the law on grid connection, or stop the system altogether.

## Self-check

1. It's sunny, 2 pm, and grid power shows 1.5 kW bought. What could explain that?
2. Which daily number matters most for your EVN bill?
3. What would you change before a typhoon?

<details><summary>Answers</summary>

1. A big load beyond what PV and the battery's discharge limit can cover (the hob and oven together), or the battery hit its reserve on a hazy day. If nothing big is on, the CT may be wrong.
2. kWh bought from the grid.
3. Raise the reserve SOC (or use backup mode) so the battery is full when the power goes.
</details>
