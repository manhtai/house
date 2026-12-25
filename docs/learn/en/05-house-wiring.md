# 05 · This house's wiring

[← 04 Battery](04-battery.md) · [Course index](../README.md) · Next: [06 Daily use →](06-daily-use.md) · [Tiếng Việt](../vi/05-he-thong-dien-nha.md)

This lesson puts the pieces together on one diagram, a **single-line diagram**: each line stands for a whole cable, whatever the number of wires in it. Electricians draw systems this way; once you can follow this one, you can follow theirs.

## The whole system on one page

```mermaid
flowchart TD
  POLE["EVN pole + meter<br/>(sidewalk, ~6 m up)"] -->|"buried service, 2 × 10 mm², 18.2 m"| MAIN
  subgraph TD1["TĐ-T1 main switchboard (living room, A wall)"]
    MAIN["Main MCB-2P 50 A<br/>+ CT smart meter"] --> GO["Grid-only box<br/>P5 oven · P6 hob"]
    MAIN --> INVCB["Inverter GRID breaker"]
    MAIN -.->|"bypass path"| BYP
  end
  INVCB -->|"facade feeder, 17.0 m<br/>grid-in 2 × 10 mm²"| ACISO
  subgraph TER["Front terrace, B wall"]
    ACISO["AC isolator<br/>(+ AC SPD)"] --> INV["Hybrid inverter"]
    DCISO["DC isolator(s)<br/>+ DC SPD"] --> INV
    BAT["16 kWh LFP<br/>+ battery breaker"] <--> INV
  end
  PV["Rear string 5.12 kWp<br/>(front 2.4 kWp later)"] -->|"2 × 4 mm², 22.6 m"| DCISO
  INV -->|"backup out, 2 × 10 mm²<br/>same conduit"| BYP["Bypass / changeover switch<br/>INVERTER · OFF · GRID"]
  BYP --> ESS["TĐ-T1 busbar: everything else<br/>P1 floor 2 · P2 floor 3 · P7/P8 bedroom 1 + AC<br/>P3 sockets · P4 fridge · P9 lights · P10 pump · P11 wifi"]
  CT["CT"] -.-> INV
  EARTH["4 earth rods, ≤ 4 Ω"] --- MAIN
```

Grid-in and backup-out run in **one** painted PVC conduit down the front facade, together with the earth wire and the smart meter's data cable. Inside the conduit they are two separate circuits.

**Earthing: the house's own is reused.** The house already has a ring of 4 earth rods in the front yard, joined to TĐ-T1's earth bar by a 10 mm² cable. The solar system adds no rods: a new earth wire in the facade conduit (6 mm² in the contract, 10 mm² recommended) carries the inverter, the battery, the panel frames and the pergola steel down to that earth bar. The floor-3 board's earth wire is only 2.5 mm², too thin for this job, so it is not used. Before the system is switched on, the electrician measures the rods (≤ 4 Ω) and checks that TĐ-T1's earth bar really connects to them.

**The breaker box.** The isolators and surge arresters on the terrace sit together in one lockable IP65 box above the inverter (`breaker_box_ip65`). The inverter's cables run up to it in a short conduit (`cable_inverter_to_breaker_box`), and the feeder to TĐ-T1 leaves from it, so the feeder passes **through** the AC isolator and the inverter can be cut off on the terrace. Every cable enters the box from below, through a gland with a drip loop; a cable entering from the top lets rain run in. Check this at handover.

**Surge protection (SPD, chống sét lan truyền).** The panels sit high and exposed, and Đà Nẵng has many thunderstorms, so the plan has four: a DC SPD at each end of the long panel cable (one in the switch box on the rear-terrace back wall, `pv_dc_isolator_spd_array_end`, and one in the IP65 breaker box above the inverter), and an AC SPD at TĐ-T1 and at the inverter's AC isolator. That switch box on the rear terrace also lets you switch the panel string off at the array. A green-and-yellow bonding wire, in the same conduit as the panel cable (`cable_pv_dc_array_to_isolator`), earths the pergola steel and every panel frame. Each SPD has a small window that turns red when it has done its job and needs replacing (lesson 07).

## What is backed up and what is not

| On TĐ-T1's busbar, through the inverter (on during outages) | In the grid-only box (off during outages) |
|---|---|
| P1 floor-2 feeder: master bedroom, bedroom 3, their ACs, the common room | P5 oven |
| P2 floor-3 feeder: altar room, terrace, floor-3 sockets | P6 induction hob |
| P7 / P8 bedroom 1 and its AC | |
| P3 living-room sockets · P9 living-room and kitchen lighting | |
| P4 fridge · P10 water pump · P11 low voltage: wifi, cameras | |

The circuit numbers are those of ME sheet E 11. Ask the electrician to label the grid-only box and the bypass switch when the hob and oven circuits are moved.

The hob and oven get cheaper too: through the CT, the inverter covers them from sun and battery as long as it can, and they only go off in an outage. During an outage the whole house shares the inverter's backup output (lesson 03), so leave water heaters, kettles and hair dryers off while the ACs run.

## Where everything is

| Item | Location | Model object (viewer) |
|---|---|---|
| EVN meter | On the pole, sidewalk, in line with wall A, 3.5 m out from the gate | `evn_meter_box` |
| TĐ-T1 | Living room, A wall, by the front door, 1.5 m high | `main_switchboard_TD_T1` |
| Grid-only box (hob, oven) + bypass switch | Right next to TĐ-T1 | `grid_only_box`, `bypass_changeover_switch` |
| TĐ-T2 / TĐ-T3 sub-boards | Front of the stair core, floors 2 and 3 | `sub_board_TD_T2`, `sub_board_TD_T3` |
| Inverter, breaker box | Front terrace, B wall | `hybrid_inverter`, `breaker_box_ip65` |
| Battery | Front terrace, B corner, on a skid | `battery_LFP_16kWh` |
| Earth rods | Front yard | `earth_rod_1…4` |

## Using the bypass / changeover switch

> **Not in the contract yet.** SINPOWER's contract has a 100 A automatic transfer switch (ATS) in its distribution box, not this manual switch or the grid-only box. The steps below apply once a manual bypass is fitted; otherwise follow the installer's own instructions.

The bypass switch is a 3-position switch: **1 = INVERTER, 0 = OFF, 2 = GRID**. Its two "on" positions are interlocked so the inverter output and the grid can never be connected together.

- **Normal:** position 1. The house is fed through the inverter's backup port.
- **Inverter fault or maintenance:** move it to **0**, wait a few seconds, then to **2**. The house now runs straight from EVN, as it did before the solar system. You lose outage backup until you switch back.
- **Back to normal:** only when the inverter shows normal operation: 2 → 0 → 1.

Practise it once with the installer at handover, so you know how it feels.

## Self-check

1. The inverter shows a fault and has turned off. The fridge is warm. What do you do?
2. Which circuits stay on during a night-time outage?
3. Where should the feeder from the inverter pass before entering the conduit?
4. A small window on an SPD has turned red. What does that mean?

<details><summary>Answers</summary>

1. Move the bypass switch 1 → 0 → 2 so the house runs on the grid, then call the installer.
2. All of them except P5 (oven) and P6 (hob).
3. Through the AC isolator in the IP65 box above the inverter.
4. The SPD has absorbed a surge and must be replaced; it no longer protects.
</details>
