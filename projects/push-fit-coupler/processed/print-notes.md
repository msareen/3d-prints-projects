# Print notes — revision 4 (screw joint, compact attachment)

Two objects: **push-fit-coupler-mount** (green) and **push-fit-coupler-attachment** (gold). Both print in PLA on one plate, in the orientation they are modelled in. Do not rotate them.

- Mount: original orientation. The M10 threaded hole is horizontal.
- Attachment: body upright, with the M6 seat on top. The M10 screw lies horizontal on a small flat.

The mount is the original Anti-Gravity Handle mount by user_1409559140 (BY-NC). Its twist-lock socket is filled and replaced by an M10×1.5 threaded hole; nothing else changes. Personal, non-commercial use only.

## Before printing: measure the fitting
Measure your brass fitting's hex **across the corners** with calipers. The design allows up to **12.0 mm**; a catalogue PC4-M6 hex is 10 mm across flats, about 11.55 across corners. If yours is bigger, don't print yet: the stop face has to move back (D10/D12).

## Assembly (in this order)
1. **Fitting first.** Start the brass M6×1 fitting squarely in the top seat of the attachment and tighten it with a spanner now. It has 5 mm of thread; the seat is 5.4 mm deep including its 0.4 mm chamfer. Stop if it binds rather than forcing it. Once the attachment is on the mount, only 0.6 mm is left between the hex and the mount face, which is too little for a spanner on that side.
2. Clean any strings out of both M10 threads. Screw the attachment into the mount by hand: it's a right-hand thread, so turn clockwise looking into the hole. Stop when the body's back face sits flat on the mount face. Hand-tight only; don't use tools on the joint.
3. Seated, the M6 seat should point about the same way as in revision 2: +55° in the mount's source X/Z frame. The direction comes from the thread phase, not a key, so expect it within about ±15°. If it's well off and that matters, change the M10 clearance in 0.05 mm steps: tighter threads stop it sooner.
   If you can take the mount off the handle, screw the attachment on first. While it turns, the attachment and fitting sweep a circle of about 25 mm radius around the screw axis (more with the tube), and the space around the handle hasn't been checked.
4. Bare 1.75 mm filament enters the underside funnel, passes the 2.6 mm guide and the metal fitting, then goes into the 4 mm OD PTFE tube. Keep the blue release collar reachable.

## Accepted printcheck warnings
- **Overhang (both parts):** the 60° ISO flanks of the M10 and M6 threads, the underside of the horizontal M10 screw, and the roof of the M10 hole. These are intentional thread features. **Turn supports off** for both parts. The spec flag says "allowed" only because the strict check flags the thread flanks. Even "support on build plate only" would put supports under the screw, right on the thread, and they can't be removed cleanly. The hole roof is a small arch and prints without support. A support-free print hasn't been physically verified.
- **Small holes:** the intentional 2.6 mm filament guide, plus section cuts through the helical thread grooves (not extra holes). The mount's small horizontal holes are from the original design.
- **Thin walls:** thread crests, chamfer edges and the bed relief on both parts (on the attachment, the thinnest is where the 0.8 mm tip chamfer cuts the M10 crest into a feather edge), and the original mount's sharp curved tip and arm end, which are unchanged original geometry. None of these is a load-bearing wall. The mount keeps at least 2.4 mm of wall around the M10 hole and 3.0 mm behind it.
- The socket fill sits 0.05 mm inside the block walls to keep the mesh clean. That leaves a 0.05 mm step on the rounded corner, which won't print.

## Fit and adjustment
- Each part gets the PLA sliding clearance on the M10 thread: 0.20 mm per side, so about 0.4 mm radial gap at the crests and 0.2 mm on each flank. The M6 seat keeps the 0.10 mm snug allowance.
- The screw's flat bottom (needed for printing) removes about 17 % of the thread at the bottom. About 2.4 turn-equivalents engage, plenty for hand tightening.
- **Elephant foot:** set the slicer's elephant-foot compensation to about 0.15 mm (Bambu Studio: Quality → Elephant foot compensation). Otherwise the squashed first layer at the edges of the screw's flat can rub in the hole.
- **Too tight:** raise the M10 clearance by 0.05 mm per side in `processed/fits-PLA.json` (`sliding`) and re-release. **Too loose / wobbly:** lower it by 0.05 mm. Change one 0.05 mm step at a time.
- CAD check (`processed/mechanical-check.json`): zero overlap when seated, zero overlap over 4.5 turns of unscrewing, and the back face blocks further turning past the stop. A fitting envelope (Ø12.0 over the hex corners, 16 mm tall) never touches the mount, seated or while screwing. This is nominal geometry, not printed accuracy or strength.

Slicing and printing are your steps. Nothing here contacts a printer.
