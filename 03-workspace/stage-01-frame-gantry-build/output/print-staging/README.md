# Stage 1 print staging: every printed part for the build

**This file is the master list of printed parts.** Other docs point here. Updated 2026-12-31.

**What's printed for this build:** stock DoomCube-2 350 (rounded corners) plus stock Voron 2.4 R2 for everything DoomCube doesn't replace, lengthened in Y for Vorlong, on the LDO Monolith CNC gantry (2WD, FT, milled Z joints). Bought parts replace printed ones where we have them. A part modified for this build replaces the original, and the original goes to `../retired/` (its README says what replaced what). decisions.md 2026-12-23.

Printer: **Bambu P2S**. **Material: black ABS for every part**, `[a]` parts included (decisions.md 2026-12-21). `[a]` marks parts the mods print in an accent colour; those get reprinted in colour at the rebuild after functional testing.

> **On hold until the top section is settled** (`02-planning/top-section-plan.md`): the 12 `[a]_top_deck_*` pieces in `06` and the top leaf skirts in `08` (`leaf_*_main_top_*`). Project `06` was sliced with all 42 pieces, so take the top deck ones off the plates before printing. The `04` test piece is a top skirt: print it only to check the ribs, since its shape may change.

## Status at a glance

**Folders, Bambu Studio projects and the checklist sections share the same numbers** (since 2026-12-28).

| Folder | What | Status |
| --- | --- | --- |
| `00-done` | build tools, corners, Z drives, unused Hybrid Z joints ("Done" in the checklist) | **Printed.** Corner dry-fit pending |
| `01-frame-and-gantry` | DoomCube Z idlers, Monolith FT spacers, X/Y endstop housings, 9 mm pulley helper | **Printed, except the 4 redesigned Z drive mains: print those next** |
| `02-electronics-bay` | PSU brackets, bottom cover posts, deck spacers, WAGO DIN mount, power inlet panel | **Printed** |
| `03-belt-covers-and-door-handle` | covers for the belt notches in the bottom deck, door handle | **Printed** |
| `04-leaf-skirt-test` | one leaf main as a test | To print, before `08` |
| `05-panel-skirt-flanges-0.8` | panel frame skirt flanges | To print |
| `06-panel-inner-frames-0.8` | panel frame inner rails | To print, except the top deck pieces (on hold) |
| `07-door-frame-0.8` | door panel frame | To print |
| `08-leaf-skirts` | Leaf skirts | To print last, not sliced yet. Top pieces on hold |
| `optional-cable-clips` | Monolith cable clips | Optional, not counted in the checklist |

**Ready-to-open Bambu Studio projects** are in `print-projects/` (made 2026-12-24; 05, 06 and 07 rebuilt 2026-12-30 for the 580 mm frame and the single-sheet back, sides and bottom deck; sliced without warnings). Generic ABS, textured PEI, 5 mm brim, High Flow nozzle.

| Project | Parts | Nozzle | Settings | Slicer estimate |
| --- | --- | --- | --- | --- |
| `01-frame-and-gantry` | Z idlers, FT spacers x2, X/Y endstop housings, pulley helper (13) | 0.4 | 8 walls, 8/8, 45% | 5.2 h, 131 g |
| `02-electronics-bay` | PSU brackets x2, bottom cover posts x6, deck spacers x4, WAGO DIN mount, power inlet panel (14) | 0.4 | 8 walls, 8/8, 45% | 5.5 h, 145 g |
| `03-belt-covers-and-door-handle` | Z belt covers x4, door handle (5) | 0.4 | 4 walls, 4/4, 15% | 2.3 h, 68 g |
| `04-leaf-skirt-test` | one `leaf_end_main_top_A`, **lattice face down** | 0.4 | 4 walls, 4/4, 15% | 2.3 h, 40 g |
| `05-panel-skirt-flanges-0.8` | 24 flanges, 4 plates | 0.8 | 0.4 mm layers, 4 walls, 4/4, 15% | 17.0 h, 700 g |
| `06-panel-inner-frames-0.8` | 42 inner frame rails, 3 plates | 0.8 | same | 15.9 h, 639 g |
| `07-door-frame-0.8` | 12 door frame parts | 0.8 | same | 5.1 h, 204 g |

Print in number order.

---

## 00-done: printed

### Build tools (assembly aids, not part of the printer)

| File | Qty | Source | Status |
| --- | --- | --- | --- |
| `jig.stl` | 4 | mods/build-tools/extrusion-squaring-jig | printed |
| `z-locks-150.stl` | 3 | mods/build-tools/z-locks | printed |
| `TensionMeter.stl` | 1 | mods/build-tools/belt-tension-meter (100% infill) | printed |
| `pulley_jig.stl` | 1 | stock R2 Tools | printed. For the stock-size pulleys (Z drives) |

### DoomCube corners (match Thunderbird's Rounded Corners): ABS, 0.4mm nozzle, 8 walls / 8 top-bottom / 45% infill

Structural — frame + Z drive junction, high sustained load.

| File | Qty | Source |
|---|---|---|
| lower_corner_x4.stl | 4 (printed) | mods/doomcube-2/STLs/Corners/Rounded Extrusions/Lower/ |
| upper_corner_x4.stl | 4 (printed) | mods/doomcube-2/STLs/Corners/Rounded Extrusions/Upper/ |
| [a]_lower_corner_cap_x4.stl | 4 (printed) | same. Required: the foot bolts through it |
| [a]_upper_corner_cap_x4.stl | 4 (printed) | same. Cosmetic top cap |
| [a]_corner_base_accent_x8.stl | 8 (printed) | mods/doomcube-2/STLs/Corners/Rounded Extrusions/. Required: 5 mm spacer between corner block and extrusions |

`[a]` = accent colour only. The base accents and lower caps are part of the corner stack (checked in the CAD 2026-09-30), not decorative shrouds.

### Z drives: ABS, 0.4mm, 8/8/45%

Structural: the Z motor drive at each corner, under continuous belt tension. They mount upside down **under** the bottom frame extrusions, in the electronics bay (decisions.md 2026-12-30); DoomCube has them on top. Which part goes where, for the main, retainer, motor mount and tensioner: front left and rear right take the A parts, front right and rear left the B parts (seen from the front of the printer). **The printed mains are not used:** they hit the foot. The redesigned ones are in `01-frame-and-gantry`. The retainers, motor mounts and tensioners stay as printed. Mains and retainers are the DoomCube repo files (decisions.md 2026-12-21). The motor mounts and tensioners are stock Voron 2.4 R2.

| File | Qty | Source |
|---|---|---|
| `z_drive_main_a_x2_doom.stl` / `_b_x2_doom.stl` | 2 + 2 (printed, not used) | mods/doomcube-2/STLs/Z_Drives/ |
| `z_drive_retainer_a_x2_doom.stl` / `_b_x2_doom.stl` | 2 + 2 (printed) | same |
| `z_motor_mount_a_x2.stl` / `_b_x2.stl` | 2 + 2 (printed) | stock R2 `Z_Drive/` |
| `[a]_belt_tensioner_a_x2.stl` / `_b_x2.stl` | 2 + 2 (printed) | stock R2 `Z_Drive/` |

The stock R2 `z_drive_baseplate` is not used: the DoomCube main sits directly against the bottom extrusion, and the rubber foot the baseplate carried moves to the DoomCube lower corner cap.

The trimmed Thunderbird exports of the main and retainer are retired (`../retired/02-thunderbird-z-drives/`). Fit-check one assembled corner with the milled Monolith Z joint, and check for cracks after tensioning the belts.

### Hybrid Z joints: printed, not used

`Hybrid_V2_Z_joint_a.stl` and `_b.stl`, 2 of each, printed in ABS in September. The milled Monolith Z joints replace them (decisions.md 2026-11-10). Don't print more.

## 01-frame-and-gantry: ABS, 0.4mm, 8/8/45%

### Pulley helper

| File | Qty | Source | Status |
| --- | --- | --- | --- |
| `LDO_9mm_pulley_alignment_helper.stl` | 1 | Monolith LDO kit repo `STLs/Tools/` | printed. The tool the Monolith manual uses to align the 9 mm gantry pulleys (p.29, p.45) |

### Z drive mains for the bottom position

| File | Qty | Source |
| --- | --- | --- |
| `z_drive_main_a_bottom_x2.stl` | 2 | **Thunderbird** (2026-12-30): DoomCube main with a 45 degree face that clears the foot by about 1 mm, and the two unused stock baseplate holes filled. Front left and rear right |
| `z_drive_main_b_bottom_x2.stl` | 2 | same, mirrored. Front right and rear left |

Not in the `01-frame-and-gantry` Bambu Studio project; the user slices. Same settings and orientation as the first mains.

### DoomCube Z idlers

The Z idlers go at the **top** of each Z belt, upside down, because the drives are at the bottom (2026-12-30). Bracket A goes front right and rear left, bracket B front left and rear right. DoomCube ships its own printed idlers for this ("New Z Idlers (only printed parts required)", DoomCube README). Uses the stock R2 Z idler hardware, per corner: one 20T 9 mm toothed idler (4 in the LDO kit BOM), 3x M5x30 BHCS (axle and 2 mounting screws), M3x16 SHCS and M3 hex nut (tension). Modeled in Thunderbird 2026-12-24; every hole lines up. The BZI metal idlers from West3D are not used. Placed in Thunderbird 2026-12-23 (`Z Axis/Z Idlers (DoomCube)`, from DoomCube's own CAD, front pair moved 100 mm for Vorlong; no collisions with frame, rails or bed).

| File | Qty | Source |
| --- | --- | --- |
| `z_tensioner_bracket_a_x2_dc.stl` | 2 | DoomCube repo `STLs/Z_Idlers/` (restored from git history to `01-reference/mods/doomcube-2/STLs/Z_Idlers/`) |
| `z_tensioner_bracket_b_x2_dc.stl` | 2 | same |
| `[a]_z_tensioner_bracket_x4_9mm_dc.stl` | 4 | same. The `_pinned` variant is for the Pins mod; not used |

### Monolith parts

Printed parts the LDO Monolith CNC kit needs in this configuration (2WD, FT rear mounts, milled Z joints). Sources: `Monolith3D/LDO_Monolith_Gantry_Kits` (CC BY-NC-SA 4.0) and `Monolith3D/Monolith_Gantry`. Copies kept in `01-reference/mods/monolith-gantry/`.

| File | Qty | Why |
| --- | --- | --- |
| `LDO_V2_FT_spacer_x2.stl` | 2 | Required. LDO BOM `_33_LDO_V2_9mm_rear_motor_mounts_FT_0.csv` lists 2; manual p.54 installs them on the FT rear mounts. Applies to 2WD. Already shown in Thunderbird's rear mounts |
| `X_endstop_housing_x1.stl` | 1 | X endstop under the **left** Y extrusion (manual p.14; Monolith CAD). Home Y first. It slides along the extrusion; set its Y position when the toolhead is fitted. Left side means X homes to min, unlike stock Voron (X max) |
| `Y_endstop_housing_x1.stl` | 1 | Y endstop on the rear extrusion between the rear mounts, triggered by the X beam |

Endstops vs sensorless: the Beacon does Z homing, QGL and the bed mesh, but not X/Y. Switches chosen (decisions.md 2026-12-23). Both housings take a **KW10 microswitch** with 2x M2x10 self-tappers and mount with M3 drop-in T-nuts (X: 2x M3x30, Y: 2x M3x12), per the Monolith STEPs. Both are placed in Thunderbird (`Gantries/Monolith Gantry (Vorlong)/Endstops (Monolith)`).

Not needed: `LDO_9mm_VT_NP_spacer`, `V2_Z_idler_spacer`, `Printed_Hybrid_V2_Z_joint_spacer_NP` are NP-mode parts. The milled Z joint kit ships its own spacers.

## 02-electronics-bay: ABS, 0.4mm

Stock R2 electronics bay parts the LDO kit doesn't already supply. The kit's printed parts include the Leviathan brackets, 4 DIN clips, bed WAGO mount and DIN end caps (`01-reference/documentation/ldo-bom-rev-d.md`), so those aren't staged.

| File | Qty | Source | Note |
| --- | --- | --- | --- |
| `lrs_200_psu_bracket_x2.stl` | 2 | stock R2 `Electronics_Bay/` | LRS-200-24 (kit PSU). Stage 4 adds an LRS-100-48 |
| `deck_spacer_x4.stl` | 4 | custom, modeled in Thunderbird | Already printed. Goes through the 17 mm deck holes between a bed rail and a DIN rail. 23 mm long, M5x30 BHCS |
| `plug_panel_iec_switch_1mm_x1.stl` | 1 | Thunderbird panel plus the stock Voron `power_inlet_IECGS_1mm` cutout | For the LDO kit's combined socket, switch and fuse. Replaces the filtered-inlet panel, which that part doesn't fit. Keeps the network jack opening |
| `bottom_cover_post_x6.stl` | 6 | custom, `../electronics-bay/bottom-cover-post.step` | Holds the bottom cover. The foot goes under the skirt flange on an existing M3 skirt screw, which has to be 5 mm longer (M3x20 suggested, check at assembly). M3 heat-set insert in the bottom end. Prints on its side |
| `wago_221-415_din_mount_x1.stl` | 1 | stock R2 WAGO mount with a flat back | Screws onto the kit's 4th DIN clip with 2 M2x10 self-tapping screws, before the WAGOs go in. The stock mount needs a frame face that the DoomCube deck covers |

DoomCube moves the low-voltage electronics to the top and keeps high voltage at the bottom (DoomCube README). **Thunderbird won't follow that** (decision 2026-12-23): the top is kept free for the toolchanger umbilicals and a tophat that extends upward, so the electronics bay is a custom layout. Everything goes underneath, closed by a bottom cover (2026-12-24). The layout is in `../electronics-bay/electronics-bay-layout.svg`; cover and components are modeled in Thunderbird. The Raspberry Pi mounts on the Leviathan (LDO), so it needs no bracket.

## 03-belt-covers-and-door-handle: ABS, 0.4mm, 4/4/15%, cosmetic

### Z belt covers

| File | Qty | Source |
| --- | --- | --- |
| `[a]_z_belt_cover_non_reflectix_A_x2.stl` / `_B_x2.stl` | 2 + 2 | DoomCube repo `STLs/Panels/Deck/` |

They close the corner notches in the **bottom deck** where the Z belts come up from the drives, between the chamber and the electronics bay. They moved there with the drives on 2026-12-30. Z height is unchanged by Vorlong, so the stock files fit.

Placed in Thunderbird 2026-12-23 (`Z Axis/Z Belt Covers (DoomCube)`), using DoomCube's own `CAD/Doors and Side Panels/z_belt_cover_non_reflectix.step` (now in `01-reference/mods/doomcube-2/CAD/`):

- The plate goes on top of the bottom frame extrusions, flush with the outside of the frame. The curved wall points down into the deck notch.
- Two M3 holes per cover: one into the side extrusion and one into the front or rear extrusion, so M3 T-nuts. The length isn't in DoomCube's docs; M3x8 is a starting guess [check at fit].
- A goes front-left and rear-right, B goes front-right and rear-left.
- Checks: the belt strands clear the window, and nothing hits the Z drives, rails, deck or gantry. The keys and the wall touch the extrusion faces by 0.5 mm or less (inside the tolerance of DoomCube's 250-size reference).

### Door handle

| File | Qty | Source |
|---|---|---|
| `[a]_door_handle_x1.stl` | 1 | Thunderbird `Panels and Door/350Door/Handle`, identical to the DoomCube repo file |

The hinges in Thunderbird are Misumi HHPSN5 metal hinges (bought, not printed); the hinge-side door frame edge in `07-door-frame-0.8` has the matching recess.

## 04-leaf-skirt-test: ABS, 0.4mm, 4/4/15%

One `leaf_end_main_top_A_x4.stl`, lattice face down. Same file as in `08-leaf-skirts`, which needs 3 more after this one. Check the 2.2 mm ribs before printing `08`.

## 05, 06 and 07: DoomCube panel frame

Not structural. Panel frame edges and skirt flanges that clip into the extrusion slots. **Vorlong-ready as of 2026-11-10**: quantities and lengths checked against `Project Thunderbird` (every piece exported and compared mesh-to-mesh against the DoomCube repo STLs; repo files kept wherever they match exactly).

The rails are 3-piece (end + center + end). Vorlong's +100 mm Y only changes the **center** piece of rails that run front to back: the side panel skirt flanges (246 mm) and the deck inner frame (262 mm). Those now come from Thunderbird; the stock-length centers are still used on the rear panel and across the deck.

Thunderbird STLs are exported from the body's own component frame, so they open at odd angles: lay them flat in the slicer.

### 05-panel-skirt-flanges-0.8: ABS, 0.8mm HF, 0.4 mm layers, 4/4/15%

| File | Qty | Source |
|---|---|---|
| `[a]_side_panel_center_skirt_flange_246_x4.stl` | 4 | **Thunderbird**, left/right side panels: one slot, closed on top, hollow and ribbed underneath |
| `[a]_back_panel_center_skirt_flange_x2.stl` | 2 | **Thunderbird**, back panel: one slot, closed on top, hollow and ribbed underneath |
| `[a]_panel_side_skirt_flange_A_x6.stl` / `_B_mirror_x6.stl` | 6 + 6 | **Thunderbird**, back, left and right panels: one slot, same hollow shape. Looking at a panel from inside the printer, A goes bottom right and top left, B the other two |
| `[a]_center_skirt_and_display_door_flange_tb_x2.stl` | 2 | **Thunderbird**. Differs slightly from the repo file (+77 mm³, 3 holes at 3.6 mm) |
| `[a]_side_skirt_door_flange_x4.stl` | 4 | repo |

### 06-panel-inner-frames-0.8: ABS, 0.8mm HF, 0.4 mm layers, 4/4/15%

| File | Qty | Source |
|---|---|---|
| `[a]_panel_inner_frame_center_212_x6.stl` | 6 | **Thunderbird**, back, left and right panels: 13 mm deep, one slot |
| `[a]_panel_inner_frame_side_A_x6.stl` / `_B_mirror_x6.stl` | 6 + 6 | **Thunderbird**, back, left and right panels. Looking at a panel from inside the printer, A goes bottom right and top left, B the other two |
| `[a]_top_deck_inner_frame_center_262_x2.stl` | 2 | **Thunderbird**, top deck, front to back, two slots |
| `[a]_bottom_deck_inner_frame_center_262_x2.stl` | 2 | **Thunderbird**, bottom deck: one groove, cut off below it except for tabs around the screws |
| `[a]_top_deck_inner_frame_center_x2.stl` | 2 | repo `side_and_deck` part, top deck front and rear |
| `[a]_bottom_deck_inner_frame_center_x2.stl` | 2 | **Thunderbird**, bottom deck: one groove, cut off below it except for tabs around the screws |
| `[a]_top_deck_inner_frame_edge_front_back_x4.stl` | 4 | repo, top deck |
| `[a]_bottom_deck_inner_frame_edge_front_back_x4.stl` | 4 | **Thunderbird**, bottom deck: one groove, cut off below it except for tabs around the screws |
| `[a]_top_deck_inner_frame_edge_side_x4.stl` | 4 | repo, top deck |
| `[a]_bottom_deck_inner_frame_edge_side_x4.stl` | 4 | **Thunderbird**, bottom deck: one groove, cut off below it except for tabs around the screws |


### 07-door-frame-0.8: ABS, 0.8mm HF, 0.4 mm layers, 4/4/15%

| File | Qty | Source |
|---|---|---|
| `[a]_door_panel_frame_center_x2.stl` | 2 | repo, top and bottom (was x4) |
| `[a]_door_panel_frame_side_center_199_x2.stl` | 2 | **Thunderbird**, left and right, 580 mm frame |
| `[a]_door_panel_frame_top_bottom_edge_x4.stl` | 4 | repo |
| `[a]_door_panel_frame_side_edge_x2.stl` | 2 | repo, handle side (was x4) |
| `[a]_door_panel_frame_side_edge_hinge_misumi_x2.stl` | 2 | **Thunderbird**, hinge side: has a recess at the Misumi HHPSN5 hinges. If printed hinges are chosen instead, print 4 of the repo side edge and skip this |

## 08-leaf-skirts: ABS, cosmetic (2026-11-10)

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
| `power_inlet_skirt_section_x1.stl` | 1 | rear, bottom center (no accent or panel; its inlet panel is `02-electronics-bay/plug_panel_iec_switch_1mm_x1.stl`) |
| `[a]_end_accent_A_x8.stl` | 8 | accent strip, left ends |
| `[a]_end_accent_B_mirror_x8.stl` | 8 | accent strip, right ends |
| `[a]_center_146_accent_x3.stl` | 3 | |
| `[a]_center_246_accent_x4.stl` | 4 | |
| `end_backing_panel_x16.stl` | 16 | 3 mm, any end |
| `center_146_backing_panel_x3.stl` | 3 | |
| `center_246_backing_panel_x4.stl` | 4 | |

Totals: 24 mains (incl. power inlet), 23 accents, 23 panels. Print the mains **face down** (rotate about 80 degrees so the lattice face is on the bed): standing on the flange as exported, the downward leaf tips start in mid-air and Bambu Studio warns about floating regions. Print one leaf main as a test first (cannabis-skirt README): ribs are 2.2 mm and the serrations 0.7 mm deep, so check them on the nozzle you plan to use. The Blank skirt set in Thunderbird is not exported.

Fusion source: `Skirts/Leaf Skirts` and `Skirts/Unique Skirt Sections/Power Inlet Section`. Export and grouping scripts were one-off (session 2026-11-10); to redo, export each visible body with `exportManager.createSTLExportOptions` (mm, high refinement).

## optional-cable-clips

| File | Qty | Why |
| --- | --- | --- |
| `Cable_management_clip_S/M/L.stl` | as needed | Optional. Clip to the M3 hole on the milled Z joints |

---

## Open items (not staged)

| Item | Status |
| --- | --- |
| Nevermore Micro V5 Duo | Under the bed between the bed extrusions; the V2 plenum is 130 mm wide, which matches Thunderbird's 130 mm gap. Needs a 5015 fan (not in the kit) and carbon. Read LDO's guide (`ldomotion.com/guides/nevermore-v5-duo---v24`) before printing. See `01-reference/documentation/nevermore-options.md` |
| Cable routing | **Umbilical** (decision 2026-12-23), for the future multi-tool setup. No drag chains: the LDO kit chains are spares. Toolhead umbilical parts come with the toolhead work (Stage 2); the A/B motors and endstops on the Monolith gantry still need a route (Monolith cable clips in `optional-cable-clips` are one option) |
| Electronics bay | Modeled in Thunderbird 2026-12-24. Airflow decided 2026-12-29: slits in the front of the bottom cover and skirts, fans at the back behind the leaf skirts. Still to do: model both, earth connection for the bottom cover |
| Bottom cover for the bay | Modeled and in the panel cut list (`bottom-cover.dxf`, 2026-12-24), not ordered. The kit's 469 x 469 mm bottom panel is 100 mm short in Y, so it isn't used |
| Stealthburner X carriage for the Monolith belt clamp, Beacon mount | Stage 2 (questions.md) |
| Door hinges | Misumi HHPSN5 metal hinges (bought); the hinge-side door frame edge in `07-door-frame-0.8` has the recess |
| 12864 display and hour meter skirt sections | Hidden in Thunderbird, not part of the current skirt layout |

Retired and replaced parts: `../retired/README.md`.
