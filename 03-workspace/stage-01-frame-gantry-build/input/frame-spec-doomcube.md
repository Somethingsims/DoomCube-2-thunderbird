# Frame Mod — DoomCube-2
**Status:** 580 mm uprights to order (decisions.md 2026-12-30); the 530 mm ones bought 2026-08-08 are not used. The rounded profile comes clear anodized and gets painted black. SendCutSend order not yet submitted  
**Mod:** DoomCube-2 (FrankenVoron)  
**Reference:** https://github.com/FrankenVoron/DoomCube-2  
**Build size:** 350mm, confirmed supported  
**Extrusion profile:** HFSR5-404020-580 (rounded 404020, not square 4040)

---

## What DoomCube Changes

DoomCube-2 adds larger 404020 rounded extrusions around the 4 vertical corner uprights (B extrusions). The rounded profile is L-shaped, and the stock 2020 upright stays in the build, nested in its inside corner. This is **completely independent** of the Vorlong mod — different extrusions are affected by each.

| Component | Stock V2.4 | DoomCube-2 | Change |
|-----------|-----------|------------|--------|
| Vertical B extrusions (×4) | HFSB5-2020-530 (2020, 530mm) | New 2020, 580mm, **plus** **HFSR5-404020-580** (404020 rounded, 580mm) around it | Rounded profile added; both 50 mm longer; Misumi drills the 2020 |
| Y-direction A extrusions (×4) | 470mm 2020 | 570mm 2020 (Vorlong) | Unchanged by DoomCube |
| All other horizontals | Unchanged | Unchanged | — |

---

## Joining the rounded and 2020 uprights

Source: DoomCube-2 README (BOM note) and its photos `404020-1.jpg`, `404020-2.jpg`. Added 2026-12-28.

- Each 2020 upright sits in the inside corner of a rounded upright and touches it on two faces.
- Per joint: an M5 button head screw with its head in the 2020's slot, threaded into an M5 T-nut in the rounded upright's slot. The hex key reaches the head through an access hole drilled through the 2020 from the opposite side. An M5 socket head is too tall for the slot.
- **Misumi drills the holes** (user, 2026-12-31). DoomCube gives no hole count or positions. The part configured on 2026-12-30 is `HFSB5-2020-580-AP10-BP100-CP290-DP480-EP570`, which reads as holes at 10, 100, 290, 480 and 570 mm. Before ordering, check against Misumi's drawing that the holes are on the right faces for both sides of the joint and that the hex key fits [UNVERIFIED]. The earlier plan was 3 joints per face, 6 per upright, 24 in total. Screw length: M5x6 or M5x8, not M5x10. Scaled from DoomCube's photo, the 2020 lip is about 1.9 mm and the slot about 5.8 mm deep, so anything over about 7.5 mm bottoms out before it clamps [estimate, measure both with calipers]. The 530 mm uprights on hand can be used to measure the slots.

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
| `back-panel.dxf` | 1 | 457.9 × 577.8 | none (X-Z plane) | plain, one sheet (2026-12-30) |
| `side-panel.dxf` | 2 (one per side) | 557.9 × 577.8 | +100 depth | plain, one sheet (2026-12-30) |
| `top-panel.dxf` (DeckPanelTop) | 2 | 558 × 458 | +100 depth | 4 corner notches + square notch breaking back edge |
| `deck-panel.dxf` (DeckPanelBottom) | 1 | 558 × 458 | +100 depth | 4 corner notches + Ø12 round hole at back (84mm from edge) |
| `door.dxf` | 2 | 416 × 527.8 | none (X-Z plane) | plain |

> **Panels are double-skinned** — each panel position = 2 stacked sheets in the CAD (`Panels` component has Body1 + Body2), except the back, sides and bottom deck, which are one sheet each since 2026-12-30, hence qty = 8 sheets total. Heights are for the 580 mm uprights (decisions.md 2026-12-30). Good for hot-chamber insulation (Nylon / PA-CF). Material: ACM 3mm black for solid panels, Polycarbonate 3mm clear for the door. SendCutSend validated all files at correct mm + closed paths.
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

> Updated 2026-12-25: only the SendCutSend order is still open. Current panel list: `01-reference/mods/doomcube-2/DXFs-350/README-vorlong-cutlist.md` (9 sheets with the bottom cover).

| Item | Action |
|------|--------|
| DXF modifications | Back, side and door are ready. Top, deck and bottom cover are on hold (cut list). Order not submitted |
| Extrusion choice confirmed | Rounded HFSR5-404020-580 selected. The rounded profile needs no machining; Misumi drills the access holes in the 2020 uprights nested in it |
| Skirt style | **Resolved:** Thunderbird Leaf skirts |
| Door hardware | **Resolved:** Misumi HHPSN5 metal hinges plus the DoomCube printed handle |
| Front clearance sizing | **Resolved:** Vorlong +100 mm; those extrusions are on hand |
| Panel clip / 4040 groove fastener spec | **Resolved (2026-08-14)** — DoomCube-2 repo has no unique fastener BOM; README defers to standard Voron 2.4 hardware (M3 heat-sets, M3 SHCS) for all panel clips. Fully covered by LDO kit BOM + on-hand inventory (see `01-reference/purchases/tools-consumables-inventory.md`). Only discrete spec in repo: door hinges are Misumi HHPSN5-SET (silver) or HHPBSN5-SET (black), qty 2 each — needed only if skipping printed hinges. |
