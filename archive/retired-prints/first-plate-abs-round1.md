# First Plate — ABS Round 1 (fit-check, pre-ASA-CF)

> **2026-12-21:** the ASA-CF reprint is dropped (decisions.md). The corner blocks printed here are the final parts if they pass the dry-fit. ASA-CF steps below are history.

**Created:** 2026-09-13
**Purpose:** first print round for the Phase 1 structural frame parts, in ABS, to validate fit against the extrusions and Z-drive hardware before committing ASA-CF. Once fit is confirmed, reprint this same set in the final material (ASA-CF) per `print/README.md`.

Printer: **Bambu P2S**. Print settings: same as the final-material spec below — only the material changes for this round (ABS instead of ASA-CF). Keep nozzle/walls/infill identical so the fit-check is representative of the final parts.

**Settings:** 0.4mm hardened steel nozzle, 8 walls, 8 top/bottom layers, 40% infill.

**Status (2026-09-26): PRINTED.** All 20 pieces below printed in ABS at **8 walls / 8 top / 8 bottom / 45% infill** (45%, not the 40% planned). The 08-build-tools set was also printed in the same ABS profile. Fit-check (below) not yet done. ASA-CF production reprint still pending. Decide whether it uses 40% or 45% infill.

---

## Parts on this plate

### 01-doomcube-corners — structural blocks only (8 pcs)

| File | Qty |
|---|---|
| lower_corner_x4.stl | 4 |
| upper_corner_x4.stl | 4 |

The `[a]_lower_corner_cap`, `[a]_upper_corner_cap`, and `[a]_corner_base_accent` pieces from this folder are **not on this plate**. They were first described here as cosmetic shrouds that don't affect fit, which is wrong for two of them (corrected 2026-09-30 from the Thunderbird CAD):

- `[a]_corner_base_accent` (42 × 42 × 5 mm, ×8): a spacer between each corner block and the end of the extrusions. It sets the height of every corner block, so it is **required**, and the fit-check isn't complete without it.
- `[a]_lower_corner_cap` (11 mm, ×4): the foot's M5×30 passes through foot, cap and lower block, so the printer stands on it. **Required.**
- `[a]_upper_corner_cap` (11 mm, ×4): tops the upper blocks. Looks cosmetic.

The `[a]` prefix only means accent colour. Print the base accents and lower caps before the dry-fit.

### 02-doomcube-z-drive-mounts (8 pcs)

| File | Qty |
|---|---|
| z_drive_main_a_x2_doom.stl | 2 |
| z_drive_main_b_x2_doom.stl | 2 |
| z_drive_retainer_a_x2_doom.stl | 2 |
| z_drive_retainer_b_x2_doom.stl | 2 |

### 05-monolith-z-joints (4 pcs)

| File | Qty |
|---|---|
| Hybrid_V2_Z_joint_a.stl | 2 |
| Hybrid_V2_Z_joint_b.stl | 2 |

**Total: 20 pieces.** Split across as many Bambu Studio plates as needed to fit the P2S bed — group by part family above if it has to be split, so a failed/reprinted plate doesn't mix families.

---

## Not on this plate (by design)

- Corner caps and base accents from 01-doomcube-corners. Base accents and lower caps are in the load path (see above) and are needed for the dry-fit; the upper caps are cosmetic.
- Cosmetic/panel parts (03-doomcube-panel-frame, 04-vorlong-skirts, 07-deck-supports) — deferred to a later plate; not part of the Phase 1 fit-check.
- Build tools (08-build-tools) — these are assembly aids, not reprinted in final material, so they don't belong in an "ABS round 1 vs. final material" plate. Print separately, whenever convenient before frame assembly.
- Anything in the deferred-to-Stage-4 list (dderg joints, AWD motor mounts, LDO_V2_FT_spacer) — do not print.

## After printing

- [ ] Dry-fit corner blocks + caps on the DoomCube-2 verticals and frame extrusions
- [ ] Dry-fit Z-drive mounts on the Z motors + BZI V2.4 idlers
- [ ] Dry-fit Monolith Z-joints with M5×30 spacers and M3×16 LP SHCS clamp screws (8× M3 heat-set inserts required — see `build/stage-1-frame-gantry.md`)
- [ ] Note any dimensional or tolerance issues here before reprinting in ASA-CF
- [ ] Once fit is confirmed, requeue this same 20-piece list in ASA-CF as the production set
