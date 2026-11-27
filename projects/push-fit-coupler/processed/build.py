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
import printcheck  # noqa: E402
import printers  # noqa: E402
from safeio import safe_text  # noqa: E402

PROJECT_DIR = Path(__file__).resolve().parent
FITS = cad.load_fits(PROJECT_DIR)  # per-side clearances: fits.json if present, else defaults

# ===================== PARAMETERS START =====================
NAME = "push-fit-coupler"
MATERIAL = "PLA"
COLOR = {"mount": "#53b972", "attachment": "#f1a532"}
COLOUR_NAME = {"mount": "green", "attachment": "gold"}
PRINTER = "generic"
PRINTER_BED = (180, 180, 180)
NOZZLE = 0.4
LAYER = 0.2
OVERHANG_LIMIT = 45
SUPPORTS_ALLOWED = True
EXPECTED_BODIES = 1
ASSEMBLY = False
THREAD_D = 6.0  # D4 confirmed M6
HARDWARE_LENGTH = 5.0  # D5 user supplied
THREAD_PITCH = 1.0  # D8 user confirmed M6x1
BODY_W = 16.0  # D9 Threaded body width
BODY_D = 12.4  # D10 Body depth; its back face is the stop face (= D12)
FIT_Y = 5.8  # D53 M6 fitting / filament axis Y from the body front (rev 2 position)
HEX_AC_MAX = 12.0  # D54 Largest fitting hex across corners that clears the mount face (catalogue PC4-M6: 10 AF = 11.55 AC)
HEX_MARGIN = 0.6  # D55 Gap between that hex and the mount face plane
FITTING_H = 16.0  # fitting height above the body top (catalogue 20.3 total minus 4.5 thread), for the clearance check only
BODY_H = 12.0  # D11 Threaded body height / filament path length
SOCKET_FACE = 12.4  # D12 Stop face Y: body back face seats on the mount's socket face
AXIS_Z = 3.8  # D16 Joint axis Z above print bed (attachment); stub sits on a flat
PASSAGE_D = 2.6  # D32 Filament guide bore diameter
ENTRY_D = 5.0  # D33 Filament entry mouth diameter
ENTRY_DEPTH = 1.2  # D34 Filament entry funnel depth
THREAD_DEPTH = 5.4  # D35 Threaded socket total depth
THREAD_ENTRY = 0.4  # D36 Thread starting chamfer depth
FOOT = 0.2  # D37 Small bed-edge relief
SOCKET_D = 12.0  # D38 Original socket mouth diameter (filled)
SOCKET_DEEP_R = 7.0  # D40 Original slot outer radius (fill covers it)
SOCKET_DEPTH = 5.0  # D42 Original slot depth (fill covers it)
JOINT_D = 10.0  # D43 Joint thread major diameter, M10
JOINT_P = 1.5  # D44 Joint thread pitch, ISO coarse
HOLE_DEPTH = 7.0  # D46 Threaded hole depth in the mount, from the socket face
STUB_L = 6.0  # D47 Male stub length beyond the stop face
HOLE_CHAMFER = 0.8  # D48 Threaded hole mouth chamfer
STUB_CHAMFER = 0.8  # D49 Stub tip chamfer
THREAD_PRESHIFT = 0.17  # D56 Male helix shifted out of the hole (about 41 deg of phase) so the load flank is nearly closed when the face seats
FILL_DEPTH = 6.0  # D52 Socket fill depth in the mount, from the socket face
FILL_INSET = 0.05  # fill outline inset from the block walls (avoids coplanar slivers); far below print resolution
# Source mount geometry (input/pushfit_coupler.3mf, read as data via source-projections.json).
SOURCE_FILE = "source-projections.json"
SOURCE_AXIS = (7.6, 31.1813183, 7.6)  # socket centre on the face, source frame (rev 2 measurement)
SEAT_ANGLE = 35.0  # deg: attachment print X at +145 deg, print Z (filament) at +55 deg in source X/Z (rev 2)
MOUNT_X = 14.0  # print layout: mount placed beside the attachment on the bed
# Numerical resolution / exact ISO geometry ratios; not mating dimensions.
THREAD_SEGMENTS = 96
THREAD_STEPS_PER_PITCH = 32
ISO_MINOR_FACTOR = 1.0825317547305482
ISO_ROOT_HALF = 0.0625
ISO_FLANK_END = 0.375
EPSILON = 0.02
PROBES_INSIDE = {"attachment": [(7.0, 5.8, 5.0), (0.0, 11.0, 4.0), (0.0, 16.0, 3.8)],
                 "mount": [(MOUNT_X + 7.6, 22.0, 7.6), (MOUNT_X + 7.6, 28.0, 1.0), (MOUNT_X + 1.0, 28.0, 7.6)]}
PROBES_OUTSIDE = {"attachment": [(0.0, 5.8, 3.0), (0.0, 5.8, 9.0), (0.0, 19.0, 3.8), (6.0, 15.0, 3.8)],
                  "mount": [(MOUNT_X + 7.6, 28.0, 7.6), (MOUNT_X + 7.6, 30.9, 7.6)]}
# ===================== PARAMETERS END =====================

# ===================== GEOMETRY START =====================
import json
import math
import numpy as np
import manifold3d as m3


def block(x0, x1, y0, y1, z0, z1):
    return m3.Manifold.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))


def helix(rmin, rmax, pitch, z0, z1):
    """Solid of revolution with a right-hand 60-degree ISO profile about +z, z0..z1.

    The phase depends on absolute z, so two helices built in the same frame mesh:
    radius is rmax where z/pitch - theta/2pi is an integer and rmin half a pitch away."""
    levels = np.linspace(z0, z1, int(math.ceil((z1 - z0) / pitch * THREAD_STEPS_PER_PITCH)) + 1)
    theta = np.linspace(0, 2 * math.pi, THREAD_SEGMENTS, endpoint=False)
    zz, aa = np.meshgrid(levels, theta, indexing="ij")
    phase = np.abs((zz / pitch - aa / (2 * math.pi) + 0.5) % 1 - 0.5)
    frac = np.clip((ISO_FLANK_END - phase) / (ISO_FLANK_END - ISO_ROOT_HALF), 0, 1)
    rr = rmin + (rmax - rmin) * frac
    v = np.c_[(rr * np.cos(aa)).ravel(), (rr * np.sin(aa)).ravel(), zz.ravel()].tolist()
    f = []
    n = THREAD_SEGMENTS
    for j in range(len(levels) - 1):
        for i in range(n):
            k = (i + 1) % n
            a = j * n + i
            b = j * n + k
            c = (j + 1) * n + k
            d = (j + 1) * n + i
            f.extend([[a, b, c], [a, c, d]])
    lower = len(v)
    v.append([0, 0, z0])
    upper = len(v)
    v.append([0, 0, z1])
    top = (len(levels) - 1) * n
    for i in range(n):
        k = (i + 1) % n
        f.extend([[lower, k, i], [upper, top + i, top + k]])
    solid = m3.Manifold(m3.Mesh64(np.asarray(v, dtype=np.float64), np.asarray(f, dtype=np.uint64)))
    if solid.status() != m3.Error.NoError:
        raise ValueError("thread mesh failed")
    return solid


def thread_cutter(allowance=None, length=None):
    """M6x1 seat cavity for the metal fitting, opening at the body top."""
    allowance = FITS["snug"] if allowance is None else allowance
    length = THREAD_DEPTH + EPSILON if length is None else length
    rmin = (THREAD_D - ISO_MINOR_FACTOR * THREAD_PITCH) / 2 + allowance
    rmax = THREAD_D / 2 + allowance
    return helix(rmin, rmax, THREAD_PITCH, 0, length).translate((0, FIT_Y, BODY_H - THREAD_DEPTH))


# Frames. J: joint frame, origin on the socket face at the axis, +z out of the mount.
def _mat(rot, t):
    m = np.eye(4)
    m[:3, :3] = rot
    m[:3, 3] = t
    return m


J_TO_SRC = _mat([[1, 0, 0], [0, 0, 1], [0, -1, 0]], SOURCE_AXIS)


def att_to_src():
    """Attachment print frame -> source frame in the seated position (rev 2 transform)."""
    c = math.cos(math.radians(SEAT_ANGLE))
    s = math.sin(math.radians(SEAT_ANGLE))
    return _mat([[-c, 0, s], [0, -1, 0], [s, 0, c]],
                [SOURCE_AXIS[0] - s * AXIS_Z, SOURCE_AXIS[1] + SOCKET_FACE, SOURCE_AXIS[2] - c * AXIS_Z])


def _apply(solid, m):
    return solid.transform(tuple(tuple(float(x) for x in row) for row in m[:3]))


def joint_radii(sign):
    """sign=+1: female cavity radii; -1: male thread radii. Each side gets the sliding fit."""
    c = sign * FITS["sliding"]
    return (JOINT_D - ISO_MINOR_FACTOR * JOINT_P) / 2 + c, JOINT_D / 2 + c


def find_source():
    for folder in (PROJECT_DIR, PROJECT_DIR.parent):
        path = folder / SOURCE_FILE
        if path.is_file():
            return path
    raise FileNotFoundError(f"{SOURCE_FILE} not found next to build.py")


def source_mount():
    data = json.loads(find_source().read_text(encoding="utf-8"))
    return m3.Manifold(m3.Mesh64(np.asarray(data["vertices"], dtype=np.float64),
                                 np.asarray(data["faces"], dtype=np.uint64)))


def mount_part(source=None):
    """Original mount, socket filled with the block outline, M10 hole cut. Source frame."""
    src = source_mount() if source is None else source
    in_j = _apply(src, np.linalg.inv(J_TO_SRC))
    # Solid block outline behind the socket, kept FILL_INSET inside the block walls so the
    # fill never shares a face with them (coplanar faces leave slivers).
    outline = in_j.slice(-HOLE_DEPTH - EPSILON * 10).offset(-FILL_INSET, m3.JoinType.Miter)
    fill = m3.Manifold.extrude(outline, FILL_DEPTH).translate((0, 0, -FILL_DEPTH))
    rmin, rmax = joint_radii(+1)
    hole = helix(rmin, rmax, JOINT_P, -HOLE_DEPTH, EPSILON)
    mouth = m3.Manifold.cylinder(HOLE_CHAMFER + EPSILON, rmax, rmax + HOLE_CHAMFER + EPSILON,
                                 THREAD_SEGMENTS).translate((0, 0, -HOLE_CHAMFER))
    return src + _apply(fill, J_TO_SRC) - _apply(hole + mouth, J_TO_SRC)


def male_stub():
    """M10 stub in the attachment frame, built from the joint-frame helix."""
    rmin, rmax = joint_radii(-1)
    # The thread clearance lets a centred stub turn about 55 deg on the seated face before a flank
    # bears. Shifting the male helix out of the hole pre-closes the load flank: about 14 deg of free
    # turn left in CAD, close to zero once FDM swell (about 0.1 mm per side) is added.
    stub = helix(rmin, rmax, JOINT_P, -STUB_L - JOINT_P, STUB_CHAMFER + JOINT_P).translate((0, 0, THREAD_PRESHIFT))
    tip = (m3.Manifold.cylinder(STUB_CHAMFER, rmax - STUB_CHAMFER, rmax, THREAD_SEGMENTS)
           + m3.Manifold.cylinder(STUB_L, rmax, rmax, THREAD_SEGMENTS).translate((0, 0, STUB_CHAMFER)))
    stub = stub ^ tip.translate((0, 0, -STUB_L))
    j_to_att = np.linalg.inv(att_to_src()) @ J_TO_SRC
    return _apply(stub, j_to_att)


def attachment_part():
    body = cad.chamfered_extrude(cad.translate2d(cad.rect(BODY_W, BODY_D), y=BODY_D / 2), BODY_H,
                                 bottom=FOOT, top=FOOT)
    stub = male_stub()
    above_bed = block(-BODY_W, BODY_W, -1, SOCKET_FACE + STUB_L + 1, 0, BODY_H + 1)
    solid = body + (stub ^ above_bed)
    bore = cad.hole(PASSAGE_D, BODY_H, BODY_H, foot=FOOT).translate((0, FIT_Y, 0))
    entry = m3.Manifold.cylinder(ENTRY_DEPTH, ENTRY_D / 2, PASSAGE_D / 2, THREAD_SEGMENTS).translate((0, FIT_Y, 0))
    lead = m3.Manifold.cylinder(THREAD_ENTRY + EPSILON, THREAD_D / 2 + FITS["snug"] + EPSILON,
                                THREAD_D / 2 + FITS["snug"] + THREAD_ENTRY + 2 * EPSILON,
                                THREAD_SEGMENTS).translate((0, FIT_Y, BODY_H - THREAD_ENTRY))
    transition_r = (THREAD_D - ISO_MINOR_FACTOR * THREAD_PITCH) / 2 + FITS["snug"] + EPSILON
    transition_h = transition_r - PASSAGE_D / 2
    transition = m3.Manifold.cylinder(transition_h + EPSILON, PASSAGE_D / 2, transition_r + EPSILON,
                                      THREAD_SEGMENTS).translate((0, FIT_Y, BODY_H - THREAD_DEPTH - transition_h))
    return solid - bore - entry - thread_cutter() - lead - transition


def build_part():
    if abs(SOCKET_FACE - BODY_D) > 1e-9:
        raise ValueError("the body back face is the stop face: SOCKET_FACE must equal BODY_D")
    if SOCKET_FACE - FIT_Y < HEX_AC_MAX / 2 + HEX_MARGIN - 1e-9:
        raise ValueError("stop face too close to the fitting: the hex would cross the mount face")
    return {"attachment": attachment_part(),
            "mount": mount_part().translate((MOUNT_X, 0, 0))}
# ===================== GEOMETRY END =====================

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
