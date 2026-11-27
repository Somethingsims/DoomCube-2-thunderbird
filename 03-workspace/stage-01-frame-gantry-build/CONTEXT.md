# Stage 1: Frame + Gantry Build

## What this stage does

Assemble the Voron 2.4 R2 350mm on the Vorlong +100mm Y + DoomCube-2 frame using the **LDO Monolith CNC Gantry (CNC-milled plates), built in 2WD**, with the Carbonara CF X-beam and 9mm belts. AWD drivetrain electronics (48V rail, Leviathan Expansion Board, dderg XY joints, Fysetc shuttle) are deferred to Stage 4 (toolchanger upgrade) — see decisions.md 2026-09-11. The 500mm MGN9H Y rails are installed now — they're correct for both 2WD and future AWD. The toolhead is not installed in this stage.

## Status

[ ] Not started  [x] In progress  [ ] Complete

Printing: structural parts + build tools printed in ABS (fit-check round, 8W/8T/8B/45%) as of 2026-09-26; ASA-CF reprint and all cosmetic parts pending. See `stage-1-print-checklist.xlsx`. The current print set is `output/print-staging/README.md` (Thunderbird parts only, 2026-11-10); it overrides the table below where they differ.

## Prerequisite

None — this is Stage 1. All hardware must be sourced and printed parts ready before starting.

## Hardware to source before starting

| Item | Source | Notes | Status |
|------|--------|-------|--------|
| MGN9H 500mm Y linear rails (×2) | Amazon — uxcell 2-pack | H carriage, 1 block per rail; correct for Vorlong Y extension, 2WD and AWD | ✅ Ordered 2026-08-08 |
| LDO Monolith CNC Gantry kit | LDO Systems | CNC-milled plates; 2WD/AWD capable | ✅ Ordered 2026-09-11 |
| Gates GT2 9mm belt | Bundled with gantry | Check length covers both AB belts (questions.md) | ✅ Ordered 2026-09-11 |
| Carbonara CF X-beam 350mm | — | Replaces the stock X extrusion | ✅ Received 2026-08-08 |
| Monolith CNC Z Joint Kit (LDO Motors) ×1 | West3D | Used instead of the printed Hybrid_V2_Z_joint a/b (decisions.md 2026-11-10) | ✅ On hand |
| Monolith CNC Belt Clamp (LDO Motors) ×1 | West3D | Fit location to be confirmed | ✅ On hand |

> **Deferred to Stage 4:** 4× S45R long-shaft motors (AWD), LRS-100-48, Leviathan Expansion Board, Fysetc CNC Shuttle, dderg XY joints. LDO Monolith CNC Gantry kit (CNC-milled) purchased 2026-09-11 and used now, in 2WD, for Stage 1 — see decisions.md 2026-09-11.

Frame hardware (Vorlong + DoomCube-2) sourced per input specs — see `frame-spec-vorlong.md` and `frame-spec-doomcube.md` in `/input/`.

## Printed parts to prepare before starting

Printer: **Bambu P2S**, hardened steel 0.4mm nozzle (structural CF parts) or 0.8mm HF nozzle (cosmetic/bulk).

**Structural spec (ASA-CF):** 8 walls, 8 top/bottom layers, 40% infill
**Cosmetic spec (ASA):** 4 walls, 4 top/bottom layers, 15% infill

| Part | Material | Nozzle | Notes |
|------|----------|--------|-------|
| DoomCube-2 corner blocks upper/lower (×4 each) | **ASA-CF** | 0.4 HS | Structural — frame + Z drive junction; high sustained load |
| Thunderbird Z drives (main + retainer A/B, ×4 sets; `print-staging/02-thunderbird-z-drives/`) | **ASA-CF** | 0.4 HS | Structural, motor mount under continuous belt tension. Replaces the DoomCube repo Z drive mounts (decisions.md 2026-11-10) |
| ~~Monolith Z-joints (Hybrid_V2_Z_joint a/b, 2x each)~~ | — | — | Not printed: the milled Monolith Z joints are used (decisions.md 2026-11-10) |
| X/Y endstop housings | **ASA** | 0.4 HS | Low load; plain ASA fine |
| DoomCube-2 panel frame edges and clips (Vorlong lengths, `print-staging/03-doomcube-panel-frame/`) | **ASA** | 0.8 HF | Not structural; use 0.8 HF to print fast |
| DoomCube-2 door hardware (hinges ×6, handles ×4, latches ×2) | **ASA** | 0.8 HF | Light duty; cosmetic — style TBD, see frame-spec-doomcube.md |
| Thunderbird Leaf skirts (main, accent, backing panel; `print-staging/09-thunderbird-leaf-skirts/`) | **ASA** | test first | Cosmetic. Replaces the stock Vorlong skirts, which don't fit the DoomCube frame. Test-print one leaf main before choosing the nozzle (2.2 mm ribs, 0.7 mm serrations) |
| Pulley alignment jig | **ASA** | 0.8 HF | Temporary assembly aid; not permanent. LDO_V2_FT_spacer and a printed Z-idler spacer are AWD-only — not needed for 2WD, do not print (see print-staging/README.md) |

> **Deferred to Stage 4 — do not print yet:** dderg XY joints (ABS-CF or ASA-CF), Fysetc CNC Shuttle mounts, AWD front/rear motor mounts, LDO_V2_FT_spacer — these are AWD-specific parts. The Monolith gantry plates and 2WD XY joints are CNC-milled parts from the LDO kit, not printed.

## Inputs

- [ ] Read: `/03-workspace/stage-01-frame-gantry-build/input/frame-spec-vorlong.md` — Vorlong extrusion part numbers, lengths, quantities
- [ ] Read: `/03-workspace/stage-01-frame-gantry-build/input/frame-spec-doomcube.md` — DoomCube-2 extrusion spec, printed parts list
- [ ] Read: `/03-workspace/stage-01-frame-gantry-build/input/frame-spec.md` — combined frame spec index and cost summary
- [ ] Read: `/01-reference/documentation/assembly-manual-overview.md` — assembly sequence and LDO deviations
- [ ] Read: `/01-reference/documentation/ldo-build-notes-faq.md` — page-by-page deviations from stock manual
- [ ] Read: `/01-reference/documentation/ldo-monolith-gantry-v2-batch-2-plus.pdf` — Monolith assembly (2WD front idlers p.16-22, rear mounts p.37-53, Z-joints p.56-58, XY joints p.70-82, X-beam p.96-98, belt path p.99). Replaces the stock manual's A/B drive, gantry and A/B belt sections
- [ ] Read: `/02-planning/decisions.md` — electronics architecture (48V rail, common ground, motor wiring)

## Process

1. Assemble Vorlong frame: 570mm Y extrusions (×6), 550mm gantry crossmembers (×2), per frame-spec-vorlong.md
2. Install DoomCube-2 vertical extrusions (4× HFSR5-404020-530); fit DoomCube corner blocks and Z mounts
3. Install Z drives (×4), Z idlers (BZI V2.4 — from kit), build plate, and bed assembly
4. Install Monolith gantry (CNC-milled kit) and 2WD XY joints per the LDO Monolith manual. Y rails go on the **inside** of the Y extrusions; titanium backers, if used, go on the **outside**, never on top (manual p.12)
5. Install stock LDO AB motors (from kit)
6. Route 9mm belts per 2WD belt path (Gates GT2 EPDM 9mm, bundled with Monolith gantry order)
7. Install 500mm MGN9H Y rails (uxcell — re-lube with high-temp grease before install)
8. Wire all Z motors, AB motors, bed, endstops — no toolhead yet
9. Install DoomCube-2 panels (DXF modified for Vorlong +100mm Y)
10. Power on; verify AB motors respond, QGL completes, 350mm XY travel confirmed

## Electronics architecture

```text
24V logic: LRS-200-24 (kit) → Leviathan v1.2 logic + all steppers (Z0–Z3, A, B)
48V rail: deferred to Stage 4
```

## Output

- Create: `/03-workspace/stage-01-frame-gantry-build/output/build-log.md`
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
| DoomCube panel DXFs | Modified + validated 2026-06-14. Final set in `01-reference/mods/doomcube-2/DXFs-350/`. SendCutSend-validated. Confirm Body1 ≡ Body2 before submitting. |
| 9mm belt length | Gates GT2 EPDM 9mm bundled with the Monolith gantry order, 2026-09-11 — used now for Stage 1's 2WD belt path. |
| dderg XY-joint mod source | Deferred to Stage 4 (AWD-specific). Source: Monolith UserMods repo (UserMods/dderg). Joints mount upside-down; −2mm front Y travel. |
| Fysetc CNC Shuttle | Deferred to Stage 4. In stock at Fabreeko and stealthchanger.com. |
