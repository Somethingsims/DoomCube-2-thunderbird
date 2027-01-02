# Project Context: Project Thunderbird

A Voron 2.4 R2 350 for personal use: Vorlong + DoomCube-2 frame, LDO Monolith CNC gantry, Stealthburner. What the finished printer has to do is in `plan/brief.md`.

## Current status

Stage 1, printing frame parts. The frame isn't assembled.
Last updated: 2027-01-01 (folders reorganized, docs brought in line; no build progress since 2026-12-31)

| | |
| --- | --- |
| **Printed** | Folders 01, 02 and 03, corner blocks, base accents, caps, build tools and all Z drive parts, including the 4 redesigned mains |
| **Ready to print** | `print/` folders 04 to 07, then 08 once the leaf test piece is good. STEP files in print position; the user slices |
| **On hold** | Everything for the top: flanges, door frame, top leaf skirts |
| **To order** | 580 mm uprights and the front door extrusions (Misumi), panels (SendCutSend), foam, Beacon, nozzle |

## Start here next session

1. **Top door: get the user's OK.** The frame joints are redesigned as flush half-laps with sunken screws (2027-01-01, `plan/top-section-plan.md`). Nothing from the top gets exported or printed before the user approves the new top. Two open questions for the user: should the door sheets keep the 7 joint notches or be plain rectangles (the joints would then stand a few mm above the frame), and should the door get a stop at about 100 to 110° (it now folds back to just over 150°)? **Don't cut the two top door sheets yet,** and don't use `panels/top-panel.dxf`, which is the old top panel. The user said "not yet" to a new cut file (2027-01-01).
2. **Filament and wire route.** The black riser lifts the top skirts 34 mm and carries the door inside them, hinge tops level with the skirt tops. The filament enters at the exact center of the back and the Beacon wire runs inside the toolhead (modeled 2027-01-01; waiting for the user's OK). The model's gantry is at mid height (Z 146). Next: the filament elbow and cable exit on top of the toolhead, the two Z chain brackets, and a guard at the front right idler. The user will measure the Nitehawk and Beacon cables; Beacon has to be about 3 mm or less: `plan/umbilical-plan.md`.
3. **Then export the top parts as STEP:** 9 panel flanges, 3 front strips, 8 riser pieces, 7 door frame pieces and 12 top leaf mains, each on its best side. Add them to the checklist, and replace `panels/top-panel.dxf` with the two 474 x 569 mm sheets, with 7 notches each.
4. **Then publish a new model release on GitHub.** The joints it was waiting for are redesigned; ask before publishing.

## Waiting on the user

- **Misumi order:** check the access hole positions, faces and size on the four 2020 uprights, and the wrench hole position on the two door uprights, against Misumi's drawings. Part numbers are in `build/frame-spec.md`.
- **A/B motor shafts:** the Monolith mounts need shafts of at least 37 mm. The LDO kit's A/B motors are listed at 22 mm. The user will check what they have when the build starts (`plan/questions.md`).
- **Day-to-day materials:** choose from `reference/documentation/chamber-temperatures.md`. It sets the Stage 3 tuning order.
- **Skirt screws at the top:** the parts under each screw are about 10 mm thick now. Check the screw length.
- **Panel order:** back, sides and door are ready to cut; the user confirms the final order. Top, deck and bottom cover are on hold.

## Current plan

- **Print everything in black ABS,** accents included. Colours come at a rebuild after testing (decisions.md 2026-12-21).
- **First build is a single toolhead:** Stealthburner, Rapido 2 Plus UHF PT1000, G2E, Beacon, Nitehawk SB, on the Monolith gantry in 2WD with the Carbonara X beam.
- **AWD on 48 V and a toolchanger are Stage 4.** The changer isn't chosen, so buy nothing for it.
- **Chamber heater and filter:** probably one unit of our own design (user, 2027-01-01). Chamber temperature: 65 °C (user). Power, voltage, position and the over-temperature cutout are open. The Nevermore Micro V6 in the model is a stand-in, and the kit's V5 Duo isn't planned.
- **Nitehawk-36:** spare. Possible uses are in `reference/components/nitehawk-36-uses.md`.

## Next on the build

- **Uprights:** paint the 4 rounded 580 mm ones black when they arrive, since they only come clear anodized. A 2020 nests inside each and joins it through the drilled access holes. The 530 mm uprights on hand aren't used.
- **Corners:** dry-fit the 8 corner blocks with the base accents and caps once the workspace is set up. Check one assembled corner against the milled Monolith Z joint.
- **Z drives:** they go at the bottom of the frame, upside down, with the DoomCube idlers at the top. Use the redesigned mains (`print/01-frame-and-gantry/`), not the 4 DoomCube mains printed earlier. The BZI and BFI metal idlers are spares.
- **Bed rails:** 570 mm, mounted as in `Heated Bed/Bed Rail Mounts` in the model. Each rail end takes an OpenBuilds 90° corner bracket, an M5x16 BHCS into the tapped end, and an M5x10 BHCS with a 1 mm shim into a drop-in T-nut.
- **Panels:** `panels/README.md` has the cut list and the foam cutting plan. The kit's clear side panels are too short for the door.
- **Deck cable hole:** about 16 mm at x 98, y 210, for the gantry motor and endstop wires. Not cut in the model; settle it before the deck is cut (`plan/umbilical-plan.md`).
- **Electronics bay:** everything hangs under the bottom deck on the kit's 2 DIN rails, on the printed 23 mm deck spacers, closed by a cover on 6 posts. Layout: `design/electronics-bay/electronics-bay-layout.svg`. Measure the DIN rails before mounting (modeled at 310 mm). Settle the earth connection for the deck sheet and the bottom cover before wiring. Hold the cover sheet if the air slits will be cut into it.
- **Before Stage 2:** test print the X carriage (`print/toolhead/x-carriage/`). Don't print the Beacon spacer until the nozzle height is measured. Hold off on a CNC shuttle.

Progress is tracked in `print/stage-1-print-checklist.xlsx`.

## Not in the model yet

Door screws, inserts and the two M3x50 hinge pins; top skirt screws; the five holes in each corner upright; bay air slits, rear fans and earth points; chamber heater and filter; riser joint screws and inserts; tophat.

## Stages

| Stage | What | Notes |
| --- | --- | --- |
| 1 | Frame and 2WD Monolith gantry | `build/stage-1-frame-gantry.md` |
| 2 | Toolhead T0 | `build/stage-2-toolhead.md` |
| 3 | Klipper setup and tuning | `build/stage-3-firmware.md` |
| 4 | AWD on 48 V, then a toolchanger | `build/stage-4-awd-toolchanger.md` |

## How to resume

Read this file, then `plan/decisions.md`, `plan/questions.md` and `plan/feedback.md`, then the notes for the current stage.
