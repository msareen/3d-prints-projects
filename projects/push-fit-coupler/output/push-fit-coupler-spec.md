# Push-fit coupler: screw-joined mount + attachment — revision 4

## Design
Two PLA parts joined by an M10×1.5 screw thread.

- **Mount** (`push-fit-coupler-mount`): the original Anti-Gravity Handle mount from the supplied 3MF. Its only change: the Bambu twist-lock socket (Ø12 recess, three arc slots, Ø3 centre hole) is filled with the block's own outline, 6 mm deep, and a blind M10×1.5 threaded hole, 7 mm deep, is cut on the same axis. Printed in its original orientation.
- **Attachment** (`push-fit-coupler-attachment`): the threaded body with the M6×1 seat for the brass PC4-M6 fitting, the 2.6 mm filament guide and the entry funnel. Revision 4 makes the body 12.4 mm deep and uses its back face as the stop. The 6 mm M10×1.5 male stub comes straight off that face; there's no neck or shoulder. It screws into the mount until the back face seats on the socket face. The fitting axis stays 5.8 mm from the front, so a hex up to 12.0 mm across the corners stays 0.6 mm clear of the mount face.

Both threads come from one helix defined in the assembled position. The filament axis therefore ends at the revision-2 angle (+55° in source X/Z) when the stop face seats.

## Full dimension register
All lengths in mm. **Bold IDs** are new or changed in revision 4; (r3) marks rows added in revision 3.

| ID | Dimension | Value | Basis | Confidence | Critical | Source |
|---|---|---:|---|---|---|---|
| D1 | Mount X envelope (original, unchanged) | 40.7 | measured | high | yes | input/pushfit_coupler.3mf |
| D2 | Mount Y envelope (original, unchanged) | 31.1813 | measured | high | yes | input/pushfit_coupler.3mf |
| D3 | Mount Z envelope (original, unchanged) | 15.2 | measured | high | yes | input/pushfit_coupler.3mf |
| D4 | Fitting thread major diameter (M6) | 6 | given | high | yes | User confirmed M6x1 |
| D5 | Fitting exposed thread length | 5 | given | high | yes | User |
| D6 | PTFE tube OD | 4 | measured | medium | yes | Listing screenshot |
| D7 | Filament diameter | 1.75 | measured | medium | yes | Listing screenshot |
| D8 | Fitting thread pitch | 1 | given | high | yes | User |
| D9 | Body width | 16 | default | medium | no | rev 2 |
| **D10** | Body depth; back face is the stop (was 11.6) | **12.4** | default | medium | no | rev 4: D53 + D54/2 + D55 |
| D11 | Body height / filament path length | 12 | default | medium | no | rev 2 |
| **D12** | Stop face Y = body back face (was 20) | **12.4** | default | medium | no | rev 4: neck removed |
| D16 (r3) | Joint axis Z above bed (was 0.8) | 3.8 | default | medium | no | rev 3: stub sits on a flat |
| D32 | Filament guide bore | 2.6 | default | medium | no | rev 2 |
| D33 | Filament entry mouth | 5 | default | medium | no | rev 2 |
| D34 | Entry funnel depth | 1.2 | default | medium | no | rev 2 |
| D35 | M6 seat total depth | 5.4 | default | medium | no | rev 2 |
| D36 | M6 seat chamfer | 0.4 | default | medium | no | rev 2 |
| D37 | Bed-edge relief | 0.2 | default | medium | no | rev 2 |
| D38 | Original socket mouth Ø (now filled) | 12 | measured | high | no | source sections |
| D40 | Original slot outer radius (fill covers it) | 7 | measured | high | no | source sections |
| D42 | Original slot depth (fill covers it) | 5 | measured | high | no | source sections |
| D43 (r3) | Joint thread major Ø (M10) | 10 | default | medium | no | rev 3: leaves ≥2.4 mm wall in the 15.2 mm block |
| D44 (r3) | Joint thread pitch (ISO coarse) | 1.5 | default | medium | no | rev 3 |
| D45 (r3) | Joint thread clearance per side, each part | 0.2 (sliding) | default | medium | no | PLA profile |
| D46 (r3) | Mount hole depth from socket face | 7.0 | default | medium | no | rev 3; 3.0 mm back wall |
| D47 (r3) | Male stub length beyond the stop face | 6.0 | default | medium | no | rev 3; 1 mm short of hole bottom |
| D48 (r3) | Hole mouth chamfer | 0.8 | default | medium | no | rev 3 |
| D49 (r3) | Stub tip chamfer | 0.8 | default | medium | no | rev 3 |
| D52 (r3) | Socket fill depth from face | 6.0 | derived | medium | no | covers D42 + 1 mm |
| **D53** | Fitting / filament axis Y from body front | **5.8** | default | medium | no | rev 2 position, now its own parameter |
| **D54** | Largest fitting hex across corners that clears the mount | **12.0** | default | medium | no | design limit; catalogue PC4-M6 = 10 AF / 11.55 AC |
| **D56** | Male thread pre-shift out of the hole (≈41° of phase) | **0.17** | derived | medium | no | review finding: closes the free turn past the stop |
| **D55** | Gap between that hex and the mount face plane | **0.6** | derived | medium | no | D12 − D53 − D54/2 |

Removed in revision 4: D13 (shoulder thickness), D15 (neck width), D50 (shoulder Ø), D51 (neck height).
Removed in revision 3: D14 (flange height), D17–D31 (snap fingers, hooks, reliefs, key, locating land), D39 and D41 (twist-lock slot details, no longer mated).

## Feature positions
- Attachment body: X=-8..8, Y=0..12.4, Z=0..12. M6 fitting screws downward into the top at X=0, Y=5.8. The back face (Y=12.4) is the stop.
- Filament passage: axis X=0, Y=5.8, through Z (unchanged).
- Male stub: axis X=0, Z=3.8, Y=12.4..18.4, flat at the bed.
- Mount (print layout offset X=+14): socket axis source X=7.6, Z=7.6, along −Y from the face at Y=31.1813. Fill Y=25.18..31.18; threaded hole Y=24.18..31.18.

## Assumptions and setup
- Revision 4 (2026-11-28): the user asked to shorten the space between the body and the screw as much as possible. The limit is the fitting's hex, which must not cross the mount face plane.
- The fitting's hex was not measured. The catalogue PC4-M6 is 10 mm across flats (11.55 across corners); the design allows up to 12.0. Measure across the corners before printing, and if it's larger, raise D10/D12.
- Tighten the brass fitting into the attachment *before* screwing the attachment into the mount: only 0.6 mm is left on the mount side of the hex.
- Confirmed by the user on 2026-11-28 after reviewing the draft renders and the 3D viewer.
- User request (2026-11-28): both parts join by a screw, with the threaded hole in the main mount and the screw on the new attachment. Two output objects.
- A1 mini, 180 × 180 × 180 mm, 0.4 mm nozzle, 0.2 mm layer, PLA only (as rev 2).
- The original mount is otherwise unchanged. It is BY-NC (designer user_1409559140): this modified copy is for personal, non-commercial use, with attribution.
- Seated angle: the filament axis is designed to end at +55° in source X/Z, as in rev 2. It comes from the thread phase, not a key, so it depends on how tight the printed threads are. With a centred thread, the clearance lets the part turn about 55° on the seated face before a flank bears. The male helix is therefore pre-shifted 0.17 mm (D56), leaving about 14° of free turn in CAD and less on a real print. Expect the final angle within about ±15° of the design.
- Printed-on-printed thread: each part gets the 0.20 mm PLA sliding clearance on both radii (0.4 mm radial gap at crests, 0.2 mm on each flank). Adjust in 0.05 mm steps only.
- The stub is trimmed flat at the bed, so about 17 % of the bottom circumference does not engage. Full profile overlaps over about 2.9 turns: about 2.4 turn-equivalents after the flat, plenty for hand tightening.
- Both threads print with a horizontal axis. Print with supports **off**: the remaining overhangs are thread flanks and the arched roof of the M10 hole. The spec flag stays "allowed" only because the strict overhang check flags the flanks.
- No fit coupon; the first print is the fit trial.
- The socket fill sits 0.05 mm inside the block walls, which keeps the mesh clean. That leaves a 0.05 mm step on the rounded corner, below print resolution.

## Validation
Result (`mechanical-check.json`): seated overlap 0, unscrew sweep over 4.5 turns 0, 10° past the stop collides, nominal M6 hardware overlap 0. Printcheck passes on both parts (overhang, small-hole and thin-wall warnings accepted in print-notes.md); all drawing checks pass.

Planned checks: seated overlap and an unscrewing sweep (rotation + 1.5 mm/turn advance) between attachment and mount, both ≈ 0. Nominal M6 hardware clearance as rev 2. Printcheck on both parts; drawing checks.

Revision 1 implementation: original mount retained; added transverse filament path, threaded body, stop, key and two opposed retaining fingers.

Revision 2: PLA-only output. Thread radial clearance 0.15 → 0.10 mm; locating-land clearance 0.25 → 0.20 mm.

Revision 3: the snap-in adapter becomes a screw joint, at the user's request. The mount's twist-lock socket is filled and an M10×1.5 hole is added. The attachment drops the fingers, key and land, and gets a neck, a Ø14 shoulder and an M10 stub. Output: two objects (mount, attachment).

Revision 4: neck and Ø14 shoulder removed, at the user's request (shorten as much as possible). The body is 12.4 mm deep and its back face is the stop; the stub starts there. The fitting axis stays at Y=5.8, leaving 6.6 mm to the mount face: room for a hex up to 12.0 mm across the corners plus 0.6 mm. The attachment shrinks from 26 to 18.4 mm. The mount is unchanged. After an independent review: the male helix is pre-shifted 0.17 mm (D56) so the part does not turn about 55° past the design angle on its seated face; corrected back wall (3.0 mm) and engaged turns (about 2.4); supports off; slicer elephant-foot compensation advised.
