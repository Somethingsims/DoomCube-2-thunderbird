# Stage 1: Frame + Gantry Build

## What this stage does

Assemble the Voron 2.4 R2 350mm on the Vorlong +100mm Y + DoomCube-2 frame using the **LDO Monolith CNC Gantry (CNC-milled plates), built in 2WD**, with the Carbonara CF X-beam and 9mm belts. AWD drivetrain electronics (48V rail, Leviathan Expansion Board, dderg XY joints, Fysetc shuttle) are deferred to Stage 4 (toolchanger upgrade) — see decisions.md 2026-09-11. The 500mm MGN9H Y rails are installed now — they're correct for both 2WD and future AWD. The toolhead is not installed in this stage.

## Status

[ ] Not started  [x] In progress  [ ] Complete

Printing: everything in black ABS (decisions.md 2026-12-21). Done: jobs 01 to 03, corner blocks, base accents, lower and upper caps, build tools and the Z drive parts, including the 4 redesigned Z drive mains. The top deck frames and top leaf skirts are on hold (`/plan/top-section-plan.md`). The master parts list with status is `print/README.md`.

## Prerequisite

None — this is Stage 1. All hardware must be sourced and printed parts ready before starting.

## Hardware to source before starting

| Item | Source | Notes | Status |
|------|--------|-------|--------|
| MGN9H 500mm Y linear rails (×2) | Amazon — uxcell 2-pack | H carriage, 1 block per rail; correct for Vorlong Y extension, 2WD and AWD | ✅ On hand (confirmed 2026-12-25) |
| LDO Monolith CNC Gantry kit | LDO Systems | CNC-milled plates; 2WD/AWD capable | ✅ On hand (confirmed 2026-12-25) |
| Gates GT2 9mm belt | Bundled with gantry | Check length covers both AB belts (questions.md) | ✅ On hand (confirmed 2026-12-25) |
| Carbonara CF X-beam 350mm | — | Replaces the stock X extrusion | ✅ Received 2026-08-08 |
| Monolith CNC Z Joint Kit (LDO Motors) ×1 | West3D | Used instead of the printed Hybrid_V2_Z_joint a/b (decisions.md 2026-11-10) | ✅ On hand |
| Monolith CNC Belt Clamp (LDO Motors) ×1 | West3D | Clips onto the MGN12H X carriage, not the Z belts (questions.md) | ✅ On hand |

> **Deferred to Stage 4:** 4× S45R long-shaft motors (AWD), LRS-100-48, Leviathan Expansion Board, Fysetc CNC Shuttle, dderg XY joints. LDO Monolith CNC Gantry kit (CNC-milled) purchased 2026-09-11 and used now, in 2WD, for Stage 1 — see decisions.md 2026-09-11.

Frame hardware (Vorlong + DoomCube-2) sourced per input specs — see `frame-spec-vorlong.md` and `frame-spec-doomcube.md` in `build/`.

## Printed parts to prepare before starting

The list, quantities, sources and status are in `print/README.md` (the one master list; decisions.md 2026-12-23). Retired parts and what replaced them: `archive/retired-prints/README.md`.

Printer: **Bambu P2S**. All parts black ABS. Structural: 0.4 mm nozzle, 8 walls, 8 top/bottom, 45% infill. Cosmetic: 0.8 mm HF, 4 walls, 4 top/bottom, 15% infill.

Layout reminders that change the print list from stock R2:
- The Z drives go at the **bottom** of the frame, upside down, in the electronics bay; the Z idlers go at the top and are DoomCube's printed ones (`print/01-frame-and-gantry`), not the BZI metal idlers (decisions.md 2026-12-30). A/B parts per corner: see `print/README.md`.
- The Monolith FT rear mounts need 2 printed `LDO_V2_FT_spacer` in 2WD too (LDO BOM).
- DoomCube's panel frame holds the deck panels; the stock deck supports aren't used.

> **Stage 4, don't print yet:** dderg XY joints, Fysetc CNC shuttle mounts, AWD front motor mounts. The Monolith plates and 2WD XY joints are CNC-milled parts from the LDO kit.

## Inputs

- [ ] Read: `/build/frame-spec-vorlong.md` — Vorlong extrusion part numbers, lengths, quantities
- [ ] Read: `/build/frame-spec-doomcube.md` — DoomCube-2 extrusion spec, printed parts list
- [ ] Read: `/build/frame-spec.md` — combined frame spec index and cost summary
- [ ] Read: `/reference/documentation/assembly-manual-overview.md` — assembly sequence and LDO deviations
- [ ] Read: `/reference/documentation/ldo-build-notes-faq.md` — page-by-page deviations from stock manual
- [ ] Read: `/reference/documentation/ldo-monolith-gantry-v2-batch-2-plus.pdf` — Monolith assembly (2WD front idlers p.16-22, rear mounts p.37-53, Z-joints p.56-58, XY joints p.70-82, X-beam p.96-98, belt path p.99). Replaces the stock manual's A/B drive, gantry and A/B belt sections
- [ ] Read: `/plan/decisions.md` — electronics architecture (48V rail, common ground, motor wiring)

## Process

1. Assemble Vorlong frame: 570mm Y extrusions (×6), 550mm gantry crossmembers (×2), per frame-spec-vorlong.md
2. Bolt each new 580 mm 2020 upright (access holes drilled by Misumi) into a rounded 580 mm vertical (4× HFSR5-404020-580, painted black first; see `build/frame-spec-doomcube.md`), and install them; fit DoomCube corner blocks and Z mounts. The 530 mm uprights on hand are not used
3. Install the Z drives upside down under the bottom frame extrusions (×4, with the redesigned mains), the DoomCube Z idlers at the top (×4), build plate, and bed assembly
4. Degrease the 500mm MGN9H Y rails (uxcell) and re-lube them with high-temp grease, then install the Monolith gantry (CNC-milled kit) and 2WD XY joints per the LDO Monolith manual. Y rails go on the **inside** of the Y extrusions; titanium backers, if used, go on the **outside**, never on top (manual p.12)
5. Install the A/B motors, wires pointing at each other. **Check the shafts first:** the Monolith mounts need 5 mm shafts of at least 37 mm, and the LDO kit's A/B motors are listed at 22 mm (`plan/questions.md`). The Z motors' plugs point to the middle of the bay (`plan/umbilical-plan.md`)
6. Route 9mm belts per 2WD belt path (Gates GT2 EPDM 9mm, bundled with Monolith gantry order)
7. Wire all Z motors, AB motors, bed, endstops — no toolhead yet
8. Install DoomCube-2 panels (DXF modified for Vorlong +100mm Y)
9. Power on; verify AB motors respond, QGL completes, 350mm XY travel confirmed

## Electronics architecture

```text
24V logic: LRS-200-24 (kit) → Leviathan v1.2 logic + all steppers (Z0–Z3, A, B)
48V rail: deferred to Stage 4
```

## Output

- Update: `build/build-log.md`
- Criteria: All 4 motors respond to movement commands; QGL completes; full 350mm XYZ travel confirmed; no mechanical binding

## Do not

- Do not print dderg XY joints yet — those are AWD-specific, Stage 4
- Do not wire 48V or install the Leviathan Expansion Board yet — Stage 4
- Do not install Y rails on factory oil — degrease and re-lube with high-temp grease first
- Do not start Stage 2 without QGL completing and 350mm travel confirmed
- Do not reduce print volume below 350mm XYZ

## Open questions

None blocking Stage 1.

## Resolved questions

| Question | Answer |
|----------|--------|
| DoomCube panel DXFs | Modified + validated 2026-06-14. Final set in `panels/`. Resized 2026-12-30 and 2026-12-31 for the 580 mm frame, so run the back, side and door files through the SendCutSend check again before ordering. |
| 9mm belt length | About 4.25 m needed for the two A/B belts and 5.1 m for the four Z belts, spare included (580 mm model, 2026-12-31). The kit's 6 m covers Z. Measure the bundled Gates belt before cutting: it has to be at least 4.25 m (questions.md). |
| dderg XY-joint mod source | Deferred to Stage 4. Picked for the StealthChanger shuttle, so choose the joints with the toolchanger. Source: Monolith UserMods repo (UserMods/dderg). Joints mount upside-down; −2mm front Y travel. |
| Fysetc CNC Shuttle | Deferred to Stage 4. StealthChanger-specific: don't buy until the toolchanger is chosen (decisions.md 2026-12-21). |
