"""Render inspected source mesh, using system Python's Pillow."""
from pathlib import Path
import json
import numpy as np
from PIL import Image, ImageDraw
root=Path(__file__).resolve().parents[1]
data=json.loads((root/'processed/source-projections.json').read_text())
v=np.array(data['vertices']); faces=data['faces']; extents=data['extents']
canvas=Image.new('RGB',(1500,650),'white'); d=ImageDraw.Draw(canvas)
for idx,(ax,title) in enumerate([((0,1),'TOP: X/Y'),((0,2),'FRONT: X/Z'),((1,2),'SIDE: Y/Z')]):
    pts=v[:,ax]; scale=420/max(extents)
    xy=pts*scale; xy[:,1]*=-1; xy += [idx*500+40,560]
    for f in faces:
        p=[tuple(xy[i]) for i in f]; d.line(p+[p[0]], fill='#6c8796',width=1)
    d.text((idx*500+30,30),title,fill='black')
    d.text((idx*500+30,55),f'Envelope {extents[ax[0]]:.3f} x {extents[ax[1]]:.3f} mm',fill='black')
canvas.save(root/'processed/source-views.png')
