# Stage 4: Monolith AWD + StealthChanger Toolchanger Expansion

> **Toolchanger reopened 2026-12-21 (decisions.md).** Phase B and the probe strategy below describe the StealthChanger plan and may be replaced. Don't buy shuttles, dock parts, dderg joints or extra Nitehawk SB boards until a system is chosen. Phase A (AWD) also needs a check then, since the dderg joints were picked for the Fysetc shuttle.

## What this stage does

Two phases, in order:

1. **Motion upgrade** — convert the LDO Monolith CNC gantry (installed in 2WD in Stage 1) to 4-motor 48V AWD: AWD front/rear motor mounts, dderg XY joints, LRS-100-48 rail, Leviathan Expansion Board, and the Fysetc CNC shuttle. The 9mm belts are already in place. Re-tune the machine after the conversion.
2. **6-tool StealthChanger** — build out the StealthChanger / ModularDock toolchanger system, move T0 onto a shuttle, add 5 more tools, wire the USB toolhead fleet, and calibrate per-tool offsets.

Both the AWD conversion and the toolchanger are installed in this stage — the machine arrives here as a tuned single-tool **2WD Monolith** printer from Stage 3.

> **Frame note:** the DoomCube-2 4040-class verticals are one of the layouts the Monolith manual lists for AWD **Full Travel (FT)** mode (manual p.6-8), so NP mode and the Z-belt relocation may not be needed. Confirm against the manual before printing AWD parts.

## Status

[ ] Not started  [ ] In progress  [ ] Complete

## Prerequisite

Stage 3 complete — machine fully tuned, printing reliably in target materials.

## Inputs

- [ ] Read: `/00-brief/brief.md` — volume preservation constraint, 6-tool requirement
- [ ] Read: `/02-planning/decisions.md` — toolchanger system (StealthChanger confirmed), probe strategy (3-layer)
- [ ] Read: `/03-workspace/stage-01-frame-gantry-build/input/frame-spec-vorlong.md` — enlarged frame dimensions and docking clearance
- [ ] Read: `/03-workspace/stage-03-firmware-tuning/output/printer.cfg` — current working config (base for toolchanger additions)
- [ ] Read: `/01-reference/documentation/stealthchanger-faq.md` — tool count formula, preload adjustment, alignment macros

## Electronics architecture (installed in this stage)

**Power:**

- 24V logic rail: kit LRS-200-24 — carried over from Stage 1
- 48V motor rail: LRS-100-48 — added in this stage (feeds only TMC5160 Vmot; common ground with 24V)
- Leviathan Expansion Board — added in this stage (2× TMC5160 for the 4th AB pair; Leviathan v1.2 alone has only 7 stepper outputs, AWD needs 8)

**Toolhead boards (6× Nitehawk SB):**

- Nitehawk SB communicates via **USB, not CAN**
- All 6 boards connect via USB hub — Nitehawk-Hexa (questions.md says LDO, this file said DraftShift; confirm maker and availability before Stage 4)
- 1 Nitehawk SB in LDO kit (T0); purchase 5 more before this stage

## Probe strategy (resolved)

Three-layer probing — each component has a distinct role:

- **Beacon (T0)** — bed mesh and Z homing; on T0 Stealthburner only
- **OptoTap (all tools, baked into StealthChanger)** — StealthChanger's own per-tool nozzle-contact probe (opto board + backplate flexure); NOT Voron TAP. Establishes each tool's Z. T0 also carries an OptoTap once it's an SC tool; whether T0's Z=0 is driven by its OptoTap or its Beacon Contact is an open config choice to lock against a reference config in this stage.
- **Sexball probe** — dedicated calibration tool in its own dock; used for precise XY inter-tool offset calibration

## Process

### Phase A — Monolith AWD motion upgrade

1. Replace the 2WD XY joints with dderg XY joints (mount upside-down per decisions.md 2026-06-09; accounts for −2mm front Y travel in dock positions) and install the AWD front/rear motor mounts
2. Install 4× S45R long-shaft AB motors and re-route the 9mm belts for the AWD path
3. Wire the 48V rail (LRS-100-48) and Leviathan Expansion Board (2× TMC5160); confirm common ground with 24V
4. Update printer.cfg for 4-motor AWD (TMC5160 sense_resistor, current, 48V Vmot); confirm all 4 AB motors respond and QGL completes
5. Re-run input shaper on the AWD gantry; re-validate print quality before adding tools

### Phase B — 6-tool StealthChanger

1. Confirm ModularDock standard frame variant is compatible with Vorlong depth (resolved — see frame-spec-vorlong.md)
2. Print and install ModularDock hardware for 6 tool positions; install StealthChanger docking row
3. Install StealthChanger coupler system: 6× Fysetc CNC Shuttles, backplates, endstop hardware; move T0 off the stock carriage onto a shuttle
4. Install CableManagement umbilical system: 6 umbilicals, FannyPack, ECAS panel
5. Wire 5 additional Nitehawk SB boards; connect all 6 to Nitehawk-Hexa USB hub
6. Configure Klipper for toolchanger macros (tool pickup, dock, offset calibration per tool)
7. Run Sexball probe calibration — establish XY inter-tool offsets for all 6 tools
8. Validate all 6 tools home and dock reliably; run multi-tool test print

## Output

- Update: `/03-workspace/stage-03-firmware-tuning/output/printer.cfg` — add toolchanger macros and per-tool config
- Create: `/03-workspace/stage-04-toolchanger/output/toolchanger-notes.md` — dock tuning, offset data, build notes
- Copy final versions to: `/05-final/`
- Criteria: All tools dock/undock reliably; print quality maintained across tools; per-tool offsets calibrated

## Do not

- Do not start without Stage 3 fully complete and signed off in `/04-review/feedback.md`
- Do not reduce print volume below 350mm XYZ
- Do not purchase 5× additional Nitehawk SB without confirming Nitehawk-Hexa USB hub availability first
