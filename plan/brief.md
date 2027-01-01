# Project Brief: Project Thunderbird

## What we're making
A personal Voron 2.4 R2 350mm 3D printer build. This project keeps the different sub-projects and customizations organized, allowing for ongoing mods, tuning, upgrades, and troubleshooting over time.

## Success definition

**Part 1:** A finished, working single-toolhead machine: T0 printing cleanly in Nylon and PA-CF with the full upgrade stack installed, frame built to Vorlong + DoomCube-2 spec from day one on the LDO Monolith CNC gantry (2WD), and Klipper tuned.

**Part 2:** Convert the Monolith gantry to AWD on 48V, then add a reliable toolchanger (system not chosen), with tools docking and calibrating repeatably. Part 2 only begins once Part 1 is stable.

## Constraints (non-negotiables)
- Full 350mm XYZ build volume must be preserved at all times
- Component compatibility must be validated before purchasing or installing
- Frame geometry should be enlarged (not shrunk) to make room for toolchanger
- USB-first toolhead architecture (Nitehawk SB via USB hub) — CAN port on Leviathan reserved for future expansion
- Must handle Nylon, PA-CF and other high-temp engineering plastics (day-to-day materials: see questions.md)

## Out of scope
- Nothing is explicitly out of scope at this stage — the project is open-ended and ongoing

## Core risks (original, 2026-05) and how they were resolved

- **Component compatibility:** resolved 2026-05-30. Stealthburner carries the Rapido 2 Plus UHF (Phaetus adapter), G2E (native), Beacon (community mount) and Nitehawk SB (in kit). Rapidoburner was ruled out.
- **Build volume preservation:** resolved with Vorlong +100mm Y (tools park at Y=-71mm; ~29mm margin). See `build/frame-spec-vorlong.md`.
- **Frame geometry:** resolved. Extrusions ordered 2026-08-08 (6x 570mm, 2x 550mm, 4x HFSR5-404020-530). The uprights change to 580 mm for the full 350 mm of Z (decisions.md 2026-12-30). See `frame-spec.md`.

Remaining open items live in `questions.md`.

## Upgrade stack (current, 2027-01-01)

| Component | Selection |
|-----------|-----------|
| Toolhead | Stealthburner |
| Hotend | Phaetus Rapido 2 Plus UHF PT1000 (received 2026-08-08) |
| Extruder | LDO Galileo 2 (G2E) |
| Nozzle | Undertaker Tungsten Carbide |
| Probe | Beacon (USB; Contact/TrueZero is a firmware feature) |
| Backers | Titanium backers |
| MCU | Leviathan v1.2 |
| Toolhead board | Nitehawk SB (USB) |
| Frame | Vorlong +100mm Y + DoomCube-2 (404020 rounded verticals) |
| Motion system (Part 1) | LDO Monolith CNC gantry, 2WD, 9mm belts, 24V, Carbonara CF X-beam |
| Motion system (Part 2 upgrade) | Same Monolith gantry converted to AWD, 4-motor 48V (Stage 4) |
| Tool system | Not chosen (Stage 4) |
| Chamber heater and filter | Probably one unit of our own design. Chamber designed for 65 °C (`reference/documentation/chamber-temperatures.md`) |
| Top | Hinged top door level with the leaf skirts, both raised by a black riser; filament in at the center of the back; our own tophat later |
| Printed parts | Black ABS for the first build; accent colours at the post-test rebuild |
