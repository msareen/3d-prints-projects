# bed-side-table: design specification

> Status: **confirmed**, revision 8. All dimensions in mm. Machine-readable twin:
> `spec.json` (same IDs). The model is built only from what is written here.

Revisions:
- rev 8 (2026-12-12): inner plate tip 5.8 -> 6.3 thick (D41, user: 'revert that 0.5mm reduction', 'go ahead with 6.3'); total reduction 0.7 from the 7. Shelf and both test pieces.
- rev 7 (2026-12-12): the shelf gets the tested inner plate (user: 'where is the 45 degree 15mm drop'): root 8 thick (D1 7 -> 8) for 25, 45 deg step, 5.8 thick for the last 15 (D41, D36), floor 4 -> 4.6 (D7, D8), tray set back 1 (D45, D6 170 -> 169), brace X 76.5 (D17), overall X 88.6 (D4).
- rev 6 (2026-12-12): inner plate tip 5.6 -> 5.8 thick (D41, user: total reduction 1.2 mm from the shelf's 7); both test pieces. The shelf is unchanged.
- rev 5 (2026-12-12): inner plate tip 6.3 -> 5.6 thick (D41, user); new third part F11, the inverse-L test piece (D44), on its own plate. The shelf is unchanged.
- rev 4 (2026-12-12): rail gap 71.5 -> 72.0 (D3, user). The outer plate moves 0.5 to Y 79..89, the brace foot on it to X 76.8 (D17), the fit test piece is 90 wide. Everything else as rev 3 (the shelf still has its rev 2 floor, the test piece the rev 3 changes).
- rev 3 (2026-12-12): fit test piece only, at the user's request: inner plate 8 thick for the first 25 and 6.3 (7 - 0.7) for the last 15, cap 4.0 -> 4.6 (D39 to D43). The shelf is unchanged.
- rev 2 (2026-12-12): after the structural review: floor 3 -> 4 (D7, D8; the taper of the 3MF dropped, D9), inside fillet R2.5 -> R1 (D13), brace foot Y 154.9 -> 164 with the angle kept (D17 76.8, D18 164); overall X 87 -> 88 (D4). The fit test piece cap is 4 thick. Outer corner round R1 (D33, user), chamfers 0.4 / 0.6 at the Z ends (D34, D35).
- rev 1, build (2026-12-12): tray 180 -> 170 so the footprint keeps the 5 mm printcheck margin (D6, D31); D20, D22, D28 move 10 with the far end; D6 critical again.
- rev 1, confirmed (2026-12-12): the user removed the X-brace and asked for the plan and elevations; taken as the confirmation. D14, D15, D33 and F9 deleted; the fit test piece sits at X 100..130 in the model frame (envelope X 130).
- rev 1, draft c (2026-12-12, before confirmation): inner and outer corrected (user): the plate towards the mattress (tray end) is the inner one, 7 thick and at most 40 deep (D1, D36); the room-side plate with the diagonal brace is the outer one, 10 thick and 72 deep (D2, D38). The X-brace is removed (user). The tray is back to 180. Brace foot, taper start and overall X change (D4, D17, D18, D9).
- rev 1, draft b (2026-12-12, before confirmation): a fit test piece added as a second part (F10, D37).
- rev 1 (2026-12-12): first spec, from input/Mensolina_per_letto_PLA.3mf. Rail gap 25.4 -> 71.5 (user), X-brace (user, removed again in draft d).

## 1. Purpose and context

A bedside shelf that hangs on a bed ledge, the same design as the user's
Mensolina_per_letto 3MF (a tray with two hook plates, a diagonal brace, two
phone ribs and a glasses eyelet), with these changes:
1. the gap between the two hook plates, which sits over the ledge, grows from 25.4 to **72** mm;
2. the **inner** plate (towards the mattress) goes between the mattress and the frame, so it stays 7 thick and at most **40** deep;
3. the **outer** plate (room side) carries the load, so it is **10** thick and **72** deep (the 3MF has 7 and 57).

The tray carries a phone, a watch, a small lamp or a plant; the load is light but it acts as a lever on the outer plate.

A second, small part, the **fit test piece**, is a 30 mm slice of the hook that can be printed first to check that it goes onto the ledge.

## 2. Inputs reviewed

| File | Kind | What it shows / says | Usable for |
|---|---|---|---|
| input/Mensolina_per_letto_PLA.3mf | model | One mesh, 72 x 180 x 180 (X, Y, Z of the file), A1 mini, PLA, 0.4 / 0.2, tree supports, 6 walls. Photos show a black tray on a bed ledge with a phone, watch, plant and glasses hanging from the eyelet | every size, by sections of the mesh |
| input/brief.md | text | The user's words: gap 71.5 inner, rest the same, add a cross support on the outer side | D3 (the X-brace was added, then removed by the user) |
| chat, 2026-12-12 | text | inner (towards the mattress): at most 40 deep, 7 thick; outer: more thickness and length; a small test piece for the ledge | D1, D2, D36, D38, F10 |

## 3. Coordinate system and datum

- Origin: the corner at the tray end (Y = 0, the mattress side), the rim top (X = 0), the bed (Z = 0).
- X: hook direction: 0 at the rim top, grows downward in use; the inner plate ends at X = 56, the outer plate at X = 88.
- Y: from the tray end (mattress side) towards the far end of the tray; the tray is 170 long.
- Z: up = print direction = along the bed ledge; the part stands on Z = 0.
- Front of the part faces -Y (the tray end, with the inner plate).

(The 3MF's own frame is the same but centred: X_ref = X - 36, Y_ref = Y - 90, Z_ref = Z - 90.)

## 4. Views and extracted dimensions

The views were extracted first, from sections of the 3MF mesh and from renders of it (front, right, top). The old 25.4 gap is replaced by 72, and the plates by the user's sizes.

### 4.1 Front elevation (looking along +Y; X right, Z up)
- Sources: input/Mensolina_per_letto_PLA.3mf
- Outline: the tray-end wall (rim, X 0..16.6) and the inner plate (X 16.6..56.6) as a 171.4 tall panel; behind it the outer plate shows from X 56.6 to X 88.6; the eyelet ring peeks over the top edge near X 5..10 up to Z 180

| ID | Dimension | Value |
|---|---|---:|
| D4 | overall depth X: rim top to the outer hook plate tip | 88.6 |
| D5 | tray and hook plate length along Z | 171.4 |
| D26 | eyelet ring outer diameter | 10 |
| D29 | eyelet outer centre Z (ring top at Z 180) | 175 |
| D30 | eyelet X start (ring is 5 thick along X) | 5 |
| D32 | overall height Z (A1 mini bed limit, ring top) | 180 |
| D36 | inner hook plate depth below the floor underside (goes between mattress and frame) | 40 |
| D38 | outer hook plate depth below the floor underside | 72 |

### 4.2 Side elevation (looking along -X; Y right, Z up)
- Sources: input/Mensolina_per_letto_PLA.3mf
- Outline: the two plate edges as strips 171.4 tall: the inner plate Y 0..8 and the outer plate Y 80..90 with the 72 gap between; the tray floor runs on to Y 170; the eyelet ring above the top edge at Y 125

| ID | Dimension | Value |
|---|---|---:|
| D1 | inner hook plate thickness at the root (first 25 below the floor; mattress side) | 8 |
| D2 | outer hook plate thickness (room side, with the diagonal brace) | 10 |
| D3 | rail gap, inner clear width between the two hook plates | 72 |
| D5 | tray and hook plate length along Z | 171.4 |
| D6 | tray length along Y (Y 1..170) | 169 |
| D12 | rim wall thickness at the two Z ends | 2.6 |
| D24 | phone rib start Z | 10.8 |
| D25 | phone rib length along Z | 150 |
| D27 | eyelet hole diameter | 7 |
| D28 | eyelet centre Y | 125 |
| D29 | eyelet outer centre Z (ring top at Z 180) | 175 |
| D31 | overall length Y (A1 mini bed 180 less 2 x 5 margin) | 170 |
| D32 | overall height Z (A1 mini bed limit, ring top) | 180 |
| D34 | bottom edge chamfer at Z = 0 (bed side) | 0.4 |
| D35 | top edge chamfer at the far end of Z | 0.6 |
| D37 | fit test piece length along Z | 30 |
| D39 | fit test piece: inner plate root thickness (first section, from the cap) | 8 |
| D40 | fit test piece: inner plate root section length (from the cap) | 25 |
| D41 | fit test piece and shelf: inner plate tip thickness (last section) | 6.3 |
| D42 | fit test piece: inner plate tip section length | 15 |
| D43 | fit test piece: cap (ledge bridge) thickness | 4.6 |
| D44 | inverse-L test piece: cap length beyond the inner plate's gap face | 20 |

### 4.3 Top elevation (looking down -Z; X right, Y up)
- Sources: input/Mensolina_per_letto_PLA.3mf (top render and sections at Z = 0 and 60)
- Outline: the profile that is the same all along Z: the tray as a 12 deep rim around a 4.6 thick floor along the left (X 0..16.6), the inner plate Y 0..8 running right to X 56, the outer plate Y 80..90 running to X 88 with the 72 gap between, the diagonal brace from the outer plate's tray-side face back to the floor, two phone ribs near the far end

| ID | Dimension | Value |
|---|---|---:|
| D1 | inner hook plate thickness at the root (first 25 below the floor; mattress side) | 8 |
| D2 | outer hook plate thickness (room side, with the diagonal brace) | 10 |
| D3 | rail gap, inner clear width between the two hook plates | 72 |
| D4 | overall depth X: rim top to the outer hook plate tip | 88.6 |
| D6 | tray length along Y (Y 1..170) | 169 |
| D7 | floor thickness (= the cap of the test, D43) | 4.6 |
| D8 | floor thickness at the far end (= D7: the taper of the 3MF is dropped) | 4.6 |
| D9 | floor taper start (Y); no taper now, so it is the far end | 170 |
| D10 | rim height above the floor top | 12 |
| D11 | rim wall thickness at the two Y ends | 3 |
| D13 | inside fillet on every inside corner of the profile | 1 |
| D16 | diagonal brace thickness (outer plate to floor) | 3.6 |
| D17 | diagonal brace foot on the outer plate: X of its inner face | 76.5 |
| D18 | diagonal brace foot on the floor underside: Y of its inner face | 164 |
| D19 | phone rib thickness (both ribs) | 2 |
| D20 | straight phone rib: Y of its near face | 162.1 |
| D21 | phone rib top, X (both ribs) | 3 |
| D22 | leaning phone rib: Y of its near face at the floor | 142.4 |
| D23 | leaning phone rib: lean towards +Y over its height | 2.4 |
| D31 | overall length Y (A1 mini bed 180 less 2 x 5 margin) | 170 |
| D33 | outer corner round on the profile (every convex corner) | 1 |
| D36 | inner hook plate depth below the floor underside (goes between mattress and frame) | 40 |
| D38 | outer hook plate depth below the floor underside | 72 |

### 4.4 Plan section at Z = 60 (looking down -Z; X right, Y up)
- Sources: input/Mensolina_per_letto_PLA.3mf
- Why this height: mid length, clear of the rim walls at the Z ends and of the ring; it cuts the plates, floor, rims, brace and phone ribs.
- Outline: cut through both hook plates, the floor with the rim walls, the diagonal brace, both phone ribs

| ID | Dimension | Value |
|---|---|---:|
| D1 | inner hook plate thickness at the root (first 25 below the floor; mattress side) | 8 |
| D2 | outer hook plate thickness (room side, with the diagonal brace) | 10 |
| D3 | rail gap, inner clear width between the two hook plates | 72 |
| D7 | floor thickness (= the cap of the test, D43) | 4.6 |
| D10 | rim height above the floor top | 12 |
| D11 | rim wall thickness at the two Y ends | 3 |
| D16 | diagonal brace thickness (outer plate to floor) | 3.6 |
| D19 | phone rib thickness (both ribs) | 2 |

## 5. Overall description

One piece, printed standing. A **tray** 170 long (Y 1..170) and 171.4 wide (Z): a floor 4.6 thick at X 12..16.6, a **rim** 12 high (X 0..12) round its edge (3 thick at the two Y ends, 2.6 at the two Z ends, R1 fillet inside), and the floor stays 4 thick to the far end (no taper).

Two **hook plates** hang from the floor's underside at the near end, both 171.4 long (Z). The **inner plate** (towards the mattress) is at the tray end, Y 0..8, 7 thick, ending at X = 56 (40 below the floor); above the floor only the 3 thick rim wall stands at Y 0..3. The **outer plate** (room side) is at Y 79..89, 10 thick, ending at X = 88 (72 below the floor). The clear gap between them is **72**.

A **diagonal brace** 3.6 thick joins the outer plate's tray-side face (X 76.8) to the floor underside at Y 164 (about 51 deg, full Z length).

Two **phone ribs** 2 thick, X 3..12 and Z 10.8..160.8, stand on the floor at the far end: a straight one at Y 162.1..164.1 and one leaning 2.4 towards +Y at Y 142.4 at the floor. An **eyelet ring** (outer D10, hole D7, 5 thick, X 5..10) at Y 125 rises from the top rim edge to Z 180. Every outer corner is rounded R1 (D33), and the bottom and top ends of Z are chamfered 0.4 and 0.6 (D34, D35), so there is no sharp edge; the fit test piece has the same R1 corners.

The **fit test piece** (F10) is a separate part on its own plate: a 30 long U channel with a 4.6 thick cap and the same 72 gap. The **inner plate** is stepped: 8 thick for the first 25 above the cap and 6.3 thick (7 - 0.7) for the last 15, the thinner face being the mattress side so the gap is unchanged, with a 45 deg lead-in where it steps. The **outer plate** is 10 thick and 72 deep as on the shelf. No tray, brace or ribs. It slides onto the ledge from the side; it fits if the ledge goes in with no force and no big play, and the thin tip goes in between the mattress and the frame.

## 6. Dimension register

| ID | Dimension | Value | Tol | Basis | Confidence | Critical | Source | Model param |
|---|---|---|---|---|---|---|---|---|
| D1 | inner hook plate thickness at the root (first 25 below the floor; mattress side) | 8 |  | given | high | no | user: the plate towards the mattress had 'max 7mm thickness' (the 3MF has 7.0); later 'first 25mm (more than original) you can go thick': 8 chosen (= D39), the extra goes on the mattress-side face; the last 15 are D41 | |
| D2 | outer hook plate thickness (room side, with the diagonal brace) | 10 |  | given | high | no | user: the outer plate 'could have more thickness'; 10 chosen from the options offered | |
| D3 | rail gap, inner clear width between the two hook plates | 72 | +0.3/-0.0 | given | high | yes | user brief: 'bedhook ... 71.5mm (inner)'; the 3MF has 25.4 (then 72.0, user, 2026-12-12) | |
| D4 | overall depth X: rim top to the outer hook plate tip | 88.6 |  | derived | high | yes | D10 + D7 + D38 = 12 + 4.6 + 72 | |
| D5 | tray and hook plate length along Z | 171.4 |  | measured | high | yes | input/Mensolina_per_letto_PLA.3mf (object_1.model, sections measured): body spans 171.4 along Z (eyelet up to 180) | |
| D6 | tray length along Y (Y 1..170) | 169 |  | derived | high | yes | 3MF 180 shortened by 10 at the far end (printcheck wants 5 mm free on each side of the A1 mini bed, = D31) and by 1 for the thick root (D45) | |
| D7 | floor thickness (= the cap of the test, D43) | 4.6 |  | derived | high | no | structural review 2026-12-12: 3 -> 4 (stress -44 %, sag /2.4), then user: ledge bridge +0.5 -> 4.6 (0.2 grid); the underside goes down so the tray inside stays the same (3MF 3.0) | |
| D8 | floor thickness at the far end (= D7: the taper of the 3MF is dropped) | 4.6 |  | derived | high | no | structural review: the 1 mm lip beyond the brace foot was the weakest spot; the 3MF tapers 3 -> 1 | |
| D9 | floor taper start (Y); no taper now, so it is the far end | 170 |  | derived | high | no | = D6: with D8 = D7 the floor stays 4 mm to the end | |
| D10 | rim height above the floor top | 12 |  | measured | high | no | input/Mensolina_per_letto_PLA.3mf (object_1.model, sections measured): rim top x=-36, floor top x=-24 | |
| D11 | rim wall thickness at the two Y ends | 3 |  | measured | high | no | input/Mensolina_per_letto_PLA.3mf (object_1.model, sections measured): y=87..90 at the far end | |
| D12 | rim wall thickness at the two Z ends | 2.6 |  | measured | medium | no | input/Mensolina_per_letto_PLA.3mf (object_1.model, sections measured): z=-90..-87.4 and 78.9..81.4 (2.5 to 2.6; 2.6 = 13 layers) | |
| D13 | inside fillet on every inside corner of the profile | 1 |  | default | medium | no | structural review: R2.5 would keep a square-cornered ledge from seating; the 3MF has about R2.5 | |
| D16 | diagonal brace thickness (outer plate to floor) | 3.6 |  | measured | medium | no | input/Mensolina_per_letto_PLA.3mf (object_1.model, sections measured): section of the brace across its slope | |
| D17 | diagonal brace foot on the outer plate: X of its inner face | 76.5 |  | derived | medium | no | keeps the 51 deg angle with the foot at Y 164: 16.6 + (164 - 90) / 1.2345 = 76.5 (the outer plate's far face is at Y 90) | |
| D18 | diagonal brace foot on the floor underside: Y of its inner face | 164 |  | derived | medium | no | structural review: foot moved out from 154.9 to 164, so the unsupported lip beyond it is only 6 mm | |
| D19 | phone rib thickness (both ribs) | 2 |  | measured | high | no | input/Mensolina_per_letto_PLA.3mf (object_1.model, sections measured): ribs 2.0 thick | |
| D20 | straight phone rib: Y of its near face | 162.1 |  | derived | high | no | input/Mensolina_per_letto_PLA.3mf (object_1.model, sections measured): y=82.08..84.08, +90, then -10 with the shorter far end (same distance to the end wall) | |
| D21 | phone rib top, X (both ribs) | 3 |  | measured | high | no | input/Mensolina_per_letto_PLA.3mf (object_1.model, sections measured): rib top at x=-33 -> X 3.0 (9 above the floor top) | |
| D22 | leaning phone rib: Y of its near face at the floor | 142.4 |  | derived | high | no | input/Mensolina_per_letto_PLA.3mf (object_1.model, sections measured): y=62.43..64.5 at the floor, +90, then -10 with the shorter far end | |
| D23 | leaning phone rib: lean towards +Y over its height | 2.4 |  | measured | medium | no | input/Mensolina_per_letto_PLA.3mf (object_1.model, sections measured): top face 2.4 further along +Y than the base (about 15 deg) | |
| D24 | phone rib start Z | 10.8 |  | measured | high | no | input/Mensolina_per_letto_PLA.3mf (object_1.model, sections measured): ribs run z=-79.3..70.7 -> Z 10.8..160.8 | |
| D25 | phone rib length along Z | 150 |  | measured | high | no | input/Mensolina_per_letto_PLA.3mf (object_1.model, sections measured): z=-79.3..70.7 | |
| D26 | eyelet ring outer diameter | 10 |  | measured | high | no | input/Mensolina_per_letto_PLA.3mf (object_1.model, sections measured): ring y=40..50 | |
| D27 | eyelet hole diameter | 7 |  | measured | high | no | input/Mensolina_per_letto_PLA.3mf (object_1.model, sections measured): hole y=41.5..48.5, z=82.3..89.1 | |
| D28 | eyelet centre Y | 125 |  | derived | high | no | input/Mensolina_per_letto_PLA.3mf (object_1.model, sections measured): y=45 -> Y 135, then -10 with the shorter far end (same distance to the end wall) | |
| D29 | eyelet outer centre Z (ring top at Z 180) | 175 |  | measured | high | no | input/Mensolina_per_letto_PLA.3mf (object_1.model, sections measured): ring top z=90 -> Z 180; hole centre sits 0.7 higher | |
| D30 | eyelet X start (ring is 5 thick along X) | 5 |  | measured | high | no | input/Mensolina_per_letto_PLA.3mf (object_1.model, sections measured): ring x=-31..-26 -> X 5..10 | |
| D31 | overall length Y (A1 mini bed 180 less 2 x 5 margin) | 170 |  | derived | high | yes | 180 - 2 x 5, the printcheck margin; the 3MF has 180 | |
| D32 | overall height Z (A1 mini bed limit, ring top) | 180 |  | measured | high | yes | 3MF bounding box Z 180.0 = A1 mini bed Z; kept | |
| D33 | outer corner round on the profile (every convex corner) | 1 |  | given | high | no | user 2026-12-12: 'keep the outer edge corner very slightly rounder, so no sharp edge'; 1.0 is the largest that every 3 mm wall allows with margin | |
| D34 | bottom edge chamfer at Z = 0 (bed side) | 0.4 |  | default | high | no | repo template: 0.3 to 0.5 hides elephant foot and softens the edge | |
| D35 | top edge chamfer at the far end of Z | 0.6 |  | default | high | no | repo template: 3 layers, cosmetic | |
| D36 | inner hook plate depth below the floor underside (goes between mattress and frame) | 40 | +0.0/-1.0 | given | high | yes | user: 'inner mean go toward mattress has 40mm limit'; the 3MF has 57 | |
| D37 | fit test piece length along Z | 30 |  | default | medium | no | design choice (new): long enough to feel the fit, small enough to print quickly | |
| D38 | outer hook plate depth below the floor underside | 72 |  | given | high | yes | user: the outer plate 'could have ... long length'; 72 chosen from the options offered (the 3MF has 57) | |
| D39 | fit test piece: inner plate root thickness (first section, from the cap) | 8 |  | default | medium | no | user: 'first 25mm (more than original) you can go thick'; 1.0 more than the 7 of the shelf, chosen for the test. The extra goes on the mattress-side face; the gap-side face stays at Y 7 | |
| D40 | fit test piece: inner plate root section length (from the cap) | 25 |  | given | high | no | user: 'first 25mm' | |
| D41 | fit test piece and shelf: inner plate tip thickness (last section) | 6.3 |  | given | high | no | user: 'last 15mm go 0.7mm less than original': 7 - 0.7 = 6.3; later tried 5.6 and 5.8, then 'revert that 0.5mm reduction' and 'go ahead with 6.3'; the thinner face is the mattress side, so the 72 gap stays | |
| D42 | fit test piece: inner plate tip section length | 15 |  | given | high | no | user: 'last 15mm' (25 + 15 = 40 = D36) | |
| D43 | fit test piece: cap (ledge bridge) thickness | 4.6 |  | derived | high | no | user: 'increase the whole ledge bridge by 0.5mm' on the 4 of the shelf; 4.5 rounded up to 4.6 so every flat face sits on the 0.2 layer grid | |
| D44 | inverse-L test piece: cap length beyond the inner plate's gap face | 20 |  | default | medium | no | design choice: long enough for the L to rest on the ledge and be held in the hand; user: 'a test print with just this small inverse L' | |
| D45 | tray end set back from the inner plate's mattress-side face (Y) | 1 |  | derived | high | no | the 8 root is 1 more than the 7 of before; the tray keeps Y 1..170 so the footprint stays 170 (printcheck margin) | |

## 7. Features

| ID | Feature | Count | Position (from datum) | Dimensions | Notes |
|---|---|---|---|---|---|
| F1 | inner hook plate (mattress side) | 1 | Y 0..8 (D1) at the root, 6.3 thick (Y 1.7..8) for the last 15 (D41), 45 deg step on the mattress-side face; its face is 1 proud of the tray end (D45); X 16.6..56.6 under the floor, Z 0..171.4 | D1, D5, D36 | goes between the mattress and the frame: 40 deep; 8 thick for the first 25 below the floor, a 45 deg step, 6.3 thick for the last 15 |
| F2 | outer hook plate (room side) | 1 | Y 80..90 (D1+D3 .. +D2), X 16.6..88.6 (D38 = 72 under the floor), Z 0..171.4 | D2, D3, D4, D5, D38 | thicker and longer than the inner plate; the rail gap D3 lies between F1 and F2; carries the diagonal brace on its tray-side face |
| F3 | tray floor | 1 | X 12..16.6 (D7 thick), Y 1..170, Z 0..171.4; flat to the far end (the 3MF taper is dropped) | D5, D6, D7, D8, D9 | the floor bridges the whole gap D3 between the plates |
| F4 | rim | 1 | X 0..12 around the floor edge: D11 at the two Y ends, D12 at the two Z ends | D10, D11, D12, D13, D33, D34, D35 | inside fillet D13 at the floor; outer corners rounded D33; chamfers D34 (bed side) and D35 (top) at the two Z ends |
| F5 | diagonal brace | 1 | from the outer plate's tray-side face at X 76.8, Y 89 up to the floor underside at X 16, Y 164; full Z length | D16, D17, D18 | same angle as the 3MF (51 deg); longer because the plate is deeper |
| F6 | leaning phone rib | 1 | base on the floor top at Y 142.4, leaning +Y by D23 to X 3; Z 10.8..160.8 | D19, D21, D22, D23, D24, D25 |  |
| F7 | straight phone rib | 1 | Y 162.1..164.1, X 3..12, Z 10.8..160.8 (a slot to the end wall) | D19, D20, D21, D24, D25 |  |
| F8 | eyelet ring | 1 | centre Y 125, Z 175, X 5..10, on the top rim edge; hole centre Z 175.7 | D26, D27, D28, D29, D30, D32 | for hanging glasses; prints as a vertical disc |
| F10 | fit test piece (second part) | 1 | its own plate: a short U channel, 30 long: cap (ledge bridge) 4.6 thick over the whole width; inner plate stepped: 8 thick for the first 25 above the cap, 6.3 thick for the last 15 (the thickness change is on the mattress-side face, with a 45 deg lead-in where it steps); outer plate 10 thick, 72 deep, as the shelf; gap 72 | D3, D36, D37, D38, D39, D40, D41, D42, D43 | TEST of the changes the user asked for (inner plate tighter at the tip, thicker bridge); the shelf itself is unchanged until the test says they work |
| F11 | inverse-L test piece (third part) | 1 | its own plate: 30 long, Y 100..128 beside the fit test piece in the model frame; cap 4.6 thick and 28 wide (from the plate's mattress-side face, Y -1, to 20 beyond the gap face) with the same stepped inner plate: 8 thick for the first 25 above the cap, 6.3 thick for the last 15 | D36, D37, D39, D40, D41, D42, D43, D44 | an additional test requested by the user: checks the inner plate thickness on its own, without the outer plate and the 72 gap |

## 8. Consistency checks

- Y chain: inner plate 7 (D1) + gap 72 (D3) + outer plate 10 (D2) = 89; the tray runs on to Y 170, 81 beyond the outer plate. The far end is 10 shorter than the 3MF, so the phone ribs and the eyelet moved 10 towards the tray end (D20, D22, D28).
- X chain: rim 12 (D10) + floor 4.6 (D7) = 16.6; the inner plate to 16.6 + 40 = 56.6 (D36); the outer plate to 16.6 + 72 = 88.6 (D4 = D10 + D7 + D38).
- Brace: the 3MF angle atan(47.9 / 38.8) = 51 deg (tan 1.2345) is kept; with the foot at Y 164 the run in Y is 164 - 90 = 74, so the run in X is 74 / 1.2345 = 60.0 and the brace meets the outer plate at X 16 + 60.8 = 76.8 (D17, D18), 11.2 above the tip at 88.
- Z: tray 171.4 (D5); ring top at 180 = 175 + 5 (D29, D26/2) = bed limit D32. Phone ribs 10.8 + 150 = 160.8 inside the 171.4 with 10.8 left each end.
- Envelope: X 88.6 (shelf; 130 with the fit test piece beside it, A14), Y 170 = 180 - 2 x 5 margin, Z 180.

## 9. Print setup

- Printer: Bambu Lab A1 mini, bed 180 x 180 x 180. Nozzle 0.4, layer 0.2. PLA. Quantity 1 shelf, 1 fit test piece and 1 inverse-L test piece.
- Orientation of the shelf: standing, as in the 3MF: Z up, footprint 88.6 x 170, height 180 (the A1 mini limit): a brim up to 5 mm still fits in Y.
- Orientation of the inverse-L test piece: cap on the bed, the plate pointing up; footprint 28 x 30, height 44.6; no supports.
- Orientation of the fit test piece: cap on the bed, plates pointing up; footprint 90 x 30, height 76.6; no supports (the step in the inner plate faces upward).
- Supports for the shelf: allowed (tree, auto, as in the 3MF); the rim at the top end of Z overhangs the tray.

## 10. Assumptions

1. A1: The gap D3 = 72 is the finished clear width between the plates; no clearance is added. FDM shrinks such a slot by about 0.1 per side, which is fine for a loose fit. If the ledge must be a tight fit, tell me its real width.
2. A2: Axes: X is the hook direction (0 at the rim top, grows downward in use), Y runs from the tray end (the mattress side) to the far end of the tray, Z is along the bed rail and the print direction. The part prints standing, as the 3MF does.
3. A3: Inner and outer are as the user defines them seen from above: the INNER plate is the one towards the mattress (at the tray end), 8 thick at the root, 6.3 at the tip, and at most 40 deep (D36); the OUTER plate is the room-side plate, 10 thick (D2) and 72 deep (D38). Both numbers for the outer plate were chosen from options; say if you want others.
4. A4: The tray is 170 long, not the 3MF's 180 (D6, D31): printcheck needs 5 mm free on each side of the 180 mm bed, as on the bathroom-plate. The 10 mm come off the far end, and the phone ribs and the eyelet move with the far end (D20, D22, D28). The outer plate moves so the gap is 72: it is at Y 79..89; the tray runs 81 beyond it.
5. A5: No X-brace (cross support): the user removed it on 2026-12-12 after seeing the draft. The thicker (10) and longer (72) outer plate with the diagonal brace is the stiffening. If the shelf flexes in use, a rib pattern can be added in a revision.
6. A6: The diagonal brace keeps its 51 deg angle but its foot on the floor moves out to Y 164 (D18), so only a 6 mm lip is unsupported at the far end; it attaches to the outer plate at X 76.8 (D17), 11.2 above the tip. The leaning phone rib (Y 142.4..146.8) and the straight one (Y 162.1..164.1) stand on the other side of the floor.
7. A7: Rim, floor, ribs and the eyelet are taken from the 3MF sections (measured), rounded to 0.1. The inside fillet R1 (D13) is a design choice and is modelled on every inside corner of the profile. Outer corners are rounded R1 (D33, user) and the two ends of Z are chamfered 0.4 / 0.6 (D34, D35).
8. A8: The 3MF used tree supports (auto) and a 'Strength' profile with 6 walls. SUPPORTS_ALLOWED is true here; the rim wall at the top end of Z overhangs 12 mm over the tray. Supports on the rim underside only.
9. A9: PLA only, Bambu Lab A1 mini, 0.4 nozzle, 0.2 layer, quantity 1 of the shelf and 1 of the test piece (all as in the 3MF).
10. A10: '40 mm max inside the bed' is read as the inner plate hanging 40 mm below the floor underside (D36). If 40 mm is the whole depth from the rim top, the plate would be only 25 deep: say so.
11. A11: The fit test piece is a separate part on its own plate: cap 4.6 thick (D43), inner plate 8 thick for the first 25 and 6.3 thick for the last 15 (D39 to D42), outer plate 10 thick and 72 deep, gap 72, 30 long (D37), no tray, no ribs. It prints with the cap on the bed (footprint 90 x 30, height 76.6), no supports.
12. A20: Revision 8 (2026-12-12): the user reverted the extra 0.5 mm: the tip is 7 - 0.7 = 6.3 thick again (D41), on the shelf and on both test pieces. The cap and floor stay 4.6, the root 8.
13. A19: Revision 7 (2026-12-12): the shelf now has the inner plate of the test pieces (user asked where the 45 deg 15 mm drop is in the final render). The root is 8 thick, so its mattress-side face is 1 proud of the tray end: the tray is set back 1 (D45) and is 169 long so the footprint stays 170. The cap of the tests is the floor: 4 -> 4.6 (D7), thickened downwards so the tray inside is unchanged. The test pieces are unchanged. Not yet checked on the ledge: print the inverse L first.
14. A18: Revision 6 (2026-12-12): the user corrected the tip to a total reduction of 1.2 mm (0.7 + 0.5), so D41 = 7 - 1.2 = 5.8 (rev 5 had 5.6). It applies to both test pieces; the shelf still has the plain 7 mm inner plate (D1) until a test fits.
15. A17: Revision 5 (2026-12-12): the inner plate tip goes from 6.3 to 5.6 thick (D41, user: 'reduce the last 15mm depth by 0.7mm more'), 1.4 below the shelf's 7. 'Adjust the final plate' is read as the print plates: the fit test piece is updated and a third part, the inverse-L (D44 = 20 cap length, my choice), is released on its own plate. The shelf is still unchanged (D1 7, D7 4) until a test fits.
16. A16: Revision 3 (2026-12-12) changes only the fit test piece, as the user asked ('first just give me a test'): the inner plate is thinner at its tip and the cap thicker. D1 and D7 of the shelf stay 7 and 4 until the test shows the change works. The test root thickness of 8 (D39) is my choice; the user only said thicker. The thin face is the mattress-side one (the user said 'inner edge'), so the gap D3 is not changed. Say if the 'inner edge' meant something else.
17. A12: The 3MF has a 1.9 mm bump at Y about 90, X 15 (the brace foot fillet); it is dropped.
18. A14: In the model frame the fit test piece sits beside the shelf at X 100..130 (Y 1..90.5, the plate gap face at Y 8) so the preview and the drawings do not overlap; it is released on its own plate (print.plates).
19. A15: Revision 2 applies the structural review (2026-12-12): floor 3 -> 4 mm (D7, thickened downwards so the tray inside is unchanged), fillets R2.5 -> R1 (D13, so a square ledge seats), brace foot Y 154.9 -> 164 and the floor taper dropped (D8, D9, D17, D18). The review put the static safety factor at about 17, the creep margin at about 4 at 23 C and under 2 near 45 C. The ledge corner radius and height are unknown: the fit test piece will show whether it seats.
20. A13: The part is 170 in Y and 180 high; a brim of up to 5 mm fits in Y. The 88.6 mm in X leaves plenty of room.

## 11. Open questions

| ID | Question | Blocking | Answer |
|---|---|---|---|
| Q1 | Is 72 the real ledge width or a size to print as given? | no | given: 72 inner (user) |
