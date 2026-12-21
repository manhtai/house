# 03 · The hybrid inverter

[← 02 Solar panels](02-solar-panels.md) · [Course index](../README.md) · Next: [04 Battery →](04-battery.md) · [Tiếng Việt](../vi/03-bien-tan-hybrid.md)

The inverter is the brain of the system. It decides, many times a second, where every watt goes: from the panels to the house, into the battery, out of the battery, from the grid. "Hybrid" means it handles panels **and** a battery **and** the grid in one box.

## The four ports

```mermaid
flowchart LR
  PV1["Rear string<br/>4.8 kWp"] -->|DC| M1["PV input / MPPT 1"]
  PV2["Front string<br/>2.4 kWp (later)"] -->|DC| M2["PV input / MPPT 2"]
  subgraph INV["Hybrid inverter"]
    M1
    M2
    B["BAT port"]
    G["GRID port"]
    L["LOAD / BACKUP port"]
  end
  BAT["16 kWh LFP battery"] <-->|DC 51.2 V| B
  TD["TĐ-T1 main switchboard<br/>(EVN)"] <-->|AC 230 V| G
  L -->|AC 230 V| ESS["TĐ-T1 busbar: the house<br/>(via bypass switch)"]
  CT["CT smart meter<br/>on TĐ-T1 incoming main"] -.->|RS485 data| INV
```

| Port | What it does |
|---|---|
| **PV / MPPT** | Takes DC from a string. An **MPPT** (maximum power point tracker) keeps adjusting the string voltage to get the most power as light and temperature change. Two MPPTs means two strings can be tracked separately, which matters here because the rear and front arrays have different sizes, shading and voltage. |
| **BAT** | Charges and discharges the battery. It talks to the battery's own management system (BMS) through a data cable, so the inverter knows the battery's state and limits. |
| **GRID** | Connects to EVN through TĐ-T1. Power can come in (to run loads or charge the battery). With zero export set, it is not allowed to go out. |
| **LOAD / BACKUP** | Feeds TĐ-T1's busbar: the whole house except the hob and oven. With the grid present, it passes grid and solar through; during an outage, it keeps running from the battery and panels. |

## The CT smart meter: offsetting the whole house

The hob and the oven are not on the LOAD port. To cut the bill on them too, and to keep export at zero, the inverter needs to know what the whole house is drawing. A **CT (current transformer)** clamped around TĐ-T1's incoming main measures it. The smart meter sends that reading to the inverter, which then pushes just enough power out of its GRID port to make the import from EVN close to zero.

**Zero export:** the same reading lets the inverter make sure no power flows *out* to EVN. Exporting without EVN's approval is not allowed, and you are not paid for it anyway. When the battery is full and the house uses little, the inverter simply turns the panels down ("curtailment"). You will see this on sunny afternoons: PV output flattens even though the sky is clear. That is normal, not a fault.

A CT clamped the wrong way round makes the inverter think the house is exporting when it is importing. Symptom: the battery drains or charges at the wrong times, or the app shows nonsense. It is a common installation error; lesson 08 covers it.

## Operating modes

Brands use different names; the ideas are the same.

| Mode | What it does | When to use it |
|---|---|---|
| **Self-use / self-consumption** | Sun → house first, surplus → battery, battery → house in the evening and night, grid only when both run short. | The normal everyday mode for this house. |
| **Backup / battery priority** | Keeps the battery full and only uses it in an outage. | Before a typhoon or a planned EVN cut. |
| **Time-of-use (TOU)** | Lets you set hours to charge from the grid and hours to discharge. | Only pays on a time-of-use tariff (lesson 04). |
| **Off-grid** | Runs without the grid. | Not used here. |

## During a power cut

When EVN fails, the inverter disconnects its GRID port within a fraction of a second (required by law: it must never feed power back into EVN's lines while linemen may be working on them, called *anti-islanding*). Its LOAD port then keeps the house running from the battery and the panels.

- **Transfer time:** many hybrids switch in about 10–20 ms, short enough that lights don't flicker much and most computers and wifi routers keep running. Some switch with no gap at all. Check the datasheet ("switch time" / "UPS mode").
- The hob and the oven, which are **not** on the LOAD port, go dark until EVN returns.
- The panels still charge the battery during the day, so a sunny outage can go on for days.

## When the load is too big

Every inverter has a limit on its backup output, with a short surge allowance for motors starting. For example, the GoodWe GW6000-ES-C10 in the first quote gives 6.6 kVA (30 A) during an outage, 12 kVA for 10 seconds, and 40 A with the grid up. Model TBC.

- **With the grid present:** house loads above what the inverter can supply are made up from the grid through the inverter, up to its pass-through limit. Nothing goes off.
- **During an outage:** if the house asks for more than the inverter's backup rating, or more than the battery can give, the inverter shuts its backup output off to protect itself (alarm "overload"), waits, and tries again. If you keep adding load, it will keep tripping.

That is why the hob (P6) and the oven (P5) stay grid-only: one induction hob alone can draw 3–4 kW. Everything else is backed up, so during an outage the whole house shares the backup output. The house rule is at most two ACs at once during an outage. Two ACs and the fridge draw about 2–3 kW; add a water heater, a kettle or a hair dryer and the inverter can trip.

> **In this house** — the inverter (`hybrid_inverter`) hangs on the B wall of the front terrace, next to the battery, with a lockable IP65 breaker box above it (`breaker_box_ip65`) that holds its isolators and surge arresters. Its feeder runs 16.3 m down the front facade to TĐ-T1 (`cable_ac_TD_T1_to_inverter`). Turn on the "Battery" and "Cables" layers in the viewer.

## What to look for when choosing one (with the installer)

- Two MPPTs, each accepting ≥ 16 A input current, and a maximum PV input voltage of at least 500 V (lesson 02). A lowest MPPT voltage well below 150 V keeps the future front string possible.
- Rated for a 51.2 V LFP battery, and on the battery maker's compatibility list (so their BMS can talk).
- Backup output of at least 5–6 kW, at least 40 A of backup output with the grid up because the whole house runs through the inverter, and a short switch time.
- Outdoor enclosure IP54/IP55 or better, coastal-grade finish (the terrace is sheltered but open to driven rain and salt air).
- Supports zero export with a CT / smart meter.
- A local service partner in Đà Nẵng and a Vietnamese app or support line. A good inverter with no local support is a bad choice.

## Self-check

1. What does the CT on TĐ-T1 let the inverter do?
2. It's a clear 2 pm, the battery is at 100 %, and PV output is far below what you'd expect. Fault?
3. During an outage you run a kettle, an iron and a hair dryer together while the bedroom ACs are running, and the whole house goes off for a minute. What happened?
4. Why must the inverter disconnect from EVN during a power cut?

<details><summary>Answers</summary>

1. Measure the whole house's grid import so it can offset the hob and oven too, and enforce zero export.
2. Probably not. With zero export and a full battery, the inverter curtails the panels to match the house's use.
3. The backup output was overloaded (or the battery hit its current limit), so the inverter shut off the output and restarted.
4. To avoid sending power into EVN's lines, which could electrocute line workers (anti-islanding).
</details>
