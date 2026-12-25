# Frame Mod — DoomCube-2
**Status:** Extrusions ordered 2026-08-08 (Misumi, clear anodize, to be painted black). Panel DXFs final; SendCutSend order not yet submitted  
**Mod:** DoomCube-2 (FrankenVoron)  
**Reference:** https://github.com/FrankenVoron/DoomCube-2  
**Build size:** 350mm, confirmed supported  
**Extrusion profile:** HFSR5-404020-530 (rounded 404020, not square 4040)

---

## What DoomCube Changes

DoomCube-2 replaces the 4 vertical corner uprights (B extrusions) with larger 404020 extrusions. This is **completely independent** of the Vorlong mod — different extrusions are affected by each.

| Component | Stock V2.4 | DoomCube-2 | Change |
|-----------|-----------|------------|--------|
| Vertical B extrusions (×4) | HFSB5-2020-530 (2020, 530mm) | **HFSR5-404020-530** (404020 rounded, 530mm) | Profile upgrade |
| Y-direction A extrusions (×4) | 470mm 2020 | 570mm 2020 (Vorlong) | Unchanged by DoomCube |
| All other horizontals | Unchanged | Unchanged | — |

---

## Panels — DoomCube + Vorlong Combined

DoomCube's panel system uses the 4040 groove to mount panels — not the standard Voron clip system. Panel dimensions also shift because the 4040 profile is wider than 2020.

With Vorlong applied, panels must account for both:
1. DoomCube mounting geometry (4040 groove — use DoomCube DXF files as base)
2. Vorlong +100mm Y extension (DXFs need Y dimension updated before cutting)

**Do NOT use standard Voron panel dimensions for any panel.**

### Which panels extend — the rule

Vorlong extends the **Y axis** (front-to-back depth). A panel only changes if its geometry includes the Y dimension:

- **Horizontal panels** (X-Y plane — top cover, bottom cover, both decks): Y is their depth → **+100mm**.
- **Side panels** (Y-Z plane — left/right): their width *is* the Y depth → **+100mm**.
- **Back and door panels** (X-Z plane — width is the X axis): Vorlong does **not** touch X → **no change**.

**Final modified DXFs (done 2026-06-14)** in `01-reference/mods/doomcube-2/DXFs-350/`; originals preserved in `archive/`. The repo ships one shared `side_back` rectangle for sides + back, and a stray plain `cover_panel_topbottom` that is **not** a panel in the CAD (dropped). Five panel files cut from coordinates edited directly (not scaled): +100mm applied to the **depth** axis only.

| Panel (final file) | Qty (sheets) | Size (mm) | Vorlong | Cutouts |
|--------------------|--------------|-----------|---------|---------|
| `back-panel.dxf` | 2 | 457.9 × 527.8 | none (X-Z plane) | plain |
| `side-panel.dxf` | 4 (2 panels × 2) | 557.9 × 527.8 | +100 depth | plain |
| `top-panel.dxf` (DeckPanelTop) | 2 | 558 × 458 | +100 depth | 4 corner notches + square notch breaking back edge |
| `deck-panel.dxf` (DeckPanelBottom) | 2 | 558 × 458 | +100 depth | 4 corner notches + Ø12 round hole at back (84mm from edge) |
| `door.dxf` | 2 | 418 × 477.8 | none (X-Z plane) | plain |

> **Panels are double-skinned** — each panel position = 2 stacked sheets in the CAD (`Panels` component has Body1 + Body2), hence qty = 12 sheets total. Good for hot-chamber insulation (Nylon / PA-CF). Material: ACM 3mm black for solid panels, Polycarbonate 3mm clear for the door. SendCutSend validated all files at correct mm + closed paths.
>
> **Corrections log:** (2026-06-11) bottom/decks are horizontal and extend; back is X-Z and does not. (2026-06-14) the depth axis on the decks is the drawing **X** axis, not Y — extend X. The repo `cover_panel_topbottom` is a plain square with no cutouts and is not used; the cutout panels are the two decks. Door (418×477.8) is a single inset front door, smaller than the rear panel.

---

## Printed Parts Required

DoomCube-2 has ~136 STLs. Required for this build (filter for 350mm + 404020 profile):

- Z drive mounts (DoomCube-specific, ×4 sets)
- Corner blocks — upper (×4) and lower (×4)
- Skirt choice: **Hexagon**, Blank, Bruag, or Slotted (defer style decision until after tuning)
- Panel frame edges and clips for 4040 groove system
- Door hardware: hinges (×6), handles (×4), latches (×2)

> Print in ABS or ASA. Skirt parts: 0.3mm layer height, 20% infill per DoomCube repo recommendation. All others: standard 0.2mm / 40% infill.

> Door hinges: printed or Misumi HHPSN5-SET metal hinges. Style decision — defer.

---

## StealthChanger Clearance — Confirmed Non-Issue

DoomCube skirts are at the **base** of the printer. ModularDock mounts at **gantry height** on the front X extrusion. These are different vertical zones — no interference between DoomCube aesthetics and the toolchanger dock system.

---

## Open Items Before Ordering

> Updated 2026-12-25: only the SendCutSend order is still open. Current panel list: `01-reference/mods/doomcube-2/DXFs-350/README-vorlong-cutlist.md` (13 sheets with the bottom cover).

| Item | Action |
|------|--------|
| DXF modifications | **Done.** Files are final; order not submitted |
| Extrusion choice confirmed | Rounded HFSR5-404020-530 selected (no machining required) |
| Skirt style | **Resolved:** Thunderbird Leaf skirts |
| Door hardware | **Resolved:** Misumi HHPSN5 metal hinges plus the DoomCube printed handle |
| Front clearance sizing | **Resolved:** Vorlong +100 mm; extrusions ordered 2026-08-08 |
| Panel clip / 4040 groove fastener spec | **Resolved (2026-08-14)** — DoomCube-2 repo has no unique fastener BOM; README defers to standard Voron 2.4 hardware (M3 heat-sets, M3 SHCS) for all panel clips. Fully covered by LDO kit BOM + on-hand inventory (see `01-reference/purchases/tools-consumables-inventory.md`). Only discrete spec in repo: door hinges are Misumi HHPSN5-SET (silver) or HHPBSN5-SET (black), qty 2 each — needed only if skipping printed hinges. |
