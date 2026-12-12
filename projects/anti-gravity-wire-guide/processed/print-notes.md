## Part notes: anti-gravity-wire-guide (revision 3)

**Orientation.** Print it on its side, as exported: the clip-and-loop outline flat on the bed,
12 mm tall. No supports. The peg lies on the bed on a 0.5 mm flat.

**Fitting.**
1. The loop goes on the bar's **outer** face, away from the handle's mounting block. The
   peg sits over the small hole on top of the bar.
2. Push the clip straight down. Each leg spreads about 0.8 mm and clicks under the bar's bottom
   chamfers. To remove it, pull it straight up.
3. Push the toolhead cable up into the loop through the 4.5 mm slit in its bottom wall (6.5 mm
   lead-in). The cable runs along the bar and slides up and down inside the loop as Z moves.

**Revision 3 (after the test print).** Revision 2 was a little loose on the bar (the loop end
swung about 2 mm) and its peg was loose. Revision 3 grips the bar with 0.05 mm per side instead
of 0.20 (a tight snap fit), and the peg is Ø3.3 instead of Ø2.9 (snug in the 3.5 hole).

**If the fit is off** (change these fits in 0.05 mm steps, then rebuild):
- The clip is too tight to click on, or cracks: raise the clip clearance (`fits-PLA.json`
  "press") from 0.05 to 0.10, or reduce the hook depth D31 from 0.8 to 0.75.
- The peg is too tight for the hole: sand it lightly, or raise "snug" from 0.10 to 0.15.
- The peg is still loose: lower "snug" to 0.05.
- The cable won't go through the slit, or falls out: the slit is 4.5 mm (expect about 4.3 mm as
  printed). Measure the cable and widen or narrow D9.

**Accepted.** The cable diameter was not measured. The loop takes 5.5 to 7.5 mm cables.

## Flag pole (anti-gravity-wire-guide-flag, revision 5): plate 2

- **Printing.** It prints on its own plate, lying flat and diagonally, as exported. It is about 19 cm long,
  which fits only on the diagonal of the 18 cm bed. Don't rotate it square to the bed. The pole, pin and ball
  have a small flat underneath, so no supports are needed.
- **Revision 5.** Revision 4's Ø5.4 pin was too tight to go into the printed hole, so the pin is now Ø5.3 (0.05 mm
  looser per side). The pennant now points the other way.
- **Fitting.** Push the Ø5.3 pin into the Ø5.6 hole in the frame's top corner, above the mount plate, until the step rests
  on the edge of the hole. It goes about 30 mm deep. It is tight with a little wiggle, and it turns, so you can point the flag where you like.
- **If the fit is off** (change it in 0.05 mm steps): change `PIN_LOOSEN` in build.py (now 0.05 per side,
  on the flag pin only). Too loose → 0.0. Still too tight → sand it lightly, or 0.10.
- **Purpose.** It stops the PTFE filament tube and the toolhead cable flipping over that side of the handle.
