# Project Context: Project Thunderbird

## Purpose

Build a Voron 2.4 R2 350mm 3D printer for personal use, with organized tracking of sub-projects and customizations across the full build lifecycle.

## Success criteria

A finished, working Voron 2.4 R2 350mm printer with the selected upgrade stack installed and validated. The project structure supports ongoing mods, tuning, upgrades, and troubleshooting indefinitely.

## Current status

Printing frame parts; frame not assembled yet
Last updated: 2026-12-31 (top section modeled, front door 578 mm, STEP files for printing)

## Start here next session (written 2026-12-31)

Thunderbird is saved in the Fusion cloud as v68 (2026-12-31) with everything below included. Check that version is open before changing the model.

Do these in order:

1. **Top door frame joints.** Replace the 7 screw tabs that stand up from the frame. The user doesn't like them. Claude's suggestion, not approved: overlapping joints screwed from above, so nothing sticks up. The pieces are in `Panels and Door/Top Door` in Thunderbird. Nothing from the top gets exported or printed before this is done.
2. **Umbilical.** With the top door closed it touches the door from about Z 165 when the toolhead is at the back. First idea: a sideways exit at the toolhead with a flatter loop. The test shapes are in the hidden group `CHECK umbilical at Z 350 (delete later)`.
3. **Then export the top parts as STEP:** 3 front flanges, 9 panel flanges, 9 tray strips, 7 door frame pieces and 12 top leaf mains. Lay each on its best side, and add them to the checklist. Also replace `top-panel.dxf` with the two 474 x 574 mm sheets.

Waiting on the user:

- **Misumi order:** check the access hole positions and faces of the four corner uprights and the wrench hole position of the two door uprights against Misumi's drawings. The parts are in `03-workspace/stage-01-frame-gantry-build/input/frame-spec.md`.
- **Filter:** not chosen. The model has a Nevermore Micro V6 as a stand-in, which is also the recommendation in `01-reference/documentation/nevermore-options.md`; the kit has the parts for a V5 Duo.
- **Skirt screws at the top:** the parts under each screw are about 10 mm thick now. Check the screw length.
- **Ready to print now:** `print-staging` folders 04 to 07. The user slices.

Not in the model yet: door screws, inserts and the two M3x50 hinge pins; top skirt screws; the five holes in each corner upright; bay air slits, fans and earth points; chamber heater; filament path; tophat.

Current plan:
- Print everything in black ABS, accent parts included. Accent and other colours are reprinted at a rebuild after functional testing. ASA-CF is dropped for now (decisions.md 2026-12-21)
- First build is a single-toolhead printer. The toolchanger system is reopened, so buy nothing changer-specific yet (decisions.md 2026-12-21)
- Build the Vorlong + DoomCube frame directly on the LDO Monolith CNC gantry (CNC-milled plates) in 2WD, with the Carbonara CF X-Beam. The stock LDO gantry step is skipped (decisions.md 2026-09-11, 2026-09-26)
- Keep AWD drivetrain (48V, Leviathan Expansion Board, dderg XY joints) in Stage 4
- Use Stealthburner for T0 with Rapido 2 Plus UHF PT1000, G2E, Beacon, and Nitehawk SB

Next actions:
- **The frame uses 580 mm uprights for the full 350 mm of Z (decisions.md 2026-12-30).** To order from Misumi: 4x `HFSR5-404020-580` (rounded) and 4x 2020, 580 mm, **with the access holes drilled by Misumi** (user, 2026-12-31). The 2020 was configured as `HFSB5-2020-580-AP10-BP100-CP290-DP480-EP570`. Before ordering, check the hole positions, faces and size against Misumi's drawing. The 530 mm uprights on hand aren't used, so don't paint or drill them. Thunderbird, the back, side and door DXFs, the STEP files in `print-staging` and the checklist all match the 580 mm frame. The front door needs its own four extrusions too (`frame-spec.md`)
- **Next up: the top section** (user, 2026-12-31). The tray and top door are modeled and fine with the user for now (`02-planning/top-section-plan.md`). Before exporting or printing the top parts: redesign the 7 screw tabs on the door frame. Still open: the umbilical route and the tophat
- Panels: back (1 sheet) and sides (1 each) in 3 mm ACM and the door (2) in 3 mm clear polycarbonate are ready to cut (`01-reference/mods/doomcube-2/DXFs-350/`). Top, deck and bottom cover are on hold. The kit's clear side panels (503 mm) are too short for the 525.8 mm door. The bottom deck is 1 ACM sheet too, in the upper slot. The electronics hang under it at the original height on the printed 23 mm deck spacers, used as they are. Insulation for all four: 2 sheets of McMaster `6564T13` (1/4" polyimide foam), not ordered; cutting plan in the cut list. Earth the bottom deck sheet and the bottom cover
- Paint the 4 new rounded 580 mm uprights black when they arrive (this profile only comes clear anodized)
- Each new 2020 upright nests inside a rounded one and joins it through the drilled access holes (decisions.md 2026-12-28 and 2026-12-31)
- Dry-fit the 8 ABS corner blocks with the base accents and lower caps (all corner parts printed, upper caps too). Waiting on the workspace being set up
- Z drives: all printed (DoomCube mains and retainers, stock R2 motor mounts and tensioners). They go at the **bottom** of the frame, upside down, and the DoomCube Z idlers (printed) go at the top (2026-12-30). The redesigned mains `z_drive_main_a/b_bottom_x2.stl` (`print-staging/01-frame-and-gantry/`), which clear the foot, are printed (2026-12-31); the 4 printed DoomCube mains are not used; the BZI and BFI metal idlers aren't used (decisions.md 2026-12-23). Check one assembled corner against the milled Monolith Z joint
- Before Stage 2: test print the X carriage adapted for the Monolith belt clamp (`03-workspace/stage-02-toolhead-t0/output/x-carriage/`, made 2026-12-29). Don't print the Beacon spacer until the nozzle height is measured on the assembled toolhead. Hold off on a CNC shuttle
- Before cutting panels: settle the top section and tophat plan (`02-planning/top-section-plan.md`; the old top deck parts are retired, and the new top parts aren't exported yet) and the size of the rear cable hole in the bottom deck (`02-planning/umbilical-plan.md`)
- Chamber heater: the user wants one in the chamber (2026-12-30). Nothing chosen: power, voltage, position and over-temperature cutout are open
- Still to model for the bay: front air slits in the bottom cover and skirts, rear fans behind the leaf skirts (decisions.md 2026-12-29), earth points
- Parts still to print are STEP files in `03-workspace/stage-01-frame-gantry-build/output/print-staging/` (04 to 08), already lying in print position. No sliced projects are kept; the user slices (2026-12-31)
- Jobs 01, 02 and 03 are printed, including the 4 redesigned Z drive mains. Next is the panel frame (05, bottom flanges only; 06; 07), one leaf main as a test and the leaf skirts. Master list: `03-workspace/stage-01-frame-gantry-build/output/print-staging/README.md`; retired parts in `output/retired/`
- Open before the build needs them: the filter under the bed (Nevermore Micro V6 or the kit's V5 Duo, not chosen; the V5 Duo fits the 130 mm bed extrusion gap; pick a fan and carbon; `01-reference/documentation/nevermore-options.md`), umbilical parts and the A/B motor and endstop route on the gantry (umbilical chosen 2026-12-23), custom electronics bay (the top stays free for toolchanger umbilicals and a tophat that extends upward)
- Electronics bay: everything goes underneath, closed by a bottom cover (2026-12-24). Layout: (`03-workspace/stage-01-frame-gantry-build/output/electronics-bay/electronics-bay-layout.svg`). Everything hangs under the bottom deck on the kit's 2 DIN rails, bolted through the deck into the bed rails. The cover (507 x 607 mm, `bottom-cover.dxf`) and its 6 printed posts are modeled in `Panels and Door/Bottom Cover`. The components, deck spacers, WAGO DIN mount, power inlet panel and wire ducts are modeled too, in the same arrangement as LDO's Rev D wiring guide. Before mounting: measure the kit's DIN rails (modeled at 310 mm). Before wiring: settle the bottom cover's earth connection. Airflow (fans, slots in the skirts or cover) comes later
- Thunderbird model (1.0 until the printer is built): has the DoomCube Z idlers, Monolith endstops, Z belt covers, 570 mm bed rails and bed rail mounts. Added 2026-12-24: 4 Z belts, both A/B belts at Vorlong length, Z idler hardware, MGN12H X carriage block and the Monolith CNC belt clamp. Electronics bay added. Added 2026-12-29: T0 toolhead with Beacon and adapted X carriage (UHF printhead and nozzle length), and a Nevermore Micro V6 as a candidate filter. Still missing: umbilicals and filament path (planned), air slits and fans
- Thunderbird bed rails set to 570 mm on 2026-12-23 (y -335 to 235, between the front and rear extrusions like DoomCube's own CAD). Their mounting hardware is added as `Heated Bed/Bed Rail Mounts`, copied from the stock Voron 2.4r2 Fusion assembly. Per rail end: an OpenBuilds 90° corner bracket, an M5x16 BHCS into the rail's tapped end, and an M5x10 BHCS with a 1 mm M5 shim into an M5 drop-in T-nut in the bottom front or rear extrusion. Remove the 600 mm known issue from `README.md` when a new model release is published. Skirt, panel rail and door exports are staged (2026-11-10)
- SendCutSend panel order: not placed. Back, sides (ACM) and door (clear polycarbonate) are ready to cut; the user confirms the final order. Top, deck and bottom cover are on hold. `bottom-cover.dxf` is in the cut list; hold that one sheet if the air slots should be cut into it
- Track print progress in `stage-1-print-checklist.xlsx`
- Skirts in `Project Thunderbird` (2026-10-18): Leaf set (serrated cannabis lattice, purple panels) and Blank set, both resized for Vorlong (246 mm side centers); Bruag, Slotted and Hexagon sets removed; red printed parts now purple. STLs exported and staged 2026-11-10. Next: test print one leaf piece. Status and how to continue: `03-workspace/stage-01-frame-gantry-build/output/cannabis-skirt/README.md`

## Stage overview

- Stage 1 - Frame + Gantry Build: Assemble Vorlong frame + DoomCube-2 vertical extrusions + Monolith CNC gantry (2WD, 9mm belts) + 500mm MGN9H Y rails
- Stage 2 - Toolhead T0 Install: Install Stealthburner + Rapido 2 Plus UHF PT1000 + G2E + Beacon + Nitehawk SB on the running machine
- Stage 3 - Firmware & Tuning: Configure Klipper for the single-tool 2WD Monolith machine, run calibration, and back up config
- Stage 4 - Monolith AWD + toolchanger: Convert the installed Monolith gantry from 2WD to 4-motor 48V AWD, then add a toolchanger. System reopened 2026-12-21; the stage folder still describes StealthChanger

## How to resume this project

1. Read this CONTEXT.md
2. Read /02-planning/decisions.md and /00-brief/questions.md
3. Check /04-review/feedback.md for any notes from last session
4. Navigate to the current stage folder and read its CONTEXT.md
