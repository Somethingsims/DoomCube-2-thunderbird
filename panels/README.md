# DoomCube-2 350mm panels: cut list for Vorlong +100mm Y and the 580 mm frame

DXFs for the Vorlong +100mm Y build. **Updated 2026-12-30 for the 580 mm uprights:** back and side are 50 mm taller and the door 48 mm, the back and sides are now one sheet each, and the door is 416 mm wide instead of 418. The 530 mm versions are in `archive/panels/530mm-frame/`; don't cut those.

**Ready to cut:** back, side and door. **Hold:** top (`top-panel.dxf` is the old top deck; two 474 × 574 mm sheets for the top door replace it), deck (rear cable hole size) and bottom cover (air slits). Vorlong's +100 has been
applied to the panels whose depth (front-to-back) dimension is affected. Original
repo downloads are in `archive/`. Units = mm.

## Cut set: 6 panel files, 9 sheets (door and top double-skinned)

> **The door and top are double-skinned** — 2 stacked sheets per position for hot-chamber
> insulation (Nylon / PA-CF). This matches the CAD: each `Panels` body in the model is
> **2 bodies** (see `archive/fusion_tree.txt`, `Panels and Door` component). Qty below is **sheets to
> cut** (already ×2), not positions. Total = **8 sheets**,
> plus 1 bottom cover, which is outside the chamber and single. The back, sides and bottom
> deck are one ACM sheet each with 1/4" polyimide foam on the inside (decisions.md 2026-12-30).

| File | Qty (sheets) | Positions | Size (mm) | Material | Features |
|------|--------------|-----------|-----------|----------|----------|
| `back-panel.dxf` | 1 | 1 | 457.9 × 577.8 | ACM 3mm | Plain. One sheet, in the outer slot. |
| `side-panel.dxf` | 2 | 2 | 557.9 × 577.8 | ACM 3mm | Plain. One sheet per side, in the outer slot. +100 on depth, +50 on height. |
| `top-panel.dxf` | 2 | 1 | 558 × 458 | ACM 3mm | DeckPanelTop. +100 on depth. 4 corner notches + square notch breaking the back edge (centered). |
| `deck-panel.dxf` | 1 | 1 | 558 × 458 | ACM 3mm | DeckPanelBottom, one sheet in the upper slot. +100 on depth. 4 corner notches + Ø12 round hole at the back (not touching edge), 84mm from back edge. 4 × Ø17 holes for the electronics bay deck spacers (added 2026-12-24; the rear pair moved 10 mm forward 2026-12-30 to clear the Z motors). Needs an earth connection: it is the ceiling of the mains bay. |
| `door.dxf` | 2 | 1 | 416 × 525.8 | PC 3mm clear | Plain. +48 on height (the door is 578 mm tall, 2 mm less than the frame, for clearance; 2026-12-31). Clear so you can see prints. **Single inset front door**, double-skinned (2 sheets). |
| `bottom-cover.dxf` | 1 | 1 | 507 × 607 | ACM 3mm | Closes the electronics bay (added 2026-12-24). 17.2 mm corner notches for the feet, 6 × Ø4 holes for M3 screws. Same width as DoomCube's original cover, +100 on depth. No air slots yet. |

Material: **ACM (aluminum composite) 3mm black** for solid panels; **polycarbonate
3mm clear** for the door (and any side you want as a window). Not acrylic — this
build runs a hot chamber for Nylon / PA-CF.

## Insulation: 1/4" adhesive-backed polyimide foam, McMaster `6564T13` (24" x 48"), 2 sheets

| Foam sheet | Cut |
| --- | --- |
| 1 | both sides, 549 x 553 mm each (549 along the length); from the 121 mm end strip: deck top middle, 120 x 414 mm |
| 2 | back, 449 x 553 mm, and deck underside, 449 x 549 mm (449 along the length for both); from the 321 mm end strip: deck top left and right, 138.5 x 549 mm each |

On the back and sides it goes on the chamber face of the ACM and rests on the printed flanges at the top
and bottom. Cut a 20 x 7 mm notch in each corner there, so a short hex key still reaches the frame screws. The bottom deck has it on both faces: three
pieces on top, between and beside the bed rails, with the space under the Nevermore left bare; one piece
underneath, cut out around the wire ducts and the four spacer holes (the DIN rails hang below it). Fit the panel and its printed frame first, then the foam,
and notch it around the frame screw heads. Trace the deck pieces from the ACM sheet for the holes, and cut each
corner back to clear the Z belt covers (about 23 x 44 mm).

## Name mapping (your CAD -> file)

- Back Panel -> `back-panel.dxf`
- Left Panel and Right Panel -> `side-panel.dxf`
- 350DeckPanelTop (old top deck, deleted from the model 2026-12-31) -> `top-panel.dxf`
- Bottom Deck -> `deck-panel.dxf`
- Front Door -> `door.dxf`

## What changed vs the repo originals

- Sides + top + deck: +100mm on the depth (front-to-back) axis only.
- Back + sides: +50mm on the height for the 580 mm uprights (2026-12-30). Door: +48mm (2026-12-31).
- Door: 416 mm wide, was 418. The slots are 418 mm apart at the bottom, so 418 left no room to
  expand. All panel slots are 3.25 mm, for 3 mm sheet.
- All cutouts preserved exactly (corner notches, back hole/notch); coordinates
  cleaned of floating-point noise; 5mm corner radii kept.
- The repo's `cover_panel_topbottom` was a plain square with no cutouts and is not
  a panel in the CAD, so it was dropped (original still in `archive/`). `bottom-cover.dxf` replaces
  it for the bottom (2026-12-24).

## Before ordering

Upload ONE file to the SendCutSend quoter first to confirm scale (mm) and closed
paths, then order the full set.

## archive/ — original repo downloads

`cover_panel_topbottom_x2.dxf`, `deck_panel_bottom_x2.dxf`,
`deck_panel_top_x2.dxf`, `side_back_x6.dxf` — as-downloaded 350mm DXFs, kept for
provenance. Do not cut from these.
