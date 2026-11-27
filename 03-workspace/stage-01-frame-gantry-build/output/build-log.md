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
| BFI + BZI V2.4 idlers | In kit | Free add-on with order |

### Stage 1 Frame Hardware

| Item | Status | Notes |
|------|--------|-------|
| Vorlong extrusions | Ordered 2026-08-08, ships 08/12/2026 | Misumi, Elk Grove IL; HFSB5-2020-570-TPW-SC ×6, HFSB5-2020-550-SC ×2. See `input/frame-spec-vorlong.md` |
| DoomCube-2 vertical extrusions | Ordered 2026-08-08, ships 08/12/2026 | Misumi, Elk Grove IL; HFSR5-404020-530-SC ×4 — Clear Anodize (only finish Misumi offers for this profile); will be painted black post-delivery. See `input/frame-spec-doomcube.md` |
| 500mm MGN9H Y rails | Ordered 2026-08-08 | uxcell 2-pack via Amazon; H carriage, one block per rail confirmed |
| Custom panels | DXFs ready / quote pending submission | Confirm final order before cutting |

### Stage 1 Gantry Hardware

| Item | Status | Notes |
|------|--------|-------|
| LDO Monolith CNC Gantry kit (CNC-milled, 2WD/AWD capable) | Ordered 2026-09-11 | LDO Systems. Building in 2WD for Stage 1. See decisions.md 2026-09-11. |
| Gates GT2 EPDM 9mm belt | Ordered 2026-09-11 | Bundled with gantry order |
| Carbonara Carbon Fiber X-Beam (350mm, Purple) | Received 2026-08-08 | Installs on Monolith gantry now (previously open, resolved — questions.md #18) |
| Monolith CNC Z Joint Kit by LDO Motors (×1) | On hand | West3D. Used instead of the printed Hybrid_V2_Z_joint a/b (decisions.md 2026-11-10) |
| Monolith CNC Belt Clamp by LDO Motors (×1) | On hand | West3D. Where it fits (Z belts or the toolhead carriage) to be confirmed |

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

- [ ] Paint the 4 DoomCube-2 vertical extrusions (HFSR5-404020-530-SC, Clear Anodize as shipped) black before or during frame assembly

### Printed parts for Stage 1

> Progress is tracked line by line in `stage-1-print-checklist.xlsx` (project root). As of 2026-09-26, all structural parts and build tools have been printed in **ABS, 8W/8T/8B, 45% infill** as the fit-check round (see `_removed-from-staging-2026-11-10/first-plate-abs-round1.md`). The current print set is `print-staging/README.md` (Thunderbird parts only, 2026-11-10). The ASA-CF production reprint is pending the fit-check.

- [~] DoomCube-2 corner blocks upper/lower (ABS fit-check printed; ASA-CF pending; accent caps/base accents not printed)
- [~] Z drives: DoomCube repo mounts printed in ABS for the fit-check; the ASA-CF set is the Thunderbird Z drives (`print-staging/02-thunderbird-z-drives/`), pending
- [ ] DoomCube-2 panel frame edges and clips (Vorlong-length centers exported from Thunderbird 2026-11-10, staged in `print-staging/03-doomcube-panel-frame/`)
- [ ] DoomCube-2 door hardware if using printed hardware
- [ ] Thunderbird Leaf skirts (`print-staging/09-thunderbird-leaf-skirts/`; test-print one leaf main first)
- [ ] Deck supports, 4mm (x8)
- [x] ~~Monolith Z-joints (Hybrid_V2_Z_joint a/b)~~ ABS fit-check printed; not reprinted: the milled Monolith Z joints are used (decisions.md 2026-11-10)
- [x] Assembly jigs / build tools (squaring jig x4, Z-locks x3, tension meter, pulley jig), ABS

### Keep out of this stage

- [ ] Do not print dderg XY joints yet — AWD/Fysetc shuttle specific, Stage 4
- [ ] Do not print AWD front/rear motor mounts or LDO_V2_FT_spacer yet — Stage 4
- [ ] Do not wire 48V yet
- [ ] Do not install Leviathan Expansion Board yet

---

## Assembly Log

### Phase 1 - Frame Assembly

- [ ] Assemble frame with Vorlong 570mm Y extrusions and 550mm gantry crossmembers
- [ ] Install DoomCube-2 vertical extrusions with DoomCube corner blocks
- [ ] Verify squareness
- [ ] Install Z drive motors and pulleys
- [ ] Install BZI V2.4 Z idlers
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
| 1 | Sourcing | DoomCube vertical extrusion (HFSR5-404020-530-SC) ordered in Clear Anodize; rest of new frame extrusions are Black Anodize | Black Anodize is not offered by Misumi for the HFSR5-404020 R-shaped profile — Clear was the only finish option. Will paint the 4 verticals after delivery to match the black frame. | Resolved — paint post-delivery |

---

## Acceptance Criteria (from PRD Stage 1)

| Criterion | Status |
|-----------|--------|
| AB motors respond to movement commands | Pending |
| QGL completes without error | Pending |
| Full 350mm XYZ travel confirmed | Pending |
| No mechanical binding on any axis | Pending |
