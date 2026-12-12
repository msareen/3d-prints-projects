#!/usr/bin/env python3
"""Parametric build script for one FDM part (3d-print-design skill template).

Copy this file into a fresh, empty project folder (never inside a cloned
repository or a folder of downloaded files), then:
    python -P build.py            -> runs printcheck, writes out/<NAME>.stl + out/<NAME>.json
    python -P build.py --check    -> runs printcheck only, writes nothing
Set PRINT3D_SKILL_DIR to the skill folder unless it is installed in
~/.claude/skills/3d-print-design.

Three zones:
  PARAMETERS  every number lives here, in millimetres, each with a comment
              saying why it has that value. Iterate by editing only this block.
  GEOMETRY    build_part() turns the parameters into a solid. It uses
              parameter names, never bare numbers (0, 1, 2 and halves are fine).
  HARNESS     below the DO NOT EDIT line: name check, printcheck, export.

Units: mm. Z is up. The part must sit on z = 0 in its print orientation.
This script never contacts a printer; slicing and printing are your steps.
"""
import os
import sys

# Never import code from the project folder. Python puts this script's folder
# first on sys.path, so a planted argparse.py, pathlib.py or cad.py next to
# build.py would run. os and sys are already loaded by the interpreter, so this
# runs before anything that could be shadowed. (`python -P build.py` does the
# same; this keeps plain `python build.py` safe too.)
if not getattr(sys.flags, "safe_path", False):
    _HERE = os.path.realpath(os.path.dirname(os.path.abspath(__file__)))
    sys.path[:] = [p for p in sys.path if os.path.realpath(p or os.getcwd()) != _HERE]

import argparse  # noqa: E402
from pathlib import Path  # noqa: E402


def _skill_scripts() -> Path:
    """Find the skill's scripts/ folder (cad.py + printcheck.py).

    Only two places are trusted: $PRINT3D_SKILL_DIR/scripts and the installed
    skill in ~/.claude/skills/3d-print-design/scripts. Folders around the
    project are never searched, so a repository or download folder that
    happens to contain a scripts/cad.py cannot inject code.
    """
    candidates = []
    env = os.environ.get("PRINT3D_SKILL_DIR")
    if env:
        candidates.append(Path(env).expanduser().resolve() / "scripts")
    candidates.append(Path.home() / ".claude" / "skills" / "3d-print-design" / "scripts")
    for c in candidates:
        if (c / "cad.py").is_file() and (c / "printcheck.py").is_file():
            return c.resolve()
    sys.exit("cannot find the 3d-print-design scripts: set PRINT3D_SKILL_DIR to the skill folder")


sys.path.insert(0, str(_skill_scripts()))
import assembly  # noqa: E402
import cad  # noqa: E402
import numpy as np  # noqa: E402
import shapely  # noqa: E402
import printcheck  # noqa: E402
import printers  # noqa: E402
from safeio import safe_text  # noqa: E402

PROJECT_DIR = Path(__file__).resolve().parent
FITS = cad.load_fits(PROJECT_DIR)  # per-side clearances: fits.json if present, else defaults

# ===================== PARAMETERS START (edit only this block) =====================
NAME = "bed-side-table"          # output file stem: a-z, 0-9 and dashes only
MATERIAL = "PLA"                 # from intake; sets density for the mass estimate
COLOR = {"": "#4f8cff", "fit-test": "#f59e0b", "fit-test-l": "#22c55e"}   # preview colour per part
COLOUR_NAME = {"": "blue", "fit-test": "orange", "fit-test-l": "green"}  # filament colour in words

PRINTER = "generic"              # printer profile (scripts/printers.py): "generic" or "bambu-x2d"
PRINTER_BED = (180, 180, 180)    # Bambu Lab A1 mini
NOZZLE = 0.4                     # nozzle diameter; minimum wall = 2 x NOZZLE
LAYER = 0.2                      # layer height
OVERHANG_LIMIT = 45              # degrees from vertical this printer manages without support
SUPPORTS_ALLOWED = True          # the rim wall at the top end of Z overhangs (the 3MF used tree supports)
EXPECTED_BODIES = 1              # one solid per part
ASSEMBLY = False                 # two separate parts, each on its own plate (spec print.plates)

# Model frame: X = hook direction (0 at the rim top, grows downward in use), Y = from the tray end
# (mattress side) to the far end, Z = print direction = along the bed ledge.
PLATE_IN_T = 8.0                 # D1 inner (mattress side) hook plate root thickness: 8 for the first 25 below the floor, then 5.8 (user)
PLATE_OUT_T = 10.0               # D2 outer (room side) hook plate thickness (given, user)
GAP = 72.0                       # D3 rail gap, clear width between the plates (given, user)
LZ = 171.4                       # D5 tray and plate length along Z (measured, 3MF)
TRAY_L = 169.0                   # D6 tray length along Y (derived: Y 1..170; 3MF 180 less 10 for the bed margin, less 1 for the thick root)
TRAY_Y0 = 1.0                    # D45 tray end set back from the inner plate's mattress-side face (the 8 mm root is 1 proud of the 7 of before)
FLOOR_T = 4.6                    # D7 floor thickness = the cap of the test (user: ledge bridge +0.5, on the 0.2 grid); thickened downwards
FLOOR_T_END = 4.6                # D8 floor thickness at the far end: equal to D7, the 3MF taper is dropped
TAPER_Y0 = 170.0                 # D9 floor taper start = the far end: no taper
RIM_H = 12.0                     # D10 rim height above the floor top (measured, 3MF)
RIM_T_Y = 3.0                    # D11 rim wall at the two Y ends (measured, 3MF)
RIM_T_Z = 2.6                    # D12 rim wall at the two Z ends (measured 2.5 to 2.6; 13 layers)
FILLET_R = 1.0                   # D13 inside fillet on every inside corner of the profile (structural review: so a square ledge seats)
EDGE_R = 1.0                     # D33 round on every outer corner of the profile (user: very slightly rounder, no sharp edge)
FOOT_CHAMFER = 0.4               # D34 chamfer on the bottom (bed) edges: hides elephant foot, rounds the edge
TOP_CHAMFER = 0.6                # D35 chamfer on the top edges at the other end of Z
BRACE_T = 3.6                    # D16 diagonal brace thickness (measured, 3MF)
BRACE_X = 76.5                   # D17 brace foot on the outer plate: X of its inner face (derived, keeps 51 deg)
BRACE_Y = 164.0                  # D18 brace foot on the floor underside: Y of its inner face (structural review)
RIB_T = 2.0                      # D19 phone rib thickness (measured, 3MF)
RIB_Y_STRAIGHT = 162.1           # D20 straight phone rib, Y of its near face (derived, 3MF -10)
RIB_TOP_X = 3.0                  # D21 phone rib top X (measured, 3MF)
RIB_Y_LEAN = 142.4               # D22 leaning phone rib, Y of its near face at the floor (derived, 3MF -10)
RIB_LEAN = 2.4                   # D23 lean towards +Y over the rib height (measured, 3MF)
RIB_Z0 = 10.8                    # D24 phone rib start Z (measured 10.7, on a 0.2 layer)
RIB_L = 150.0                    # D25 phone rib length along Z (measured, 3MF)
EYE_D = 10.0                     # D26 eyelet ring outer diameter (measured, 3MF)
EYE_HOLE_D = 7.0                 # D27 eyelet hole diameter (measured, 3MF)
EYE_Y = 125.0                    # D28 eyelet centre Y (derived, 3MF -10)
EYE_Z = 175.0                    # D29 eyelet outer centre Z; ring top at 180 (measured, 3MF)
EYE_X0 = 5.0                     # D30 eyelet X start, 5 thick along X (measured, 3MF)
IN_DEPTH = 40.0                  # D36 inner plate depth below the floor underside (given, user)
TEST_L = 30.0                    # D37 fit test piece length (default)
OUT_DEPTH = 72.0                 # D38 outer plate depth below the floor underside (given, user)

TEST_IN_ROOT_T = 8.0             # D39 fit test: inner plate root thickness, first section above the cap (chosen: more than 7)
TEST_IN_ROOT_L = 25.0            # D40 fit test: root section length (user)
TEST_IN_TIP_T = 6.3              # D41 inner plate tip thickness (shelf and tests), 7 - 0.7 (user)
TEST_IN_TIP_L = 15.0             # D42 fit test: tip section length (user); D40 + D42 = D36
TEST_CAP_T = 4.6                 # D43 fit test: cap (ledge bridge) thickness: 4 + 0.5 on the 0.2 layer grid (user)
TESTL_CAP_LEN = 20.0            # D44 inverse-L test piece: cap length from the plate's gap face (chosen: enough to rest on the ledge)
TESTL_Y0 = 100.0                 # layout: the L piece sits beside the fit test piece (Y 100..128), root face at Y 100
TEST_Y0 = 0.0                    # layout: the test piece is moved 1 mm in Y so its thick root face sits at Y = 0
EYE_HOLE_DZ = 0.7                # eyelet hole centre sits this much above the ring centre (3MF: hole z 82.3..89.1)
EYE_T = 5.0                      # eyelet ring thickness along X (3MF: x -31..-26)
TEST_X0 = 100.0                  # the fit test piece sits beside the shelf in the model frame (no overlap in drawings)

PROBES_INSIDE = {"": [(13.5, 40.0, 80.0), (30.0, 3.5, 80.0), (50.0, 85.0, 80.0), (6.0, 2.5, 80.0), (50.0, 5.0, 80.0)],   # floor, inner plate, outer plate, end wall
                 "fit-test": [(TEST_X0 + 15.0, 40.0, 1.5), (TEST_X0 + 15.0, 4.0, 20.0), (TEST_X0 + 15.0, 85.0, 40.0)],  # cap, inner plate (root), outer plate
                 "fit-test-l": [(TEST_X0 + 15.0, TESTL_Y0 + 19.0, 1.5), (TEST_X0 + 15.0, TESTL_Y0 + 3.0, 10.0), (TEST_X0 + 15.0, TESTL_Y0 + 5.0, 40.0)]}  # cap, plate root, plate tip
PROBES_OUTSIDE = {"": [(35.0, 40.0, 80.0), (6.0, 100.0, 80.0), (60.0, 130.0, 80.0)],                    # rail gap, tray inside, below the floor
                  "fit-test": [(TEST_X0 + 15.0, 40.0, 20.0), (TEST_X0 + 15.0, 40.0, 60.0), (TEST_X0 + 15.0, 0.5, 40.0)],              # the gap, above the cap
                  "fit-test-l": [(TEST_X0 + 15.0, TESTL_Y0 + 19.0, 20.0), (TEST_X0 + 15.0, TESTL_Y0 - 2.0, 10.0), (TEST_X0 + 15.0, TESTL_Y0, 40.0)]}  # above the cap, mattress side of the root and of the tip
# ====================== PARAMETERS END ======================


# ===================== GEOMETRY START =====================
FLOOR_X0 = RIM_H                 # floor top face (X)
FLOOR_X1 = RIM_H + FLOOR_T       # floor underside (X) = start of the hook plates
TRAY_Y1 = TRAY_Y0 + TRAY_L       # far end of the tray (Y)
OUT_Y0 = PLATE_IN_T + GAP        # outer plate near face (Y)
OUT_Y1 = OUT_Y0 + PLATE_OUT_T    # outer plate far face (Y), where the brace starts
OVERLAP = 0.5                    # pieces overlap by this much so the union is one solid


def profile():
    """Section that is the same all along Z: floor, Y-end rim walls, two hook plates, diagonal brace."""
    floor = shapely.Polygon([(FLOOR_X0, TRAY_Y0), (FLOOR_X1, TRAY_Y0), (FLOOR_X1, TAPER_Y0),
                             (FLOOR_X1 - (FLOOR_T - FLOOR_T_END), TRAY_Y1), (FLOOR_X0, TRAY_Y1)])
    walls = [cad.box2d(0, TRAY_Y0, FLOOR_X0 + OVERLAP, TRAY_Y0 + RIM_T_Y), cad.box2d(0, TRAY_Y1 - RIM_T_Y, FLOOR_X0 + OVERLAP, TRAY_Y1)]
    # inner plate: PLATE_IN_T thick for TEST_IN_ROOT_L below the floor, a 45 deg step on the mattress-side face,
    # then TEST_IN_TIP_T thick for the rest (same section as the fit test piece, D39 to D42)
    y_tip = PLATE_IN_T - TEST_IN_TIP_T
    xr = FLOOR_X1 + TEST_IN_ROOT_L
    inner = shapely.union_all([
        shapely.Polygon([(FLOOR_X1, 0), (xr - y_tip, 0), (xr, y_tip), (FLOOR_X1 + IN_DEPTH, y_tip),
                         (FLOOR_X1 + IN_DEPTH, PLATE_IN_T), (FLOOR_X1, PLATE_IN_T)]),
        cad.box2d(FLOOR_X1 - OVERLAP, TRAY_Y0, FLOOR_X1 + OVERLAP, PLATE_IN_T)])
    outer = cad.box2d(FLOOR_X1 - OVERLAP, OUT_Y0, FLOOR_X1 + OUT_DEPTH, OUT_Y1)
    # diagonal brace: its inner face runs from the outer plate (BRACE_X, OUT_Y1) to the floor underside (FLOOR_X1, BRACE_Y)
    p0 = np.array([BRACE_X, OUT_Y1]); p1 = np.array([FLOOR_X1, BRACE_Y])
    d = (p1 - p0) / np.linalg.norm(p1 - p0)
    n = np.array([d[1], -d[0]])
    if n[0] < 0:
        n = -n
    brace = shapely.Polygon([p0 - OVERLAP * d, p1 + OVERLAP * d, p1 + OVERLAP * d + BRACE_T * n, p0 - OVERLAP * d + BRACE_T * n])
    shape = shapely.union_all([floor, *walls, inner, outer, brace])
    # inside fillets: close every concave corner with radius FILLET_R
    shape = shape.buffer(FILLET_R, join_style="round").buffer(-FILLET_R, join_style="round")
    # outer corners: round every convex corner with EDGE_R (every wall is at least 3 thick, so none vanishes)
    shape = shape.buffer(-EDGE_R, join_style="round").buffer(EDGE_R, join_style="round")
    return shape.simplify(0.01)


def shelf():
    body = cad.chamfered_extrude(profile(), LZ, bottom=FOOT_CHAMFER, top=TOP_CHAMFER)
    # rim walls at the two Z ends: the full tray outline, from the rim top to just into the floor
    outline = cad.box2d(0, TRAY_Y0, FLOOR_X0 + OVERLAP, TRAY_Y1).buffer(-EDGE_R, join_style="round").buffer(EDGE_R, join_style="round")
    z_walls = [cad.chamfered_extrude(outline, RIM_T_Z, bottom=FOOT_CHAMFER),
               cad.chamfered_extrude(outline, RIM_T_Z, top=TOP_CHAMFER, z0=LZ - RIM_T_Z)]
    # phone ribs: straight and leaning, along Z
    straight = cad.extrude(cad.box2d(RIB_TOP_X, RIB_Y_STRAIGHT, FLOOR_X0 + OVERLAP, RIB_Y_STRAIGHT + RIB_T), RIB_L, z0=RIB_Z0)
    lean = cad.extrude(shapely.Polygon([(FLOOR_X0 + OVERLAP, RIB_Y_LEAN), (FLOOR_X0 + OVERLAP, RIB_Y_LEAN + RIB_T),
                                        (RIB_TOP_X, RIB_Y_LEAN + RIB_T + RIB_LEAN), (RIB_TOP_X, RIB_Y_LEAN + RIB_LEAN)]),
                       RIB_L, z0=RIB_Z0)
    # eyelet ring: axis along X, on the top rim edge
    ring = cad.cylinder(EYE_D, EYE_T, n=cad.segments_for(EYE_D))
    hole = cad.cylinder(EYE_HOLE_D, EYE_T + 2, n=cad.segments_for(EYE_HOLE_D))
    ring = cad.translate(cad.rotate(ring, y=90), x=EYE_X0, y=EYE_Y, z=EYE_Z)
    hole = cad.translate(cad.rotate(hole, y=90), x=EYE_X0 - 1, y=EYE_Y, z=EYE_Z + EYE_HOLE_DZ)
    return cad.union(body, *z_walls, straight, lean, cad.difference(ring, hole))


def _inner_plate_section():
    """Inner plate in (Y across, height) with the cap at height 0: stepped, mattress-side face only.

    TEST_IN_ROOT_T thick for TEST_IN_ROOT_L above the cap, then TEST_IN_TIP_T thick for TEST_IN_TIP_L. The
    gap-side face stays at Y = PLATE_IN_T; the mattress-side face steps with a 45 deg lead-in (it faces up,
    so it prints without support). Returns (polygon, y_root)."""
    y_root = PLATE_IN_T - TEST_IN_ROOT_T          # mattress-side face, root section (negative: sticks out)
    y_tip = PLATE_IN_T - TEST_IN_TIP_T            # mattress-side face, tip section
    z_root = TEST_CAP_T + TEST_IN_ROOT_L          # top of the root section
    z_top = z_root + TEST_IN_TIP_L                # top of the inner plate (= cap + IN_DEPTH)
    lead = y_tip - y_root                         # 45 deg lead-in height = the step
    poly = shapely.Polygon([(y_root, 0), (PLATE_IN_T, 0), (PLATE_IN_T, z_top), (y_tip, z_top),
                            (y_tip, z_root), (y_root, z_root - lead)])
    return poly, y_root


def _test_piece(sec, y0):
    """Round the section like the shelf, extrude TEST_L and turn it so the length runs along X."""
    sec = sec.buffer(FILLET_R, join_style="round").buffer(-FILLET_R, join_style="round")
    sec = sec.buffer(-EDGE_R, join_style="round").buffer(EDGE_R, join_style="round").simplify(0.01)
    piece = cad.rotate(cad.rotate(cad.extrude(sec, TEST_L), x=90), z=90)   # (px, py, pz) -> (pz, px, py)
    return cad.translate(piece, x=TEST_X0, y=y0)


def fit_test():
    """A TEST_L slice of the hook in print orientation: the cap on the bed, both plates pointing up."""
    width = PLATE_IN_T + GAP + PLATE_OUT_T
    inner, y_root = _inner_plate_section()
    sec = shapely.union_all([cad.box2d(y_root, 0, width, TEST_CAP_T), inner,
                             cad.box2d(OUT_Y0, 0, width, TEST_CAP_T + OUT_DEPTH)])
    return _test_piece(sec, TEST_Y0)


def fit_test_l():
    """Just the inner plate and the cap: an inverse L, to check the plate thickness on its own."""
    inner, y_root = _inner_plate_section()
    sec = shapely.union_all([cad.box2d(y_root, 0, PLATE_IN_T + TESTL_CAP_LEN, TEST_CAP_T), inner])
    return _test_piece(sec, TESTL_Y0)


def build_part():
    return {"": shelf(), "fit-test": fit_test(), "fit-test-l": fit_test_l()}
# ====================== GEOMETRY END ======================


# ============ HARNESS: DO NOT EDIT BELOW THIS LINE ============
def _per_part(value, suffix):
    return value.get(suffix, value.get("", None)) if isinstance(value, dict) else value


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=f"Build {NAME} and check it before export.")
    ap.add_argument("--out", default="out", help="output folder inside the project folder (default out)")
    ap.add_argument("--check", action="store_true", help="run printcheck only, write nothing")
    ap.add_argument("--thin-walls", type=int, default=400, metavar="N",
                    help="surface samples for the thin wall check (0 to skip)")
    args = ap.parse_args(argv)
    g = globals()
    try:
        name = cad.validate_name(g["NAME"])
        out_dir = cad.safe_out_dir(PROJECT_DIR, args.out)
        profile = printers.get(g.get("PRINTER"))
    except ValueError as exc:
        print(f"refusing: {safe_text(exc)}", file=sys.stderr)
        return 2

    parts = build_part()
    if not isinstance(parts, dict):
        parts = {"": parts}
    together = bool(g.get("ASSEMBLY", False)) and len(parts) > 1
    colours = {sfx: str(_per_part(g.get("COLOUR_NAME"), sfx) or "") for sfx in parts}
    n_colours = len(set(colours.values())) if len(parts) > 1 else 1
    try:
        bed = printers.bed_for(profile, n_colours, g.get("PRINTER_BED"))
    except ValueError as exc:
        print(f"refusing: {safe_text(exc)}", file=sys.stderr)
        return 2
    results = []
    for suffix, solid in parts.items():
        try:
            part_name = name if not suffix else cad.validate_name(f"{name}-{suffix}")
        except ValueError as exc:
            print(f"refusing: {safe_text(exc)}", file=sys.stderr)
            return 2
        mesh = cad.to_trimesh(solid)
        res = printcheck.check_printable(
            mesh, bed=bed, layer=g["LAYER"], nozzle=g["NOZZLE"],
            overhang_deg=g["OVERHANG_LIMIT"], supports=g["SUPPORTS_ALLOWED"],
            expected_bodies=_per_part(g["EXPECTED_BODIES"], suffix),
            thin_wall_samples=args.thin_walls,
            probes_inside=_per_part(g.get("PROBES_INSIDE", ()), suffix) or (),
            probes_outside=_per_part(g.get("PROBES_OUTSIDE", ()), suffix) or (),
            standalone=not together,
        )
        print(res.summary(part_name))
        results.append((part_name, suffix, mesh, res))

    joined = None
    if together:
        joined = assembly.check_assembly(
            parts, bed=bed, layer=g["LAYER"], nozzle=g["NOZZLE"], overhang_deg=g["OVERHANG_LIMIT"],
            supports=g["SUPPORTS_ALLOWED"], expected_bodies=g.get("ASSEMBLY_BODIES", 1),
            nozzles=profile["nozzles"])
        print(joined.summary(f"{name} (all {len(parts)} colour parts joined)"))
    two_nozzle_bed = not g.get("PRINTER_BED") and n_colours >= 2 and bool(profile.get("bed_two_nozzles"))
    notes = printers.notes(profile, g["MATERIAL"], n_colours, two_nozzle_bed)
    for note in notes:
        print(f"note ({profile['label']}): {note}")

    failed = [r[0] for r in results if not r[3].ok] + ([name + " (joined)"] if joined and not joined.ok else [])
    if failed:
        print(f"\nprintcheck failed for {', '.join(failed)}: nothing written. "
              "Fix the parameters or the geometry and run again.", file=sys.stderr)
        return 1
    if args.check:
        print("\ncheck only: nothing written")
        return 0
    params = cad.param_snapshot(g)
    params["FITS"] = FITS
    extra = {"printer": profile["name"], "assembly": together, "printer_notes": notes}
    if joined is not None:
        extra["assembly_check"] = joined.to_dict()
    handoff = []
    for part_name, suffix, mesh, res in results:
        hex_colour = _per_part(g.get("COLOR"), suffix)
        try:
            stl, meta = cad.write_part(out_dir, part_name, mesh, res, material=g["MATERIAL"], params=params,
                                       color=hex_colour, bed=bed, extra=dict(extra, colour=colours[suffix]))
        except (ValueError, OSError) as exc:
            print(f"refusing: {safe_text(exc)}", file=sys.stderr)
            return 2
        print(f"wrote {stl.relative_to(PROJECT_DIR)} and {meta.relative_to(PROJECT_DIR)}")
        z0, z1 = float(mesh.bounds[0][2]), float(mesh.bounds[1][2])
        handoff.append({"stl": stl.name, "colour": colours[suffix], "colour_hex": hex_colour, "z": (z0, z1),
                        "layers": int(round((z1 - z0) / g["LAYER"])), "volume_mm3": float(mesh.volume)})
    if profile.get("handoff"):
        job = printers.x2d_job(name, handoff, assembly=together, material=g["MATERIAL"], layer=g["LAYER"],
                               nozzle=g["NOZZLE"], supports=g["SUPPORTS_ALLOWED"], profile=profile,
                               printer_notes=notes)
        try:
            path = printers.write_handoff(out_dir, job, profile["handoff_file"])
        except (ValueError, OSError) as exc:
            print(f"refusing: {safe_text(exc)}", file=sys.stderr)
            return 2
        print(f"wrote {path.relative_to(PROJECT_DIR)}: draft job for the {profile['handoff']} skill "
              "(template and filament numbers are filled there)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
