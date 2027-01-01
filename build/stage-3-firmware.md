# Stage 3: Firmware & Tuning

## What this stage does

Configure Klipper for the single-tool machine (LDO Monolith gantry in 2WD with 9mm belts on 24V + Leviathan v1.2 + Nitehawk SB + Beacon + G2E + Rapido 2 Plus UHF), calibrate all axes, run input shaper, tune pressure advance, and commission the printer for production use. This is the final tuning pass for Part 1 — the machine prints reliably as a single-tool printer. The AWD conversion, 48V rail, and Leviathan Expansion Board are deferred to Stage 4.

## Status

[ ] Not started  [ ] In progress  [ ] Complete

## Prerequisite

Stage 2 complete — T0 installed, first print confirmed working.

## Inputs

- [ ] Read: `/plan/brief.md` — target materials (Nylon, PA-CF, high-temp engineering plastics; day-to-day materials are open in `plan/questions.md`, chamber temperatures in `reference/documentation/chamber-temperatures.md`)
- [ ] Read: `build/build-log.md` — confirmed component stack and any config notes
- [ ] Klipper docs for: Beacon probe, Nitehawk SB, Leviathan v1.2 MCU, Galileo 2 G2E
- [ ] Review: kit AB motor wiring from Stage 1 (A → Leviathan, B → Leviathan; 2WD Monolith on 24V)

## Process

1. Finalize printer.cfg: Leviathan v1.2 MCU (stock 2WD A/B + Z motors on 24V), Nitehawk SB USB MCU
2. Configure stock AB and Z motors (driver current, microstepping)
3. Configure Beacon probe (mesh, z-offset, scan settings)
4. Configure G2E extruder (rotation distance, current). Check the Nitehawk SB's documented driver `sense_resistor` value (the non-default sense_resistor note in decisions.md 2026-05-25 was recorded for the Nitehawk-36, not the SB) [UNVERIFIED for SB]
5. Configure Rapido 2 Plus UHF PT1000 (PID, max temp 350°C, fan settings)
6. Run input shaper (resonance testing on the 2WD Monolith gantry) — record results as the single-tool baseline
7. Tune pressure advance for primary materials: ABS/ASA first, then Nylon, then PA-CF
8. Validate first layer and print quality across materials
9. Back up final printer.cfg to `config/`

## Output

- Create: `config/printer.cfg`
- Create: `build/tuning-notes.md` — IS results, PA values per material, any config decisions
- Criteria: Clean first layers at target temperatures; PA and IS tuned; config backed up

## Do not

- Do not skip input shaper — this is a 350mm CoreXY, resonance matters
- Do not start Stage 4 (AWD and toolchanger) without a fully tuned, production-quality single-toolhead config
- Do not tune for AWD or toolchanger motion in this stage — both are handled in Stage 4
