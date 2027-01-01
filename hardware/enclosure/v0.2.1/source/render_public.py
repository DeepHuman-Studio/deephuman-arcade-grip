#!/usr/bin/env python3
"""Render only DeepHuman enclosure geometry (no phone reference meshes)."""
import argparse, subprocess, tempfile
from pathlib import Path
from PIL import Image,ImageDraw
from build_v2_base import PARTS
from build_v21 import MODELS
ROOT=Path(__file__).resolve().parents[1]
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--renderer',type=Path,required=True);a=ap.parse_args()
 with tempfile.TemporaryDirectory() as d:
  d=Path(d);images=[]
  for m in MODELS:
   lines=[]
   for p in PARTS:
    i=p['id']
    if i not in ('01','02','03','04','05','06','07','08','09','11'):continue
    if i=='01':f=ROOT/'stl'/'01_lower_chassis_v0.2.1.stl'
    elif i=='02':f=ROOT/'stl'/f'02_phone_cradle_{m}_v0.2.1.stl'
    else:f=ROOT/'v2-base'/(i+'_'+p['name']+'_v0.2.stl')
    lines.append(' '.join(map(str,[i,f,*p['color'],0,0,0])))
   man=d/'manifest.txt';man.write_text('\n'.join(lines)+'\n')
   ppm=d/'out.ppm'
   subprocess.run([str(a.renderer.resolve()),str(man),str(ppm),str(d/'out.tsv'),'780','520','.55','-1','.86'],check=True)
   im=Image.open(ppm).copy();images.append(im)
  board=Image.new('RGB',(1800,510),(247,249,249));dr=ImageDraw.Draw(board)
  dr.text((18,15),'DeepHuman Arcade Grip V2.1 | empty cradles, actual enclosure meshes',fill=(30,55,57),font_size=27)
  for i,(m,im) in enumerate(zip(MODELS,images)):
   resized=im.resize((590,393));board.paste(resized,(i*600+5,53))
   dr.text((i*600+20,460),{'17':'iPhone 17','17-pro':'iPhone 17 Pro','17-pro-max':'iPhone 17 Pro Max'}[m],fill=(30,55,57),font_size=22)
  (ROOT/'views').mkdir(exist_ok=True)
  board.save(ROOT/'views'/'V2.1_Cradle_Comparison.png')
if __name__=='__main__':main()
