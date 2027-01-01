
# Frame Modification Spec — Index

**Status:** Vorlong extrusions and rails on hand. **The uprights change to 580 mm** (decisions.md 2026-12-30 and 2026-12-31) and are not ordered yet
**Constraint:** Full 350mm XYZ print volume must be preserved

This build uses two independent frame modifications. They affect different extrusions and can be reasoned about separately, but **panel orders and final extrusion orders must be reviewed together**.

---

## Mods

| Mod | File | Affects | Status |
|-----|------|---------|--------|
| Vorlong +100mm Y | [frame-spec-vorlong.md](frame-spec-vorlong.md) | 6× Y-direction A extrusions, 2× gantry crossmembers, 2× Y linear rails, belts, skirts, panels | Extrusions + rails ordered 2026-08-08 |
| DoomCube-2 | [frame-spec-doomcube.md](frame-spec-doomcube.md) | 4× vertical B extrusions (2020→404020), panels, printed parts | 530 mm verticals on hand, not used; 580 mm uprights to order; panel order not yet submitted |

---

## Key dependency: cleared 2026-06-14

The two mods were checked against each other before the first extrusion order. Still to order: the 580 mm uprights, the front door extrusions, and the back, side and door panels. The top, deck and bottom cover panels are on hold (`panels/README.md`).

1. ✅ Vorlong Y extension confirmed appropriately sized (Y=−71mm park → +100mm, ~29mm margin)
2. ✅ DoomCube DXFs sourced, modified for Vorlong depth, and SendCutSend-validated
3. ✅ Extrusion part numbers finalized against the official Vorlong BOM (`-TPW` tapped suffix on the 6 frame members; 2 gantry crossmembers + 4 DoomCube verticals plain)

### Extrusion BOM

| P/N | Length | Qty | Role | Ends | Supplier |
|-----|--------|-----|------|------|----------|
| `HFSB5-2020-570-TPW` | 570mm | 6 | Y frame sides (×4) + bed rails (×2) | tapped both ends | Misumi |
| `HFSB5-2020-550` | 550mm | 2 | gantry Y-rail crossmembers | plain (roll-in T-nut) | Misumi |
| `HFSR5-404020-580` | 580mm | 4 | DoomCube-2 verticals, **to order** | plain, rounded 404020 | Misumi |
| `HFSB5-2020-580-AP10-BP100-CP290-DP480-EP570` | 580mm | 4 | 2020 uprights nested in the verticals, **to order** | access holes drilled by Misumi; check positions, faces and size before ordering | Misumi |
| `HFSB5-2020-578-LCP-RCP` | 578mm | 2 | front door uprights, **to order** | wrench hole near each end (7.35 mm, both directions) for the crossbar screws | Misumi |
| `HFSB5-2020-428-TPW` | 428mm | 2 | front door crossbars, top and bottom, **to order** | tapped both ends | Misumi |
| MGN9H 500mm rail | 500mm | 2 | Y linear rails | H carriage | uxcell via Amazon (ordered 2026-08-08) + high-temp re-lube |

**Keep from LDO kit (do not order):** 4× 470mm A (X-direction top/bottom frame), 1× 430mm D, 1× 340mm E. The 4× 530mm B verticals and the 4 rounded 530 mm ones are spares now: 580 mm uprights replace them. Stock 6× 470 Y and 2× 450 gantry → set aside as surplus.
**Hardware:** 16× M5×16 BHCS + 16× roll-in M5 T-nuts (gantry crossmembers + panel mounting).
**Finish:** mixed — black new extrusions + grey LDO stock X-members (no extra extrusions ordered).
