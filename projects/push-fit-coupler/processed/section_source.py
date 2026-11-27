"""Dimensioned cross sections of the supplied mesh only, not new geometry."""
import json
from pathlib import Path
import numpy as np
import trimesh

folder = Path(__file__).resolve().parent
data = json.loads((folder / 'source-projections.json').read_text())
mesh = trimesh.Trimesh(data['vertices'], data['faces'])
sections = []
for axis, level in [(1,21.19),(1,25),(1,27),(1,29.5),(1,30.5),(2,10),(0,7.6),(0,11)]:
    normal = np.eye(3)[axis]
    segments = trimesh.intersections.mesh_plane(mesh, normal, normal * level)
    axes = [i for i in range(3) if i != axis]
    seg2 = segments[:,:,axes]
    sections.append(dict(axis=axis,level=level,axes=axes,segments=seg2.tolist()))
(folder/'source-sections.json').write_text(json.dumps(sections))
print('Source sections saved')
