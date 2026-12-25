# Project Thunderbird

![Project Thunderbird, door side, from the Fusion model](images/project-thunderbird.png)

Project Thunderbird is my Voron 2.4 R2 350 printer. It's built on a [DoomCube-2](https://github.com/FrankenVoron/DoomCube-2) frame lengthened 100 mm in Y for the [Vorlong +100y](https://github.com/DraftShift/StealthChanger/tree/main/UserMods/TheSin-/Vorlong_%2B100y) extension, with an LDO Monolith CNC gantry and a Stealthburner toolhead. The extra depth leaves room for a front-docked toolchanger later without giving up any of the 350 x 350 x 350 mm print volume.

Status: printing frame parts. The printer isn't assembled yet, so nothing here has been proven on a finished machine. Check fit before printing a full set.

## The printer

| Part | Choice |
| --- | --- |
| Frame | Vorlong +100y: 6x 570 mm 2020 (`HFSB5-2020-570-TPW`), 2x 550 mm 2020 gantry crossmembers (`HFSB5-2020-550`), 2x MGN9H 500 mm Y rails. DoomCube rounded verticals (`HFSR5-404020-530`). |
| Gantry | LDO Monolith CNC gantry, 2WD for now, FT rear mounts, Carbonara carbon fiber X beam |
| Toolhead | Stealthburner, Phaetus Rapido 2 Plus UHF PT1000, LDO Galileo 2, Beacon, Nitehawk SB over USB |
| Electronics | LDO Leviathan v1.2 |
| Printed parts | Black ABS for the first build. Accent colours come later, at a rebuild after testing |
| Planned | AWD on 48 V, then a toolchanger (system not chosen yet) |

## What's different from a stock DoomCube 350

| Area | Change |
| --- | --- |
| Panels | Sides, top and deck panels are 100 mm deeper. Back and door are stock. |
| Panel frame | Center pieces of the front-to-back rails are longer: side skirt flange centers 246 mm (x4), deck inner frame centers 262 mm (x4). Everything else is the DoomCube original. |
| Door | Hinge-side frame edge has a recess for Misumi HHPSN5 metal hinges. |
| Z drives and idlers | Stock DoomCube layout (drives on top, DoomCube printed idlers at the bottom), with the front pair 100 mm further forward for Vorlong. Motor mounts and tensioners are stock R2. |
| Gantry parts | LDO Monolith CNC kit replaces the stock A/B drives, idlers, XY joints and Z joints. Printed extras: 2 FT spacers for the rear mounts and Monolith X/Y endstop housings. |
| Skirts | Leaf skirt set: a cut-through leaf lattice over a contrasting backing panel, side centers 246 mm. |
| Belts | Each AB belt is about 200 mm longer than stock. |

## Where to find things

| You want | Look in |
| --- | --- |
| STLs to print, with quantities and settings | `03-workspace/stage-01-frame-gantry-build/output/print-staging/` (start with its README) |
| Panel DXFs for the Vorlong depth (12 double-skinned sheets plus a single bottom cover) | `01-reference/mods/doomcube-2/DXFs-350/` |
| Leaf skirt lattice scripts and previews | `03-workspace/stage-01-frame-gantry-build/output/cannabis-skirt/` |
| Frame specs and extrusion BOM | `03-workspace/stage-01-frame-gantry-build/input/` |
| Build log | `03-workspace/stage-01-frame-gantry-build/output/build-log.md` |
| Why each part was chosen | `02-planning/decisions.md` |
| Current status and next steps | `CONTEXT.md` |
| Open questions | `00-brief/questions.md` |

## Fusion model

The full Fusion model, `Project Thunderbird.f3d`, is too big to keep in git. Download it from the [Releases](https://github.com/Somethingsims/DoomCube-2-thunderbird/releases) page and open it in Fusion with File > Open > Open from my computer.

## Not in this repo

- Third-party manuals and CAD (Voron 2.4 manual and assembly, Stealthburner STLs). Get them from [VoronDesign](https://github.com/VoronDesign/Voron-2).

## Known issues

- The Fusion model still shows 600 mm bed rails. The real part is 570 mm (V2.4 manual p.18-20).
- STLs exported from the Fusion model open at odd angles. Lay them flat in the slicer.
- Leaf skirt ribs are 2.2 mm with 0.7 mm serrations. Test-print one piece on your nozzle first.

## Credits and license

Designed and built by Somethingsims, on top of [DoomCube-2](https://github.com/FrankenVoron/DoomCube-2), [Vorlong +100y](https://github.com/DraftShift/StealthChanger/tree/main/UserMods/TheSin-/Vorlong_%2B100y), the [Monolith gantry](https://github.com/Monolith3D/Monolith_Gantry), [StealthChanger](https://github.com/DraftShift/StealthChanger) and the [Voron 2.4](https://github.com/VoronDesign/Voron-2). The DoomCube-2 history is still in this repo's git log. Licensed GPL-3.0 (see `LICENSE`).
