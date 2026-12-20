# 02 · Solar panels and strings

[← 01 Electricity basics](01-electricity-basics.md) · [Course index](../README.md) · Next: [03 Hybrid inverter →](03-hybrid-inverter.md) · [Tiếng Việt](../vi/02-tam-pin.md)

## What a panel does

A solar panel (module) turns light into DC electricity. No moving parts, no fuel; output follows the light almost instantly. A cloud passing over drops output in a second, and it comes back just as fast.

**Wp (watt-peak)** is the panel's power under a standard test: strong sun (1,000 W/m²) and cells at 25 °C. Real roofs rarely see both at once, so a 600 Wp panel typically gives 400–500 W at a clear noon, and far less on cloudy days. What matters for your bill is **kWh per day**, not the Wp label.

> **In this house**
> - **Rear array (now):** 8 × 600 Wp = **4.8 kWp**, on a steel pergola over the rear terrace, tilted 10° to face SSW (195°). Viewer layer: "Solar".
> - **Front array (later):** 4 × 600 Wp = **2.4 kWp**, on its own frame above the front-terrace side walls, same tilt and direction. Viewer layer: "Front PV (later)".
> - Panel size 2278 × 1134 mm; exact model TBC.

## Strings: panels in series

Panels are wired in a chain called a **string**: plus of one to minus of the next. In series, **voltages add up, current stays the same**, like stacking batteries in a torch.

```mermaid
flowchart LR
  P1["Panel 1<br/>~44 V"] --- P2["Panel 2"] --- P3["Panel 3"] --- P4["…"] --- P8["Panel 8<br/>~44 V"]
  P8 -->|"string ≈ 8 × 44 ≈ 350 V, ~14 A"| ISO["DC isolator"] --> MPPT["Inverter MPPT 1"]
  F["Front string<br/>4 panels ≈ 175 V"] --> ISO2["DC isolator 2"] --> MPPT2["Inverter MPPT 2"]
```

Why series? Higher voltage means less current for the same power, so thinner cable and smaller losses over the 21.3 m run from the rear terrace to the inverter.

## The numbers on the panel label

Every panel has a label and a datasheet. The four numbers your electrician uses (typical values for a 600 Wp panel of this size; check the real datasheet):

| Label | Meaning | One panel (typical) | Rear string of 8 |
|---|---|---|---|
| **Voc** — open-circuit voltage | Voltage with nothing connected (the highest it gets) | ~52–53 V | ~420 V |
| **Vmp** — voltage at max power | Voltage while working | ~44 V | ~350 V |
| **Isc** — short-circuit current | Current if the ends are shorted (the highest it gets) | ~14.5 A | ~14.5 A (same) |
| **Imp** — current at max power | Current while working | ~14 A | ~14 A |

**Temperature changes them.** Panels make *more voltage when cold* and less when hot (about −0.25 to −0.3 % per °C). A cool clear morning gives the highest voltage; that sets the inverter's maximum input voltage check. A hot noon gives the lowest; that must stay above the inverter's minimum MPPT voltage. Đà Nẵng rarely goes below ~15 °C, so the rear string reaches about 430 V open-circuit at most: the inverter's maximum PV input voltage must be at least 500 V (550–600 V gives margin). The short front string (4 panels, ~175 V working, ~150 V when hot) needs an inverter whose MPPT works well below 150 V.

**Check the current too.** ~14.5 A per string is more than some older inverters accept per MPPT (some are limited to 13 A), and other 600 Wp panels, wider and shorter than this one, give ~18 A. When the inverter is chosen, check "max input current per MPPT ≥ panel Isc".

## Shading and dirt

In a string, the same current must pass through every panel. If one panel is shaded, it can drag the whole string down. Panels have **bypass diodes** that let current skip a shaded section, so the loss is smaller than it used to be, but shade still costs far more than its area suggests.

- **Shade:** this is why the front array is lifted above the 12.2 m wall tops: at pergola level, the side walls and the main-roof parapet would shade it and cost about 20–25 %.
- **Dirt and salt:** dust, bird droppings and the salty sea air leave a film. At a low 10° tilt, rain only partly washes it off. A dirty array can lose 5–15 %; a bird dropping over one cell can cause a **hot spot**, which damages the cell over time.

## How much energy to expect in Đà Nẵng

| | Sunny months (≈ Feb–Aug) | Rainy season (≈ Sep–Dec) |
|---|---|---|
| Rear 4.8 kWp | 22–25 kWh/day | 12–15 kWh/day |
| Front 2.4 kWp (later) | about 9–9.5 kWh/day on average | |
| Both, 7.2 kWp | 29–33 kWh/day | 17–21 kWh/day |

Daily output swings a lot with the weather. Compare months with the same month last year, not one day with another.

Panels age slowly: expect about 0.4–0.5 % less output each year, with most warranties promising ~85–88 % after 25–30 years.

## Self-check

1. You see "4.8 kWp" on the quote. Should you expect 4.8 kW at noon?
2. Two panels are wired in series. What happens to the voltage and the current?
3. Why does a cold morning matter for choosing the inverter?
4. One panel has a big bird dropping. Why fix it soon?

<details><summary>Answers</summary>

1. No. Usually 3.5–4 kW at a clear noon, less in heat or haze. kWp is a lab rating.
2. The voltages add; the current stays the same.
3. Panels give their highest voltage when cold; the string's cold Voc must stay below the inverter's maximum input voltage.
4. It shades a cell, cuts the string's output and can create a hot spot that damages the panel.
</details>
