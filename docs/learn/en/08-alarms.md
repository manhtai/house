# 08 · Alarms and faults

[← 07 Maintenance](07-maintenance.md) · [Course index](../README.md) · Next: [09 Glossary →](09-glossary.md) · [Tiếng Việt](../vi/08-canh-bao-loi.md)

Every brand has its own code numbers, but the faults behind them are the same few. When the app or the screen shows an alarm, find its family below. The brand's own code table goes in the last section once the inverter is chosen.

## First, three questions

```mermaid
flowchart TD
  A["Alarm shows"] --> S{"Smoke, burning smell,<br/>heat, sparks, swelling<br/>battery?"}
  S -->|"yes"| E["Leave the terrace, close the door.<br/>Switch off the inverter breaker in TĐ-T1 if safe.<br/>Call 114 and the installer."]
  S -->|"no"| R{"Does it clear by itself<br/>within an hour?"}
  R -->|"yes, once"| L["Note it in the logbook.<br/>Nothing else to do."]
  R -->|"no, or it keeps coming back"| C["Note the code, time, weather.<br/>Screenshot the app.<br/>Call the installer."]
```

Many alarms are **self-clearing**: the inverter detects a condition, stops, waits, and restarts when it is gone. One alarm on a stormy day means little; the same alarm every day means something is wrong.

## Alarm families

| Family (typical names) | What it means | Safe to wait? | What to tell the installer |
|---|---|---|---|
| **Grid lost / no grid / grid abnormal** | EVN power is off, or its voltage or frequency is out of limits | Yes. Essentials run on the battery. It reconnects by itself, usually after a delay of 1–5 minutes. | Only if EVN is on but the inverter won't reconnect: then the GRID breaker or feeder may be off. |
| **Grid over-voltage / under-voltage** (often in the evening) | The street voltage is too high or low; the inverter disconnects to obey grid rules | Yes, if occasional | If daily: ask them to log the voltage; it may be EVN's problem, not yours. Don't widen the limits yourself. |
| **ISO fault / insulation fault / low Riso** | Leakage from the PV cables to earth: damaged insulation, water in a connector, a cracked panel | PV stops; battery and grid still work. Not urgent for safety, but don't ignore it. | "ISO fault, usually after rain / in the morning." That pattern points to water in a connector. |
| **Ground fault / GFCI / residual current** | Current leaking to earth on the PV or AC side while running | Same as ISO, but more urgent if it trips repeatedly | Time and weather; whether it trips as soon as the sun rises |
| **Arc fault (AFCI)** | The inverter heard the crackle of an arc: a loose or burnt DC connection | **No.** Leave it off, don't reset it again and again | Urgent visit; a thermal scan of all DC connections |
| **Over-temperature / derating** | Inverter or battery too hot; output reduced | Yes on a hot afternoon. If often: check vents, sun on the unit | How often, and the time of day |
| **BMS communication lost / battery comm error** | Inverter cannot talk to the battery; it stops using it | Battery offline, house runs on PV and grid | Did anything change: a firmware update, someone working near the cable? |
| **Battery over/under voltage, cell imbalance, BMS protection** | The BMS stopped charge or discharge to protect a cell | Let it recover. If it keeps happening: call | SOC at the time; SOH and cell spread from the app |
| **Overload / backup overload** | The essentials asked for more than the backup output can give | Yes, after reducing the load | Which loads were on. If no big load was on: an appliance may be faulty. |
| **PV over-voltage / PV input over-current** | String voltage or current is above the inverter's limit | No if it repeats | Usually a design mistake (string too long, or wrong inverter for the panels' current) |
| **CT / meter fault, or strange grid readings** | The smart meter is disconnected or the CT is reversed | Yes, but savings stop or zero export may fail | "Grid shows export when the house is buying": a reversed CT |
| **SPD tripped** (red window, or an alarm if wired in) | The surge protector absorbed a surge | Yes, but you have no protection now | Replace the SPD cartridge |
| **Fan fault** | Cooling fan stuck or blocked | Not for long in summer | Clean or replace the fan |
| **Inverter offline in the app** (no alarm) | Wifi or the data dongle has dropped; the inverter itself usually still runs | Yes | Check the router first, then the dongle |

## Typhoon season: before and after

**Before (when a typhoon is forecast):**
1. Set the reserve SOC to 100 % (or switch to backup mode) a day before, so the battery is full when EVN cuts the power.
2. Charge phones and lamps anyway.
3. Clear loose objects off both terraces. Check that the front terrace's open street side won't drive rain onto the inverter and battery.
4. You do not need to switch the system off. Inverters ride through storms; they disconnect from the grid by themselves if EVN fails.

**After:** follow "After every typhoon" in [lesson 07](07-maintenance.md). If you shut down, restart in the order of [lesson 00](00-safety.md). Then set the reserve back to 20–30 %.

## Brand-specific codes (fill in once chosen)

| Code | Brand's name | Family above | Notes |
|---|---|---|---|
| TBC | | | |

## Self-check

1. "ISO fault" appears every morning after rain, and goes away by 10 am. What is the likely cause?
2. You see "arc fault". Should you reset it?
3. The app says "offline" but the lights work and the battery level changed overnight. What's wrong?

<details><summary>Answers</summary>

1. Water in a DC connector or cable, drying out as the day warms. It needs a visit.
2. No. Leave it off and call the installer: it points to a loose or burning DC connection.
3. Only the monitoring link (wifi or dongle) is down; the system itself is running.
</details>
