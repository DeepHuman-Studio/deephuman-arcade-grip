#!/usr/bin/env python3
"""Visual comparison of y=0 analytic sections; no third-party mesh."""
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from check_clearance import old_lower
from build_v22 import lower
ROOT=Path(__file__).resolve().parents[1]
def main():
    im=Image.new('RGB',(1400,680),'#f4f7f7')
    d=ImageDraw.Draw(im)
    d.text((40,24),'V2.2 | finger-loop repair',font_size=32,fill='#173c40')
    d.text((40,70),'Centre-plane section (y = 0 mm). Camera opening to the right of the dashed line.',font_size=19,fill='#48656a')
    scale=5.0
    xs=np.arange(52,151,.2);zs=np.arange(137,58,-.2)
    for i,(name,field) in enumerate([('V2.1 | severed front root',old_lower),('V2.2 | restored front root',lower)]):
        ox=42+i*700;oy=158
        d.rounded_rectangle((ox-14,115,ox+626,600),radius=15,fill='#ffffff',outline='#cad7d8',width=2)
        d.text((ox,126),name,fill='#a44b22' if i==0 else '#1c6d70',font_size=23)
        mask=field(xs[None,:],0,zs[:,None])<0
        pix=np.empty((*mask.shape,3),dtype=np.uint8);pix[:]=[255,255,255];pix[mask]=[46,90,93]
        img=Image.fromarray(pix).resize((int(len(xs)*.2*scale),int(len(zs)*.2*scale)),Image.Resampling.NEAREST)
        im.paste(img,(ox+32,oy))
        def xy(x,z):return (ox+32+(x-52)*scale,oy+(137-z)*scale)
        x1,y1=xy(124.5,137);_,y2=xy(124.5,60)
        for y in range(int(y1),int(y2),14):d.line((x1,y,x1,y+7),fill='#e17b3a',width=3)
        p=xy(129,97) if i==0 else xy(116,103)
        q=(ox+470,p[1])
        d.line((p,q),fill='#e17b3a' if i==0 else '#1c6d70',width=3)
        d.ellipse((p[0]-5,p[1]-5,p[0]+5,p[1]+5),fill='#e17b3a' if i==0 else '#1c6d70')
        d.text((ox+475,p[1]-10),'Open gap' if i==0 else 'Solid strut',fill='#a44b22' if i==0 else '#1c6d70',font_size=17)
        d.text((ox+5,565),'Nominal window starts at X = 124.5 mm',fill='#48656a',font_size=16)
    d.text((40,625),'Analytic geometry comparison only; not a structural strength test. Units: mm.',fill='#48656a',font_size=18)
    (ROOT/'views').mkdir(exist_ok=True)
    im.save(ROOT/'views'/'V2.2_Loop_Section.png')
if __name__=='__main__':main()
