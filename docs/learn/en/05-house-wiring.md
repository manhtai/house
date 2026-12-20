# 05 · This house's wiring

[← 04 Battery](04-battery.md) · [Course index](../README.md) · Next: [06 Daily use →](06-daily-use.md) · [Tiếng Việt](../vi/05-he-thong-dien-nha.md)

This lesson puts the pieces together on one diagram, a **single-line diagram**: each line stands for a whole cable, whatever the number of wires in it. Electricians draw systems this way; once you can follow this one, you can follow theirs.

## The whole system on one page

```mermaid
flowchart TD
  POLE["EVN pole + meter<br/>(sidewalk, ~6 m up)"] -->|"buried service, 2 × 10 mm², 18.2 m"| MAIN
  subgraph TD1["TĐ-T1 main switchboard (living room, A wall)"]
    MAIN["Main MCB-2P 50 A<br/>+ CT smart meter"] --> BUS["TĐ-T1 busbar"]
    BUS --> GO["Grid-only circuits<br/>P1 floor 2 · P5 oven · P6 hob<br/>P7/P8 bedroom 1 + AC · P10 pump"]
    BUS --> INVCB["Inverter GRID breaker"]
    BUS -.->|"bypass path"| BYP
  end
  INVCB -->|"facade feeder, 15.3 m<br/>grid-in 2 × 16 mm²"| ACISO
  subgraph TER["Front terrace, B wall"]
    ACISO["AC isolator<br/>(+ AC SPD)"] --> INV["Hybrid inverter"]
    DCISO["DC isolator(s)<br/>+ DC SPD"] --> INV
    BAT["16 kWh LFP<br/>+ battery breaker"] <--> INV
  end
  PV["Rear string 4.8 kWp<br/>(front 2.4 kWp later)"] -->|"2 × 6 mm² PV1-F, 18.5 m"| DCISO
  INV -->|"backup out, 2 × 16 mm²<br/>same conduit"| BYP["Bypass / changeover switch<br/>INVERTER · OFF · GRID"]
  BYP --> ESS["Essentials panel<br/>P2 floor 3 · P3 living sockets · P4 fridge<br/>P9 living + kitchen lights · P11 wifi, cameras"]
  CT["CT"] -.-> INV
  EARTH["4 earth rods, ≤ 4 Ω"] --- MAIN
```

Grid-in and backup-out run in **one** painted PVC conduit down the front facade, together with the earth wire and the smart meter's data cable. Inside the conduit they are two separate circuits.

**Earthing: the house's own is reused.** The house already has a ring of 4 earth rods in the front yard, joined to TĐ-T1's earth bar by a 10 mm² cable. The solar system adds no rods: a new 10 mm² earth wire in the facade conduit carries the inverter, the battery, the panel frames and the pergola steel down to that earth bar. The floor-3 board's earth wire is only 2.5 mm², too thin for this job, so it is not used. Before the system is switched on, the electrician measures the rods (≤ 4 Ω) and checks that TĐ-T1's earth bar really connects to them.

**The AC isolator.** The concept route in the 3D model draws the feeder straight from the inverter's side, past the isolator box above it. In the real installation the feeder must go **through** the AC isolator first, so the inverter can be cut off on the terrace. Check this at handover.

**Surge protection (SPD, chống sét lan truyền).** The panels sit high and exposed, and Đà Nẵng has many thunderstorms, so the plan has four: a DC SPD at each end of the long panel cable (one in the switch box on the rear-terrace back wall, `pv_dc_isolator_spd_array_end`, and one in the isolator box above the inverter), and an AC SPD at TĐ-T1 and at the inverter's AC isolator. That switch box on the rear terrace also lets you switch the panel string off at the array. A green-and-yellow bonding wire (`cable_pv_bonding_array_to_inverter`) earths the pergola steel and every panel frame. Each SPD has a small window that turns red when it has done its job and needs replacing (lesson 07).

## What is backed up and what is not

| On the essentials panel (on during outages) | Grid only (off during outages) |
|---|---|
| P2 floor-3 feeder: altar room, terrace, floor-3 sockets | P1 floor 2: master and bedroom-3 ACs, water heater |
| P3 living-room sockets | P5 oven |
| P4 fridge | P6 induction hob |
| P9 living-room and kitchen lighting | P7 / P8 bedroom 1 and its AC |
| P11 low voltage: wifi, cameras | P10 water pump (the roof tank gravity-feeds) |

The circuit numbers are those of ME sheet E 11. Ask the electrician to relabel both panels when the essentials are moved.

Even the grid-only circuits get cheaper: through the CT, the inverter powers the whole house from sun and battery as long as it can, and only the outage backup is limited to the essentials.

## Where everything is

| Item | Location | Model object (viewer) |
|---|---|---|
| EVN meter | On the pole, sidewalk, in line with wall A, 3.5 m out from the gate | `evn_meter_box` |
| TĐ-T1 | Living room, A wall, by the front door, 1.5 m high | `main_switchboard_TD_T1` |
| Essentials panel + bypass switch | Right next to TĐ-T1 | `backup_loads_panel`, `bypass_changeover_switch` |
| TĐ-T2 / TĐ-T3 sub-boards | Front of the stair core, floors 2 and 3 | `sub_board_TD_T2`, `sub_board_TD_T3` |
| Inverter, isolators | Front terrace, B wall | `hybrid_inverter`, `ac_dc_isolators` |
| Battery | Front terrace, B corner, on a skid | `battery_LFP_16kWh` |
| Earth rods | Front yard | `earth_rod_1…4` |

## Using the bypass / changeover switch

The bypass switch is a 3-position switch: **1 = INVERTER, 0 = OFF, 2 = GRID**. Its two "on" positions are interlocked so the inverter output and the grid can never be connected together.

- **Normal:** position 1. The essentials are fed from the inverter's backup port.
- **Inverter fault or maintenance:** move it to **0**, wait a few seconds, then to **2**. The essentials now run straight from EVN through TĐ-T1. You lose outage backup but keep the fridge and lights.
- **Back to normal:** only when the inverter shows normal operation: 2 → 0 → 1.

Practise it once with the installer at handover, so you know how it feels.

## Self-check

1. The inverter shows a fault and has turned off. The fridge is warm. What do you do?
2. Which circuits stay on during a night-time outage?
3. Where should the feeder from the inverter pass before entering the conduit?
4. A small window on an SPD has turned red. What does that mean?

<details><summary>Answers</summary>

1. Move the bypass switch 1 → 0 → 2 so the essentials run on the grid, then call the installer.
2. P2 (floor 3), P3, P4, P9 and P11.
3. Through the AC isolator above the inverter.
4. The SPD has absorbed a surge and must be replaced; it no longer protects.
</details>
