# 04 · The LFP battery

[← 03 Hybrid inverter](03-hybrid-inverter.md) · [Course index](../README.md) · Next: [05 This house's wiring →](05-house-wiring.md) · [Tiếng Việt](../vi/04-pin-luu-tru.md)

## What is in the box

The battery is a stack of lithium iron phosphate cells (**LFP**, LiFePO₄). LFP is the type used for homes because it is the hardest lithium chemistry to set on fire and it lasts thousands of cycles. Each cell is 3.2 V; 16 in series make the pack's **51.2 V**. The pack also contains a **BMS (battery management system)**: a small computer that watches every cell's voltage and temperature and opens a switch if anything goes out of range.

> **In this house** — `battery_LFP_16kWh`, the GoodWe GW16.1-BAT-LV-G10 from the SINPOWER quote: 470 × 245 × 895 mm, 122 kg, on a 0.1 m skid against wall B of the front terrace, right beside the altar-room door, where less rain blows in. The door still opens to 90°; a door stop keeps it from hitting the pack. Keep the door closed when nobody is using it, so the pack has air in front. Viewer layer: "Battery".

## The words on the datasheet

| Word | Meaning | This battery |
|---|---|---|
| **Nominal capacity** | Total energy stored | 16 kWh (= 51.2 V × ~312 Ah) |
| **Usable capacity / DoD** | How much you may actually use. DoD = depth of discharge. | ~90 % → about **14.4 kWh** (check the datasheet) |
| **SOC** (state of charge) | How full it is now, 0–100 %, like a fuel gauge | Shown in the app |
| **C-rate** | Charge/discharge speed relative to size. 0.5 C = full to empty in 2 hours. | 0.5 C ≈ 8 kW; the inverter will usually be the limit |
| **Cycle life** | How many full charge-discharge cycles before it falls to ~70–80 % of its capacity | ~6,000 cycles at 80–90 % DoD: about 16 years of one cycle a day |
| **Operating temperature** | Charging usually 0–50 °C, discharging about −10 to 55 °C | Lives longest at 15–30 °C |

## Which pack to buy

The pack stands outdoors on a roofed terrace that is open to blown-in rain and salty air, so it must be **outdoor-rated: IP65 or better**. Then it needs no cabinet. A louvred screen on the street side is also proposed, to keep most of the blown-in rain off the equipment (viewer layer: "Louvred rain screen"). Indoor packs (IP20/IP21, such as the Deye RW-F16, the Deye SE-F16-E or the Dyness PowerBrick SC) are 10–15 M VND cheaper, but they would need a ventilated IP55 cabinet with a fan, which costs that back.

Buy the battery and the hybrid inverter as a **pair the inverter maker approves**. The two then talk over the BMS cable without trouble, and the warranty covers both. A **6 kW** inverter is enough if you run at most two ACs during an outage. Check that it gives at least 40 A of backup output with the grid up, because the whole house runs through it. The GoodWe 6 kW does (40 A), and the GoodWe 8 kW gives the house no more.

| # | Battery | IP | Size (mm), weight | ≈ M VND | Inverter | ≈ M VND | Why |
|---|---|---|---|---|---|---|---|
| 1 | Solis IntelliHome-16kWh-OD | IP66 | 470 × 950 × 240, 126 kg | 55–61 | Solis S6-EH1P8K-L-PLUS | 27 | Meets every need, and the cheapest pair |
| 2 | GoodWe GW16.1-BAT-LV-G10 | IP65 | 470 × 895 × 245, 122 kg | 56–58 | GoodWe GW6000-ES-C10 or GW8000-ES-C10 (ES Uniq) | 19 (6 kW) / 34 (8 kW) | Plenty of headroom, also for the future front panels; first quote received (below) |
| 3 | Pylontech FB-L-16 | IP65, C5-M (salt-air rated) | 435 × 900 × 240, 130 kg | 48–52 | Deye SUN-8K-SG05LP1-EU-SM2-P | 33 | Rated for salty air (GoodWe's manual also says C5-M, but its datasheet lists that as optional); on Deye's approved list |
| 4 | Deye SE-F16 Max | IP65 | 464 × 914 × 245, 118 kg | ? | Deye SUN-8K-SG05LP1-EU-SM2-P | 33 | No Vietnamese price yet; not on Deye's list yet |

Sellers: EPC Solar (Ngũ Hành Sơn), Sunrise Solar (Hoà Khánh) and SinSolar (Cẩm Lệ) in Đà Nẵng, and Sunny Solar in HCMC. Not suitable outdoors: Deye RW-F16 (IP20, although one seller lists it as IP65), Deye SE-F16-E and Dyness PowerBrick SC.

Prices change often: get two or three quotes. SINPOWER's final contract (25 Dec 2026, 126.46 M VND with VAT, GoodWe 6 kW + 16 kWh + 8 × 640 W, not signed yet) is reviewed in [docs/quotes](../../quotes/2026-12-21-sinpower-goodwe-6kw.md). Before you pay, ask for:
- the official datasheet, showing the IP rating and charging up to at least 50 °C
- whether the warranty covers an outdoor install near the sea, and whether the case has a C4/C5 coastal finish
- the warranty years and the capacity promised at the end (for example 70 % after 10 years)
- whether the price includes VAT, delivery and carrying it up to floor 3

The breakers, isolators and surge arresters beside it go in a lockable IP65 box, with the cables entering from below.

## How the BMS protects it

```mermaid
flowchart TD
  C["Cells (16 × 3.2 V)"] --> BMS["BMS watches voltage,<br/>current and temperature<br/>of every cell"]
  BMS -->|"all OK"| ON["Contactor closed:<br/>battery available"]
  BMS -->|"too hot / too cold /<br/>a cell too high or low /<br/>current too high"| OFF["Limits current or<br/>opens contactor"]
  BMS <-->|"CAN / RS485 data cable"| INV["Inverter adjusts<br/>charge and discharge"]
```

- The BMS also **balances** the cells: it nudges them back to the same SOC so one weak cell does not limit the whole pack. Balancing mostly happens near 100 %, which is one reason the battery should reach full charge regularly (a sunny day does this naturally).
- If the data cable between battery and inverter fails, most inverters stop using the battery and raise a "BMS communication" alarm (lesson 08).

## Why heat is the enemy

Heat ages lithium cells faster: as a rule of thumb, every 10 °C above ~25 °C roughly halves calendar life. That is why the pack sits against the B wall of the front terrace, out of the hot WNW afternoon sun, on a skid so terrace water never reaches it. From April to August the morning sun still reaches that corner, partly through the clear polycarbonate roof, so an opaque shade panel is proposed under the roof (viewer layer: "Battery sun shade"). In June it would more than halve the sun on the pack. Keep the pack's sides clear for air, and never cover the pack itself.

## The outage reserve

In normal self-use, the inverter uses the battery each evening down to a floor you set: the **reserve SOC** (also called "backup SOC" or "discharge cut-off"). Whatever stays above that is spent on cutting the bill; whatever is below is kept for a power cut.

- A reserve of **20–30 %** keeps about 3–5 kWh for when EVN fails at night: enough for the fridge, lights, wifi and fans until the sun comes back, or about 4–9 hours with one bedroom AC. In the hot months, or when cuts are likely, raise it to about 50 %.
- Raise it to 80–100 % (or switch to backup mode) before a typhoon or an announced EVN cut.
- With the battery full and no sun (14.4 kWh usable), the house lasts about **18–26 hours with one bedroom AC and the fridge** (0.55–0.8 kW), the usual case, or **12–17 hours with two ACs** (0.85–1.2 kW). Either way that is a full night. On fans in place of the ACs (0.25–0.4 kW) it lasts about **1.5–2 days**. The AC figures are assumed for inverter-type units; check them on the app once the system runs.

## Charging from the grid in the morning, using it in the evening?

Technically yes: time-of-use mode lets you schedule grid charging. Whether it saves money depends on the tariff:

- **EVN's household tariff is tiered by monthly kWh, not by time of day.** A kWh costs the same at 8 am and 8 pm, so grid charging saves nothing and loses ~10–15 % in the round trip through the battery.
- **On a time-of-use (3-rate) meter** it can pay, but only if the price gap beats the cost of each cycled kWh:
  - battery wear: ~45 M VND ÷ (6,000 cycles × 14.4 kWh) ≈ **500 VND/kWh**
  - round-trip loss: ≈ **300–400 VND/kWh**
  - so you need **peak price − charging-hour price ≥ ~900–1,000 VND/kWh**
- EVN's cheap hours are usually overnight, not the morning. If you ever switch tariff, set the charge window to the real off-peak hours, cap grid charging at about 3 kW so it never overloads TĐ-T1's 50 A main, and keep the outage reserve.
- On sunny days the panels fill the battery for free anyway. Prices and hours change: check the current EVN tariff before deciding.

## Self-check

1. The app says SOC 25 % at 6 am and the reserve is set to 25 %. What happens if EVN fails now?
2. Why does it matter that the battery reaches 100 % now and then?
3. What will shorten this battery's life most in Đà Nẵng?
4. On the normal household tariff, should you schedule grid charging at 6 am?

<details><summary>Answers</summary>

1. The house runs from that 25 % (about 3.5–4 kWh) plus the morning sun.
2. The BMS balances the cells mostly when full; without it, cells drift and usable capacity shrinks.
3. Heat: keep it shaded and ventilated.
4. No. The price is the same all day, so you only lose energy in the round trip.
</details>
