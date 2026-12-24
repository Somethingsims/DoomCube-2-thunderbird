# DoomCube-2 350mm panels — Vorlong +100mm Y cut list

Final, ready-to-cut DXFs for the Vorlong +100mm Y build. Vorlong's +100 has been
applied to the panels whose depth (front-to-back) dimension is affected. Original
repo downloads are in `archive/`. Units = mm.

## Cut set: 6 panel files, 13 sheets (double-skinned, except the bottom cover)

> **Every chamber panel position is double-skinned** — 2 stacked sheets per position for hot-chamber
> insulation (Nylon / PA-CF). This matches the CAD: each `Panels` body in the model is
> **2 bodies** (see `fusion_tree.txt`, `Panels and Door` component). Qty below is **sheets to
> cut** (already ×2), not positions. Total = **12 sheets**,
> plus 1 bottom cover, which is outside the chamber and single.

| File | Qty (sheets) | Positions | Size (mm) | Material | Features |
|------|--------------|-----------|-----------|----------|----------|
| `back-panel.dxf` | 2 | 1 | 457.9 × 527.8 | ACM 3mm | Plain. Vorlong does not touch the back (X-Z plane) — stock dimensions. |
| `side-panel.dxf` | 4 | 2 | 557.9 × 527.8 | ACM 3mm (or PC if window) | Plain. +100 on depth (was 457.9). Height 527.8 unchanged. |
| `top-panel.dxf` | 2 | 1 | 558 × 458 | ACM 3mm | DeckPanelTop. +100 on depth. 4 corner notches + square notch breaking the back edge (centered). |
| `deck-panel.dxf` | 2 | 1 | 558 × 458 | ACM 3mm | DeckPanelBottom. +100 on depth. 4 corner notches + Ø12 round hole at the back (not touching edge), 84mm from back edge. 4 × Ø17 holes for the electronics bay deck spacers (added 2026-12-24). |
| `door.dxf` | 2 | 1 | 418 × 477.8 | PC 3mm clear | Plain. X-Z plane, no change. Clear so you can see prints. **Single inset front door**, double-skinned (2 sheets) — the CAD has exactly one `350Door`. |
| `bottom-cover.dxf` | 1 | 1 | 507 × 607 | ACM 3mm | Closes the electronics bay (added 2026-12-24). 17.2 mm corner notches for the feet, 6 × Ø4 holes for M3 screws. Same width as DoomCube's original cover, +100 on depth. No air slots yet. |

Material: **ACM (aluminum composite) 3mm black** for solid panels; **polycarbonate
3mm clear** for the door (and any side you want as a window). Not acrylic — this
build runs a hot chamber for Nylon / PA-CF.

## Name mapping (your CAD -> file)

- 350SidePanel (back instance) -> `back-panel.dxf`
- 350SidePanel (×2 side instances) -> `side-panel.dxf`
- 350DeckPanelTop -> `top-panel.dxf`
- 350DeckPanelBottom -> `deck-panel.dxf`
- 350Door -> `door.dxf`

## What changed vs the repo originals

- Sides + top + deck: +100mm on the depth (front-to-back) axis only.
- Back + door: unchanged (Vorlong does not affect the X dimension).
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
