# 01 · Electricity basics

[← 00 Safety](00-safety.md) · [Course index](../README.md) · Next: [02 Solar panels →](02-solar-panels.md) · [Tiếng Việt](../vi/01-dien-co-ban.md)

Four words carry almost everything in this course: **volts, amps, watts and kilowatt-hours**. If you can explain these to someone else, the rest of the course is easy.

## The water-pipe picture

Think of the wiring as water pipes.

```mermaid
flowchart LR
  V["Volts (V)<br/>= water pressure"] --> W["Watts (W)<br/>= how much work per second<br/>W = V × A"]
  A["Amps (A)<br/>= how much water flows"] --> W
  W -->|"× hours"| KWH["kWh<br/>= total work done<br/>(what EVN bills)"]
```

| Word | Water picture | Unit | In this house |
|---|---|---|---|
| **Voltage** | Pressure pushing the water | volt (V) | EVN supply: 230 V AC. Battery: 51.2 V DC. Rear panel string: about 350 V DC while working. |
| **Current** | How much water flows | ampere (A) | TĐ-T1's main breaker trips above 50 A. |
| **Power** | Pressure × flow: how hard the system is working right now | watt (W), kilowatt (kW = 1,000 W) | 230 V × 50 A ≈ **11.5 kW**, the most the house can draw from EVN. |
| **Energy** | Total water delivered over time | kilowatt-hour (kWh) | The battery holds **16 kWh**. Your EVN bill counts kWh ("số điện"). |

**Power is a rate, energy is an amount.** A 1 kW kettle running for 2 hours uses 2 kWh. A fridge draws only ~100–150 W, but it runs all day, so it uses about 1–1.5 kWh per day. A 9,000 BTU air conditioner draws roughly 0.8–1 kW while running.

The same power can come as high voltage and low current, or low voltage and high current. 6 kW is 26 A at 230 V, but about 120 A at the battery's 51.2 V. That is why the battery cable is thick and must stay short (0.9 m in this house), and why panels are wired in series to raise their voltage (lesson 02).

## AC and DC

- **DC (direct current)** flows one way. Panels and batteries are DC.
- **AC (alternating current)** reverses direction 50 times a second (50 Hz in Viet Nam). EVN supplies AC, and every socket and appliance in the house uses it.

The **inverter**'s job is to convert between them: DC from the panels and the battery into 230 V AC for the house, and AC from the grid into DC to charge the battery. Lesson 03 covers it.

## Cables get hot: size matters

Current heats a cable. Too much current for its size and the insulation melts. Thicker cable (more mm² of copper) carries more current.

> **In this house** (from the ME drawings, sheet E 11)
> - Incoming EVN service to TĐ-T1: 2 × 10 mm², protected by the 50 A main.
> - TĐ-T1 to the floor-2 and floor-3 sub-boards (TĐ-T2, TĐ-T3): 2 × 6 mm² on 32 A breakers.
> - New feeder from TĐ-T1 to the inverter (15.2 m, down the front facade): 2 × 16 mm² for grid-in and another 2 × 16 mm² for the backup output, plus an earth wire.
> - Panel string to the inverter: 2 × 6 mm² solar cable (PV1-F), 21.1 m.

Long cables also lose some voltage along the way ("voltage drop"), which is another reason the feeder is sized generously.

## Breakers, RCDs and earthing

- An **MCB (aptomat, CB)** trips when the current is too high for its cable: overload or short circuit. It protects the wire, not people.
- An **RCD / RCBO (chống giật, CB chống dòng rò)** compares the current going out on one wire with the current coming back on the other. If more than about 30 mA goes missing (perhaps through a person to earth), it trips in a fraction of a second. It protects people. The hob circuit (P6) has an RCBO 25 A.
- **Earthing (tiếp địa)** gives fault current a safe path into the ground instead of through a person. This house has 4 earth rods in the front yard (2.4 m long, target ≤ 4 Ω), connected to TĐ-T1. The inverter, battery frame, panel frames and metal pergolas must all be bonded to it.

> **In this house** — in the 3D viewer, click `earth_rod_1` … `earth_rod_4` (front yard) and the cable `cable_earth_TD_T1_to_rods`.

## Self-check

1. The inverter's display shows the house load at 2.3 kW. About how many amps flow from TĐ-T1?
2. During an outage the house uses 0.5 kW on average. How long would a full 16 kWh battery last without sun? (Use about 14.4 kWh usable; lesson 04 explains why.)
3. Which device protects a person who touches a faulty appliance: the MCB or the RCD?
4. Why is the battery cable much thicker than the AC feeder, for the same power?

<details><summary>Answers</summary>

1. 2,300 W ÷ 230 V = 10 A.
2. 14.4 kWh ÷ 0.5 kW ≈ 29 hours (closer to 15 h at 1 kW).
3. The RCD (or RCBO). The MCB only trips on large overcurrent.
4. The battery is at 51.2 V, so the same power needs about 4.5 times more current than at 230 V.
</details>
