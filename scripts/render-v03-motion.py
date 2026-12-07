"""Render the approved V01 v03 artwork on its measured 30 fps narration clock."""
import argparse
from functools import lru_cache
import hashlib
import json
import math
import os
from pathlib import Path
import subprocess
import tempfile
import xml.etree.ElementTree as ET

from PIL import Image, ImageDraw

REPO = Path(__file__).resolve().parents[1]
ART = REPO / "campaigns/V01/infographics/v03"
OUT = REPO / "campaigns/V01/revisions/v03/motion"
CACHE = REPO / ".cache/v03-motion"
STEMS = ["01-books", "02-one-school", "03-parent", "04-paper-to-screen", "05-laptop",
         "06-fees", "07-attendance", "08-grades", "09-action", "09-action-status"]
TIMING = json.loads((ART / "audio-guide/timing-v01.json").read_text())
CUES = [s["from_frame"] for s in TIMING["visual_cues"]]
FPS = 30
END = round(FPS * TIMING["picture_duration_s"])
XLINK = "{http://www.w3.org/1999/xlink}href"
SVG = "{http://www.w3.org/2000/svg}"
RESAMPLE = Image.Resampling.BICUBIC

def step(f, start, length):
    u = min(1.0, max(0.0, (f - start) / length))
    return u * u * (3 - 2 * u)

def read_png(path):
    with Image.open(path) as image:
        return image.convert("RGBA")

class Picture:
    def __init__(self, ratio, width):
        self.ratio = ratio
        self.scale = width / 1080
        self.h = 1350 if ratio == "4x5" else 1920
        self.size = (width, round(self.h * self.scale))
        self.tall = ratio == "9x16"

    @lru_cache(maxsize=20)
    def still(self, i):
        im = read_png(ART / "png" / f"{STEMS[i]}_{self.ratio}.png")
        return im.convert("RGB").resize(self.size, Image.Resampling.LANCZOS)

    @lru_cache(maxsize=64)
    def layer(self, i, ids):
        """Rasterize the actual SVG groups once, keeping typography and art isolated."""
        src = ART / "editable" / f"{STEMS[i]}_{self.ratio}.svg"
        original = src.read_bytes()
        tree = ET.fromstring(original)
        digest = hashlib.sha256(original + str((ids,self.size)).encode())
        for node in list(tree):
            if node.tag == SVG + "g" and node.get("id") not in ids.split(","):
                tree.remove(node)
        for el in tree.iter(SVG + "image"):
            href = el.get(XLINK)
            if not href.startswith("data:"):
                path = (src.parent / href).resolve()
                digest.update(path.read_bytes())
                el.set(XLINK, path.as_uri())
        target = CACHE / f"{digest.hexdigest()}.png"
        if not target.exists():
            with tempfile.TemporaryDirectory(dir=CACHE) as tmp:
                tmp = Path(tmp)
                (tmp/"source.svg").write_bytes(ET.tostring(tree))
                (tmp/"fonts.conf").write_text(f'<fontconfig><include>/etc/fonts/fonts.conf</include><dir>{REPO}/brand/fonts</dir><cachedir>{tmp}/cache</cachedir></fontconfig>')
                env = {**os.environ, "FONTCONFIG_FILE":str(tmp/"fonts.conf"), "XDG_CACHE_HOME":str(tmp), "INKSCAPE_PROFILE_DIR":str(tmp)}
                subprocess.run(["inkscape",str(tmp/"source.svg"),f"--export-width={self.size[0]}",f"--export-filename={tmp}/layer.png"],env=env,check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
                (tmp/"layer.png").replace(target)
        im = read_png(target)
        box = im.getchannel("A").getbbox()
        if not box: raise ValueError(f"Empty layer {src.name} {ids}")
        return im.crop(box), box[:2]

    def put(self, canvas, i, ids, dx=0, dy=0, scale_x=1, scale_y=1, opacity=1,
            reveal=1, anchor_y=0.5):
        if opacity <= 0 or reveal <= 0: return
        im,(x,y) = self.layer(i,ids)
        if scale_x!=1 or scale_y!=1:
            w,h=im.size
            nw,nh=max(1,round(w*scale_x)),max(1,round(h*scale_y))
            im=im.resize((nw,nh),RESAMPLE)
            x+=(w-nw)/2; y+=(h-nh)*anchor_y
        if reveal<1:
            im=im.crop((0,0,max(1,round(im.width*reveal)),im.height))
        mask=im.getchannel("A")
        if opacity<1:mask=mask.point(lambda a:round(a*opacity))
        canvas.paste(im,(round(x+dx*self.scale),round(y+dy*self.scale)),mask)

    def base(self,i,ids):
        im,xy=self.layer(i,ids)
        result=Image.new("RGB",self.size,"#faf9f3")
        result.paste(im,xy,im)
        return result

    def camera(self,image,amount):
        # Move towards the luminous inner screen, keeping the desktop horizon out of the proof.
        w,h=self.size
        cx,cy=w*.51,h*(.58 if self.tall else .56)
        factor=1+1.08*amount
        return image.resize(self.size,RESAMPLE,(cx-cx/factor,cy-cy/factor,
            cx+(w-cx)/factor,cy+(h-cy)/factor))

    def opening(self,f):
        if f>=24:return self.still(0)
        base=self.base(0,"lighting-and-desk")
        self.put(base,0,"headline-and-highlight")
        airborne=1-min(1,f/9)**2
        squash=math.sin(math.pi*min(1,max(0,(f-9)/10)))
        self.put(base,0,"contact-shadow",opacity=1-.53*airborne)
        self.put(base,0,"register-illustrations",dy=-56*airborne,
                 scale_x=1+.012*squash,scale_y=1-.018*squash,anchor_y=1)
        return base

    def question(self,f,start,end):
        if start+18<=f<end-10:return self.still(2)
        p=step(f,start,15); exit=step(f,end-10,10)
        im=self.base(2,"lighting-and-desk")
        self.put(im,2,"contact-shadow",opacity=.3+.7*p)
        self.put(im,2,"register-illustrations",dx=25*(1-p),dy=15*(1-p)-4*exit,
                 scale_x=.975+.025*p+.025*exit,scale_y=.975+.025*p+.025*exit)
        self.put(im,2,"question",dy=6*(1-p))
        self.put(im,2,"supporting-copy",opacity=step(f,start+3,12))
        return im

    def bridge(self,f,start,end):
        # An actual ruled source layer tracks the fanned page onto the laptop plane.
        entry=step(f,start,10)
        clear=step(f,start+12,max(1,end-start-12))
        sheet,xy=self.layer(3,"illustrated-page-aligns-to-digital-register")
        im=self.base(3,"desk")
        self.put(im,3,"headline")
        self.put(im,3,"contact-shadow,laptop,verified-demo-screen",opacity=.42+.58*entry)
        # Erase the paper along its own slanted registration edge, revealing intact UI pixels.
        if clear<1:
            w,h=sheet.size
            mask=sheet.getchannel('A').copy()
            if clear>0:
                lead=-.18+1.37*clear
                ImageDraw.Draw(mask).polygon([(0,0),(w*(lead+.14),0),(w*lead,h),(0,h)],fill=0)
            x,y=xy
            im.paste(sheet,(round(x-110*self.scale*(1-entry)),round(y+50*self.scale*(1-entry))),mask)
        self.put(im,3,"source-label",opacity=entry*(1-clear))
        return im

    def product(self,i,f,start):
        # The real detail and its editorial caption arrive on the same paper plane.
        if f>=start+15:return self.still(i)
        p=step(f,start,14)
        im=self.base(i,"background,category,headline")
        self.put(im,i,"paper-layers,proof-caption,authentic-demo-detail",dx=(34 if i>5 else 0)*(1-p),dy=18*(1-p),
                 scale_x=.986+.014*p,scale_y=.986+.014*p,opacity=.6+.4*p)
        self.put(im,i,"source-credit",opacity=.75+.25*p)
        return im

    def frame(self,f,status=False):
        opening,swash,parent,paper,laptop,fees,attendance,grades,action,settled=CUES
        if f<swash:return self.opening(f)
        if f<parent:
            if f>=swash+11:return self.still(1)
            before=self.still(0).copy(); after=self.still(1)
            # Restrict the write-on to the orange ink and wording that actually change.
            left=round((80 if self.tall else 57)*self.scale)
            right=round(left+502*self.scale*step(f,swash-1,11))
            if right>left:before.paste(after.crop((left,0,right,self.size[1])),(left,0))
            return before
        if f<paper:return self.question(f,parent,paper)
        if f<laptop:return self.bridge(f,paper,laptop)
        if f<fees:
            if f<laptop+8:
                im=self.base(4,"desk,contact-shadow,laptop,verified-demo-screen")
                self.put(im,4,"headline",reveal=.42+.58*step(f,laptop,7))
                self.put(im,4,"source-label",opacity=step(f,laptop-1,7))
                return im
            if f>=fees-22:
                im=self.base(4,"desk,contact-shadow,laptop,verified-demo-screen")
                self.put(im,4,"headline,source-label",opacity=1-step(f,fees-22,6))
                return self.camera(im,step(f,fees-16,16))
            return self.still(4)
        if f<attendance:return self.product(5,f,fees)
        if f<grades:return self.product(6,f,attendance)
        if f<action:return self.product(7,f,grades)
        i=9 if status else 8
        if f>=settled:return self.still(i)
        im=self.base(i,"white-ground-and-corner,question,original-logo")
        p=step(f,action,settled-action)
        self.put(im,i,"primary-demo",dy=(1-p)*13,opacity=.4+.6*p)
        self.put(im,i,"secondary-whatsapp",opacity=step(f,action+3,settled-action-3))
        return im

def encode_segment(picture, start, stop, status, path, quality):
    width,height=picture.size
    args=["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{width}x{height}",
          "-framerate",str(FPS),"-i","pipe:0","-an","-c:v","libx264","-threads","2",
          "-pix_fmt","yuv420p","-preset","veryfast","-crf",str(quality),"-colorspace","bt709",
          "-color_trc","bt709","-color_primaries","bt709","-vf","scale=out_color_matrix=bt709,setsar=1",
          "-movflags","+faststart",str(path)]
    proc=subprocess.Popen(args,stdin=subprocess.PIPE)
    prev=None; data=None
    try:
        for frame in range(start,stop):
            im=picture.frame(frame,status)
            if im is not prev:data=im.tobytes()
            proc.stdin.write(data);prev=im
        proc.stdin.close()
        if proc.wait():raise RuntimeError("Picture encode failed")
    finally:
        if proc.poll() is None:proc.kill();proc.wait()

def render(ratio,width):
    picture=Picture(ratio,width)
    proof=width!=1080
    prefix="proof-" if proof else "picture-"
    with tempfile.TemporaryDirectory(dir=OUT) as td:
        work=Path(td)
        head=work/"head.mp4"
        encode_segment(picture,0,CUES[-2],False,head,21 if proof else 16)
        for status in ([False,True] if ratio=="9x16" else [False]):
            key="status" if status else ratio
            encode_segment(picture,CUES[-2],END,status,work/"tail.mp4",21 if proof else 16)
            index=work/"clips.txt";index.write_text("file 'head.mp4'\nfile 'tail.mp4'\n")
            output=work/"picture.mp4"
            subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",str(index),
                "-map","0:v","-c","copy","-movflags","+faststart",str(output)],check=True)
            output.replace(OUT/f"{prefix}{key}.mp4")
            print(f"Rendered {prefix}{key}.mp4",flush=True)
    picture.still.cache_clear();picture.layer.cache_clear()

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--width",type=int,choices=[360,1080],default=1080)
    parser.add_argument("ratios",nargs="*",default=["4x5","9x16"])
    args=parser.parse_args()
    if any(r not in ("4x5","9x16") for r in args.ratios):parser.error("Expected 4x5 or 9x16")
    OUT.mkdir(parents=True,exist_ok=True);CACHE.mkdir(parents=True,exist_ok=True)
    for ratio in args.ratios:render(ratio,args.width)
