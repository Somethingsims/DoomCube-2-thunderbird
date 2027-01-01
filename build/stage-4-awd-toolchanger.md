# Stage 4: Monolith AWD and toolchanger

> **The toolchanger isn't chosen** (reopened 2026-12-21, decisions.md). Phase B says what any changer has to meet. Don't buy shuttles, docks, XY joints or extra toolhead boards until it is. The earlier StealthChanger plan is kept in `reference/documentation/stealthchanger-plan.md`.

## What this stage does

The machine arrives here as a tuned single-tool printer on the 2WD Monolith gantry. Two phases, in order:

1. **Phase A, motion:** convert the gantry to 4-motor AWD on 48 V, then tune again.
2. **Phase B, toolchanger:** choose a system, install it, add tools and calibrate their offsets.

## Status

[x] Not started  [ ] In progress  [ ] Complete

## Prerequisite

Stage 3 complete and signed off in `plan/feedback.md`: fully tuned, printing reliably in the target materials.

## Read first

- `plan/brief.md`: constraints
- `plan/decisions.md`: 48 V power and toolchanger rows
- `build/frame-spec-vorlong.md`: frame dimensions and docking clearance
- `config/printer.cfg`: the working config from Stage 3
- `plan/umbilical-plan.md` and `plan/top-section-plan.md`: what's above the gantry

## What a toolchanger has to meet

| Requirement | Why |
| --- | --- |
| Full 350 x 350 x 350 mm print volume | Project constraint |
| Docks within the 100 mm that Vorlong adds at the front | The frame is already sized for it |
| Works with the Monolith belt path, 9 mm belts and an MGN12H X rail | The gantry is staying |
| Carries the Stealthburner, or the cost of changing toolheads is accepted | T0 is a Stealthburner with a Rapido 2 Plus UHF |
| Chamber of 60 to 65 °C and a nozzle up to 350 °C | Nylon and PA-CF (`reference/documentation/chamber-temperatures.md`) |
| USB toolhead boards | The Leviathan CAN port stays reserved |
| One umbilical per tool, to a fixed exit at the top rear | The top is kept free for this |
| Stable on Voron 2.4 with Klipper, with other people running it | We want a working printer |

Checked so far: Bondtech INDX (2026-12-21) is limited to 60 °C ambient and a 300 °C nozzle, and its adapter is listed for 6 mm belts, so it misses three of these.

To decide with the system: number of tools, toolhead boards and USB hub, how each tool gets its Z 0, and how XY offsets are measured.

## Electronics added here

- **48 V rail:** LRS-100-48, motor power only. Logic stays on the kit's 24 V LRS-200-24, with a common ground.
- **Leviathan Expansion Board:** 2x TMC5160. The Leviathan has 7 stepper outputs and AWD needs 8.
- **Toolhead boards:** USB, through a hub. T0 keeps its Nitehawk SB.

## Phase A: AWD

> The DoomCube-2 verticals are one of the layouts the Monolith manual lists for AWD **Full Travel (FT)** mode (p.6-8), so NP mode and moving the Z belts may not be needed. Confirm it before printing AWD parts.

1. Choose the XY joints. The dderg joints were picked for the StealthChanger shuttle, so check whether the joints in the LDO kit work for AWD with the chosen changer.
2. Confirm the motor part number with LDO. The notes list both `LDO-42STH48-2504AH` (S45R, long shaft) and `LDO-42STH48-2804`, and neither has been checked.
3. Install the AWD front and rear motor mounts, the 4 motors and the 9 mm belts on the AWD path.
4. Wire the 48 V rail and the expansion board. Check the common ground.
5. Update `config/printer.cfg` for the TMC5160 drivers: sense resistor, current and 48 V. Confirm all 4 A/B motors respond and QGL completes.
6. Run input shaper again and check print quality before adding tools.

## Phase B: toolchanger

1. Choose the system against the table above and record it in `plan/decisions.md`.
2. Model the docks, the tools and their umbilicals in Thunderbird. Check clearance to the door, the skirts and the top before buying.
3. Settle what's needed above the gantry: the riser or the tophat.
4. Print and install the docks. Move T0 over first and get it printing again before adding a second tool.
5. Add the remaining tools one at a time: umbilical, board, config and offsets.
6. Run a multi-tool test print.

## Output

- Update: `config/printer.cfg`
- Create: `build/toolchanger-notes.md` with dock tuning, offsets and build notes
- Done when: every tool docks and undocks reliably, offsets are calibrated and print quality holds across tools

## Do not

- Do not start before Stage 3 is signed off
- Do not reduce print volume below 350 mm in X, Y or Z
- Do not buy toolhead boards before the USB hub for them is confirmed available
