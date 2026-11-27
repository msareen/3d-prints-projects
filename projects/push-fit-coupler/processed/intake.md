# Push-fit coupler adapter — revision 1, incomplete draft

## 1. Intent
Preserve the original Anti-Gravity Handle mount geometry from the supplied 3MF. Proposed interpretation: add a separate locking adapter at the original Bambu coupler attachment, accepting the user's metal PC4-M6 fitting with 5 mm exposed thread. Align the filament entrance, threaded fitting bore and outgoing PTFE tube. Whether “second plate” means a physical adapter or a second slicer plate is awaiting clarification. No new geometry has been modelled.

## 2. Inputs and transcription
- `input/brief.md`: user's original request, including “m6”, “petg”, “5mm thread lenght”, “second plate” and “with lock”.
- `input/pushfit_coupler.3mf`: one mesh object, `MeshBody1.obj`, 503 vertices and 1010 triangles; watertight. Units explicitly millimetres. Original build transform applied for inspection. Metadata title: “PUSHFIT COUPLER for Anti-Gravity Handle  A1 Mini”; designer `user_1409559140`; license string `BY-NC`. Source presets: Bambu Lab A1 mini, 0.4 mm nozzle, 0.2 mm layers, PLA, supports disabled, 180 × 180 mm printable XY area. These are source settings, not yet user-confirmed output settings.
- `input/Screenshot 2026-11-27 215206.png`: product title “3D Printer PC4-M6 Fitting Connector for OD 4 mm PTFE Tube: Quantity: 2 pcs.(Thread Size : M6, Feed for 1.75 mm Filament) (PC4-01)”. No dimension arrows. Shows brass hex-body threaded fittings with blue release collars. The title mixes PC4-M6 and PC4-01; do not infer a pitch from this listing. Other visible commerce text is not dimensional evidence.
- `input/Screenshot 2026-11-27 215347.png`: title “PUSHFIT COUPLER for Anti-Gravity Handle A1 Mini”; user `user_1409559140`. Perspective assembly photograph with original white Bambu connector and green mount. No numeric dimension callouts.
- `input/Screenshot 2026-11-27 222826.png`: close-up of green mount and white connector, PTFE tube attached. No text or dimension callouts. Background grid has no stated pitch and is not used to scale critical dimensions.
- `.gitkeep`: empty placeholder, no design evidence.

## 3. Datum and orientation
Source inspection uses the original 3MF build orientation, translated to its minimum XYZ corner. X/Y lie on the bed and Z is upward. These reference measurements do not define the future adapter's envelope or printing orientation.

## 4. Dimension register (known values only)
| ID | Description | mm | Tolerance | Basis / confidence | Critical | Source |
|---|---|---:|---|---|---|---|
| D1 | Original mount X envelope | 40.7000122 | Mesh reference | measured / high | yes | 3MF transformed vertices |
| D2 | Original mount Y envelope | 31.1813183 | Mesh reference | measured / high | yes | 3MF transformed vertices |
| D3 | Original mount Z envelope | 15.20001221 | Mesh reference | measured / high | yes | 3MF transformed vertices |
| D4 | Fitting nominal thread major diameter | 6 | Nominal; actual unmeasured | given / high | yes | User M6, supported by screenshot |
| D5 | Fitting exposed thread length | 5 | User value; tolerance unspecified | given / high | yes | User request |
| D6 | PTFE tube outer diameter | 4 | Listing nominal | measured / medium | yes | Product screenshot |
| D7 | Filament diameter | 1.75 | Listing nominal | measured / medium | yes | Product screenshot |
| D8 | Thread pitch | 1 | Nominal M6×1 | given / high | yes | User follow-up: “yes m6x1” |

## 5. Proposed features and unresolved dimensions
Retain the exact original handle attachment using source geometry. A removable adapter needs a positive axial stop, anti-rotation restraint during screw installation, and a lock at the original connector interface. Thread pitch is confirmed as 1 mm. Body/collar clearance, available engagement, and locking insertion path must be resolved before choosing dimensions. Prefer an exposed threaded mounting face over a close-fitting hex recess, to reduce dependence on the unknown hardware body size and keep the release collar accessible. Keep a continuous filament passage, with an entry lead-in and no obstructing step at the metal thread end. The passage diameter and lead-in remain design choices to be dimensioned in the complete spec.

## 6. Assumptions and blocking questions
1. Confirm physical locking adapter versus replacement mount on a second slicer plate.
2. Thread confirmed M6×1. Product attributes supplied: blue/gold, hexagonal, PC4-01 style, brass/nickel finish. These contain no body dimensions. Research distinguishes PC4-M6 from PC4-01; the explicit user thread confirmation governs. Resolve body clearance through an exposed mounting face where possible; do not substitute another manufacturer's dimensions as exact.
3. Confirm printer/nozzle/material/support preference. Proposed setup: A1 mini, 0.4 mm nozzle, PETG, 0.2 mm layer, preferably no supports. PETG is provisionally interpreted as the print material; the tube shown in the listing is PTFE.
4. After these answers, finish the adapter's mating dimensions and lock design from source mesh analysis and present the complete dimension register for approval.

## 7. Checks and status
Input screenshots passed metadata scrub (already clean). Original mesh is watertight and its 40.700 × 31.181 mm footprint fits the source 180 × 180 mm bed. Original source views are `source-views.png`; detailed mesh report is `source-inspection.json`. These are inspection artifacts, not checked drawings of a new design. No adapter fit, locking motion, thread, or printability has yet been verified. The spec is incomplete and cannot be confirmed or released.

Revision 1: initial input inspection and known-dimension register; awaiting clarification and hardware dimensions.

Revision 1 draft update: recorded confirmed M6×1 and web research in `research.md`. No confirmed specification or generated adapter geometry yet.
