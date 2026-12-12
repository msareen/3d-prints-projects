## Print the fit test piece first

`bed-side-table-PLA-fit-test.3mf` holds only the fit test piece (30 x 90 x 76.6). It is a short U channel that copies the hook of the shelf:

- gap between the plates **72.0** mm, cap (ledge bridge) 4.6 thick;
- inner plate (the one that goes towards the mattress): 8 mm thick for the first 25 mm above the cap, a 45 degree step, then **6.3 mm** thick for the last 15 mm (40 deep in all; 0.7 mm thinner than the 7 of the original);
- outer plate: 10 mm thick, 72 mm deep.

Print it with the cap on the bed, plates pointing up, no supports (the step in the inner plate faces upward). Then slide it onto the bed ledge from the side:
1. It should go on with no force and no big play across the 72.0 gap.
2. The thin tip (last 15 mm, 6.3 mm) should go in between the mattress and the frame; the thicker root (first 25 mm) should fit the free space.
3. Tell me what is too tight or too loose, in mm, and I will change the shelf to match.

The printcheck overhang warning on this piece (about 44 mm2) is only the R1 round on the two bottom corners on the first layers: no supports needed.

## Additional test: the inverse L

`bed-side-table-PLA-fit-test-l.3mf` holds only the inverse L (30 x 28 x 44.6): the cap, 4.6 thick and 20 long beyond the plate, and the same stepped inner plate (8 mm for the first 25 mm, 6.3 mm for the last 15 mm). There is no outer plate and no 72 mm gap, so it checks the inner plate thickness on its own: hang it over the ledge with the plate going down between the mattress and the frame. Print it cap down, no supports. It is quick, so print it first and the larger fit test after.

## The shelf

- Prints standing: the rim end wall and the plate edges on the bed, tray floor vertical, eyelet at the top. Footprint 88.6 x 170, height 180 (the A1 mini limit).
- Supports: needed for the rim wall at the top end of Z, which overhangs about 12 mm over the tray (accepted warning, about 2000 mm2). The 3MF the design comes from used tree supports (auto). Support only the rim underside; the plates, floor and brace do not need any.
- Use 6 walls and **15 % sparse infill** (gyroid or grid), 4 top and 4 bottom layers. The walls carry the load: 6 walls are about 2.5 mm on each face, so the 4.6 mm floor, the 3 mm rim walls and the 3.6 mm brace print solid, and only the 10 mm outer plate has real infill in its middle. More than 15 % adds filament and time but no strength. Keep the 6 walls. (The source 3MF used 25 %.) The two test pieces can use the same 15 %.
- The shelf has the same inner plate as the test pieces: 8 mm thick for the first 25 mm below the floor, a 45 degree step on the mattress-side face, then 6.3 mm thick for the last 15 mm, and a 4.6 mm floor (the cap of the tests). The thick root sticks out 1 mm past the tray end (the tray starts at Y 1, 169 long, so the footprint stays 170). It has not been tried on the ledge yet: print the inverse-L test first.
- Standard PLA creeps under a steady load and softens near 55 C: keep it away from a radiator or direct sun. Structural estimate: about 17 times the strength needed for a 1 L bottle plus a phone, about 4 times against creep at room temperature.
