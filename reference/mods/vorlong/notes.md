# Vorlong +100mm Y — Mod Notes

## Sources

### TheSin- / Vorlong_+100y (base frame mod)
https://github.com/DraftShift/StealthChanger/tree/main/UserMods/TheSin-/Vorlong_%2B100y

Extends Voron 2.4r2 Y-axis by 100mm: longer 2020 extrusions, gantry extrusions,
MGN9H rails, GT2 belts (+200mm), larger acrylic side/top panels, coroplast
deck/bottom panels, and new printed side skirts. Size variants for 250/300/350
build plates — this build uses the 350 variant.

`STLs/Skirts/side_skirt_a_350_+100y_x2.stl` and `side_skirt_b_350_+100y_x2.stl`
in this folder match this mod's output. **Not used for this build:** they don't fit the
DoomCube corners, so the Thunderbird Leaf skirts replace them
(`03-workspace/stage-01-frame-gantry-build/output/retired/README.md`).

### Tavroswyn / Vorlong_+100y (StealthChanger deck panel mod)
https://github.com/DraftShift/StealthChanger/tree/main/UserMods/Tavroswyn/Vorlong_%2B100y

Stage 4 relevant. Extends the deck panel (not the frame) to add a 100mm bay
fitting three DIN rails + one fan each, for StealthChanger electronics
(Nitehawk boards, USB hub, etc.) on a Vorlong +100y frame. Includes a modified
`350_+100y_Deck_Panel.dxf` and matching side skirts.

Note: the middle fan-bay printed section is large — README suggests bisecting
it vertically for smaller beds; held together by the fan/retainer at final
assembly.

Not yet pulled into `CAD/`, `Drawing_DXFs/`, or `STLs/` here — do that when
Stage 4 electronics layout is being planned (see
`03-workspace/stage-04-toolchanger/CONTEXT.md`, Phase B step 4/5 — umbilical
and USB hub wiring).
