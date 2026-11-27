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
import math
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
import printcheck  # noqa: E402
import printers  # noqa: E402
from safeio import safe_text  # noqa: E402

PROJECT_DIR = Path(__file__).resolve().parent
FITS = cad.load_fits(PROJECT_DIR)  # per-side clearances: fits.json if present, else defaults

# ===================== PARAMETERS START (edit only this block) =====================
NAME = "cocktail-parrot-egg"          # output file stem: a-z, 0-9 and dashes only
MATERIAL = "PLA"                 # from intake; sets density for the mass estimate
COLOR = "#f1e9d8"                # preview colour in the viewer: off-white, like a cockatiel egg
COLOUR_NAME = "off-white"        # filament colour in words; goes to the print hand-off

PRINTER = "generic"              # printer profile (scripts/printers.py): "generic" or "bambu-x2d"
PRINTER_BED = (180, 180, 180)    # Bambu A1 mini build volume (A5)
NOZZLE = 0.4                     # nozzle diameter; minimum wall = 2 x NOZZLE
LAYER = 0.2                      # layer height; flat feature heights are multiples of it
OVERHANG_LIMIT = 45              # degrees from vertical this printer manages without support
SUPPORTS_ALLOWED = True          # rev 2: the user adds supports under the round blunt end
EXPECTED_BODIES = 3              # D10: three separate eggs on the plate
ASSEMBLY = False                 # one colour, printed as three loose eggs

EGG_H = 25.0                     # D1 egg height, pole to tip (default, web 24.5 to 26)
EGG_W = 19.5                     # D2 egg maximum width (default, web 19 to 20)
SHIFT = 0.8                      # D3 widest point shift towards the blunt end (estimated)
CUT = 0.0                        # D4 rev 3: no flat, the egg is fully round (the support carries it)
GAP = 8.0                        # D5 gap between neighbouring eggs
N_EGGS = 3                       # D10 number of eggs on the plate
SUPPORT_ON = 1                   # D11 built-in support under each egg: 1 = on, 0 = off (rev 2 shape)
SUP_D = 14.0                     # D12 support pedestal diameter: wide base so the egg cannot tip off
SUP_BASE = 1.2                   # D13 pedestal floor under the cradle: 6 layers
SUP_GAP = 0.2                    # D14 air gap between cradle and egg: one layer, so it breaks away
NECK_D = 2.5                     # D15 breakaway neck joining the egg to the pedestal
EGG_L = EGG_H + CUT              # D6 un-cut ovoid length (derived)
PITCH = EGG_W + GAP              # D8 centre to centre (derived)
POLE_Z = (SUP_BASE + SUP_GAP) if SUPPORT_ON else 0.0   # D16 height of the egg's lowest point (derived)
STEPS = 160                      # profile points along the egg, spaced finer at the ends
SEGMENTS = 96                    # facets around the vertical axis

# probes: the middle of each egg is solid, the gap between eggs is empty
PROBES_INSIDE = [(i * PITCH, 0.0, POLE_Z + EGG_H / 2) for i in (-1, 0, 1)]
PROBES_OUTSIDE = [(PITCH / 2, 0.0, POLE_Z + EGG_H / 2), (-PITCH / 2, 0.0, POLE_Z + EGG_H / 2)]
# ====================== PARAMETERS END ======================


# ===================== GEOMETRY START =====================
def _egg_radius(x):
    """F1 Hugelschaffer egg curve: radius at x along the axis, x in [-EGG_L/2, EGG_L/2]."""
    num = EGG_L ** 2 - 4 * x ** 2
    den = EGG_L ** 2 + 8 * SHIFT * x + 4 * SHIFT ** 2
    return (EGG_W / 2) * math.sqrt(max(num, 0.0) / den)


def _egg_profile():
    """(radius, height above the pole) points of the egg, pole to tip, wide end down."""
    x0 = -EGG_L / 2 + CUT                                  # the pole (or the flat, if CUT > 0)
    # sine spacing puts more points near the pointed tip, where the curve turns fastest
    pts = []
    for i in range(STEPS + 1):
        x = x0 + (EGG_L / 2 - x0) * math.sin(math.pi * i / STEPS / 2)
        pts.append((_egg_radius(x), x - x0))
    pts[-1] = (0.0, EGG_H)                                  # the tip lies on the axis
    return pts


def _egg(z0):
    """F1 round egg with its lowest point at height z0, as a revolved profile."""
    outline = [(0.0, z0)] + [(r, z0 + h) for r, h in _egg_profile()]
    return cad.m3.Manifold.revolve(cad.cross_section(cad.Polygon(outline)), SEGMENTS)


def _rise_at(radius):
    """Height above the pole at which the egg's radius first reaches `radius`."""
    for r, h in _egg_profile():
        if r >= radius:
            return h
    return EGG_H


def _support():
    """F3 pedestal: a cylinder whose top is a cradle that follows the egg, SUP_GAP below it,
    plus a thin neck that joins the egg to the pedestal (snaps off, then sand)."""
    rim_z = POLE_Z - SUP_GAP + _rise_at(SUP_D / 2)         # cradle height at the pedestal edge
    body = cad.cylinder(SUP_D, rim_z)
    cradle = _egg(POLE_Z - SUP_GAP)                         # the egg, shifted down by the gap
    neck = cad.translate(cad.cylinder(NECK_D, POLE_Z + 0.6 - SUP_BASE / 2), z=SUP_BASE / 2)
    return cad.union(cad.difference(body, cradle), neck)


def _one_egg_with_support():
    egg = _egg(POLE_Z)
    return cad.union(egg, _support()) if SUPPORT_ON else egg


def build_part():
    """Return one cad.Solid: N_EGGS identical eggs in a row, centred on x = 0."""
    one = _one_egg_with_support()
    eggs = [cad.translate(one, x=(i - (N_EGGS - 1) / 2) * PITCH) for i in range(N_EGGS)]
    return cad.union(*eggs)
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
