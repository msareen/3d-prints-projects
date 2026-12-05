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
