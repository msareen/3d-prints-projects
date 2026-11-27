# cocktail-parrot-egg: specification

Status: **confirmed**, revision 3. Units: mm. Quantity: 3 eggs on one plate.

## 1. Description

Three identical, solid, realistic eggs the size of a cockatiel egg ("cocktail parrot" read as cockatiel). Each egg is a smooth, fully rounded ovoid: wide at the blunt end, narrowing to a rounder tip, 25.0 tall and 19.5 across at its widest point. The widest point sits 0.8 towards the blunt end, so the egg has the slight asymmetry of a real one. There is no flat anywhere on the egg.

Revision 3 (the eggs fell off in the user's print of revision 2): each egg now carries a **built-in breakaway support**. It is a 14 diameter pedestal with a 1.2 floor, and on top of it a cradle that follows the round blunt end 0.2 (one layer) below the egg. A 2.5 diameter neck joins the egg to the pedestal, so the egg cannot tip off. After printing, snap the neck and sand the small rough patch on the blunt end. The support is a switch in the model (`SUPPORT_ON`, D11): 0 gives the rev 2 shape without it. With the support the plate is 26.4 tall. The three eggs sit in a row, 8 apart, on one plate.

## 2. Inputs

- `input/brief.md`: the user's request and answers (three identical solid eggs, PLA, Bambu A1 mini, three eggs on one plate).
- Web research (no files): cockatiel eggs are about 24.5 x 19 mm ([parrots.org](https://parrots.org/encyclopedia/cockatiel/)) and 26 x 20 mm ([Honolulu Zoo](https://www.honoluluzoo.org/services/cockatiel/)). No published egg weight was found.

## 3. Datum and orientation

- Origin: the centre of the middle egg's flat base, on the bed.
- X: along the row of eggs, left to right seen from the front.
- Y: across the eggs, towards the back. The front faces -Y.
- Z: up, the print direction. The flats sit on Z = 0.
- Print orientation: each egg stands tip up on its built-in pedestal. No extra slicer supports are needed.

## 4. Dimension register

| ID | Name | Value | Tol | Basis | Conf. | Crit. | Fit | Source |
|---|---|---|---|---|---|---|---|---|
| D1 | egg height (pole to tip) | 25.0 | ±0.3 | default | medium | | | web: 24.5 (parrots.org), 26 (Honolulu Zoo); mid-range |
| D2 | egg maximum width | 19.5 | ±0.3 | default | medium | | | web: 19 and 20; mid-range |
| D3 | widest point shift towards the blunt end | 0.8 | | estimated | medium | | | design choice: slight asymmetry |
| D4 | flat cut off the blunt end | 0.0 | | default | high | | | rev 3: fully round, the support carries the egg |
| D5 | gap between neighbouring eggs | 8.0 | | default | high | | | brim and travel room |
| D6 | ovoid length | 25.0 | | derived | high | | | D1 + D4 |
| D7 | *(deleted: flat base diameter, there is no flat any more)* | | | | | | | |
| D8 | egg pitch, centre to centre | 27.5 | | derived | high | | | D2 + D5 |
| D9 | overall plate length (X) | 74.5 | | derived | high | | | 3 x D2 + 2 x D5 |
| D10 | number of eggs | 3 | | given | high | | | user |
| D11 | built-in support (1 = on, 0 = off) | 1 | | given | high | | | user: "inbuilt option so support gets enabled" |
| D12 | support pedestal diameter | 14.0 | | default | medium | | | wide base; overhang is under 45° beyond this radius |
| D13 | pedestal floor under the cradle | 1.2 | | default | high | | | 6 layers |
| D14 | air gap between cradle and egg | 0.2 | | default | high | | | one layer, so the cradle peels away |
| D15 | breakaway neck diameter | 2.5 | | default | medium | | | joins egg and pedestal; snaps off |
| D16 | height of the egg's lowest point | 1.4 | | derived | high | | | D13 + D14 |
| D17 | overall height with the support | 26.4 | | derived | high | | | D16 + D1 |

## 5. Features

- F1 round ovoid egg, 3 of them, centred at x = -27.5, 0 and +27.5 (y = 0), lowest point at Z = 1.4 (D16). The outline is the Hügelschäffer egg curve r(x) = (W/2) · sqrt((L² − 4x²) / (L² + 8·w·x + 4·w²)) with W = D2, L = D6 and w = D3, revolved about the vertical axis, wide end down.
- F3 built-in support, 3 of them, one under each egg on its axis, from Z = 0: a Ø14 cylinder (D12) whose top is a cradle that follows the egg 0.2 below it (D14), a 1.2 solid floor (D13), and a Ø2.5 neck (D15) from the floor into the egg's blunt end. `SUPPORT_ON` = 0 removes F3.

## 6. Assumptions

- A1: "Cocktail parrot" means a cockatiel. Published sizes are 24.5 x 19 mm and 26 x 20 mm, so 25.0 x 19.5 is the mid-range. Real eggs vary by about ±1 mm, and the last-laid eggs of a clutch are smaller.
- A2: A solid PLA egg weighs about 6.2 g at 100 % infill (egg 4.97 cm³ from the build; the support adds about 0.5 g and breaks off). A real cockatiel egg weighs about 4 to 5.5 g (my estimate, not a published weight). Lower the infill if the weight matters.
- A3: The shell is smooth. The 0.2 mm layers leave slight steps near the tip.
- A4: Revision 3: revision 2 failed in the user's print (the eggs fell off the 5 mm flat). The support is part of the model now. Snap the neck, then sand the blunt end; expect a small rough patch. `SUPPORT_ON` = 0 gives the revision 2 shape.
- A5: Printer is a Bambu A1 mini (180 x 180 x 180 mm), 0.4 mm nozzle, 0.2 mm layers, PLA.
- A6: printcheck reports two accepted warnings: the egg's underside over the 0.2 gap counts as an overhang, and the pedestal rim is a knife edge. Both are the support working as designed.

## 7. Consistency checks

- D6 = 25.0 + 0.0 = 25.0 ✓; D16 = 1.2 + 0.2 = 1.4 ✓; D17 = 1.4 + 25.0 = 26.4 ✓ (envelope Z 26.4)
- D8 = 19.5 + 8.0 = 27.5 ✓; D9 = 3 × 19.5 + 2 × 8.0 = 74.5 ✓ (fits the 180 bed)
- Pedestal Ø14 < egg Ø19.5 and the pitch 27.5, so the pedestals do not touch ✓
- Bed contact 461.6 mm² (3 pedestals), above printcheck's 10 ✓

## 8. Open questions

None.

## Revisions

- Rev 1 (2026-11-15): first issue, confirmed by the user.
- Rev 2 (2026-11-15): round eggs at the user's request: flat cut D4 3.0 → 0.4 (so D6 28.0 → 25.4 and D7 12.6 → 5.2), supports allowed. Confirmed by the user.
- Rev 3 (2026-11-15): the eggs fell off in the user's print, so each egg gets a built-in breakaway support (D11 to D17); D4 0.4 → 0.0, D6 25.4 → 25.0, D7 deleted. Confirmed by the user.
