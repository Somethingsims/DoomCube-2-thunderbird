# Stage 1 Build Log: Frame + Gantry Build

**Printer:** Voron 2.4 R2 - 350mm
**Frame spec:** Vorlong +100mm Y + DoomCube-2 vertical extrusions
**Gantry:** LDO Monolith CNC Gantry (CNC-milled plates), 2WD configuration
**Build start date:** TBD
**Status:** As of 2026-09-11, Stage 1 builds directly on the Monolith gantry in 2WD (stock LDO gantry step skipped — see decisions.md 2026-09-11). AWD drivetrain electronics (Leviathan Expansion Board, 48V, dderg joints, shuttle) remain deferred to Stage 4.

---

## Sourcing Status

### LDO Kit

| Item | Status | Notes |
|------|--------|-------|
| LDO Voron 2.4 R2 350mm kit | Received | Base kit in hand |
| Galileo 2 G2E | Received | In West3D |
| Titanium backers | Received | In West3D |
| Nitehawk SB | In kit | Confirm revision during assembly |
| Leviathan v1.2 | In kit | Confirm revision during assembly |
| BFI + BZI V2.4 idlers | In kit, not used | Free add-on. Monolith has its own 2WD front idlers, and DoomCube's printed Z idlers replace the Z idlers (decisions.md 2026-12-23) |

### Stage 1 Frame Hardware

| Item | Status | Notes |
|------|--------|-------|
| Vorlong extrusions | On hand (confirmed 2026-12-25) | Misumi, Elk Grove IL; HFSB5-2020-570-TPW-SC ×6, HFSB5-2020-550-SC ×2. See `input/frame-spec-vorlong.md` |
| 580 mm uprights | **To order** | Misumi: HFSR5-404020-580 ×4 (clear anodize, to be painted black) and `HFSB5-2020-580-AP10-BP100-CP290-DP480-EP570` ×4, access holes drilled by Misumi. See `input/frame-spec-doomcube.md` |
| Front door extrusions | **To order** | Misumi: `HFSB5-2020-578-LCP-RCP` ×2 and `HFSB5-2020-428-TPW` ×2. Not in the June cart or the LDO kit. See `input/frame-spec-doomcube.md` |
| 530 mm DoomCube-2 verticals | On hand, not used | HFSR5-404020-530-SC ×4, replaced by the 580 mm ones (decisions.md 2026-12-30) |
| 500mm MGN9H Y rails | On hand (confirmed 2026-12-25) | uxcell 2-pack via Amazon; H carriage, one block per rail confirmed |
| Custom panels | Not ordered | Back, sides and door DXFs are ready; top, deck and bottom cover are on hold (cut list). Confirm the final order before cutting |

### Stage 1 Gantry Hardware

| Item | Status | Notes |
|------|--------|-------|
| LDO Monolith CNC Gantry kit (CNC-milled, 2WD/AWD capable) | On hand (confirmed 2026-12-25) | LDO Systems. Building in 2WD for Stage 1. See decisions.md 2026-09-11. |
| Gates GT2 EPDM 9mm belt | On hand (confirmed 2026-12-25) | Bundled with gantry order |
| Carbonara Carbon Fiber X-Beam (350mm, Purple) | Received 2026-08-08 | Installs on Monolith gantry now (previously open, resolved — questions.md #18) |
| Monolith CNC Z Joint Kit by LDO Motors (×1) | On hand | West3D. Used instead of the printed Hybrid_V2_Z_joint a/b (decisions.md 2026-11-10) |
| Monolith CNC Belt Clamp by LDO Motors (×1) | On hand | West3D. Goes on the X carriage (questions.md) |

### Deferred to Stage 4

| Item | Status | Notes |
|------|--------|-------|
| 48V PSU | Deferred | Stage 4 |
| Leviathan Expansion Board | Deferred | Stage 4 |
| dderg XY joints | Deferred | Do not print yet — AWD/Fysetc shuttle specific |
| AWD front/rear motor mounts | Deferred | Stage 4 — 2WD front idlers used for Stage 1 |
| Fysetc CNC shuttle | Deferred | Stage 4 |

---

## Pre-Build Checklist

### Finishing prep

- [ ] Order the 580 mm uprights with the holes drilled by Misumi, after checking the hole positions (see `input/frame-spec-doomcube.md`). Don't drill the 530 mm ones
- [ ] Paint the 4 rounded 580 mm uprights (HFSR5-404020-580) black before frame assembly

### Printed parts for Stage 1

> The master list with status is `print-staging/README.md`; retired parts are in `retired/README.md`. All black ABS (decisions.md 2026-12-21). Line-by-line progress: `stage-1-print-checklist.xlsx` (project root).

- [x] DoomCube corners: blocks, base accents x8, lower caps x4, upper caps x4 (ABS; dry-fit pending)
- [x] Z drives: DoomCube mains and retainers, stock R2 motor mounts x4 and belt tensioners x4 (ABS)
- [x] Build tools: squaring jig x4, Z locks x3, tension meter, stock pulley jig (ABS)
- [x] DoomCube Z idlers (`print-staging/01-frame-and-gantry`), before frame assembly
- [x] Monolith FT spacers x2 and X/Y endstop housings (`print-staging/01-frame-and-gantry`), before gantry install
- [x] Monolith 9 mm pulley alignment helper (`print-staging/01-frame-and-gantry`)
- [x] Electronics bay: PSU brackets x2, deck spacers x4, WAGO DIN mount, power inlet panel, bottom cover posts x6 (`print-staging/02-electronics-bay`)
- [x] DoomCube Z belt covers (`print-staging/03-belt-covers-and-door-handle`)
- [x] Redesigned Z drive mains x4 (`print-staging/01-frame-and-gantry`)
- [ ] DoomCube panel frame, bottom flanges only for now (`print-staging/05-panel-skirt-flanges-0.8`, `06-panel-inner-frames-0.8`, `07-door-frame-0.8`)
- [x] Door handle (`print-staging/03-belt-covers-and-door-handle`)
- [ ] Thunderbird Leaf skirts (`print-staging/08-leaf-skirts`; print `04-leaf-skirt-test` first; top pieces on hold)

### Keep out of this stage

- [ ] Do not print dderg XY joints yet (AWD, Stage 4)
- [ ] Do not print AWD front motor mounts yet (Stage 4)
- [ ] Do not wire 48V yet
- [ ] Do not install Leviathan Expansion Board yet

---

## Assembly Log

### Phase 1 - Frame Assembly

- [ ] Assemble frame with Vorlong 570mm Y extrusions and 550mm gantry crossmembers
- [ ] Bolt each 2020 upright into its rounded vertical, then install them with the DoomCube corner blocks
- [ ] Verify squareness
- [ ] Install the Z drives, with the 4 redesigned mains (`print-staging/01-frame-and-gantry/z_drive_main_a/b_bottom_x2.stl`, printed), upside down under the bottom frame extrusions
- [ ] Install the DoomCube Z idlers at the top corners (stock R2 Z idler hardware)
- [ ] Install MGN9H 500mm Y rails on the inside of the Y extrusions (Monolith layout, manual p.12); backers on the outside

**Issues / deviations:** *(none yet)*

---

### Phase 2 - Bed Assembly

- [ ] Install build plate and magnetic pad
- [ ] Mount heater bed
- [ ] Wire bed thermistor and heater, leaving toolhead-related connectors staged

**Issues / deviations:** *(none yet)*

---

### Phase 3 - Monolith Gantry (2WD) + Electronics

- [ ] Install Monolith gantry plates and 2WD XY joints (right/left, per manual p.70-82)
- [ ] Install Monolith 2WD front idlers (p.16-22) and rear mounts (p.37-53)
- [ ] Install Carbonara Carbon Fiber X-Beam (p.96-98)
- [ ] Route 9mm belts per 2WD belt path (manual p.99)
- [ ] Mount Leviathan v1.2 in the electronics bay
- [ ] Wire 24V logic, AB motors, Z motors, endstops, and bed components

**Issues / deviations:** *(none yet)*

---

### Phase 4 - Panels + Finishing

- [ ] Install DoomCube-2 panels
- [ ] Install Thunderbird Leaf skirts
- [ ] Install DoomCube door hardware

**Issues / deviations:** *(none yet)*

---

### Phase 5 - Commissioning (no toolhead)

- [ ] Flash Katapult + Klipper to Leviathan via USB
- [ ] Add a basic Stage 1 printer.cfg for the 2WD Monolith gantry (no toolhead)
- [ ] Power on and verify no smoke or firmware errors
- [ ] Home X and Y
- [ ] Run QGL
- [ ] Verify full 350mm XY travel

**Issues / deviations:** *(none yet)*

---

## Issues Log

| # | Phase | Description | Resolution | Status |
|---|-------|-------------|------------|--------|
| 1 | Sourcing | DoomCube vertical extrusion (HFSR5-404020-530-SC) ordered in Clear Anodize; rest of new frame extrusions are Black Anodize | Black Anodize is not offered by Misumi for the HFSR5-404020 R-shaped profile — Clear was the only finish option. Will paint the 4 verticals after delivery to match the black frame. The same applies to the 580 mm replacements. | Resolved — paint post-delivery |

---

## Acceptance Criteria (from PRD Stage 1)

| Criterion | Status |
|-----------|--------|
| AB motors respond to movement commands | Pending |
| QGL completes without error | Pending |
| Full 350mm XYZ travel confirmed | Pending |
| No mechanical binding on any axis | Pending |
