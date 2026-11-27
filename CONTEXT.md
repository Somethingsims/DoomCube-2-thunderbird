# Project Context: Project Thunderbird

## Purpose

Build a Voron 2.4 R2 350mm 3D printer for personal use, with organized tracking of sub-projects and customizations across the full build lifecycle.

## Success criteria

A finished, working Voron 2.4 R2 350mm printer with the selected upgrade stack installed and validated. The project structure supports ongoing mods, tuning, upgrades, and troubleshooting indefinitely.

## Current status

Printing frame parts; frame not assembled yet
Last updated: 2026-11-27

Current plan:
- Build the Vorlong + DoomCube frame directly on the LDO Monolith CNC gantry (CNC-milled plates) in 2WD, with the Carbonara CF X-Beam. The stock LDO gantry step is skipped (decisions.md 2026-09-11, 2026-09-26)
- Keep AWD drivetrain (48V, Leviathan Expansion Board, dderg XY joints, StealthChanger shuttle) in Stage 4
- Use Stealthburner for T0 with Rapido 2 Plus UHF PT1000, G2E, Beacon, and Nitehawk SB

Next actions:
- Print the 8 `[a]_corner_base_accent` spacers and 4 `[a]_lower_corner_cap` before the dry-fit (both are in the corner stack, not cosmetic; 2026-09-30)
- Dry-fit the ABS fit-check corners, then print the structural set in ASA-CF from `print-staging/`: `01-doomcube-corners` and `02-thunderbird-z-drives` (fit-check one Z drive against the milled Monolith Z joint first). The printed Hybrid Z joints are dropped: the milled Monolith Z joints are used (decisions.md 2026-11-10). Where the CNC Belt Clamp fits is still open (questions.md)
- Print cosmetic parts: upper corner caps, DoomCube panel frame, deck supports (the stock-frame Vorlong skirts aren't used with the DoomCube skirts)
- All Vorlong printed parts are staged (2026-11-10): Leaf skirts in `print-staging/09-thunderbird-leaf-skirts/`, the lengthened panel rails (246 mm flange centers, 262 mm deck rails) in `03-doomcube-panel-frame/`, `_pending-remodel` cleared, stock Vorlong skirts marked obsolete. See `print-staging/README.md`. Still to do in Thunderbird: set the bed rails to 570 mm (the 570-TPW order is correct). **2026-11-10: staging now holds Thunderbird parts only** (corners, panel frame, leaf skirts); the rest moved to `output/_removed-from-staging-2026-11-10/`. Thunderbird Z drives and door handle added 2026-11-10 (`02-thunderbird-z-drives/`, `10-door/`). Monolith gantry modeled in Thunderbird 2026-11-10 (`Gantries/Monolith Gantry (Vorlong)`, saved 2026-11-10; alternates removed, the model is now the complete build only).
- Thunderbird Z Axis restored 2026-11-10: v29 promoted to v33 (1,459 occurrences, Z Axis 220 entries). v30-v32 (no Z Axis) stay in the history. Broken-link cleanup 2026-11-10: all 11 broken external-component stubs removed through the API (stub-only folders deleted; the other 6 folders rebuilt with their real parts moved over, placements checked unchanged). 1,457 occurrences, Z Axis 220. Save after the user confirms
- Submit the SendCutSend panel order
- Track print progress in `stage-1-print-checklist.xlsx`
- Skirts in `Project Thunderbird` (2026-10-18): Leaf set (serrated cannabis lattice, purple panels) and Blank set, both resized for Vorlong (246 mm side centers); Bruag, Slotted and Hexagon sets removed; red printed parts now purple. STLs exported and staged 2026-11-10. Next: test print one leaf piece. Status and how to continue: `03-workspace/stage-01-frame-gantry-build/output/cannabis-skirt/README.md`

## Stage overview

- Stage 1 - Frame + Gantry Build: Assemble Vorlong frame + DoomCube-2 vertical extrusions + Monolith CNC gantry (2WD, 9mm belts) + 500mm MGN9H Y rails
- Stage 2 - Toolhead T0 Install: Install Stealthburner + Rapido 2 Plus UHF PT1000 + G2E + Beacon + Nitehawk SB on the running machine
- Stage 3 - Firmware & Tuning: Configure Klipper for the single-tool 2WD Monolith machine, run calibration, and back up config
- Stage 4 - Monolith AWD + StealthChanger: Convert the installed Monolith gantry from 2WD to 4-motor 48V AWD, then add ModularDock, StealthChanger couplers, CableManagement, and multi-tool Klipper macros

## How to resume this project

1. Read this CONTEXT.md
2. Read /02-planning/decisions.md and /00-brief/questions.md
3. Check /04-review/feedback.md for any notes from last session
4. Navigate to the current stage folder and read its CONTEXT.md
