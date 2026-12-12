# anti-gravity-wire-guide: design specification

> Status: **confirmed**, revision 5. All dimensions in mm. Machine-readable twin:
> `spec.json` (same IDs). The model is built only from what is written here.

## 1. Purpose and context

The A1 mini toolhead cable arcs over the Anti-Gravity Handle. The handle is tall, so when Z
comes down the cable drops onto the handle and catches. The cable's plug can't be threaded
through a closed hole, so the cable has to go in sideways through a gap.

## 2. Inputs reviewed

| File | Kind | What it shows / says |
|---|---|---|
| `input/Anti-Gravity_Handle_BambuLab_A1_Mini.gcode(2).3mf` | 3mf | the handle the guide mounts on (Bambu Studio 3MF with mesh 'Body5', 110 x 74 x 59 mm, plus listing pictures). Grip bar section, chamfers and the top hole measured from the mesh by slicing. |
| `input/brief.md` | notes | user's request in their own words: cable catches on the handle as Z comes down; guide needs a small side gap to insert the cable; may use the hole on top or a clip arch |
| `input/Suggested-design.png` | screenshot | concept render '01 Straight drop', caption '63.5 mm clear length • concept only': inverted U clip over the bar with inward lips, tall rounded loop hanging from one side, gap at the loop's bottom |
| `input/20261205_080044.jpg` | photo | top-down photo of the handle on the printer, red marks: scribble over the top hole (attach here), tall loop drawn beside the bar on the printer side, red line from the loop straight down to the toolhead |
| `input/20261205_133159.jpg` | photo | caliper across the top of the grip bar: '28.4' |
| `input/20261205_133227.jpg` | photo | caliper across the whole handle frame: '110.7' (mesh 110.0) |
| `input/20261205_133233.jpg` | photo | same measurement, other angle: '110.7' |

## 3. Coordinate system and datum

- Origin: the peg axis, on the top face of the grip bar, at the bed.
- X: across the grip bar: +X towards the handle's mount side, -X the outer face where the loop hangs.
- Y: installed vertical: +Y up; Y = 0 is the top of the bar, the loop hangs to Y = -66.
- Z: up = print direction = along the grip bar and the cable (the part lies on its side); the part sits on Z = 0.
- Front of the part faces -Y (the front elevation looks up from below the bar).

## 4. Views and extracted dimensions

The views were extracted first, from the concept render, the marked-up photo, the caliper photos and the 3MF.

### 4.1 Top elevation (down -Z = looking along the bar): the main profile
- Sources: input/Suggested-design.png, input/20261205_133159.jpg, input/3MF mesh
- Outline: the whole profile: the U clip around the 28.4 x 10.5 bar section with hooks under the bottom chamfers; the leg gap; the tall loop beside the outer leg, 63.5 x 10 inside with R3 corners, and the 5.0 opening in its bottom wall; beside it the flag pole lying diagonally on its own plate: pin, step, pole, ball and pennant
- Features: F1, F2, F4, F5, F6, F7, F8, F9

| ID | Dimension | Value |
|---|---|---:|
| D1 | grip bar depth (installed front to back) | 28.4 |
| D2 | grip bar height (printed, top to bottom face, = top hole length) | 10.5 |
| D3 | grip bar edge chamfer (all four long edges, 45°) | 2.5 |
| D26 | cable loop clear length (inside, vertical) | 63.5 |
| D27 | clip inside width | 28.5 |
| D28 | clip inside height, bridge underside to the hook bottoms | 10.6 |
| D29 | clip leg thickness | 2 |
| D30 | top bridge thickness | 2.4 |
| D31 | hook depth under the bar's bottom chamfers | 0.8 |
| D32 | gap between the outer leg and the loop | 1.2 |
| D33 | loop wall thickness | 2.4 |
| D34 | loop clear width inside | 10 |
| D35 | loop inside corner radius | 2 |
| D9 | cable opening in the loop's bottom wall | 4.5 |
| D10 | opening lead-in width at the outside of the bottom wall | 6.5 |
| D6 | largest toolhead cable diameter accepted | 7.5 |
| D7 | smallest toolhead cable diameter retained | 5.5 |
| D40 | flag pin diameter | 5.3 |
| D41 | flag pin length into the hole | 30 |
| D42 | pole diameter above the handle | 7 |
| D43 | pole height above the handle (shoulder to the top of the ball) | 160 |
| D45 | pennant height along the pole | 30 |
| D46 | pennant length from the pole to the tip | 45 |

```
   loop (hangs beside the outer face)      clip around the bar
   ┌────────────┐ ┌────────────────────────────────┐   ^ +Y
   │ ┌────────┐ │ │ ┌──── 28.5 inside ───────────┐ │   |
   │ │        │ │ │ │      bar 28.4 x 10.5       │ │ 10.6
   │ │ 10 wide│ │ │ └\_______________________/┘ │   |
   │ │        │ │ └─┘ hooks 0.8 under chamfers └─┘
   │ │ 63.5   │ │  ^ 1.2 leg gap
   │ │ inside │ │
   │ │   ●    │ │   ● cable (5.5–7.5), runs along the bar (Z), rides up and down
   │ └──┐  ┌──┘ │
   └────┘  └────┘   4.5 opening, 6.5 lead-in: push the cable up through it
```

### 4.2 Front elevation (along +Y = from below)
- Sources: input/Suggested-design.png
- Outline: the leg feet with the hooks, the loop's bottom wall with its opening, all 12 long along the bar; the peg end on the bed side
- Features: F1, F2, F4, F5, F3

| ID | Dimension | Value |
|---|---|---:|
| D13 | guide length along the bar and the cable (print height) | 12 |
| D9 | cable opening in the loop's bottom wall | 4.5 |
| D34 | loop clear width inside | 10 |
| D20 | peg tip chamfer | 0.5 |
| D21 | peg flat at the bed | 0.5 |

### 4.3 Side elevation (along -X = at the bar's outer face)
- Sources: input/20261205_080044.jpg, input/Suggested-design.png
- Outline: the loop's outer wall, 68.3 tall x 12 long; the peg (hidden) at the bed end
- Features: F4, F3, F1

| ID | Dimension | Value |
|---|---|---:|
| D13 | guide length along the bar and the cable (print height) | 12 |
| D19 | peg length below the top of the bar | 6 |
| D26 | cable loop clear length (inside, vertical) | 63.5 |

### 4.4 Plan section at Z = 1.0 (through the peg)
- Sources: input/3MF mesh, input/20261205_080044.jpg
- Outline: cut through the clip, the loop and the peg: the peg runs down from the bridge into the hole position, 1.0 off the bar centre
- Features: F1, F3, F4

| ID | Dimension | Value |
|---|---|---:|
| D5 | top hole offset from the bar centreline (across the bar) | 1 |
| D36 | peg diameter | 3.3 |
| D19 | peg length below the top of the bar | 6 |
| D4 | top hole diameter (through the grip bar, screwdriver access) | 3.5 |
| D21 | peg flat at the bed | 0.5 |

### 4.5 flag-side (flag pole standing in the hole, seen side-on with the pennant face-on)
- Sources: input/brief.md, input/3MF mesh
- Outline: Ø5.4 pin 30 long (in the hole), step to the Ø7 pole, pole up 160 above the handle to a Ø10 ball; triangular pennant 30 tall x 45 long just below the ball
- Features: F6, F7, F8, F9

| ID | Dimension | Value |
|---|---|---:|
| D40 | flag pin diameter | 5.3 |
| D41 | flag pin length into the hole | 30 |
| D42 | pole diameter above the handle | 7 |
| D43 | pole height above the handle (shoulder to the top of the ball) | 160 |
| D44 | ball on top of the pole, diameter | 10 |
| D45 | pennant height along the pole | 30 |
| D46 | pennant length from the pole to the tip | 45 |
| D49 | pin tip chamfer | 0.5 |

### 4.6 flag-end (down the pole from above (installed), or along the pole as printed)
- Sources: input/3MF mesh
- Outline: the Ø10 ball and Ø7 pole circles with the 1.9 flat on one side; the pennant seen edge-on, 2 thick, flush with the flat side (mid-plane 0.9 off the axis)
- Features: F7, F8, F9, F6

| ID | Dimension | Value |
|---|---|---:|
| D42 | pole diameter above the handle | 7 |
| D44 | ball on top of the pole, diameter | 10 |
| D47 | pennant thickness | 2 |
| D48 | flat under the lying pole and pin, below the axis | 1.9 |

### 4.7 handle-corner (section through the corner hole (handle Z = -14.5), from the 3MF)
- Sources: input/3MF mesh, user's confirmation of the hole
- Outline: vertical Ø5.6 hole 58 deep in the rounded top corner above the mount plate, rim 35.7 on the inner side and 31.3 on the outer side; Ø3.5 at the bottom
- Features: F6

| ID | Dimension | Value |
|---|---|---:|
| D37 | corner hole diameter (vertical, in the frame's top corner above the mount plate) | 5.6 |
| D38 | corner hole usable depth below its top rim | 58 |
| D39 | corner hole rim height, high side / low side (corner is rounded, R15) | 35.7 |


## 5. Overall description

**Part 2, flag pole (revision 4).** It goes on its own plate.
- **Pin (F6).** It is Ø5.3 and 30 long, and goes into the Ø5.6 hole in the frame's top corner (the corner above the mount plate,
  58 deep). The fit is tight with a little wiggle, and the pole turns freely, so the flag can point any way.
- **Pole (F7).** It is Ø7 and stands 160 above the handle. The step from Ø5.3 to Ø7 rests on the high side of the hole rim.
- **Ball (F8).** It is Ø10, on top.
- **Pennant (F9).** It is a triangle, 30 tall along the pole and 45 out to the tip, 2 thick. It is the same on both sides. It lies on the bed with the pole,
  so it sits 0.9 off the pole's centre line, on the flat side.
- **Printing.** It prints lying flat, diagonally. The pole, ball and pin share a 1.9 flat on the bed.
- **Purpose.** It stops the PTFE filament tube and the cable flipping over that side of the handle.

**Part 1, wire guide.**

One PLA piece, printed on its side, 48.5 × 68.3 × 12.0.
- **Clip (F1).** It wraps the printed grip bar (28.4 × 10.5, 2.5 chamfers) with 0.05 clearance per
  side. The inner corners follow the chamfers.
- **Hooks (F2).** These are at the foot of both legs and reach 0.8 under the bar's bottom chamfers. Push the clip
  down from above: each 2.0 leg spreads 0.8 (about 1.5 % strain) and clicks under the bar. The 45° hooks
  sit on 45° chamfers, so the clip holds firmly and still pulls off by hand.
- **Peg (F3).** It is Ø3.3 and 6 long, and sits snug in the 3.5 top hole. It stops the clip sliding along the bar and helps stop it tilting. The hole
  is 1.0 off centre towards the mount side, so the clip fits one way round.
- **Loop (F4).** It hangs from the top bridge beside the bar's outer face, separated from the outer leg
  by a 1.2 gap so that leg can still flex (it moves 0.8). Inside it is 63.5 tall and 10 wide, with R2 corners and 2.4 walls.
  The cable runs along the bar through the loop and slides up and down inside it as Z moves.
- **Opening (F5).** It is 4.5 wide, in the middle of the loop's bottom wall, with a 6.5 lead-in. Push the cable up
  through it: the long loop walls flex. A cable of 5.5 or more cannot drop out.

## 6. Dimension register

| ID | Dimension | Value | Basis | Confidence | Critical | Source | Model param |
|---|---|---:|---|---|---|---|---|
| D1 | grip bar depth (installed front to back) | 28.4 | measured | high | yes | input/20261205_133159.jpg: caliper across the top of the printed grip bar reads '28.4' (3MF mesh 28.0: the print is 0.4 larger) | BAR_D |
| D2 | grip bar height (printed, top to bottom face, = top hole length) | 10.5 | measured | high | yes | user caliper 2026-12-05: '10.5 mm'; 3MF mesh 10.0 (the print is 0.5 larger, as D1 is 0.4 larger) | BAR_H |
| D3 | grip bar edge chamfer (all four long edges, 45°) | 2.5 | measured | high | no | input 3MF mesh: section corners (27,27)-(29.5,29.5) etc. | BAR_CHAMFER |
| D4 | top hole diameter (through the grip bar, screwdriver access) | 3.5 | measured | high | no | input 3MF mesh: hole bounds -16.25..-12.75 in the bar section at handle X = -11 | HOLE_D |
| D5 | top hole offset from the bar centreline (across the bar) | 1 | measured | high | yes | input 3MF mesh: hole centre Z -14.5, bar centre Z -15.5 | HOLE_OFFSET |
| D6 | largest toolhead cable diameter accepted | 7.5 | estimated | low | no | user has no calipers (2026-12-03); designed as a range 5.5..7.5 | CABLE_MAX |
| D7 | smallest toolhead cable diameter retained | 5.5 | estimated | low | no | user has no calipers (2026-12-03); designed as a range 5.5..7.5 | CABLE_MIN |
| D9 | cable opening in the loop's bottom wall | 4.5 | default | medium | no | 1.0 below D7 so a 5.5 cable cannot fall out; narrowed from 5.0 at the user's request (2026-12-05: 'a little tighter'); the long loop walls flex to let the cable in | GAP_W |
| D10 | opening lead-in width at the outside of the bottom wall | 6.5 | default | medium | no | funnel that spreads the lips as the cable is pushed in | GAP_MOUTH |
| D13 | guide length along the bar and the cable (print height) | 12 | default | medium | no | stiff enough for the 63.5 loop; 60 layers | GUIDE_L |
| D19 | peg length below the top of the bar | 6 | default | medium | no | locator only; well short of the 10.5 hole | PEG_L |
| D20 | peg tip chamfer | 0.5 | default | medium | no | lead-in into the hole | PEG_TIP |
| D21 | peg flat at the bed | 0.5 | default | medium | no | flat reaches the 45° tangent points of the Ø3.3 peg, so no part of the lying peg overhangs more than 45°; 2.3 mm wide first layer | PEG_FLAT |
| D25 | handle overall width (printed), scale check | 110.7 | measured | high | no | input/20261205_133227.jpg and _133233.jpg: caliper '110.7' across the frame (mesh 110.0, +0.6 %) |  |
| D26 | cable loop clear length (inside, vertical) | 63.5 | given | high | no | input/Suggested-design.png: caption '63.5 mm clear length'; confirmed by the user 2026-12-05 (answer 2a) | LOOP_L |
| D27 | clip inside width | 28.5 | derived | high | yes | D1 + 2 x 0.05 (PLA press clearance): tight snap; rev 2 had 0.20 per side and the printed clip was loose (user test print 2026-12-05) |  |
| D28 | clip inside height, bridge underside to the hook bottoms | 10.6 | derived | high | yes | D2 + 2 x 0.05 |  |
| D29 | clip leg thickness | 2 | default | medium | no | 5 perimeters; thin enough to flex over the bar | LEG_T |
| D30 | top bridge thickness | 2.4 | default | medium | no | 6 perimeters; carries the loop | TOP_T |
| D31 | hook depth under the bar's bottom chamfers | 0.8 | default | medium | no | leg strain 1.5 x 2.0 x 0.8 / 12.6² ≈ 1.5 % (PLA 1–2 %); 45° hook on the 45° chamfer: snaps on and pulls off by hand | LIP |
| D32 | gap between the outer leg and the loop | 1.2 | default | medium | no | > D31 0.8: the outer leg can flex while the loop stays put; reduced from 2.0 at the user's request (2026-12-05) | LEG_GAP |
| D33 | loop wall thickness | 2.4 | default | medium | no | 6 perimeters | LOOP_T |
| D34 | loop clear width inside | 10 | default | medium | no | D6 7.5 + 2.5: the cable slides freely | LOOP_W |
| D35 | loop inside corner radius | 2 | default | medium | no | no corner for the cable to catch on; small enough to leave a flat beside the 5.0 opening | LOOP_R |
| D36 | peg diameter | 3.3 | derived | medium | no | D4 - 2 x 0.10 (PLA snug); rev 2's 2.9 was loose in the printed hole (user test print 2026-12-05) |  |
| D37 | corner hole diameter (vertical, in the frame's top corner above the mount plate) | 5.6 | measured | high | yes | input 3MF mesh: equal-area diameter 5.57 at handle X -49, Z -14.5, from Y -27 up to the corner surface; user confirmed the hole (marker picture, 2026-12-05) | HOLE2_D |
| D38 | corner hole usable depth below its top rim | 58 | measured | high | no | input 3MF mesh: Ø5.6 from the rim (Y 31.3 to 35.7 on the rounded corner) down to Y -27, then Ø3.5 to the bottom |  |
| D39 | corner hole rim height, high side / low side (corner is rounded, R15) | 35.7 | measured | high | no | input 3MF mesh section at Z -14.5: 35.7 on the inner side, 31.3 on the outer side; the shoulder rests on the high side |  |
| D40 | flag pin diameter | 5.3 | derived | high | yes | D37 - 2 x (0.10 snug + 0.05): rev 4's 5.4 was too tight to go into the printed hole (user test 2026-12-05); loosened one 0.05 step per side |  |
| D41 | flag pin length into the hole | 30 | default | medium | no | about half the 58 mm hole: steady against the 160 mm lever | PIN_L |
| D42 | pole diameter above the handle | 7 | default | medium | no | stiffer than the pin; the shoulder step rests on the hole rim | POLE_D |
| D43 | pole height above the handle (shoulder to the top of the ball) | 160 | given | high | no | user: 'vertical cylindrical bar 16cm in length'; answer 2: above the handle, can be longer as it prints diagonally | POLE_L |
| D44 | ball on top of the pole, diameter | 10 | default | medium | no | looks finished; lying on the bed it is cut by the same flat as the pole (no overhang over 45°) | BALL_D |
| D45 | pennant height along the pole | 30 | default | medium | no | user: triangular flag; size chosen here | FLAG_H |
| D46 | pennant length from the pole to the tip | 45 | default | medium | no | user: triangular flag; size chosen here | FLAG_W |
| D47 | pennant thickness | 2 | default | medium | no | a flat plate on the bed (z 0..2): the same shape on both sides; its mid-plane is 0.9 below the pole axis, on the pole's flat side (it must lie on the bed with the pole) | FLAG_T |
| D48 | flat under the lying pole and pin, below the axis | 1.9 | derived | high | no | pin radius 2.7 x cos45 = 1.91: the lying pin's underside is no steeper than 45°; the pole and ball share the same flat | AXIS_H |
| D49 | pin tip chamfer | 0.5 | default | medium | no | lead-in into the hole | PIN_TIP |

Retired in revision 2 (C-ring design): D8, D11, D12, D14–D18, D22–D24. IDs are not reused.

## 7. Features

| ID | Feature | Count | Position (from datum) | Dimensions | Notes |
|---|---|---|---|---|---|
| F1 | snap clip (top bridge and two legs) | 1 | around the bar section: X -17.25..15.25, Y -10.55..2.45, Z 0..12 | D1, D2, D3, D13, D27, D28, D29, D30 | wraps the bar; the inner corners follow the bar's 2.5 chamfers |
| F2 | hooks | 2 | leg feet, under the bottom chamfers at X -15.4..-14.4 and 12.4..13.4, Y -10.7..-9.1 | D31, D3 | 45° top face on the 45° chamfer |
| F3 | locating peg | 1 | axis along Y at X = 0, Z = 0.95, from Y = 0 down to Y = -6 | D4, D5, D36, D19, D20, D21 | in the 3.5 top hole, snug (Ø3.3); the hole is 1.0 towards the mount side, so the clip fits one way round |
| F4 | cable loop | 1 | beside the outer leg: interior X -30.85..-20.85, Y -63.45..0.05; outside X -33.25..-18.45, Y -65.85..2.45 | D26, D32, D33, D34, D35 | hangs from the top bridge; the cable runs along Z through it |
| F5 | cable opening | 1 | centre of the loop's bottom wall, X = -25.85, Y -65.85..-63.45 | D9, D10 | push the cable up through it; 4.5 wide, 6.5 lead-in |
| F6 | flag pin | 1 | bottom 30 mm of the pole, in the corner hole | D37, D40, D41, D48, D49 | round with a flat on one side (from printing lying down); turns freely in the hole |
| F7 | pole | 1 | from the shoulder on the hole rim up 160 mm | D42, D43, D39 | the step from Ø5.4 to Ø7 rests on the high side of the rim |
| F8 | ball top | 1 | top of the pole | D44 |  |
| F9 | triangular pennant | 1 | on the pole just below the ball; hoist 30 along the pole, tip 45 out | D45, D46, D47 | flat plate, the same on both sides; lies on the bed with the pole, so it sits 0.9 off the pole's centre line on the flat side; rev 5: mirrored to the other side of the pole (user) |

## 8. Consistency checks

- Clip width: D1 + 2 × 0.05 = 28.4 + 0.1 = 28.5 = D27 ✓ (drawn and checked).
- Clip height: D2 + 2 × 0.05 = 10.5 + 0.1 = 10.6 = D28 ✓.
- X chain: loop 2.4 + 10 + 2.4, gap 1.2, legs 2.0 + 28.5 + 2.0 = 48.5 = envelope X ✓.
- Y chain: bridge 2.4 + 0.05, loop 63.5 + 2.4 = 68.35 less 0.05 (loop top = bridge underside) = 68.3 = envelope Y ✓.
- The opening is 4.5, 1.0 below D7 (5.5), and the loop is 10 wide, above D6 (7.5) ✓.
- Hook strain: 1.5 × t × δ / L² = 1.5 × 2.0 × 0.8 / 12.6² = 1.5 % (PLA limit 1–2 %) ✓.
- The printed handle is 110.7 wide against 110.0 in the mesh (D25), and the bar is 28.4 × 10.5 against 28.0 × 10.0. The bar
  sizes come from the calipers, not the mesh.
- Fit, scripted with manifold3d:
  - Guide against the 3MF handle, clip running either way along the bar: overlap 0.000 mm³.
  - Seated on the printed bar section (28.4 × 10.5): overlap 0.
  - Lowering the clip onto the bar: each leg spreads at most 0.8 (= D31), and the peg never touches.

## 9. Print setup

Bambu Lab A1 mini (180 × 180 × 180), 0.4 nozzle, 0.2 layers, PLA, no supports, 1 off.
on its side: the clip + loop profile flat on the bed, extruded 12 mm up; the peg lies on the bed with a 0.5 mm flat; flag pole: lying flat on its own plate, diagonally (pole and pennant on the bed, flat under the pole). Fits: PLA profile, press 0.05 around the bar, snug 0.10 for the peg.

## 10. Assumptions

- A1: the cable diameter was not measured; the loop accepts 5.5 to 7.5 mm. Thinner may slip out through the 4.5 opening; much thicker will not pass it.
- A2: the loop hangs on the bar's OUTER face (away from the handle's mount block). On the mount side, the block 50 mm below the bar would hit it. Checked against the 3MF: no overlap.
- A3: the top hole is 1.0 mm towards the mount side, so the clip fits only one way round (peg in the hole, loop on the outer face).
- A4: the printed bar is 28.4 x 10.5 (calipers); the chamfers and the hole position are taken from the 3MF.
- A5: the clip snaps on from above (legs spread 0.8 each) and pulls off by hand. It grips the bar with 0.05 per side, and the hooks pull it down onto the bar's 45° chamfers.
- A6: Bambu Lab A1 mini, 180 x 180 x 180 mm, 0.4 mm nozzle, 0.2 mm layers, PLA, no supports.
- A7: the handle (BY-NC, from the supplied 3MF) is only a measuring and fit-check reference; it is not modified or released.
- A8: Suggested-design.png is the user's concept; the loop width, wall, opening and hook sizes are defaults chosen here.
- A9: the flag pole turns freely in the round hole, so the flag can point any way (user: 'how does it matter where it point').
- A10: the pin has a 1.9 flat on one side (it prints lying down), so it fits with a little wiggle in that direction (user: 'a little wiggle is fine').
- A11: the pole prints lying flat, diagonally, on its own plate of the 3MF (user: separate plate). The pennant is a flat plate, the same on both sides; it sits 0.9 off the pole's centre line, on the flat side.
- A12: the pole stops the PTFE filament tube and the toolhead cable from flipping over that side of the handle (user, 2026-12-05).

## 11. Open questions

| ID | Question | Blocking | Answer |
|---|---|---|---|
| Q1 | Which wire, and its diameter? | yes | toolhead cable only; no calipers, so design for 5.5 to 7.5 mm (2026-12-03) |
| Q2 | How does it attach? | yes | peg in the top hole + saddle over the bar (2026-12-03) |
| Q3 | Slide or grip the cable? | yes | slide freely (2026-12-03); superseded in revision 2 by the straight-drop loop |
| Q4 | Height above the handle? | yes | 15 mm (2026-12-03); superseded in revision 2 by the straight-drop loop |
| Q5 | Printer, nozzle, material? | yes | A1 mini, 0.4 mm, PLA (2026-12-03) |
| Q6 | Cable path: does the cable run along the bar through the tall loop (riding up and down its 63.5 mm slot as Z moves), or drop vertically through it? | yes | 1a: the cable runs along the bar through the loop and rides up and down in it (2026-12-05) |
| Q7 | Is 63.5 mm the loop's inside length to keep, and where should the loop sit: hanging below the bar, or rising above it? | yes | 2a: keep 63.5 inside, the loop hangs down beside the bar (2026-12-05) |
| Q8 | Attachment: snap clip around the whole bar (lips under the bottom chamfers) plus the peg in the top hole, clip only, or the revision 1 saddle? | yes | 3a: snap clip around the whole bar + peg in the top hole (2026-12-05) |
| Q9 | Measurements: bar height (top to bottom face, next to the hole) and the toolhead cable diameter, with calipers. | yes | bar height 10.5 mm (user caliper; 3MF 10.0). Cable diameter not given: range 5.5..7.5 kept (2026-12-05) |
| Q10 | Test print of revision 2: how does it fit? | yes | clip a little loose (the loop end swings about 2 mm) and peg too loose; make it a tight snap fit and the peg thicker (2026-12-05) |
| Q11 | Flag pole: which hole, how long, plate, flag shape, direction? | yes | the corner hole marked in the picture; 160 above the handle (can be longer, print diagonally); its own plate; triangular; direction does not matter, same on both sides (2026-12-05) |
| Q12 | Is 'PETG pile' the PTFE filament tube? | no | yes: the PTFE filament tube; the pole stops the tube and the cable flipping over (2026-12-05) |
| Q13 | Test print of revision 4: how does the flag pole fit? | yes | pin too tight, does not go in: loosen a very tiny bit; and put the flag on the other side, pointing the other way (2026-12-05) |

## Revisions

- Revision 1 (2026-12-03): C-ring on a post above the bar; draft, never released.
- Revision 2 (2026-12-05): redesigned from the new images as the "straight drop" loop. Answers 1a, 2a, 3a.
  D1 28.0 → 28.4 and D2 10.0 → 10.5 (calipers). D19 8 → 6. Added D25–D36. Retired the C-ring dimensions. Views extracted first.
  Then, at the user's request, D9 (the push-in slit) 5.0 → 4.5 to hold the cable more tightly,
  and D32 (the gap between the loop and the clip) 2.0 → 1.2. Confirmed by the user 2026-12-05.
- Revision 3 (2026-12-05): after the test print the clip was a little loose and the peg too loose.
  Clip clearance 0.20 → 0.05 per side (D27 28.8 → 28.5, D28 10.9 → 10.6): a tight snap fit. Peg Ø2.9 → Ø3.3 (D36).
- Revision 4 (2026-12-05, draft): adds the flag pole on its own plate (D37–D49, F6–F9). Confirmed by the user 2026-12-05.
  Fit, scripted against the 3MF at 12 angles: the step rests on the rim (Y ≈ 35.5), the pin is 30 deep in the Ø5.6 hole, and nothing else touches.
- Revision 5 (2026-12-05): after the test print the flag pin was too tight to go in. D40 5.4 → 5.3 (one 0.05 step per side, on the pin only).
  The pennant is mirrored to the other side of the pole, at the user's request.
