# Top section and tophat plan

**Status 2026-12-31: the user is fine with the modeled tray and double-pane top door for now.** The 7 screw tabs on the door frame were redesigned on 2027-01-01 (section "Door frame joints"). Don't export the top parts until the user has approved the new top. Next, probably a riser that lifts the top door for the filament path, and later a tophat of our own design (user, 2027-01-01). **The 80 mm riser is modeled since 2027-01-01 (section below): it lifts the skirts 34 mm and carries the door inside them.** The tophat isn't modeled. The cut list and `top-panel.dxf` still have the old top panel.

## What the user asked for

- Clean up the top parts now that the Z drives are at the bottom.
- Keep the skirts on the top now.
- When the tophat is added, the current top section just moves up onto the tophat, and the tophat takes its place.

## Direction from the user, 2026-12-31

- The lid goes down at the skirts' bottom lip, so little of the skirt is exposed to chamber heat. This replaces "near the top of the skirts" below.
- Fewer parts. The first concept (12 raised clips, 4 corner fillers, a lid resting on top of them) was rejected: the lid has to sit flush inside whatever holds it, and the black corner filler was awkward.
- The flange that holds the outside panel also carries the top panel.
- A standard umbilical from the toolhead goes in the model, to see how much room it needs.

- After the second concept (one flat sheet on a ledge): the flanges should meet in the corner around the idler, a lip or tray should give the panel contact all around, and the top panel becomes two sheets with foam tape between and its own frame, more like a door.

Third concept, modeled in Thunderbird 2026-12-31:

- **Tray:** part of the 3 front flanges and the 9 tray strips. The floor is the flange top (z 319.9 to 320), filled in to 0.3 mm around the Z idlers, whose tops are at the same height. A 1.6 mm wall stands outside the idlers, 240.3 mm from center, up to z 331.1. The flange ends meet in a miter with a 0.28 mm gap.
- **Skirts:** the lips of all 12 top skirt mains are trimmed about 7 mm on the inner edge to make room for the wall. That leaves about 1 mm of lip inside the screw holes, and the wall sits about 0.3 mm from a 5.7 mm M3 button head. The 8 end pieces also have their old Z drive slots filled and mitered corners.
- **Door:** two 474 x 574 x 3 mm sheets with 8 x 2 mm foam tape between, in a U-shaped printed frame of 7 pieces: 2 rear corners with hinge knuckles, 2 front corners, 2 sides, and 1 front piece with the handle. The largest piece is about 243 x 220 mm. The door has 0.6 mm clearance per side in the tray and rests on 8 x 2 mm foam tape that also runs over the idler tops. Its brim covers the tray wall with 0.5 mm to spare, so it also limits how far the foam compresses.
- **Frame joints:** redesigned 2027-01-01, see "Door frame joints" below. The first version had 7 tabs standing up from the frame.
- **Hinge:** one group per side, 156 to 205 mm from center on the 2 rear end tray strips: 3 door knuckles between 4 posts on a solid base, with a single M3x50 SHCS as the pin into an M3x5x4 insert. The pin goes in from the middle of the printer. The kit has 4 M3x50, and the G2E umbilical mount also uses that length. The Misumi HHPSN5 hinges don't fit behind the door. The rear skirt end lips have one 50 mm notch each. The door opens to about 97 degrees and then rests on the rear skirt accents.
- **Front:** one handle, no magnets (user, 2026-12-31). The door's own weight holds it closed.
- **Checks:** all 32 skirt screw holes line up through the flanges and tray strips (2026-12-31). No overlaps closed, and none with the door swung from 0 to 95 degrees at 7 positions (rerun after the split). The old 0.1 mm overlap between the flanges and the extrusion tops is gone too. Fit clearances need a test print.

Printing (suggested, needs a test print). The goal is easy printing, not less plastic (user, 2026-12-31). The 9 back and side flanges are split in two, without the old leg into the chamber (user, 2026-12-31). That makes 21 pieces: 3 front flanges, 9 panel flanges and 9 tray strips.

- **3 front flanges:** one piece, flat as modeled, no overhangs.
- **9 panel flanges:** the bottom flange shape turned over, with a 10 mm outer lip. Print top face down. The only overhangs are bridges about 10 mm wide, no support.
- **9 tray strips:** floor, ledge and wall, with a flat bottom at z 315. Print as modeled, no support. The two rear ends carry the hinge posts.
- **How they stack:** the two tabs overlap on the extrusion, 2.4 mm each with 0.1 mm between, under the same M3 skirt screws.
- **Extra screws:** one more M3 on each side of the rear, 218 mm from center (y 245), between the hinge and the corner. It has a 3.4 mm hole through the tray strip and the rear skirt lip and goes into the same extrusion slot.
- **Door frame:** flat, as modeled, with support inside the sheet slot (6 mm deep) and under the brim.

- **Umbilical conflict, not solved:** a 550 mm umbilical with both glands pointing up stands about 180 to 300 mm above the gantry (calculated shape, no gravity). At Z 350 that is 57 to 182 mm above z 325; the door's underside is at z 322. With the toolhead at the back it touches the door from about Z 165. The toolhead itself clears the door by about 37 mm at Z 350.

## Riser, then tophat (user, 2027-01-01)

The user will probably add a riser that lifts the lid, to give the filament path some room at the top, before moving to a tophat. The tophat will be our own design, worked out from the model.

**Height: 80 mm, calculated 2027-01-01 for a sideways filament and wire exit** (`plan/umbilical-plan.md`). Approved by the user 2027-01-01. Earlier notes on the height:

- With the toolhead at the back at Z 350, a 550 mm umbilical with both glands pointing up stands 57 to 182 mm above z 325, and the door's underside is at z 322. So that loop needs about 60 to 185 mm more height.
- A sideways exit at the toolhead with a flatter loop should bring that down. Try it before setting the height.
- The riser can use the same footprint as the door tray, so the door and its hinges move up unchanged. That needs checking in the model.
- It adds wall that needs insulation, and height that the chamber heater has to fill.

## Riser as modeled, 2027-01-01

In Thunderbird under `Panels and Door/Riser`. Pictures: `design/filament-path/riser-closed.png`, `gantry-at-z350.png` and `hinges-flush.png`. Not printed or tested.

**Third version, same day (user).** The first version stood above the skirts. The second put the skirts on top of an 80 mm band, and the door ended up deep inside them. Now the two are merged: the riser lifts the corner pieces and leaf skirts by 34 mm, and its inner wall carries the door up inside them, so the tops of the hinges are level with the top edge of the skirts (z 420.9).

- **Shape:** 8 black pieces (4 corners, 4 straight middles). Outside, a plain band from z 320 to 353.8, flush with the panels. Inside, a 3 mm wall up to the door ledge. The door is as high as before (sheet underside at z 403.6), so the filament path keeps its 80 mm.
- **Skirts:** unchanged, still tapered. The top edge is at z 420.9.
- **Door:** 5 mm shorter at the back, because the hinges touched the taper by 2 mm. The sheets are now **474 x 569 mm**. Hinge pivot at y 241, z 416.4. The handle stands 14 mm above the skirts. The door opens to just over 150°, where its rear corners touch the skirt accents. It has no separate stop.
- **Ring under the band, at the old flange height:** the 9 panel flanges with full 5 mm tabs, 3 flat front strips, and a second set of the 4 `corner_base_accent` pieces.
- **Screws:** one long screw holds skirt, riser and flange together. 31 M3x50 at the old skirt positions (the one at the center rear is left out for the filament), and 8 M5x80 through the corner pieces into the uprights. Lengths are calculated: about 6 mm of the M3 goes into the extrusion slot. Check that against the T-nuts before buying.
- **Joints:** 8, hidden behind the skirts. Each has two M3x8 SHCS into M3x5x4 inserts. Join them before the skirts go on. Seal the butt joints with foil tape or silicone.
- **Filament fitting:** PC4-M10 at x 0, screwed in from the outside and sunk into the band, leaving the back at about z 334, tilted 25°. The hole is 9.1 mm for an M10x1 tap. Starting value, test print it. A short curved guide on the inside wall, part of the same piece, turns the tube up to 40°.
- **Toolhead wires:** three cable tie posts on the inside of the rear wall, then through an opening in the rear right corner, down into the corner extrusion. The rear left corner has the same opening as a spare.
- **Checks:** no overlaps with the door closed or swung from 0 to 150°. The M3x50 hinge pins aren't modeled.
- **Printing (suggested, needs a test print):** as modeled, flat base down, no support expected except perhaps at the filament guide. The largest corner is 198 x 227 mm, the tallest piece 101 mm. The band is modeled solid, so use low infill.
- **Insulation:** not drawn. The inside wall is flat and has room for a strip.

**Still to do:** a smooth guard at the front right idler; decide whether the door needs a stop.

## Door frame joints, 2027-01-01

User: nothing may stick up. Modeled, not printed. Picture: `design/filament-path/door-joint.png` (one frame half and the upper sheet hidden).

- **Joint:** the two pieces overlap 18 mm in a half-lap, each half about 5.6 mm thick. One M3x6 SHCS per joint goes in from above, with its head sunk below the surface, into an M3x5x4 insert in the lower half. 7 screws and 7 inserts.
- **Height:** level with the rest of the frame (z 413.2), 7.7 mm below the skirt tops. Only the hinges and the handle are higher.
- **Sheets:** each joint sits in a notch in the sheet edge, so both 474 x 569 mm sheets get the same 7 notches: 7.6 mm deep, 22.6 mm wide at the bottom, with 45° sides. Centers, seen from above with the printer's center as x 0: rear edge x 0, side edges y 30 and y -130, front edge x -80 and 80. The foam tape between the sheets is interrupted there.
- **Cover:** the frame lips are 5.7 mm wider over 34 mm at each joint, so the notches don't show.
- **Assembly:** slide the two rear corners on diagonally (left first), then the two front corners, then the sides and the front piece straight in. Checked in the model: nothing catches.
- **Printing:** the rear corners are now 251.5 x 224 mm. That just fits the P2S bed, without a brim.

## Proposed plan (Claude's, not approved yet)

1. **Stays on the frame:** extrusions, Z idlers, side and back panels, and the flanges that hold those panels. The two old top deck sheets and their two-groove frame pieces are deleted from the model (2026-12-31).
2. **Lift-off top section:** the top skirts, the four corner pieces already printed, and the top door, tied together so it lifts as one unit. The top skirt ends are redrawn without the Z drive cutouts in their bottom lip (done in the third concept). None of the top skirts are printed.
3. **Tophat, later:** same outline as the frame. Its bottom bolts on where the top section sits, its top matches the top of the frame, and it needs its own panel flanges.
4. The Z idlers stick up 5 mm above the frame at each corner (z 320, frame top 315). Both the top section and the tophat need clearance there.

## Questions waiting for the user

| Question | Claude's suggestion |
| --- | --- |
| ~~Where does the lid go?~~ | Answered 2026-12-31: recessed in a tray formed by the panel flanges, at the skirt lip |
| ~~How does the umbilical get past the low lid?~~ | Answered 2027-01-01: sideways exit at the toolhead, plus the riser |
| ~~Clear or solid lid?~~ | Answered 2026-12-31: two sheets of poly with foam tape between |
| ~~What holds the door down?~~ | Answered 2026-12-31: hinge at the back, single handle at the front, no magnets |
| ~~Is there already a tophat, or are we designing one?~~ | Answered 2027-01-01: our own design, after a riser. Its height is set then; the 200 and 250 mm in older notes no longer apply |
| ~~How tall is the riser?~~ | Answered 2027-01-01: 80 mm, with filament and wires in one bundle out the back wall |

## Next steps

1. ~~Redesign the door frame joints without the tabs.~~ Done 2027-01-01.
2. Check how the top skirts and corner pieces fasten to the frame and to each other. This wasn't done: the model export was stopped partway, and it was read-only.
3. Get the user's OK on the second riser version.
4. Once approved, export STEP files for the 9 panel flanges, 3 front strips, 8 riser pieces, 12 skirt mains and 7 door frame pieces, and update the print jobs, checklist, `top-panel.dxf` and cut list. The user does the slicing.
