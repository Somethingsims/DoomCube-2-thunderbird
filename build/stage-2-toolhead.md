# Stage 2: Toolhead T0 Install

## What this stage does

Install and validate the full T0 upgrade stack on the running 2WD Monolith gantry from Stage 1: Stealthburner body, Phaetus Rapido 2 Plus UHF PT1000 hotend, LDO Galileo 2 G2E extruder, Beacon probe, Undertaker TC nozzle, and Nitehawk SB toolhead board. The toolhead mounts on an X-carriage on the Carbonara X-beam (a printed one adapted for the Monolith belt clamp, `print/toolhead/x-carriage/`; not printed yet). AWD, 48V, and the Fysetc shuttle are deferred to Stage 4. First print at end of this stage.

## Status

[ ] Not started  [ ] In progress  [ ] Complete

## Prerequisite

Stage 1 complete — all 4 motors responding, QGL completing, 350mm travel confirmed.

## Inputs

- [ ] Read: `/plan/brief.md` — constraints and upgrade stack
- [ ] Read: `/reference/documentation/chamber-temperatures.md` — what the toolboard, Beacon and panels can take
- [ ] Read: `/reference/components/` — component specs, datasheets, compatibility notes
- [ ] Read: `/plan/decisions.md` — toolhead decisions (Stealthburner confirmed, Rapido 2 Plus UHF, Nitehawk SB USB)
- [ ] Read: `/plan/questions.md` — any remaining open questions to resolve before purchasing
- [ ] Confirm: Stage 1 output — frame + gantry complete and verified

## Hardware to source before starting

| Item | Source | Notes | Status |
|------|--------|-------|--------|
| Phaetus Rapido 2 Plus UHF PT1000 | Phaetus direct | UHF variant; V6 thread; PT1000 thermistor; 350°C ceiling; Plus variant requires Phaetus adapter nut for volcano thread | ✅ Received 2026-08-08 |
| Undertaker TC nozzle | Magic Nozzle / Fabreeko | Tungsten carbide; V6 thread; compatible with Rapido 2 Plus UHF | To purchase |
| Beacon probe (USB, current RevH) | Beacon3D.com | One standard probe; Contact/TrueZero is a firmware feature, not a separate variant (decisions.md 2026-07-05) | To purchase |
| X carriage, MGN12H, 9mm belts, Monolith belt path | Print in black ABS | Adapted in CAD to clear the Monolith belt clamp (on hand). STLs and open points in `print/toolhead/x-carriage/README.md` | Ready for a test print |

Items already in kit (West3D): Stealthburner printed parts, Nitehawk SB, G2E, Titanium backers.

## Printed parts to prepare

| Part | Material | Notes |
|------|----------|-------|
| Beacon mount for Stealthburner | Black ABS | Spacer bar for the adapted carriage in `print/toolhead/x-carriage/`. Wait for the real UHF nozzle height before printing |
| Any missing Stealthburner printed parts | Black ABS | Verify kit parts before printing replacements |

## Process

1. Print the UHF body and front duct (`build/stage-2-print-queue.md`); they replace the kit's body and front plate. Verify the other Stealthburner parts from the LDO kit — condition check before use
2. Install Rapido 2 Plus UHF PT1000 via official Phaetus SB mount adapter (included with hotend); correct heatsink orientation if needed (rotate ±120° via grub screw)
3. Install G2E extruder — native CW2-interface drop-in, no adapter needed
4. Install Undertaker TC nozzle — hot-tighten at 250°C to Rapido 2 spec
5. Measure the nozzle height, then print the Beacon spacer bar and install the Beacon on the adapted X carriage (`print/toolhead/x-carriage/README.md`)
6. Install Nitehawk SB; wire toolhead (hotend, thermistor, fans, extruder motor, Beacon)
7. Mount assembled toolhead on the chosen X-carriage on the Monolith gantry. Check the carriage's belt clamps against Monolith's flipped, offset belt path (Monolith manual p.3). The Fysetc CNC Shuttle is deferred to Stage 4
8. Titanium backers: the Y backers should already be on the outside of the Y extrusions from Stage 1 (Monolith manual p.12). X backer: likely not applicable to the Carbonara CF X-beam; see questions.md
9. Flash Katapult + Klipper to Nitehawk SB via USB; confirm USB device visible on Raspberry Pi
10. Configure Beacon, G2E, Rapido 2 Plus UHF in printer.cfg; verify no firmware errors
11. Home X and Y; run Beacon calibration; home Z
12. Heat bed to 110°C; heat hotend to 280°C; run QGL; run first print

## Output

- Create: `build/compatibility-notes.md` — any issues, config deviations
- Create: `build/upgrade-log.md` — install phases and verification results
- Criteria: First print succeeds with T0 stack; bed and hotend heat to target temps; Beacon Z homing works

## Do not

- Do not start Stage 3 (firmware tuning) without a confirmed working first print from T0
- Do not purchase components before resolving open questions in `/plan/questions.md`
- Do not modify frame geometry during this stage (Stage 1 handles that)
