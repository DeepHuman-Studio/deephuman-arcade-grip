#!/usr/bin/env python3
"""Compose labelled illustrations from render_stl.cpp's actual mesh renders.
Requires Pillow. Fonts fallback to a system sans serif.
"""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"views"
records=json.loads((ROOT/"stl"/"mesh_validation.json").read_text())
parts=sorted(records.values(),key=lambda x:x["id"])
FONT="/System/Library/Fonts/Supplemental/Arial.ttf"
BOLD="/System/Library/Fonts/Supplemental/Arial Bold.ttf"
def font(size,bold=False):
    for path in ([BOLD,"DejaVuSans-Bold.ttf"] if bold else [FONT,"DejaVuSans.ttf"]):
        try:return ImageFont.truetype(path,size)
        except OSError:pass
    return ImageFont.load_default(size=size)
INK="#162d31"; SOFT="#486269"; ACCENT="#ea731e"; LINE="#d1dcdd"; BG="#f5f8f8"
def text(d,xy,s,size,bold=False,fill=INK,anchor=None):
    d.text(xy,s,font=font(size,bold),fill=fill,anchor=anchor)
def circle(d,x,y,lab,r=23):
    d.ellipse((x-r-3,y-r-3,x+r+3,y+r+3),fill="#f7faf9")
    d.ellipse((x-r,y-r,x+r,y+r),fill=INK)
    text(d,(x,y+1),lab,22,True,"white","mm")
def header(d,w,title,sub):
    d.rectangle((0,0,w,168),fill="#162d31")
    text(d,(60,33),"DEEPHUMAN STUDIO  /  ARCADE GRIP",25,True,"#f4a16d")
    text(d,(60,72),title,53,True,"white")
    text(d,(w-54,110),sub,24,False,"#c4d6d5","ra")
def explode():
    W,H=2410,1840
    im=Image.new("RGB",(W,H),BG);d=ImageDraw.Draw(im);header(d,W,"V2  •  Exploded assembly","v0.2.0 design alpha  |  millimetres")
    src=Image.open(OUT/"exploded.ppm").convert("RGB")
    rw,rh=1700,round(src.height*1700/src.width);x0,y0=15,195
    im.paste(src.resize((rw,rh),Image.Resampling.LANCZOS),(x0,y0))
    d=ImageDraw.Draw(im)
    for line in (OUT/"exploded.tsv").read_text().splitlines():
        ident,x,y,count=line.split("\t");xx=x0+float(x)*rw/src.width;yy=y0+float(y)*rh/src.height
        if ident=="09":
            d.line((xx,yy,xx-36,yy-40),fill=INK,width=4)
            circle(d,xx-48,yy-53,ident)
        else: circle(d,xx,yy,ident)
    # Right-hand legend; labels exactly match independent files.
    x=1755
    text(d,(x,205),"11 separate STL meshes",30,True)
    items={
        "01":("Lower chassis","Top-open electronics space; finger opening."),
        "02":("Phone cradle","Flat well, camera opening, locating keys."),
        "03":("Grip core","Angled handle with internal study cavity."),
        "04":("Left grip inlay","Removable cover; moulded-groove study."),
        "05":("Right grip inlay","Matching dry-fit exterior panel."),
        "06":("Orange nose cap","Open-backed arcade bumper; two keys."),
        "07":("Arcade input cap","Fixed cosmetic paddle; no moving input."),
        "08":("USB-C dock insert","Removable dummy housing; no electronics."),
        "09":("Connector envelope","Blunt dummy; not a USB-C plug."),
        "10":("Phone fit gauge","Nominal body + assumed camera bump."),
        "11":("PCB space gauge","Abstract envelope; no traces/components."),
    }
    for i,p in enumerate(parts):
        y=271+i*130
        d.line((x,y-11,W-55,y-11),fill=LINE,width=2)
        d.rounded_rectangle((x,y+11,x+42,y+51),radius=6,fill=tuple(p["color_rgb"]),outline="#9aafb0")
        text(d,(x+21,y+30),p["id"],18,True,"white","mm")
        title,body=items[p["id"]]
        text(d,(x+59,y+4),title,29,True)
        # wrap against legend width using measured font
        words=body.split();lines=[];current=""
        for word in words:
            test=(current+" "+word).strip()
            if d.textlength(test,font=font(22))>W-x-95 and current:lines.append(current);current=word
            else:current=test
        if current:lines.append(current)
        for k,t in enumerate(lines):text(d,(x+59,y+44+k*27),t,22,False,SOFT)
    d.line((55,H-95,W-55,H-95),fill=LINE,width=2)
    text(d,(55,H-72),"Actual STL mesh geometry  •  Separation illustrated; not a validated assembly sequence.",23,False,SOFT)
    text(d,(W-55,H-72),"DRY-FIT STUDY — NO REAL PHONE",23,True,INK,"ra")
    im.save(OUT/"DeepHuman_Arcade_Grip_v2_Exploded.png",optimize=True)
def assembled():
    W,H=2200,1570
    im=Image.new("RGB",(W,H),BG);d=ImageDraw.Draw(im);header(d,W,"V2  •  Assembled form","Actual mesh preview, not production hardware")
    src=Image.open(OUT/"assembled_low.ppm").convert("RGB");rw=2100;rh=1350
    im.paste(src.resize((rw,rh),Image.Resampling.LANCZOS),(50,169))
    d=ImageDraw.Draw(im)
    d.rounded_rectangle((1510,1225,2100,1432),radius=17,fill="#f7faf9",outline=LINE,width=2)
    text(d,(1535,1248),"218 × 96 mm",38,True)
    text(d,(1535,1305),"Body length × width, nominal",26,False,SOFT)
    text(d,(1535,1358),"Dummy phone shown",27,True)
    d.line((55,H-60,W-55,H-60),fill=LINE,width=2)
    text(d,(55,H-44),"Separate cradle, grip inlays, bumper, fixed arcade input cap and dummy connector.  Colours illustrative.",22,False,SOFT)
    im.save(OUT/"DeepHuman_Arcade_Grip_v2_Assembled.png",optimize=True)
if __name__=="__main__":explode();assembled()
