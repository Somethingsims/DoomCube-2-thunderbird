# Top section and tophat plan

**Status 2026-12-31: next up. Nothing in this plan is modeled.** The user wants it planned first, so don't change Thunderbird until the four questions below are answered and the user has approved a side view.

## What the user asked for

- Clean up the top parts now that the Z drives are at the bottom.
- Keep the skirts on the top now.
- When the tophat is added, the current top section just moves up onto the tophat, and the tophat takes its place.

## Proposed plan (Claude's, not approved yet)

1. **Stays on the frame:** extrusions, Z idlers, side and back panels, and the flanges that hold those panels. The two old top deck sheets and their two-groove frame pieces go away.
2. **Lift-off top section:** the top skirts, the four corner pieces already printed, and one lid sheet, tied together so it lifts as one unit. The top skirt ends get redrawn without the Z drive cutouts in their bottom lip (the user's screenshot appears to show one; it came without text). None of the top skirts are printed.
3. **Tophat, later:** same outline as the frame. Its bottom bolts on where the top section sits, its top matches the top of the frame, and it needs its own panel flanges.
4. The Z idlers stick up 5 mm above the frame at each corner (z 320, frame top 315). Both the top section and the tophat need clearance there.

## Questions waiting for the user

| Question | Claude's suggestion |
| --- | --- |
| Where does the lid go? | Near the top of the skirts. At Z 350 the toolhead is about 15 mm below the old deck; a high lid makes that roughly 90 mm. The skirts then become part of the heated chamber and need sealing, maybe foam |
| Clear or solid lid? | One sheet of clear polycarbonate (an earlier note says the user wants to see in through the top). ACM with foam holds heat better |
| How does it come off? | A few screws. Latches if the user wants to open the top often |
| Is there already a tophat, or are we designing one? | If there is one, get its size. If not, 200 mm tall instead of the 250 mm in decisions.md, because the top section adds height |

## Next steps

1. Get the four answers.
2. Check how the top skirts and corner pieces fasten to the frame and to each other. This wasn't done: the model export was stopped partway, and it was read-only.
3. Draw a side view of both setups, now and with the tophat, for the user to approve.
4. Then change the model and export STLs. The user does the slicing.
