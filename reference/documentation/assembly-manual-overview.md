# Voron 2.4 R2 Assembly Manual — Overview
Source: `Assembly_Manual_2.4r2.pdf` — Version 2023-07-04

Use this alongside the LDO Build Notes (`ldo-build-notes-faq.md`) which overrides specific pages.

---

## Table of Contents (with page numbers)
| Section | Start Page |
|---------|-----------|
| Introduction | 4 |
| Hardware | 7 |
| Frame | 12 |
| Z Drives and Idlers | 22 |
| Build Plate | 52 |
| A/B Drives and Idlers | 62 |
| Gantry | 82 |
| Z Axis | 108 |
| A/B Belts | 124 |
| Stealthburner | 146 |
| Electronics | 148 |
| Controller | 174 |
| Wiring | 180 |
| Skirts | 212 |
| Panels | 240 |
| Next Steps | 260 |

> **[Build note]** The Stealthburner section (p146+) covers the stock Stealthburner body — **follow this section** with the deviations below for the Rapido 2 Plus UHF hotend and G2E. Rapidoburner was dropped 2026-05-30 (decisions.md).
>
> **[Build note — gantry]** A/B Drives and Idlers (p62), Gantry (p82) and A/B Belts (p124) are replaced by the LDO Monolith manual (`ldo-monolith-gantry-v2-batch-2-plus.pdf`), built in 2WD for Stage 1.
>
> **[Build note: frame, Z drives, panels]** Updated 2027-01-01. The Z drives (p22) use DoomCube mains and retainers, upside down under the bottom frame extrusions, with DoomCube's printed Z idlers at the top. DoomCube's panel frame replaces the stock deck supports and panel clips (p240), the Leaf skirts replace the stock skirts (p212), and an umbilical replaces the drag chains (p194-195). Parts per corner: `03-workspace/stage-01-frame-gantry-build/output/print-staging/README.md`.
>
> **Rapido 2 Plus UHF assembly note:** The Plus UHF variant requires the Phaetus adapter nut (same part used for Rapido 1 UHF volcano nozzles) — this is included with the hotend. The official Stealthburner printhead README documents the standard HF variant only; refer to Phaetus documentation for Plus UHF-specific assembly. Install heatsink in correct orientation (rotate ±120° via grub screw if needed) before mounting to Stealthburner ducts.

---

## Printed Parts Guidelines (from manual, p4)

| Setting | Value |
|---------|-------|
| Material | **ABS** (required — chamber temps will deform PLA/PETG) |
| Layer height | 0.2mm |
| Extrusion width | Forced 0.4mm |
| Infill type | Grid, Gyroid, Honeycomb, Triangle, or Cubic |
| Infill | 40% |
| Wall count | 4 |
| Solid top/bottom layers | 5 |

**ASA** is an acceptable ABS alternative. Do not use PLA, PETG, or PC for Voron structural parts.

---

## STL File Naming Convention
| Convention | Meaning |
|-----------|---------|
| No prefix (e.g. `z_joint_lower_x4.stl`) | Primary color |
| `[a]_` prefix (e.g. `[a]_tensioner_left.stl`) | Accent color |
| `_x4` suffix | Quantity required (print 4 of this part) |

---

## Print It Forward (PIF)
If you don't have access to an ABS-capable printer to print your Voron parts, the VORON community runs a **Print It Forward** program. Approved community members can print a functional part set for you.  
Find it on the Voron Discord: https://discord.gg/voron

---

## Assembly Sequence Summary
Follow manual sections in order. Cross-reference LDO Build Notes at each step.

1. **Frame** (p12) — assemble extrusions, verify squareness. T-nut note: pre-load or test-fit before joining.
2. **Z Drives and Idlers** (p22) — 4× Z motors, pulleys, idlers.
3. **Build Plate** (p52) — magnetic bed, heater pre-applied (skip p55–56), flex plate.
4. **A/B Drives and Idlers** (p62) — **replaced by the LDO Monolith manual** (2WD front idlers + rear mounts).
5. **Gantry** (p82) — **replaced by the LDO Monolith manual.** Y rails go on the inside of the Y extrusions; backers on the outside (Monolith p.12). LDO's p88 note (skip the end rail holes) — check it against the Monolith rail layout before relying on it.
6. **Z Axis** (p108) — Z carriages, bed mount. Gantry set per p114–116 order.
7. **A/B Belts** (p124) — **replaced by the LDO Monolith manual** (flipped 9mm belt path, p.99).
8. **Toolhead** (p146+) — Follow the Stealthburner section with G2E and Rapido 2 Plus UHF deviations (see build note above).
9. **Electronics** (p148) — electronics bay layout. Use LDO wiring guide, not manual wiring pages.
10. **Controller** (p174) — Leviathan placement per LDO guide.
11. **Wiring** (p180) — follow LDO wiring guide. Keep cable chain wires loose (p194–195).
12. **Skirts** (p212) — front/rear skirts, power inlet.
13. **Panels** (p240) — acrylic and PC panels.
14. **Next Steps** (p260) — Klipper setup, calibration.

---

## Getting Help
- **Voron Discord:** https://discord.gg/voron — post in the relevant channel
- **LDO Discord channel:** `#ldo_motors` on the Voron Discord
- Check Discord before stopping on a problem — most issues are documented there
