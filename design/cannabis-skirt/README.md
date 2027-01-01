# Cannabis leaf skirt (test)

Custom DoomCube skirt: cannabis leaves cut through the 4 mm skirt face, with a contrasting backing panel behind.

## Leaf lattice redesign (2026-10-18, approved and built)

The user asked to go back to the traced leaf, strip detail down to what the printer can do, and lay it out the way the stock hexagon skirt is built. Measured from the `Hexagon Skirts 350` center skirt in Project Thunderbird: every rib is 2.2 mm, the cut window sits 2.2 mm in from the ends and about 4 mm from top and bottom, and cells that reach the window edge are cut off flat (half-hexes at the ends, flat-topped hexes top and bottom).

- Leaf: rebuilt from the trace, one smooth blade per leaflet along its own curved midline (`lattice/leafmodel.py`). Serrations removed. Solid slivers between leaflets under 1.0 mm are filled. Stem slot 1.2 mm.
- Layout (`lattice/lattice.py`, `lattice/final2.py`): leaves in two staggered rows, spaced so the closest gap is exactly 2.2 mm, clipped at the window like the hexes. The leftover space becomes filler cells, split wherever it narrows below 4 mm, with a 2.2 mm rib between every cell (measured median 2.21 mm). Fillers under 15 mm² are left solid. Filler corners are rounded to 1 mm.
- Window: u -70.4…70.4, v 11.0…62.1 (stock hex margins, inside the backing panel). Wider than the 9/29 window.
- User picked option A (34 mm leaves, top row upside down) over a 30 mm checkerboard, and asked for serrations back.
- Serrations (2026-10-18): teeth 2.0 mm pitch, 0.7 mm deep, leaning toward the leaflet tip (slow rise over 85 % of the pitch, sharp drop). They start a third of the way up each leaflet and fade in, so the crowded center stays clean. Teeth only grow outward from a base blade narrowed by half the tooth depth, so the average leaflet width is unchanged and no slivers form between the teeth and the center fill. Settings: `TOOTH_PITCH`, `TOOTH_DEPTH` in `lattice/lattice.py`.
- Current preview: `leaf-lattice-a.svg` (true scale) and `leaf-lattice-preview.png`. 11 leaf cut-outs (4 are clipped pieces at the right end), 17 fillers, 46 % open. Polygons for Fusion are in `leaf-lattice-a.json` (one outline per cut-out, about 275 points per full leaf, 25-50 per filler). Ribs measure 2.15-2.2 mm after simplification. `lattice/export.py <outdir>` regenerates them.
- Fusion build (2026-10-18, approved by the user). Done: construction planes `Leaf tool tilt` (79.69° about X from XY, hidden) and `Leaf tool plane` (offset 247.68 mm, 0.5 mm outside the outer face). 28 tool bodies `LatticeTool ...` (11 leaf pieces, 17 fillers), one sketch + new-body extrude per batch, 5 mm deep (s 242.68-247.68). Each batch took 2-6 s and every volume matches area x 5 mm. Then, with the user's go-ahead: old 9/29 cuts suppressed (timeline 2, 4, 6; skirt back to 64.669 cm³, 287 faces), saved, test Combine with one leaf (`Lattice cut test leaf`, 0.3 s, 1,076.8 mm³ removed), then `Lattice cut` with the other 27 tools (3.0 s, 11,851.2 mm³). Result: `Skirt Main` 51.741 cm³, 3,326 faces, 1 lump; backing panel unchanged at 23.076 cm³. Saved. Next: test print.
- Fusion mapping from layout (u, v) to model mm: (u, -251.23 + 0.17889 v, 0.98387 v), then `sketch.modelToSketchSpace`.

## Earlier state (2026-09-29)

- Fusion file: `Cannabis Skirt Test` (Default Project, single-component Part Design). Bodies: `Skirt Main` (Bruag center skirt with its pattern filled, 146 mm) and `Backing Panel` (stock Bruag center panel). Appearances: matte black / glossy green.
- Leaf artwork: the user's `Canna Leaf.svg` (R&D root). It holds only an embedded PNG, no vector path, so it was traced with OpenCV (`canna_trace.py`): 468-point outline, plus a separate 1 mm stem slot because the traced stem is ~0.3 mm wide at print scale.
- Layout: `canna_pack3.py` (nesting packer: centers from free space, 24 rotations per center, 1.5 mm gap, sizes 32 down to 11 mm). Best: seed 3, 14 leaves, 29 % coverage. Data for Fusion: `canna-leaf-layout.json` (outline, stem, placements). Preview: `canna_layout.png`.
- **Cut so far: leaves 1-7 of 14** (the 7 largest), saved as version "Traced Canna Leaf.svg leaves 1-7 of 14". Timeline: one `Canna leaves a-b` sketch + `Leaf cutouts a-b` cut per batch.
- **Left to do: the 7 small fillers (11-18 mm), placements 8-14 in the JSON.**

## How to continue (user asked to remember this)

Don't keep adding sketch+cut batches on the skirt face: each cut makes the body heavier (3,749 faces after 7 leaves), and the time grows fast (1 leaf 3 s, next 3 leaves 29 s, next 3 about 11 min with Fusion frozen).

1. Show the user an SVG of the proposed layout first (true scale, skirt outline + leaf window) and get approval. Then save the document.
2. Build the remaining leaves as separate tool bodies away from the skirt (sketch on a plain construction plane parallel to the face, extrude 4.5 mm), not as sketches on the skirt's face.
3. Subtract them from `Skirt Main` in one Combine (cut), `Backing Panel` excluded.
4. Try one filler leaf first; if it takes more than a few seconds, stop and tell the user before the rest.
5. Check: removed volume = leaf area x 3.87 mm, `Skirt Main` still 1 lump, panel volume unchanged (23.076 cm3).

Open question for the user: keep the smallest filler at 11 mm (leaflets ~1.3 mm wide, sub-mm teeth, borderline on a 0.4 mm nozzle) or raise the minimum to 14 mm and repack.

## Geometry reference

- Face coordinates: u = along the skirt (mm, 0 = center), v = up the 10.3° slanted face. Point on the outer face: (u, -251.23 + 0.1789 v, 0.9839 v) mm in the skirt's local frame.
- Outer face plane: s = -0.9839 y + 0.1789 z = 247.18 mm; inner side of the face 243.31 (face 3.87 mm thick); panel 240.4-243.4.
- Leaf window: u -66…66, v 15…60 (inside the backing panel with margin).
- Cut: 4.5 mm, `ExtentDirections.NegativeExtentDirection` from a sketch on the outer face, participant body `Skirt Main` only. Delete the sketch's projected reference curves before collecting profiles, or the whole face becomes a profile and gets cut.

## Earlier test

`leafgen.py` / `layout-seed11.png`: first version with generated 7-leaflet leaves (seed 11, 6 leaves). Replaced by the traced leaf.

## Later

Test print, then the 246 mm side centers, the end pieces and the front/back pieces, each with its own layout.

## Thunderbird skirts (2026-10-18)

Done in `Project Thunderbird` (saved after each step):
- Removed the Bruag and Slotted skirt sets.
- Every printed part that rendered red is now `Printed Purple` (161,26,219, the purple already used on the upper corners). Appearance names in this file don't match their colors, and the API resolves all 63 appearances named "Opaque(209,204,192)" to the first one, so red parts were found by looking: panel frames, skirt flanges, door handle, Mantis A/B drive frames, tensioners, idler carriers, and every "Opaque(214,0,0)" body. The two MGN09 rail models stay red (bought parts).
- Blank set resized for Vorlong: front sections, front end pieces, display and hour-meter sections moved 100 mm forward. The 4 side centers and their accent strips are 246 mm: ends kept, middle filled with 40 mm slices of the original, screw holes at the flange positions -165/-88.33/-11.67/65, pegs and accent holes at -160/-86.67/-13.33/60. Script: `lattice/stretch2.py`.
- Hexagon set renamed `Leaf Skirts`. Hex holes filled (each filled main is the blank piece minus the panel pocket, checked to 0.0 mm³), moved and stretched the same way, panels stretched to 246 mm.

Next: cut the leaf layouts into the 21 visible Leaf mains. Layouts in `thunderbird/` (`center-146`, `center-246`, `end-164`, `.svg` + `.json`, window-centred u right / v up as seen from outside). Per-piece frames in `lattice/frames.json` (`origin` is the centre of the outer face loop at stock position; add -100 mm y for moved pieces, and the 246 centers' windows are offset 50 mm toward the front).
- Display (top front center) and hour-meter (bottom front right end) slots now use normal pieces in both sets; the two unique sections are hidden, not deleted. The power-inlet slot (bottom rear center) still uses the unique part. The Leaf set is the visible set; the Blank set is switched off.
- Parts rebuilt through the API can draw stale (looked like gaps) until the occurrence is toggled off and on; the geometry was in place.
- Leaf lattice cut into all 23 visible Leaf mains (2026-10-18, user approved the three layouts, panels stay purple). Each removed volume matches open area x 3.87 mm to 0.01 %, every main is one piece. Method: the three patterns were built once as single tool solids in an unsaved scratch document, copied into Thunderbird with TemporaryBRepManager, placed with each piece's face frame (`lattice/cut_pieces.json`, `lattice/apply.py`) and subtracted. Bottom rear center (power inlet slot) is uncut and hidden.
- Leaf set exported and staged 2026-11-10 in `print-staging/08-leaf-skirts/` (16 distinct files with quantities; top/bottom and left/right ends are different files). Blank set not exported. Since 2026-12-31 that folder holds 12 STEP files: the 12 top mains were redesigned and aren't exported yet. Next: test print one leaf main.
