from pathlib import Path
import json
from PIL import Image, ImageDraw
folder = Path(__file__).resolve().parent
sections = json.loads((folder/'source-sections.json').read_text())
im = Image.new('RGB',(1600,1600),'white'); d=ImageDraw.Draw(im)
for i, section in enumerate(sections):
    ox=(i%2)*800+80; oy=(i//2)*400+340; scale=17
    d.text((ox,oy-320),f"Source {'XYZ'[section['axis']]} = {section['level']} mm; plane {''.join('XYZ'[a] for a in section['axes'])}",fill='black')
    for x in range(0,41,5):
        d.line([(ox+x*scale,oy),(ox+x*scale,oy-280)],fill='#dddddd')
        d.text((ox+x*scale,oy+6),str(x),fill='black')
    for y in range(0,17,2):
        d.line([(ox,oy-y*scale),(ox+700,oy-y*scale)],fill='#dddddd')
        d.text((ox-30,oy-y*scale),str(y),fill='black')
    for seg in section['segments']:
        d.line([(ox+x*scale,oy-y*scale) for x,y in seg],fill='#005b9a',width=3)
im.save(folder/'source-sections.png')
