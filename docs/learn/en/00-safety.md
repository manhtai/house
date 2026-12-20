# 00 · Safety first

[Course index](../README.md) · Next: [01 Electricity basics →](01-electricity-basics.md) · [Tiếng Việt](../vi/00-an-toan.md)

You will not do the hands-on work yourself, but you will be the person who decides when the system is switched off, who is allowed to open it, and whether a job was done safely. This lesson comes first because a solar + battery system is different from ordinary house wiring in one important way: **switching off one breaker does not make it safe.**

## Three things that stay live

```mermaid
flowchart LR
  SUN["☀️ Daylight"] -->|"DC, up to ~340 V"| PV["Panels + DC cable"]
  PV --> INV["Hybrid inverter"]
  BAT["16 kWh battery<br/>51.2 V DC"] <-->|"up to ~120 A"| INV
  GRID["EVN grid"] --> INV
  INV -->|"230 V AC, even in a blackout"| ESS["TĐ-T1: the whole house<br/>except the hob and oven"]
```

1. **The panels make DC whenever light falls on them.** There is no off switch on a panel. Even on a cloudy day, the 8 rear panels in series give roughly 300–340 V DC on the cable to the inverter. Turning off the inverter or the DC isolator only stops the current; the cable between the panels and the isolator is still live in daylight.
2. **The battery is always charged.** 51.2 V sounds low, but the battery can push over 100 A into a short circuit, enough to weld a spanner and start a fire. Its own breaker isolates it from the inverter, but the terminals on the battery itself are always live.
3. **The backup output stays on during a power cut.** That is its whole purpose. If EVN cuts the power, or you switch off TĐ-T1's main breaker, every circuit in the house except the hob and oven is **still live**, now fed from the battery. An electrician working on those circuits must isolate the inverter too, not just the EVN supply.

DC is also harder to switch off than AC: AC passes through zero volts 100 times a second, so an arc dies out by itself; DC does not, so a DC arc can keep burning. That is why DC isolators and DC fuses are special parts, and why you never unplug a PV connector under load.

## Where the switches are in this house

> **In this house** — open the [3D viewer](https://manhtai.github.io/house/), keep "Battery" and "Cables" on, and click the objects named here.

| Switch | Where | Model object |
|---|---|---|
| Inverter AC isolator and PV DC isolator(s) | Front terrace, B wall, in the locked IP65 box above the inverter (about 1.8 m above the terrace floor; keep its key with the shutdown card) | `breaker_box_ip65` |
| Inverter on/off | On the inverter (button, or in the app) | `hybrid_inverter` |
| Battery breaker / power switch | On the battery pack, front panel | `battery_LFP_16kWh` |
| Breaker feeding the inverter's GRID port | In the main switchboard TĐ-T1, living room, A wall, by the front door | `main_switchboard_TD_T1` |
| Bypass / changeover switch | Next to TĐ-T1, above the small grid-only box for the hob and oven | `bypass_changeover_switch`, `grid_only_box` |
| EVN main | TĐ-T1 main MCB-2P 50 A (EVN's own meter and breaker are on the pole, ~6 m up; not yours) | — |

Ask the installer to **label every switch** in English and Vietnamese with its function and its place in the shutdown order, and to put a printed copy of the owner card (see the [index](../README.md)) next to TĐ-T1 and next to the inverter.

## Safe shutdown order

The rule: **stop the current on the AC side first, then the battery, then open the DC from the panels last.** That way no switch is opened while large current flows through it.

1. **House to grid, then AC off:** move the bypass switch 1 → 0 → 2 so the house runs straight from EVN (see [lesson 05](05-house-wiring.md)); if you skip this, everything except the hob and oven goes dark. Then switch off the inverter's AC isolator on the terrace, and the inverter's breaker in TĐ-T1.
2. **Inverter off:** press the inverter's off button or use the app's shutdown command.
3. **Battery off:** switch off the battery's breaker / power switch.
4. **PV DC off:** turn the DC isolator(s) to OFF (one for the rear string, later a second for the front string).
5. **Wait 5–10 minutes** before anyone opens the inverter: its capacitors stay charged. The exact time is printed on the inverter label (TBC once the model is chosen).

Remember: after step 4, the cables from the panels **up to** the DC isolator are still live in daylight.

## Safe start-up order

The reverse, unless the inverter manual says otherwise (it wins):

1. Battery breaker / power switch on, wait for the battery to finish its self-test.
2. PV DC isolator(s) on.
3. Inverter on.
4. AC isolator on, then the inverter's breaker in TĐ-T1.
5. Move the bypass switch back to "inverter" (2 → 0 → 1) only after the inverter shows normal operation.

## What you never do, and never let anyone do

- Open the inverter, the battery, or the isolator boxes yourself. They contain DC and stored energy even when "off".
- Pull a PV connector (the MC4 plugs) or a battery cable while current flows.
- Hose down the inverter, the battery or the isolators. Clean them dry.
- Put anything on top of the battery or in front of the inverter's air vents.
- Let anyone drill into the B wall or the floor near the inverter without the ME drawing: a rainwater downpipe runs inside the B wall at x ≈ 13.6, and a rain drain runs under the terrace floor along the B wall and drops at x ≈ 15.03.
- Fight a battery fire with water from close up. Leave the terrace, close the door, call 114 and tell them it is a lithium battery. LFP is the safest lithium chemistry, but it can still burn.

## Questions for any electrician who works on it

- "Which switches did you open, and is it isolated from both EVN **and** the battery?"
- "Did you test for dead with a meter before touching it?"
- "Are the DC cables between the panels and the isolator still live? How are you protecting against that?"

## Self-check

1. You switch off TĐ-T1's main breaker. Is the fridge circuit dead?
2. Why do you switch off the AC side before the DC isolator?
3. It is noon and the DC isolator is OFF. Is the cable on the roof live?
4. Where is the inverter's AC isolator?

<details><summary>Answers</summary>

1. No. The fridge (P4) is on TĐ-T1's busbar, which the inverter keeps powered from the battery.
2. So the DC isolator is opened with little or no current flowing, which avoids a DC arc.
3. Yes. The panels make voltage whenever there is light; the isolator only cuts the circuit at the inverter end.
4. On the B wall of the front terrace, in the locked IP65 box above the inverter (`breaker_box_ip65`).
</details>
