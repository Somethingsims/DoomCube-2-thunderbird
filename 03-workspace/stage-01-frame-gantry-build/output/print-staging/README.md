# Stage 1 Print Staging

**Purpose:** the printed parts of `Project Thunderbird` (Vorlong DoomCube design in Fusion), ready to load into Bambu Studio. Only Thunderbird parts live here.

**Updated 2026-11-10:** cut down to Thunderbird parts only, then the Thunderbird Z drives (`02`) and door handle (`10`) added. Everything else (DoomCube repo Z drive mounts, Monolith Z-joints, Vorlong stock skirts, stock joints, deck supports, build tools, Z belt covers, the superseded door flange and the ABS round 1 plate notes) moved to `../_removed-from-staging-2026-11-10/`, same folder names.

Printer: **Bambu P2S**. `[a]` prefix = accent color per the mod's own convention.

---

## 01-doomcube-corners (match Thunderbird's Rounded Corners) — ASA-CF, 0.4mm HS nozzle, 8 walls / 8 top-bottom / 40% infill

Structural — frame + Z drive junction, high sustained load.

| File | Qty | Source |
|---|---|---|
| lower_corner_x4.stl | 4 | mods/doomcube-2/STLs/Corners/Rounded Extrusions/Lower/ |
| upper_corner_x4.stl | 4 | mods/doomcube-2/STLs/Corners/Rounded Extrusions/Upper/ |
| [a]_lower_corner_cap_x4.stl | 4 | same. Required: the foot bolts through it |
| [a]_upper_corner_cap_x4.stl | 4 | same. Cosmetic top cap |
| [a]_corner_base_accent_x8.stl | 8 | mods/doomcube-2/STLs/Corners/Rounded Extrusions/. Required: 5 mm spacer between corner block and extrusions |

`[a]` = accent colour only. The base accents and lower caps are part of the corner stack (checked in the CAD 2026-09-30), not decorative shrouds.

## 02-thunderbird-z-drives — ASA-CF, 0.4mm HS, 8/8/40%

Structural: the Z motor drive at each lower corner, under continuous belt tension. From `Z Axis/Z Drives/Z Belt Drive v1` in Thunderbird (4 placements, exported 2026-11-10).

The main and retainer are a modified stock Voron 2.4 R2 Z drive (about 1 mm off the stock file, main 48.0 cm³ vs 49.0). They are not the DoomCube repo `z_drive_main`/`retainer`, which are now in `../_removed-from-staging-2026-11-10/`. The motor mounts and belt tensioners in Thunderbird are identical to the stock R2 files, so the stock files are used (the Fusion export of the motor mount was not watertight).

| File | Qty | Source |
|---|---|---|
| `z_drive_main_A_x2.stl` | 2 | Thunderbird |
| `z_drive_main_B_mirror_x2.stl` | 2 | Thunderbird, mirror of A |
| `z_drive_retainer_A_x2.stl` | 2 | Thunderbird |
| `z_drive_retainer_B_mirror_x2.stl` | 2 | Thunderbird, mirror of A |
| `z_motor_mount_a_x2.stl` / `_b_x2.stl` | 2 + 2 | stock R2 `Z_Drive/`, identical to Thunderbird |
| `[a]_belt_tensioner_a_x2.stl` / `_b_x2.stl` | 2 + 2 | stock R2 `Z_Drive/`, identical to Thunderbird |

Compatible with the Monolith: the drives sit at the Vorlong Z joint positions in Thunderbird (pulleys at Y −307 / +207 mm), and the Monolith keeps the stock Z belt path. Fit-check one corner with the Monolith Z joint before printing the set in ASA-CF.

## 03-doomcube-panel-frame — ASA, 0.8mm HF, 4/4/15%

Not structural. Panel frame edges and skirt flanges that clip into the extrusion slots. **Vorlong-ready as of 2026-11-10**: quantities and lengths checked against `Project Thunderbird` (every piece exported and compared mesh-to-mesh against the DoomCube repo STLs; repo files kept wherever they match exactly).

The rails are 3-piece (end + center + end). Vorlong's +100 mm Y only changes the **center** piece of rails that run front to back: the side panel skirt flanges (246 mm) and the deck inner frame (262 mm). Those now come from Thunderbird; the stock-length centers are still used on the rear panel and across the deck.

| File | Qty | Source |
|---|---|---|
| `[a]_side_panel_center_skirt_flange_246_x4.stl` | 4 | **Thunderbird**, left/right side panels |
| `[a]_side_panel_center_skirt_flange_x2.stl` | 2 | repo, rear panel (was x6) |
| `[a]_side_panel_side_skirt_flange_x6.stl` / `_mirror_x6.stl` | 6 + 6 | repo |
| `[a]_side_panel_inner_frame_side_x12.stl` | 12 | repo (see note) |
| `[a]_deck_panel_inner_frame_center_262_x4.stl` | 4 | **Thunderbird**, deck rails front to back (2 per deck) |
| `[a]_side_and_deck_panel_inner_frame_center_x10.stl` | 10 | repo: 2 per side panel x3 + 2 per deck x2 (was x14) |
| `[a]_deck_panel_inner_frame_edge_front_back_x8.stl` | 8 | repo |
| `[a]_deck_panel_inner_frame_edge_side_x8.stl` | 8 | repo |
| `[a]_door_panel_frame_center_x4.stl` | 4 | repo |
| `[a]_door_panel_frame_top_bottom_edge_x4.stl` | 4 | repo |
| `[a]_door_panel_frame_side_edge_x2.stl` | 2 | repo, handle side (was x4) |
| `[a]_door_panel_frame_side_edge_hinge_misumi_x2.stl` | 2 | **Thunderbird**, hinge side: has a recess at the Misumi HHPSN5 hinges. If printed hinges are chosen instead, print 4 of the repo side edge and skip this |
| `[a]_center_skirt_and_display_door_flange_tb_x2.stl` | 2 | **Thunderbird**. Differs slightly from the repo file (+77 mm³, 3 holes at 3.6 mm) |
| `[a]_side_skirt_door_flange_x4.stl` | 4 | repo |

Note: in Thunderbird 6 of the 12 side inner frame edges are mirrored copies, and the part is not quite symmetric (0.44 mm). The DoomCube repo ships one file x12, so print 12 of it.

Thunderbird STLs are exported from the body's own component frame, so they open at odd angles: lay them flat in the slicer.

## 09-thunderbird-leaf-skirts — ASA, cosmetic (2026-11-10)

The Leaf skirt set from `Project Thunderbird` (cannabis lattice, sized for Vorlong). Exported 2026-11-10 from the visible Leaf set, 69 bodies + the power inlet section, then grouped by comparing the meshes, so each file is one distinct shape and the `_x` count is how many the printer needs. Every file is watertight.

Each skirt piece is three prints: the **main** (leaf lattice face), the **accent** strip and the **backing panel** that shows through the leaves (purple in the CAD). The leaf pattern was laid out to read upright from outside, so top and bottom pieces are different files, and so are the left (A) and mirrored right (B) ends. Don't swap them.

| File | Qty | Where |
|---|---|---|
| `leaf_end_main_top_A_x4.stl` | 4 | top row, left end of each side |
| `leaf_end_main_top_B_mirror_x4.stl` | 4 | top row, right end |
| `leaf_end_main_bottom_A_x4.stl` | 4 | bottom row, left end |
| `leaf_end_main_bottom_B_mirror_x4.stl` | 4 | bottom row, right end |
| `leaf_center_146_main_top_x2.stl` | 2 | front and rear, top |
| `leaf_center_146_main_bottom_x1.stl` | 1 | front, bottom |
| `leaf_center_246_main_top_x2.stl` | 2 | left and right sides, top |
| `leaf_center_246_main_bottom_x2.stl` | 2 | left and right sides, bottom |
| `power_inlet_skirt_section_x1.stl` | 1 | rear, bottom center (no accent or panel; the filtered mains keystone is a bought part) |
| `[a]_end_accent_A_x8.stl` | 8 | accent strip, left ends |
| `[a]_end_accent_B_mirror_x8.stl` | 8 | accent strip, right ends |
| `[a]_center_146_accent_x3.stl` | 3 | |
| `[a]_center_246_accent_x4.stl` | 4 | |
| `end_backing_panel_x16.stl` | 16 | 3 mm, any end |
| `center_146_backing_panel_x3.stl` | 3 | |
| `center_246_backing_panel_x4.stl` | 4 | |

Totals: 24 mains (incl. power inlet), 23 accents, 23 panels. Print one leaf main as a test first (cannabis-skirt README): ribs are 2.2 mm and the serrations 0.7 mm deep, so check them on the nozzle you plan to use. The Blank skirt set in Thunderbird is not exported.

Fusion source: `Skirts/Leaf Skirts` and `Skirts/Unique Skirt Sections/Power Inlet Section`. Export and grouping scripts were one-off (session 2026-11-10); to redo, export each visible body with `exportManager.createSTLExportOptions` (mm, high refinement).

---

## 10-door — ASA

| File | Qty | Source |
|---|---|---|
| `[a]_door_handle_x1.stl` | 1 | Thunderbird `Panels and Door/350Door/Handle`, identical to the DoomCube repo file |

The hinges in Thunderbird are Misumi HHPSN5 metal hinges (bought, not printed); the hinge-side door frame edge in `03` has the matching recess.

---

## Deliberately NOT staged (open items, not blockers)

| Item | Why excluded |
|---|---|
| Thunderbird gantries (Afterburner, Mantis, Stock Doom) | Not compatible: the build uses the LDO Monolith CNC gantry |
| Thunderbird Z idlers (Doom Smildler v3) | BZI metal idlers used instead |
| Thunderbird Z endstop housing | Beacon homes Z |
| 12864 display and HourMeter skirt sections | Hidden in Thunderbird, not part of the current skirt layout |
| Blank skirt set (Thunderbird) | Leaf set chosen and staged in `09-thunderbird-leaf-skirts/`; Hexagon, Bruag and Slotted were removed from Thunderbird 2026-10-18 |
| DoomCube printed door hinges ×6, latches ×2 | Style/source (printed vs. Misumi HHPSN5-SET metal hinges) deferred — see frame-spec-doomcube.md |
| "Z-idler spacer / LDO_V2_FT_spacer" (named in stage-01 CONTEXT.md) | No matching STL found anywhere in the project. BFI/BZI V2.4 metal idlers (free add-on, decisions.md 2026-05-29) likely supersede whatever this was — confirm during Z-idler assembly before sourcing a print for it |
| Stock Front_Idler / Z_Idler printed parts | Superseded by BFI/BZI V2.4 metal idlers included in the kit |
| Beacon mount for Stealthburner | Stage 2 item, not Stage 1 — still needs sourcing from Printables |
