# Retired printed parts

Parts that were staged at some point and are **not printed for this build**. Each one was replaced by something else. Kept for reference only: don't slice anything from here.

The build rule (decisions.md 2026-12-23): stock DoomCube-2 350 and stock Voron 2.4 R2, lengthened in Y for Vorlong, on the LDO Monolith CNC gantry. A part modified for this build replaces the original, and the original moves here.

| Folder / file | Replaced by | Why |
| --- | --- | --- |
| `02-thunderbird-z-drives/` (main + retainer, 4 files) | DoomCube `z_drive_main/retainer_*_doom` in `print-staging/02-z-drives/` | Trimmed stock-style exports from Thunderbird. The DoomCube files are the stock DoomCube part and were already printed (decisions.md 2026-12-21) |
| `03-doomcube-panel-frame/[a]_center_skirt_and_display_door_flange_x2.stl` | `[a]_center_skirt_and_display_door_flange_tb_x2.stl` in `print-staging/03-doomcube-panel-frame/` | Thunderbird version has the hole changes (2026-11-10) |
| `04-vorlong-skirts/` | Thunderbird Leaf skirts, `print-staging/09-thunderbird-leaf-skirts/` | Vorlong's skirts are for the stock 2020 frame and don't fit the DoomCube corners |
| `05-monolith-z-joints/` (Hybrid Z joints + belt clips) | LDO Monolith milled Z joint kit (bought) | decisions.md 2026-11-10. The milled kit ships its own spacers |
| `05-stock-z-joints/` | LDO Monolith milled Z joints | Monolith gantry |
| `06-stock-xy-joints/` | LDO Monolith CNC XY joints (kit) | Monolith gantry |
| `07-deck-supports/deck_support_4mm_x8.stl` (stock R2) | DoomCube deck panel inner frame (`print-staging/03`) | DoomCube holds both deck panels inside the frame with its own panel frame; the DoomCube CAD has no deck supports (checked 2026-12-23) |
| `first-plate-abs-round1.md` | — | Notes from the September ABS fit-check plate |

Not in this folder, but also not printed for this build:

| Part | Replaced by |
| --- | --- |
| DoomCube stock-length rail centers `[a]_side_panel_center_skirt_flange_x6`, `[a]_side_and_deck_panel_inner_frame_center_x14` | Vorlong-length 246/262 mm centers from Thunderbird plus fewer stock-length ones (`print-staging/03`) |
| Stock R2 A/B drives, front idlers, X carriage, XY endstop pod | Monolith CNC rear mounts, 2WD front idlers, XY joints; X carriage is a Stage 2 item |
| Stock R2 Z idlers and BZI metal idlers | DoomCube Z idlers (`print-staging/04-z-idlers/`): DoomCube moves the Z drives to the top, so the idlers go at the bottom |
| Stock R2 Z drive baseplate, skirts, panel clips, door hinges/handles/latch | DoomCube Z drive sits on the top extrusion; DoomCube panel frame; Leaf skirts; Misumi HHPSN5 hinges + DoomCube handle |
| Stock R2 `raspberrypi_bracket`, `wago_221-415_mount_3by5` (`08-electronics-bay/`) | The Pi mounts on the Leviathan; WAGO DIN rail mount (`print-staging/08-electronics-bay/`) |
| Stock R2 exhaust filter | Nevermore Micro V5 (LDO kit). The DoomCube deck panel has no exhaust cutout |
| Stock R2 Z endstop / nozzle probe | Beacon |
| `LDO_9mm_VT_NP_spacer`, `V2_Z_idler_spacer`, `Printed_Hybrid_V2_Z_joint_spacer_NP` | Not needed: the build is FT (Full Travel), these are NP-mode parts |
