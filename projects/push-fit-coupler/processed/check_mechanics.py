"""Revision 4 joint checks (no export bypass): seated fit, unscrew sweep, stop, M6 hardware and fitting-hex clearance.

Also writes processed/assembly/ (mount + attachment in the screwed-in position) for the viewer.
"""
import os
import json
import runpy
from pathlib import Path
import numpy as np

folder = Path(__file__).resolve().parent
root = folder.parents[2]
os.environ['PRINT3D_SKILL_DIR'] = str(root / '.claude/skills/3d-print-design')
b = runpy.run_path(str(folder / 'build.py'), run_name='joint_inspection')
b['FITS'].update(json.loads((root / '.claude/skills/3d-design-pipeline/materials' / f"{b['MATERIAL']}.json")
                            .read_text())['clearance_per_side'])
apply_, J = b['_apply'], b['J_TO_SRC']
mount = b['mount_part']()
att = b['attachment_part']()
seated = apply_(att, b['att_to_src']())
in_j = apply_(seated, np.linalg.inv(J))
P = b['JOINT_P']


def overlap_after(deg):
    """Move the attachment along the thread helix: +deg unscrews (right-hand thread)."""
    moved = in_j.rotate((0, 0, float(deg))).translate((0, 0, float(deg) / 360 * P))
    return (apply_(moved, J) ^ mount).volume()


result = {'material': b['MATERIAL'], 'fits': {k: b['FITS'][k] for k in ('snug', 'sliding')}}
result['seated_overlap_mm3'] = (seated ^ mount).volume()
sweep = [dict(deg=float(d), overlap_mm3=overlap_after(d)) for d in np.arange(0, 360 * 4.5 + 1, 10)]
result['unscrew_sweep_max_overlap_mm3'] = max(s['overlap_mm3'] for s in sweep)
result['unscrew_turns_checked'] = 4.5
result['face_into_mount_10deg_overlap_mm3'] = overlap_after(-10)  # along the helix: the face blocks it


def first_contact(direction):
    """Turn on the seated face (no axial motion) until a thread flank bears; degrees of free turn."""
    for deg in range(1, 121):
        moved = in_j.rotate((0, 0, float(direction * deg)))
        if (apply_(moved, J) ^ mount).volume() > 1e-3:
            return deg - 1
    return 120


# Tightening is the negative direction (see overlap_after); this is the overshoot past the design angle.
result['free_turn_past_design_angle_tighten_deg'] = first_contact(-1)
result['free_turn_loosen_deg'] = first_contact(+1)
# Nominal M6x1 hardware envelope must stay clear of the attachment (as rev 2).
nominal = b['thread_cutter'](allowance=0) ^ b['block'](-b['BODY_W'], b['BODY_W'], 0, b['BODY_D'],
                                                     b['BODY_H'] - b['HARDWARE_LENGTH'], b['BODY_H'])
result['m6_nominal_overlap_mm3'] = (att ^ nominal).volume()
# Brass fitting envelope: a cylinder over the hex corners (HEX_AC_MAX), from the body top up FITTING_H.
# It turns with the attachment, so check it seated and along the whole unscrew sweep.
fitting = b['m3'].Manifold.cylinder(b['FITTING_H'], b['HEX_AC_MAX'] / 2, b['HEX_AC_MAX'] / 2, 96).translate(
    (0, b["FIT_Y"], b["BODY_H"]))
fit_j = apply_(apply_(fitting, b['att_to_src']()), np.linalg.inv(J))
def fitting_overlap(deg):
    moved = fit_j.rotate((0, 0, float(deg))).translate((0, 0, float(deg) / 360 * P))
    return (apply_(moved, J) ^ mount).volume()
result['fitting_envelope_seated_overlap_mm3'] = fitting_overlap(0)
result['fitting_envelope_sweep_max_overlap_mm3'] = max(fitting_overlap(d) for d in np.arange(0, 360 * 4.5 + 1, 10))
result['fitting_axis_to_mount_face_mm'] = b['SOCKET_FACE'] - b['FIT_Y']
mesh_ok = {n: bool(b['cad'].to_trimesh(s).is_watertight) for n, s in (('mount', mount), ('attachment', att))}
result['watertight'] = mesh_ok
tiny = 1e-6
result['passed'] = bool(all(mesh_ok.values()) and abs(result['seated_overlap_mm3']) < tiny
                        and result['unscrew_sweep_max_overlap_mm3'] < tiny
                        and result['face_into_mount_10deg_overlap_mm3'] > 0.1
                        and result['free_turn_past_design_angle_tighten_deg'] <= 20
                        and result['m6_nominal_overlap_mm3'] < tiny
                        and result['fitting_envelope_seated_overlap_mm3'] < tiny
                        and result['fitting_envelope_sweep_max_overlap_mm3'] < tiny)
result['note'] = ('Both threads come from one helix in the joint frame; the male helix is pre-shifted by '
                  'THREAD_PRESHIFT toward the load flank. free_turn_past_design_angle_tighten_deg is how far the '
                  'part can still turn on its seated face before a flank bears (nominal CAD; FDM swell reduces it). '
                  'Nominal CAD clearance only: print accuracy and tightening torque are not modelled.')
(folder / 'mechanical-check.json').write_text(json.dumps(dict(result, unscrew_sweep=sweep), indent=2))
print(json.dumps(result, indent=2))

# Assembly preview for the viewer only (never released). Exploded: the attachment is pulled
# EXPLODE_MM straight out along the screw axis, so the two parts read as separate pieces.
EXPLODE_MM = 15.0
assembly = folder / 'assembly'
assembly.mkdir(exist_ok=True)
for old in assembly.glob('*'):
    old.unlink()
pulled = apply_(in_j.translate((0, 0, EXPLODE_MM)), J)
for name, solid, color in (('PREVIEW-how-it-fits-mount', mount, '#53b972'),
                           ('PREVIEW-how-it-fits-attachment-pulled-out-15mm', pulled, '#f1a532')):
    b['cad'].to_trimesh(solid).export(assembly / f'{name}.stl')
    (assembly / f'{name}.json').write_text(json.dumps(dict(name=name, preview_color=color, material=b['MATERIAL'],
                                                            preview_only=True)))
(assembly / 'manifest.json').unlink(missing_ok=True)
assert result['passed'], 'Mechanical check failed'
