# Project Thunderbird

![Project Thunderbird, door side, from the Fusion model](images/project-thunderbird.png)

Project Thunderbird is my Voron 2.4 R2 350 printer. It's built on a [DoomCube-2](https://github.com/FrankenVoron/DoomCube-2) frame lengthened 100 mm in Y for the [Vorlong +100y](https://github.com/DraftShift/StealthChanger/tree/main/UserMods/TheSin-/Vorlong_%2B100y) extension, with an LDO Monolith CNC gantry and a Stealthburner toolhead. The extra depth leaves room for a front-docked toolchanger later without giving up any of the 350 x 350 x 350 mm print volume.

Status: printing frame parts. The printer isn't assembled yet, so nothing here has been proven on a finished machine. Check fit before printing a full set.

## The printer

| Part | Choice |
| --- | --- |
| Frame | Vorlong +100y: 6x 570 mm 2020 (`HFSB5-2020-570-TPW`), 2x 550 mm 2020 gantry crossmembers (`HFSB5-2020-550`), 2x MGN9H 500 mm Y rails. Uprights are 580 mm, 50 mm longer than stock, to keep the full 350 mm of Z: DoomCube rounded verticals (`HFSR5-404020-580`) with a 2020 nested inside each. |
| Gantry | LDO Monolith CNC gantry, 2WD for now, FT rear mounts, Carbonara carbon fiber X beam |
| Toolhead | Stealthburner, Phaetus Rapido 2 Plus UHF PT1000, LDO Galileo 2, Beacon, Nitehawk SB over USB |
| Electronics | LDO Leviathan v1.2 |
| Printed parts | Black ABS for the first build. Accent colours come later, at a rebuild after testing |
| Planned | A chamber heater and filter, a riser for the top door and later a tophat, AWD on 48 V, then a toolchanger (system not chosen yet) |

## What's different from a stock DoomCube 350

| Area | Change |
| --- | --- |
| Panels | Sides, top and deck are 100 mm deeper. Back and sides are 50 mm taller, the door 48 mm. The back, sides and bottom deck are one ACM sheet each with foam insulation instead of two sheets; the door and top are still double. The top is being redesigned. |
| Panel frame | Center pieces of the front-to-back rails are longer: side skirt flange centers 246 mm (x4), deck inner frame centers 262 mm (x4). The back, side and bottom deck pieces are redrawn for a single sheet, and the upright pieces are longer for the 580 mm frame. |
| Door | Hinge-side frame edge has a recess for Misumi HHPSN5 metal hinges. |
| Z drives and idlers | DoomCube parts turned upside down: drives at the bottom in the electronics bay like a stock 2.4, DoomCube printed idlers at the top, so the top stays free for a tophat and toolchanger. The front pair is 100 mm further forward for Vorlong. Motor mounts and tensioners are stock R2. |
| Gantry parts | LDO Monolith CNC kit replaces the stock A/B drives, idlers, XY joints and Z joints. Printed extras: 2 FT spacers for the rear mounts and Monolith X/Y endstop housings. |
| Skirts | Leaf skirt set: a cut-through leaf lattice over a contrasting backing panel, side centers 246 mm. |
| Belts | Each AB belt is about 200 mm longer than stock. |

## Where to find things

| You want | Look in |
| --- | --- |
| Parts to print (STEP; STL for parts already printed), with quantities and settings | `print/` (start with its README) |
| Panel DXFs for the Vorlong depth (8 sheets plus a bottom cover) | `panels/` |
| Leaf skirt lattice scripts and previews | `design/cannabis-skirt/` |
| Frame specs, extrusion BOM and notes for each build stage | `build/` |
| Build log | `build/build-log.md` |
| Why each part was chosen | `plan/decisions.md` |
| Current status and next steps | `CONTEXT.md` |
| Open questions | `plan/questions.md` |
| Manuals, mod files and component notes | `reference/` |
| Retired prints, old panel files and the original DoomCube CAD | `archive/` |

## Fusion model

The full Fusion model, `Project Thunderbird.f3d`, is too big to keep in git. Download it from the [Releases](https://github.com/Somethingsims/DoomCube-2-thunderbird/releases) page and open it in Fusion with File > Open > Open from my computer.

## Not in this repo

- Third-party manuals and CAD (Voron 2.4 manual and assembly, Stealthburner STLs). Get them from [VoronDesign](https://github.com/VoronDesign/Voron-2).

## Known issues

- The Fusion model on the Releases page is from 2026-11-27. It still has the 530 mm frame, two-sheet panels and 600 mm bed rails (the real part is 570 mm, V2.4 manual p.18-20). The files in this repo match the current 580 mm frame.
- The STEP files in `print` already lie in print position. Parts you export from the Fusion model yourself open at odd angles, so lay them flat in the slicer.
- Leaf skirt ribs are 2.2 mm with 0.7 mm serrations. Test-print one piece on your nozzle first.

## Credits and license

Designed and built by Somethingsims, on top of [DoomCube-2](https://github.com/FrankenVoron/DoomCube-2), [Vorlong +100y](https://github.com/DraftShift/StealthChanger/tree/main/UserMods/TheSin-/Vorlong_%2B100y), the [Monolith gantry](https://github.com/Monolith3D/Monolith_Gantry), [StealthChanger](https://github.com/DraftShift/StealthChanger) and the [Voron 2.4](https://github.com/VoronDesign/Voron-2). The DoomCube-2 history is still in this repo's git log. Licensed GPL-3.0 (see `LICENSE`).
