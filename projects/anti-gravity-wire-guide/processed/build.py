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
import manifold3d as m3  # noqa: E402
import shapely  # noqa: E402
import printcheck  # noqa: E402
import printers  # noqa: E402
from safeio import safe_text  # noqa: E402

PROJECT_DIR = Path(__file__).resolve().parent
FITS = cad.load_fits(PROJECT_DIR)  # per-side clearances: fits.json if present, else defaults

# ===================== PARAMETERS START (edit only this block) =====================
NAME = "anti-gravity-wire-guide"          # output file stem: a-z, 0-9 and dashes only
MATERIAL = "PLA"                 # spec print.material (user, 2026-12-03)
COLOR = {"": "#f07a2a", "flag": "#f0a02a"}  # preview colours: guide orange, flag pole amber
COLOUR_NAME = "orange"           # filament colour in words; goes to the print hand-off

PRINTER = "generic"              # printer profile (scripts/printers.py)
PRINTER_BED = (180, 180, 180)    # Bambu Lab A1 mini build volume
NOZZLE = 0.4                     # nozzle diameter; minimum wall = 2 x NOZZLE
LAYER = 0.2                      # layer height
OVERHANG_LIMIT = 45              # degrees from vertical this printer manages without support
SUPPORTS_ALLOWED = False         # spec print.supports: printed on its side, no supports
EXPECTED_BODIES = {"": 1, "flag": 1}  # each part is one solid
ASSEMBLY = False                 # two separate parts, each on its own plate (spec print.plates)

# Print frame (revision 2): X across the grip bar (+X = mount side, the loop hangs on -X, the
# outer face), Y = installed up (Y = 0 on the top of the bar), Z = print up = along the bar and
# the cable. Origin on the peg axis. The profile (clip + loop) lies flat on the bed.

# --- the handle (printed, measured with calipers; 3MF mesh 28.0 x 10.0) ---
BAR_D = 28.4                     # D1 grip bar depth, front to back (measured, caliper 20261205_133159.jpg; mesh 28.0)
BAR_H = 10.5                     # D2 grip bar height (measured by the user 2026-12-05; mesh 10.0)
BAR_CHAMFER = 2.5                # D3 45° chamfer on the bar's long edges (measured, mesh)
HOLE_D = 3.5                     # D4 top hole diameter (measured, mesh)
HOLE_OFFSET = 1.0                # D5 hole centre off the bar centreline, towards the mount side (measured, mesh)

# --- cable (no calipers: designed as a range) ---
CABLE_MAX = 7.5                  # D6 largest cable diameter accepted (estimated)
CABLE_MIN = 5.5                  # D7 smallest cable diameter retained (estimated)

# --- clip ---
GUIDE_L = 12.0                   # D13 length along the bar and the cable (print height)
LEG_T = 2.0                      # D29 clip leg thickness, 5 perimeters; flexes to snap on
TOP_T = 2.4                      # D30 top bridge thickness over the bar
LIP = 0.8                        # D31 hook depth under the bar's bottom chamfers (~1.5 % leg strain)
LEG_GAP = 1.2                    # D32 gap between the -X leg and the loop: leg flexes 0.8 (user: smaller, 2026-12-05)
PEG_L = 6.0                      # D19 peg length below the top of the bar (hole is 10.5 deep)
PEG_TIP = 0.5                    # D20 peg tip chamfer, lead-in
PEG_FLAT = 0.5                   # D21 flat under the lying peg, at its 45° tangent points

# --- cable loop ---
LOOP_L = 63.5                    # D26 loop clear length inside, vertical (user's concept, confirmed)
LOOP_W = 10.0                    # D34 loop clear width inside: 7.5 cable + room to slide
LOOP_T = 2.4                     # D33 loop wall thickness, 6 perimeters
LOOP_R = 2.0                     # D35 loop inside corner radius; leaves a flat beside the opening
GAP_W = 4.5                      # D9 opening in the loop's bottom wall, 1.0 below CABLE_MIN (user: tighter, 2026-12-05)
GAP_MOUTH = 6.5                  # D10 lead-in width of that opening at the outside
EDGE_R = 0.6                     # round-over of the profile's outside corners
FOOT_CHAMFER = 0.3               # bed-edge chamfer that hides elephant foot
TOP_CHAMFER = 0.3                # top-edge chamfer

CLIP_C = FITS["press"]                        # clearance per side around the bar: tight snap (rev 3, was sliding 0.20)
PEG_D = HOLE_D - 2 * FITS["snug"]             # D36 peg diameter: snug in the hole (rev 3, was free)
CLIP_IN_W = BAR_D + 2 * CLIP_C                # D27 clip inside width
CLIP_IN_H = BAR_H + 2 * CLIP_C                # D28 clip inside height, bridge underside to the hook bottoms

BAR_X0 = -BAR_D / 2 - HOLE_OFFSET             # outer face of the bar (-X)
BAR_X1 = BAR_D / 2 - HOLE_OFFSET              # mount-side face of the bar (+X)
LEG_OUT0 = BAR_X0 - CLIP_C - LEG_T            # outside of the -X leg
LEG_OUT1 = BAR_X1 + CLIP_C + LEG_T            # outside of the +X leg
TOP_Y = CLIP_C + TOP_T                        # top of the guide
FOOT_Y = -BAR_H - CLIP_C                      # bottom of the legs
LOOP_IN1 = LEG_OUT0 - LEG_GAP - LOOP_T        # loop interior, bar side
LOOP_IN0 = LOOP_IN1 - LOOP_W                  # loop interior, outer side
LOOP_X0 = LOOP_IN0 - LOOP_T                   # outside of the loop
LOOP_TOP = CLIP_C                             # loop interior top = underside of the bridge
LOOP_BOT = LOOP_TOP - LOOP_L                  # loop interior bottom
LOOP_Y0 = LOOP_BOT - LOOP_T                   # bottom of the guide
LOOP_CX = (LOOP_IN0 + LOOP_IN1) / 2
PEG_Z = PEG_D / 2 - PEG_FLAT                  # peg axis height above the bed

# --- flag pole (part "flag", revision 4) ---
HOLE2_D = 5.6                    # D37 corner hole diameter (measured, 3MF mesh 5.57)
PIN_L = 30.0                     # D41 pin length into the hole (58 deep available)
PIN_TIP = 0.5                    # D49 pin tip chamfer, lead-in
POLE_D = 7.0                     # D42 pole diameter above the handle
POLE_L = 160.0                   # D43 pole height above the handle, shoulder to the top of the ball (user: 16 cm)
BALL_D = 10.0                    # D44 ball on top
FLAG_H = 30.0                    # D45 pennant height along the pole
FLAG_W = 45.0                    # D46 pennant length from the pole to the tip
FLAG_T = 2.0                     # D47 pennant thickness
FLAG_GAP = 2.0                   # pennant top edge below the ball
FLAG_R = 1.0                     # rounding of the pennant corners
FLAG_SIDE = -1                   # pennant on the -v side of the pole (rev 5: user, mirrored from +v)
PIN_LOOSEN = 0.05                # extra clearance per side on the pin (rev 5: rev 4 pin too tight to go in)
AXIS_H = 1.9                     # D48 pole axis above the bed: pin radius x cos45 (45° rule under the lying pin)
FLAG_ROT = 45.0                  # laid diagonally on its plate (19 cm > the 18 cm bed side)
FLAG_X = 28.0                    # placed beside the guide in the model (each part gets its own plate)
FLAG_Y = -64.0

PIN_D = HOLE2_D - 2 * (FITS["snug"] + PIN_LOOSEN)  # D40 pin diameter: snug + 0.05 per side
TOTAL_L = PIN_L + POLE_L                      # pin tip to the top of the ball
BALL_U = TOTAL_L - BALL_D / 2                 # ball centre along the pole
FLAG_U1 = BALL_U - BALL_D / 2 - FLAG_GAP      # pennant top edge along the pole
FLAG_U0 = FLAG_U1 - FLAG_H                    # pennant bottom edge
FLAG_TIP_V = POLE_D / 2 + FLAG_W              # pennant tip, out from the pole axis


def flag_to_print(u, v, z):
    """Flag-pole frame (u along the pole from the pin tip, v towards the pennant) -> print frame."""
    import math
    c, s_ = math.cos(math.radians(FLAG_ROT)), math.sin(math.radians(FLAG_ROT))
    return (FLAG_X + u * c - v * s_, FLAG_Y + u * s_ + v * c, z)


PROBES_INSIDE_GUIDE = [
    (0.0, CLIP_C + TOP_T / 2, GUIDE_L / 2),                        # top bridge
    (LEG_OUT0 + LEG_T / 2, -BAR_H / 2, GUIDE_L / 2),               # -X leg
    (LEG_OUT1 - LEG_T / 2, -BAR_H / 2, GUIDE_L / 2),               # +X leg
    (LOOP_X0 + LOOP_T / 2, (LOOP_TOP + LOOP_BOT) / 2, GUIDE_L / 2),  # loop outer wall
    (LOOP_IN1 + LOOP_T / 2, (LOOP_TOP + LOOP_BOT) / 2, GUIDE_L / 2),  # loop inner wall
    (0.0, -PEG_L / 2, PEG_Z),                                      # peg
]
PROBES_OUTSIDE_GUIDE = [
    (LOOP_CX, (LOOP_TOP + LOOP_BOT) / 2, GUIDE_L / 2),             # inside the loop
    (LOOP_CX, LOOP_BOT - LOOP_T / 2, GUIDE_L / 2),                 # in the bottom opening
    (LEG_OUT0 - LEG_GAP / 2, -BAR_H / 2, GUIDE_L / 2),             # in the leg gap
    (BAR_D / 4, -BAR_H / 2, GUIDE_L / 2),                          # where the bar goes
    (0.0, FOOT_Y - 1, GUIDE_L / 2),                                # under the bar, between the hooks
]
PROBES_INSIDE = {"": PROBES_INSIDE_GUIDE, "flag": [
    flag_to_print(PIN_L / 2, 0, AXIS_H),                           # pin
    flag_to_print(PIN_L + POLE_L / 2, 0, AXIS_H),                  # pole
    flag_to_print(BALL_U, 0, AXIS_H + BALL_D / 2 - 0.5),           # ball, above the pole
    flag_to_print((FLAG_U0 + FLAG_U1) / 2, FLAG_SIDE * FLAG_W / 2, FLAG_T / 2),  # pennant
]}
PROBES_OUTSIDE = {"": PROBES_OUTSIDE_GUIDE, "flag": [
    flag_to_print(PIN_L / 2, 0, AXIS_H + PIN_D / 2 + 0.3),         # just above the pin
    flag_to_print(PIN_L + POLE_L / 2, FLAG_SIDE * (POLE_D / 2 + 1), AXIS_H),  # beside the pole, below the pennant
    flag_to_print((FLAG_U0 + FLAG_U1) / 2, FLAG_SIDE * FLAG_W / 2, FLAG_T + 0.3),  # just above the pennant
    flag_to_print((FLAG_U0 + FLAG_U1) / 2, -FLAG_SIDE * FLAG_W / 2, FLAG_T / 2),   # the side without the pennant
]}
# ====================== PARAMETERS END ======================


# ===================== GEOMETRY START =====================
def bar2d(grow=0.0):
    """The printed bar section (chamfered rectangle), grown by `grow` all round."""
    c = BAR_CHAMFER
    bar = shapely.Polygon([
        (BAR_X0 + c, 0), (BAR_X1 - c, 0), (BAR_X1, -c), (BAR_X1, -BAR_H + c),
        (BAR_X1 - c, -BAR_H), (BAR_X0 + c, -BAR_H), (BAR_X0, -BAR_H + c), (BAR_X0, -c),
    ])
    return bar.buffer(grow, join_style="mitre") if grow else bar


def profile():
    """Installed cross-section (X across the bar, Y up), drawn in the print XY plane."""
    clip = cad.box2d(LEG_OUT0, FOOT_Y, LEG_OUT1, TOP_Y)
    bridge = cad.box2d(LOOP_X0, LOOP_TOP, LEG_OUT0 + LEG_T / 2, TOP_Y)
    loop = cad.box2d(LOOP_X0, LOOP_Y0, LOOP_IN1 + LOOP_T, TOP_Y)
    solid = shapely.union_all([clip, bridge, loop])
    cavity = bar2d(CLIP_C)
    mouth = cad.box2d(BAR_X0 + LIP, FOOT_Y - 1, BAR_X1 - LIP, -BAR_H + BAR_CHAMFER)
    # leg gap: open at the bottom, round top so the leg root has no notch
    leg_gap = cad.box2d(LEG_OUT0 - LEG_GAP, LOOP_Y0 - 1, LEG_OUT0, LOOP_TOP - LEG_GAP / 2).union(
        cad.circle2d(LEG_GAP, x=LEG_OUT0 - LEG_GAP / 2, y=LOOP_TOP - LEG_GAP / 2))
    inner = cad.box2d(LOOP_IN0, LOOP_BOT, LOOP_IN1, LOOP_TOP)
    inner = inner.buffer(-LOOP_R, join_style="mitre").buffer(LOOP_R, join_style="round")
    gap = shapely.Polygon([
        (LOOP_CX - GAP_W / 2, LOOP_BOT + 0.1), (LOOP_CX + GAP_W / 2, LOOP_BOT + 0.1),
        (LOOP_CX + GAP_W / 2, LOOP_Y0 + LOOP_T / 2), (LOOP_CX + GAP_MOUTH / 2, LOOP_Y0 - 0.01),
        (LOOP_CX - GAP_MOUTH / 2, LOOP_Y0 - 0.01), (LOOP_CX - GAP_W / 2, LOOP_Y0 + LOOP_T / 2),
    ])
    shape = solid.difference(shapely.union_all([cavity, mouth, leg_gap, inner, gap]))
    shape = shape.buffer(-EDGE_R, join_style="round").buffer(EDGE_R, join_style="round")
    return shape.simplify(0.01)


def peg():
    """Peg along -Y under the top bridge, lying on the bed with a flat."""
    n = cad.segments_for(PEG_D)
    start = CLIP_C + TOP_T / 2                     # starts inside the bridge
    length = start + PEG_L
    body = cad.cylinder(PEG_D, length - PEG_TIP, n=n)
    tip = cad.translate(cad.cylinder(PEG_D, PEG_TIP, n=n, d_top=PEG_D - 2 * PEG_TIP), z=length - PEG_TIP)
    p = cad.translate(cad.union(body, tip), z=-start)
    p = cad.rotate(p, x=90)                        # (x, y, z) -> (x, -z, y): runs down -Y
    p = cad.translate(p, z=PEG_Z)
    bed = cad.box(PEG_D * 4, length * 4, PEG_D * 4)  # keep Z >= 0
    return cad.intersection(p, bed)


def flag_pole():
    """Flag pole lying on the bed: built along +X (u) with its axis at AXIS_H, flat at z = 0."""
    n_pin = cad.segments_for(PIN_D)
    pin = cad.union(cad.cylinder(PIN_D - 2 * PIN_TIP, PIN_TIP, n=n_pin, d_top=PIN_D),
                    cad.translate(cad.cylinder(PIN_D, PIN_L - PIN_TIP + 0.5, n=n_pin), z=PIN_TIP))
    step = (POLE_D - PIN_D) / 2
    shoulder = cad.translate(cad.cylinder(PIN_D, step, d_top=POLE_D), z=PIN_L)   # 45° step onto the rim
    pole = cad.translate(cad.cylinder(POLE_D, BALL_U - PIN_L - step), z=PIN_L + step)
    rod = cad.rotate(cad.union(pin, shoulder, pole), y=90)                       # Z axis -> +X
    ball = cad.translate(m3.Manifold.sphere(BALL_D / 2, cad.segments_for(BALL_D)), x=BALL_U)
    rod = cad.translate(cad.union(rod, ball), z=AXIS_H)
    import math
    half = math.atan2(FLAG_H / 2, FLAG_TIP_V)                    # half-angle at the tip
    tip = FLAG_TIP_V + FLAG_R * (1 / math.sin(half) - 1)          # so the rounded tip still reaches FLAG_TIP_V
    tri = shapely.Polygon([(FLAG_U0, 0), (FLAG_U1, 0), ((FLAG_U0 + FLAG_U1) / 2, FLAG_SIDE * tip)])
    tri = tri.buffer(-FLAG_R, join_style="round").buffer(FLAG_R, join_style="round")
    pennant = cad.chamfered_extrude(tri, FLAG_T, bottom=FOOT_CHAMFER, top=TOP_CHAMFER)
    bed = cad.box(4 * TOTAL_L, 4 * TOTAL_L, 4 * BALL_D)                         # keep z >= 0: the flat
    part = cad.intersection(cad.union(rod, pennant), bed)
    return cad.translate(cad.rotate(part, z=FLAG_ROT), x=FLAG_X, y=FLAG_Y)


def build_part():
    body = cad.chamfered_extrude(profile(), GUIDE_L, bottom=FOOT_CHAMFER, top=TOP_CHAMFER)
    return {"": cad.union(body, peg()), "flag": flag_pole()}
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
