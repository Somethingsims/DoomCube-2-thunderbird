# StealthChanger: the plan before the toolchanger was reopened

Collected 2027-01-01 from the Stage 4 notes. The toolchanger system was reopened 2026-12-21, so **this is one candidate, not the plan**. Don't buy from it. What any changer has to meet is in `build/stage-4-awd-toolchanger.md`. FAQ clipping: `stealthchanger-faq.md`.

## What it was

- 6 tools on StealthChanger (DraftShift), front-docked with ModularDock, "standard frame" version. That version is about tool height: the short frame doesn't suit a Stealthburner.
- Tools park at Y -71 mm in the reference config (`Toolhead_T0.cfg`). Vorlong's +100 mm leaves about 29 mm for the front extrusion and the dock.
- Each tool: a Fysetc CNC shuttle, a Stealthburner backplate and its own Nitehawk SB (1 in the kit, 5 to buy).
- All boards on a Nitehawk-Hexa USB hub. Not confirmed: who makes it, and how its ports suit SB boards.
- dderg XY joints, mounted upside down. The shuttle needs the X beam about 2 mm further back, so the milled 2WD joints don't fit as they are, and 2 mm of front Y travel is lost.
- DraftShift CableManagement: one umbilical per tool, FannyPack, ECAS panel.

## Probing

- **Beacon on T0:** bed mesh and Z homing.
- **OptoTap in every tool:** StealthChanger's own nozzle contact probe, which sets each tool's Z. It isn't Voron TAP. Whether T0 uses its OptoTap or Beacon Contact for Z 0 was left open.
- **SexBall probe:** measures the XY offset between tools. The notes disagree on where it goes: bolted to the bed frame with T-nuts, or in a dock of its own.

SexBall parts:

| Item | Source | Qty | In the LDO kit? |
| --- | --- | --- | --- |
| M5x30 mm shaft, threaded end | AliExpress | 1 | No |
| M5x12 mm threaded ball | AliExpress | 1 | No |
| 8x10x5 mm brass bushing | AliExpress or hardware store | 1 | No |
| SexBolt Z endstop, assembled, bushing version with Omron switch | West3D | 1 | No |
| M2x10 self-tapping screws | Kit | 2 | Yes |
| M3x25 SHCS | Kit | 2 | Yes |
| M3 hammer nuts | Kit | 2 | Yes |
| SexBall endstop block | LDO GitHub STL, print in ABS | 1 | No |

LDO's StealthChanger kit includes all of the SexBall hardware.

## Not settled

- **Tools on the 470 mm front extrusion:** stealthchanger.com lists the Stealthburner at 60 mm, which gives (470 - 40) / 65 = 6 tools. The FAQ lists 76 mm, which gives (470 - 40) / 76 = 5.
- **Tophat height:** the FAQ recommends 250 mm for a 350 build. Ours will be our own design (`plan/top-section-plan.md`).

## Order of work it had

1. Print and install ModularDock and the docking row.
2. Fit the shuttles, backplates and endstop parts, and move T0 off its carriage onto a shuttle.
3. Install the umbilicals, FannyPack and ECAS panel.
4. Wire the extra Nitehawk SB boards to the hub.
5. Set up the Klipper macros for pickup, docking and offsets.
6. Calibrate the XY offsets with the SexBall probe, then run a multi-tool test print.
