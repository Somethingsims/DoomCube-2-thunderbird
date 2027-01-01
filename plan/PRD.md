# Product Requirements Document: Project Thunderbird

## Status: Active, printing frame parts. Building directly on the LDO Monolith CNC gantry in 2WD (decisions.md 2026-09-11); AWD conversion deferred to Stage 4

---

## Part 1 — Machine Build + T0 (Stages 1–3)

### Part 1 Goals

- Build the Voron 2.4 R2 350mm on the Vorlong +100mm Y + DoomCube-2 frame with the LDO Monolith CNC gantry in 2WD; get it printing
- Install and validate the full T0 upgrade stack (Stealthburner / Rapido 2 Plus UHF / G2E / Beacon / Nitehawk SB)
- Configure Klipper for high-temp, high-flow single-toolhead production printing (Nylon, PA-CF)

### Part 1 Deliverables

- Working, calibrated Voron 2.4 R2 350mm printer with T0 installed and tuned
- Klipper config files backed up in config/
- Compatibility validation notes for all components

### Stage 1 — Frame + Gantry Build

- **Inputs:** Frame specs (frame-spec-vorlong.md, frame-spec-doomcube.md), LDO Monolith gantry kit + manual (`reference/documentation/ldo-monolith-gantry-v2-batch-2-plus.pdf`), Carbonara CF X-beam, 9mm belts
- **Outputs:** Complete assembled frame and gantry; kit AB motors responding in 2WD; QGL working; 350mm XYZ travel confirmed
- **Acceptance criteria:** AB motors move; QGL completes without error; full 350mm XYZ travel verified
- **Printed parts:** black ABS throughout, accents included. Accent colours are reprinted at a rebuild after functional testing (decisions.md 2026-12-21)
- **Note:** Vorlong 500mm Y rails installed from day one (correct for both 2WD and AWD Monolith)

### Stage 2 — Toolhead T0 Install

- **Inputs:** Stage 1 complete, toolhead components (Rapido 2 Plus UHF, G2E, Beacon, Undertaker, Nitehawk SB)
- **Outputs:** T0 toolhead installed and validated; first print confirmed
- **Acceptance criteria:** Bed heats, hotend heats, Beacon Z homing works, first print succeeds

### Stage 3 — Firmware & Tuning

- **Inputs:** Stage 2 complete, Klipper docs for the single-tool stack (Leviathan, Nitehawk SB, Beacon, G2E) on the 2WD Monolith gantry
- **Outputs:** Final Klipper config, input shaper results, pressure advance tuned per material
- **Acceptance criteria:** Clean first layers at target temperatures; PA and IS tuned; config backed up in config/

---

## Part 2 — Toolchanger Expansion (Stage 4)

> **The toolchanger isn't chosen** (reopened 2026-12-21, decisions.md). What any system has to meet is in `build/stage-4-awd-toolchanger.md`. The earlier StealthChanger plan is in `reference/documentation/stealthchanger-plan.md`.

### Part 2 Goals

- Convert the Monolith gantry to 4-motor AWD on 48 V
- Choose and install a toolchanger that meets the Stage 4 requirements. The number of tools depends on the system
- Give each tool its own umbilical to a fixed exit at the top rear
- Configure Klipper for multi-tool operation with per-tool offsets

### Part 2 Deliverables

- AWD gantry tuned on 48 V
- Toolchanger installed and all tools docking reliably
- Klipper config with per-tool offsets backed up in config/

### Stage 4 — Monolith AWD + toolchanger

- **Inputs:** Stage 3 complete, Monolith gantry already installed (2WD) from Stage 1, AWD motor mounts from the same kit, 4× LDO-42STH48-2504AH S45R motors, LRS-100-48 48V PSU, Leviathan Expansion Board, AWD XY joints and the toolchanger (both chosen in this stage)
- **Outputs:** Monolith gantry converted to AWD; 48V rail wired; all 4 AB motors responding; all tools home and dock reliably; multi-tool print quality validated
- **Acceptance criteria:** All 4 AWD motors move on 48V; QGL completes; all tools dock/undock reliably; tool offsets calibrated; print quality maintained across tools

---

## Open questions

See /plan/questions.md

## Constraints

- Full 350mm XYZ build volume must be preserved
- Component compatibility validated before purchasing
- Frame enlargement preferred over volume reduction
- USB-first toolhead architecture (Nitehawk SB via USB hub)
- Must handle Nylon, PA-CF and other high-temp engineering plastics

## Out of scope

Nothing is explicitly out of scope — new mods and sub-projects can be added as new stages.

---

*Review this PRD before starting any stage. Update it as decisions are made. This is the source of truth for what we're building.*
