"""Read source 3MF as data; report mesh dimensions and render inspection views."""
from pathlib import Path
import zipfile
import xml.etree.ElementTree as ET
import json
import numpy as np
import trimesh

root = Path(__file__).resolve().parents[1]
ns = {'c': 'http://schemas.microsoft.com/3dmanufacturing/core/2015/02'}
with zipfile.ZipFile(root / 'input/pushfit_coupler.3mf') as z:
    r = ET.fromstring(z.read('3D/Objects/object_41.model'))
    vertices = np.array([[float(v.get(k)) for k in ('x','y','z')] for v in r.findall('.//c:vertex', ns)])
    faces = np.array([[int(f.get(k)) for k in ('v1','v2','v3')] for f in r.findall('.//c:triangle', ns)])
    (root/'processed/source-thumbnail.png').write_bytes(z.read('Metadata/plate_1.png'))
# Original build rotates (x,y,z) to (x,z,-y); normalize to lower corner.
v = vertices[:, [0,2,1]].copy()
v[:,2] *= -1
v -= v.min(axis=0)
m = trimesh.Trimesh(v, faces, process=True)
report = dict(units='mm', source='input/pushfit_coupler.3mf',
              datum='source print orientation, minimum XYZ corner',
              extents=m.extents.tolist(), watertight=bool(m.is_watertight),
              vertices=len(m.vertices), triangles=len(m.faces),
              levels={a: sorted(set(np.round(v[:,i],3).tolist())) for i,a in enumerate('xyz')})
(root/'processed/source-inspection.json').write_text(json.dumps(report,indent=2))
(root/'processed/source-projections.json').write_text(json.dumps(dict(vertices=v.tolist(),faces=faces.tolist(),extents=m.extents.tolist())))
print(json.dumps({k: val for k,val in report.items() if k!='levels'},indent=2))
print('Z levels:', report['levels']['z'])
