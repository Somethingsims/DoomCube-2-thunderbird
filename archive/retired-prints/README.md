# Retired printed parts

Parts that were staged at some point and are **not printed for this build**. Each one was replaced by something else. Kept for reference only: don't slice anything from here.

The build rule (decisions.md 2026-12-23): stock DoomCube-2 350 and stock Voron 2.4 R2, lengthened in Y for Vorlong, on the LDO Monolith CNC gantry. A part modified for this build replaces the original, and the original moves here.

| Folder / file | Replaced by | Why |
| --- | --- | --- |
| `02-thunderbird-z-drives/` (main + retainer, 4 files) | DoomCube `z_drive_main/retainer_*_doom` in `print-staging/00-done/` | Trimmed stock-style exports from Thunderbird. The DoomCube files are the stock DoomCube part and were already printed (decisions.md 2026-12-21) |
| `03-doomcube-panel-frame/[a]_center_skirt_and_display_door_flange_x2.stl` | `[a]_center_skirt_and_display_door_flange_tb_x1.step` in `print-staging/05-panel-skirt-flanges-0.8/` | Thunderbird version has the hole changes (2026-11-10) |
| `04-vorlong-skirts/` | Thunderbird Leaf skirts, `print-staging/08-leaf-skirts/` | Vorlong's skirts are for the stock 2020 frame and don't fit the DoomCube corners |
| `05-monolith-z-joints/` (belt clips; the printed Hybrid Z joints are in `print-staging/00-done/`) | LDO Monolith milled Z joint kit (bought) | decisions.md 2026-11-10. The milled kit ships its own spacers |
| `05-stock-z-joints/` | LDO Monolith milled Z joints | Monolith gantry |
| `06-stock-xy-joints/` | LDO Monolith CNC XY joints (kit) | Monolith gantry |
| `07-deck-supports/deck_support_4mm_x8.stl` (stock R2) | DoomCube deck panel inner frame (`print-staging/06-panel-inner-frames-0.8`) | DoomCube holds both deck panels inside the frame with its own panel frame; the DoomCube CAD has no deck supports (checked 2026-12-23) |
| `530mm-frame/` (3 side panel flanges, the rear center flange, the side inner frame edge) | The `panel_*`, `back_panel_*` and new `side_panel_center_skirt_flange_246` files in `print-staging/05-panel-skirt-flanges-0.8/` and `06-panel-inner-frames-0.8/` | Two-sheet versions. The back and sides are one sheet each (decisions.md 2026-12-30) |
| `top-deck-frame/` (4 files, 12 pieces) | The top door and the tray strips in Thunderbird | The old top deck was deleted from the design (2026-12-31) |
| `top-leaf-skirts/` (4 files, 12 pieces) | The same mains with trimmed lips and mitered corners in Thunderbird, not exported yet | The top section redesign changed their shape (2026-12-31) |
| `first-plate-abs-round1.md` | — | Notes from the September ABS fit-check plate |

Not in this folder, but also not printed for this build:

| Part | Replaced by |
| --- | --- |
| DoomCube stock-length rail centers `[a]_side_panel_center_skirt_flange_x6`, `[a]_side_and_deck_panel_inner_frame_center_x14` | Vorlong-length 246/262 mm centers from Thunderbird plus fewer stock-length ones (`print-staging/05-panel-skirt-flanges-0.8` and `06-panel-inner-frames-0.8`) |
| Stock R2 A/B drives, front idlers, X carriage, XY endstop pod | Monolith CNC rear mounts, 2WD front idlers, XY joints; X carriage is a Stage 2 item |
| Stock R2 Z idlers and BZI metal idlers | DoomCube Z idlers (`print-staging/01-frame-and-gantry/`): used upside down at the top of the frame, because the Z drives are at the bottom (decisions.md 2026-12-30) |
| Stock R2 Z drive baseplate, skirts, panel clips, door hinges/handles/latch | DoomCube Z drive mounts directly under the bottom extrusion; DoomCube panel frame; Leaf skirts; Misumi HHPSN5 hinges + DoomCube handle |
| Stock R2 `raspberrypi_bracket`, `wago_221-415_mount_3by5` (`08-electronics-bay/`) | The Pi mounts on the Leviathan; WAGO DIN rail mount (`print-staging/02-electronics-bay/`) |
| Stock R2 exhaust filter | Nevermore Micro V5 (LDO kit). The DoomCube deck panel has no exhaust cutout |
| Stock R2 Z endstop / nozzle probe | Beacon |
| `LDO_9mm_VT_NP_spacer`, `V2_Z_idler_spacer`, `Printed_Hybrid_V2_Z_joint_spacer_NP` | Not needed: the build is FT (Full Travel), these are NP-mode parts |
