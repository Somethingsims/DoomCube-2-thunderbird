
# Frame Modification Spec — Index

**Status:** Order-ready (2026-06-14) — both mods reviewed together; clearance + panels + extrusion P/Ns resolved
**Constraint:** Full 350mm XYZ print volume must be preserved

This build uses two independent frame modifications. They affect different extrusions and can be reasoned about separately, but **panel orders and final extrusion orders must be reviewed together**.

---

## Mods

| Mod | File | Affects | Status |
|-----|------|---------|--------|
| Vorlong +100mm Y | [frame-spec-vorlong.md](frame-spec-vorlong.md) | 6× Y-direction A extrusions, 2× gantry crossmembers, 2× Y linear rails, belts, skirts, panels | Extrusions + rails ordered 2026-08-08 |
| DoomCube-2 | [frame-spec-doomcube.md](frame-spec-doomcube.md) | 4× vertical B extrusions (2020→404020), panels, printed parts | Extrusions ordered 2026-08-08; panel order not yet submitted |

---

## Key Dependency — CLEARED (2026-06-14)

Both blocking items are resolved, so extrusions and panels can now be ordered together:

1. ✅ Vorlong Y extension confirmed appropriately sized (Y=−71mm park → +100mm, ~29mm margin)
2. ✅ DoomCube DXFs sourced, modified for Vorlong depth, and SendCutSend-validated
3. ✅ Extrusion part numbers finalized against the official Vorlong BOM (`-TPW` tapped suffix on the 6 frame members; 2 gantry crossmembers + 4 DoomCube verticals plain)

### Order-ready extrusion BOM

| P/N | Length | Qty | Role | Ends | Supplier |
|-----|--------|-----|------|------|----------|
| `HFSB5-2020-570-TPW` | 570mm | 6 | Y frame sides (×4) + bed rails (×2) | tapped both ends | Misumi |
| `HFSB5-2020-550` | 550mm | 2 | gantry Y-rail crossmembers | plain (roll-in T-nut) | Misumi |
| `HFSR5-404020-530` | 530mm | 4 | DoomCube-2 verticals | plain, rounded 404020 | Misumi |
| MGN9H 500mm rail | 500mm | 2 | Y linear rails | H carriage | uxcell via Amazon (ordered 2026-08-08) + high-temp re-lube |

**Keep from LDO kit (do not order):** 4× 470mm A (X-direction top/bottom frame), 1× 430mm D, 1× 340mm E. Stock 6× 470 Y, 2× 450 gantry, 4× 530 B verticals → set aside as surplus.
**Hardware:** 16× M5×16 BHCS + 16× roll-in M5 T-nuts (gantry crossmembers + panel mounting).
**Finish:** mixed — black new extrusions + grey LDO stock X-members (no extra extrusions ordered).
