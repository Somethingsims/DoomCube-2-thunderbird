# Project Context: Project Thunderbird

## Purpose

Build a Voron 2.4 R2 350mm 3D printer for personal use, with organized tracking of sub-projects and customizations across the full build lifecycle.

## Success criteria

A finished, working Voron 2.4 R2 350mm printer with the selected upgrade stack installed and validated. The project structure supports ongoing mods, tuning, upgrades, and troubleshooting indefinitely.

## Current status

Printing frame parts; frame not assembled yet
Last updated: 2026-12-28 (frame and gantry hardware all on hand; print projects ready, not printed yet)

Current plan:
- Print everything in black ABS, accent parts included. Accent and other colours are reprinted at a rebuild after functional testing. ASA-CF is dropped for now (decisions.md 2026-12-21)
- First build is a single-toolhead printer. The toolchanger system is reopened, so buy nothing changer-specific yet (decisions.md 2026-12-21)
- Build the Vorlong + DoomCube frame directly on the LDO Monolith CNC gantry (CNC-milled plates) in 2WD, with the Carbonara CF X-Beam. The stock LDO gantry step is skipped (decisions.md 2026-09-11, 2026-09-26)
- Keep AWD drivetrain (48V, Leviathan Expansion Board, dderg XY joints) in Stage 4
- Use Stealthburner for T0 with Rapido 2 Plus UHF PT1000, G2E, Beacon, and Nitehawk SB

Next actions:
- Paint the 4 DoomCube verticals (`HFSR5-404020-530`, clear anodized) black before assembling the frame
- Dry-fit the 8 ABS corner blocks with the base accents and lower caps (all corner parts printed, upper caps too). Waiting on the workspace being set up
- Z drives: all printed (DoomCube mains and retainers, stock R2 motor mounts and tensioners). DoomCube mounts them on **top** of the frame, so the Z idlers go at the bottom: print the DoomCube Z idlers (`print-staging/01-frame-and-gantry/`); the BZI and BFI metal idlers aren't used (decisions.md 2026-12-23). Check one assembled corner against the milled Monolith Z joint
- Before Stage 2: print a Stealthburner X carriage for MGN12H that clears the Monolith belt clamp. No ready-made STL found yet; adapting one in CAD is the fallback (questions.md). Hold off on a CNC shuttle
- Bambu Studio projects for the next prints are in `03-workspace/stage-01-frame-gantry-build/output/print-staging/print-projects/`; start with `01-frame-and-gantry`
- Print next, before frame and gantry assembly: DoomCube Z idlers, Monolith FT spacers x2 and X/Y endstop housings (KW10 switches), Monolith 9 mm pulley helper. Then electronics bay parts, Z belt covers, panel frame, door handle, one leaf main as a test, then the leaf skirts. Master list: `03-workspace/stage-01-frame-gantry-build/output/print-staging/README.md`; retired parts in `output/retired/`
- Open before the build needs them: Nevermore Micro V5 Duo under the bed (fits the 130 mm bed extrusion gap; read LDO's guide, pick a fan and carbon; `01-reference/documentation/nevermore-options.md`), umbilical parts and the A/B motor and endstop route on the gantry (umbilical chosen 2026-12-23), custom electronics bay (the top stays free for toolchanger umbilicals and a tophat that extends upward)
- Electronics bay: everything goes underneath, closed by a bottom cover (2026-12-24). Layout: (`03-workspace/stage-01-frame-gantry-build/output/electronics-bay/electronics-bay-layout.svg`). Everything hangs under the bottom deck on the kit's 2 DIN rails, bolted through the deck into the bed rails. The cover (507 x 607 mm, `bottom-cover.dxf`) and its 6 printed posts are modeled in `Panels and Door/Bottom Cover`. The components, deck spacers, WAGO DIN mount, power inlet panel and wire ducts are modeled too, in the same arrangement as LDO's Rev D wiring guide. Before mounting: measure the kit's DIN rails (modeled at 310 mm). Before wiring: settle the bottom cover's earth connection. Airflow (fans, slots in the skirts or cover) comes later
- Thunderbird model (1.0 until the printer is built): has the DoomCube Z idlers, Monolith endstops, Z belt covers, 570 mm bed rails and bed rail mounts. Added 2026-12-24: 4 Z belts, both A/B belts at Vorlong length, Z idler hardware, MGN12H X carriage block and the Monolith CNC belt clamp. Electronics bay added. Still missing: toolhead and Beacon (Stage 2), Nevermore, filament path
- Thunderbird bed rails set to 570 mm on 2026-12-23 (y -335 to 235, between the front and rear extrusions like DoomCube's own CAD). Their mounting hardware is added as `Heated Bed/Bed Rail Mounts`, copied from the stock Voron 2.4r2 Fusion assembly. Per rail end: an OpenBuilds 90° corner bracket, an M5x16 BHCS into the rail's tapped end, and an M5x10 BHCS with a 1 mm M5 shim into an M5 drop-in T-nut in the bottom front or rear extrusion. Remove the 600 mm known issue from `README.md` when a new model release is published. Skirt, panel rail and door exports are staged (2026-11-10)
- SendCutSend panel order: on hold until the user settles the panel materials (2026-12-25). `bottom-cover.dxf` is in the cut list; hold that one sheet if the air slots should be cut into it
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
