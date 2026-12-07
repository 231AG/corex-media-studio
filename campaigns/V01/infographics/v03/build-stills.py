"""Compose the approved V01 v03 stills from local, editable illustration layers."""
from pathlib import Path
import argparse
import html
import json
import os
import shutil
import sys
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor

import numpy as np
from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[3]
ART = ROOT / 'art'
SOURCE = ROOT / 'editable'
PNG = ROOT / 'png'
PREP = ART / 'prepared'
TEAL = '#064843'
INK = '#123c37'
ORANGE = '#EF6C2F'
PAPER = '#FAF8F2'
FONT = 'Inter'
HEIGHTS = {'4x5':1350, '9x16':1920}
XLINK = 'xmlns:xlink="http://www.w3.org/1999/xlink"'
DEFS = '''<defs>
 <linearGradient id="paper" x2=".86" y2="1" gradientUnits="objectBoundingBox"><stop stop-color="#FFFEFB"/><stop offset="1" stop-color="#F4F0E7"/></linearGradient>
 <linearGradient id="pagefold"><stop stop-color="#FDFCF5"/><stop offset=".9" stop-color="#F7F3E1"/><stop offset="1" stop-color="#E4DDC7"/></linearGradient>
 <linearGradient id="swash"><stop stop-color="#FFB55F"/><stop offset="1" stop-color="#F29142"/></linearGradient>
 </defs>'''.replace('x2=".86" y2="1"','x2="86%" y2="100%"')
def fmt(x):
    return f'{x:.2f}'.rstrip('0').rstrip('.')
def group(id, data):
    return f'<g id="{id}">{data}</g>'
def image(path,x,y,w,h,extra=''):
    rel=os.path.relpath(path,SOURCE)
    return f'<image x="{fmt(x)}" y="{fmt(y)}" width="{fmt(w)}" height="{fmt(h)}" xlink:href="{html.escape(rel)}" {extra}/>'
def txt(t,x,y,size,weight=700,fill=INK,anchor='start',spacing=None):
    # Tight tracking at display sizes. Supporting text retains normal spacing.
    track=spacing if spacing is not None else (-.037*size if size>=74 else -.025*size)
    return f'<text x="{x}" y="{y}" font-family="{FONT},sans-serif" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" letter-spacing="{fmt(track)}">{html.escape(t)}</text>'
def line(x,y,w):
    return f'<path d="M{x} {y} q {w*.48} -13 {w} -1 q {-w*.46} -3 {-w} 7 z" fill="{ORANGE}"/>'
def box(x,y,w,h,fill,r=0,extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" {extra}/>'
def centered_image(path,cx,bottom,max_w,max_h):
    iw,ih=Image.open(path).size
    scale=min(max_w/iw,max_h/ih)
    w,h=iw*scale,ih*scale
    return image(path,cx-w/2,bottom-h,w,h), (cx-w/2,bottom-h,w,h)
def desk(h):
    # Overscan the set in both formats; anchor the table at two-thirds height.
    sz=max(h,1080)
    return image(ART/'set/desk.png',(1080-sz)/2,0,sz,sz)+image(ART/'set/leaf-edge.png',0,0,1080,h,'preserveAspectRatio="none"')
def grounded_shadow(asset, rect):
    """Trace the object's lower silhouette in the perspective of the desk."""
    px,py,pw,ph=rect
    mask=np.asarray(Image.open(asset).convert('RGBA').getchannel('A'))
    ih,iw=mask.shape
    edge=[]
    for col in range(1,iw-1,max(1,iw//160)):
        covered=np.flatnonzero(mask[:,col]>100)
        if len(covered) and covered[-1]>.73*ih:
            edge.append((px+pw*col/iw,py+ph*covered[-1]/ih))
    if len(edge)<2:return ''
    def shape(dx,dy,blur,opacity):
        outline=[(x-1,y-8) for x,y in edge]+[(x+dx,y+dy) for x,y in reversed(edge)]
        points=' '.join(f'{x:.1f},{y:.1f}' for x,y in outline)
        return f'<polygon points="{points}" fill="#442E17" opacity="{opacity}" filter="url(#{blur})"/>'
    return shape(39,25,'cast',.24)+shape(6,9,'contact',.39)
def logo_layer():
    logo=Image.open(REPO/'brand/Corex-Digital-Solutions-owner-original.jpg')
    logo.crop((91,273,723,487)).save(PREP/'logo.png')
def prepare_book(name):
    im=Image.open(ART/'books'/f'{name}.png').convert('RGBA')
    bbox=im.getchannel('A').point(lambda a:255 if a>9 else 0).getbbox()
    if not bbox: raise ValueError(f'Empty art: {name}')
    im.crop(bbox).save(PREP/f'{name}.png')
def project_screen():
    base=Image.open(ART/'set/laptop.png')
    w,h=base.size
    screen=Image.open(ART/'product/laptop-screen.png').convert('RGB')
    # The source's aspect ratio is preserved inside the screen plane.
    config=json.loads((ART/'set/screen-quad.json').read_text())
    quad=np.array(config['screen_corners_top_left_clockwise'],dtype=float)
    sw,sh=screen.size
    plane_ratio=np.linalg.norm(quad[0]-quad[1])/np.linalg.norm(quad[1]-quad[2])
    pw,ph=max(sw,round(sh*plane_ratio)),max(sh,round(sw/plane_ratio))
    plane=Image.new('RGB',(pw,ph),'#F4F8F6')
    plane.paste(screen,((pw-sw)//2,(ph-sh)//2))
    pts=np.array([(0,0),(pw,0),(pw,ph),(0,ph)],dtype=float)
    rows=[]; values=[]
    for (x,y),(u,v) in zip(quad,pts):
        rows.extend([[x,y,1,0,0,0,-u*x,-u*y],[0,0,0,x,y,1,-v*x,-v*y]])
        values.extend([u,v])
    coeff=np.linalg.solve(rows,values)
    plane.convert('RGBA').transform((w,h),Image.Transform.PERSPECTIVE,coeff,Image.Resampling.BICUBIC).save(PREP/'screen-projection.png')
    return w,h,quad
def book_frame(kind,h):
    tall=h==1920; x=100 if tall else 76
    is_problem=kind=='03-parent'
    artname='registers' if is_problem else ('stack' if tall else 'upright')
    pos=1546 if tall else 1110
    if is_problem: pos=1370 if tall else 994
    img,bb=centered_image(PREP/f'{artname}.png',540,pos,955 if tall else 939,
                          (662 if tall else 490) if is_problem else (715 if tall else 611))
    layers=group('lighting-and-desk',desk(h))+group('contact-shadow',grounded_shadow(PREP/f'{artname}.png',bb))+group('register-illustrations',img)
    top=(372 if tall else 192)
    if is_problem:
        top=(389 if tall else 211)
        title=txt('How is my child',x,top,88 if tall else 85)+txt('doing this term?',x,top+95,88 if tall else 85)
        layers+=group('question',title+line(x+5,top+124,166))
        supp=txt('Fees, attendance and grades',540,pos+77,45,560,INK,'middle')+txt('in separate books?',540,pos+132,45,560,INK,'middle')
        layers+=group('supporting-copy',supp)
    else:
        title=txt('Three',x,top,109)+txt('record books.',x,top+112,109)
        if kind=='02-one-school':
            yy=top+148
            accent=f'<path d="M{x-2} {yy+7} Q{x+216} {yy-6} {x+460} {yy+3} L{x+449} {yy+101} Q{x+214} {yy+94} {x-6} {yy+99}Z" fill="url(#swash)"/>'
            title+=accent+txt('One school.',x+13,yy+72,74,770,INK)
        else: title+=line(x+6,top+153,211)
        layers+=group('headline-and-highlight',title)
    return layers
def demo_frame(kind,h,device):
    tall=h==1920; x=101 if tall else 76
    y=375 if tall else 201
    hybrid=kind=='04-paper-to-screen'
    first,second=('Three records.', 'One system.') if hybrid else ('Explore the Corex', 'High School demo.')
    size=(87 if hybrid else 83) if tall else (90 if hybrid else 83)
    title=txt(first,x,y,size)+txt(second,x,y+93,size)+line(x+4,y+122,171)
    dw,dh,quad=device
    width=1000 if tall else 992
    scaled=width/dw
    boxh=dh*scaled
    left=(1080-width)/2
    bottom=1435 if tall else 1075
    top=bottom-boxh
    layers=group('desk',desk(h))+group('headline',title)+group('contact-shadow',grounded_shadow(ART/'set/laptop.png',(left,top,width,boxh)))
    layers+=group('laptop',image(ART/'set/laptop.png',left,top,width,boxh))
    layers+=group('verified-demo-screen',image(PREP/'screen-projection.png',left,top,width,boxh))
    if hybrid:
        # Paper enters along the same plane as the real register. A single torn
        # edge exposes the native interface; no graphic is overlaid on its fields.
        transform=lambda p:(left+p[0]*scaled,top+p[1]*scaled)
        tl,tr,br,bl=[transform(p) for p in quad]
        split_top=tl[0]+(tr[0]-tl[0])*.55
        split_btm=bl[0]+(br[0]-bl[0])*.44
        px=split_top+21; py=tl[1]+10
        shape=f'M{split_top} {tl[1]-17} L{tr[0]+11} {tr[1]-17} L{br[0]+12} {br[1]+12} L{split_btm} {bl[1]+12}Z'
        page=f'<defs><clipPath id="paperClip"><path d="{shape}"/></clipPath></defs><path d="{shape}" fill="url(#pagefold)" stroke="#D3CBB9" stroke-width="2"/>'
        ruling=''.join(f'<path d="M{split_btm} {py+j} h 610" stroke="#BBC9BB" stroke-width="2"/>' for j in range(82,600,40))
        content=txt('Attendance',round(px+9),round(py+58),42,690,TEAL)+txt('Present',round(px+10),round(py+129),36,540,INK)
        page+=f'<g clip-path="url(#paperClip)">{ruling}{content}</g><path d="M{split_top} {tl[1]-17}L{split_btm} {bl[1]+12}" stroke="{ORANGE}" stroke-width="5"/>'
        layers+=group('illustrated-page-aligns-to-digital-register',page)
    tagy=(1540 if tall else 1180)
    layers+=group('source-label',txt('Paper register → High School demo' if hybrid else 'High School demo · Admin view',540,tagy,37,580,TEAL,'middle'))
    return layers
def cta(h,status):
    tall=h==1920
    # The logo's clear white field matches its original JPEG paper.
    background=box(0,0,1080,h,'#FFFFFF')
    background+=f'<path d="M0 {h-35} Q640 {h-5} 1080 {h-230} V{h}H0Z" fill="#E0ECE4"/><path d="M355 {h} Q860 {h-77} 1080 {h-170} V{h}Z" fill="{ORANGE}"/><path d="M310 {h} Q775 {h-87} 1080 {h-105} V{h}Z" fill="{TEAL}"/>'
    top=380 if tall else 203
    heading=txt('Want to try',540,top,98,750,INK,'middle')+txt('the demo?',540,top+101,98,750,INK,'middle')+line(429,top+137,225)
    logo_y=640 if tall else 424
    logo=image(PREP/'logo.png',315,logo_y,450,152.37)
    button_y=887 if tall else 655
    button=box(198,button_y,684,114,'url(#swash)',56)+txt('Try the live demo',505,button_y+73,52,720,INK,'middle')+f'<path d="M776 {button_y+57}h48m-17 -17 17 17-17 17" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
    domain_y=button_y+220
    primary=button+txt('demo-school.corexlr.com',540,domain_y,66,745,TEAL,'middle') 
    divider=box(450,domain_y+57,180,2,'#B9CFC7')
    secondary_y=domain_y+153
    line2='Reply SCHOOL on WhatsApp.' if status else 'Message SCHOOL on WhatsApp.'
    contact=txt(line2,540,secondary_y,47,620,INK,'middle')+txt('+231 770 021 026',540,secondary_y+65,49,650,TEAL,'middle')
    return group('white-ground-and-corner',background)+group('question',heading)+group('original-logo',logo)+group('primary-demo',primary)+group('secondary-whatsapp',divider+contact)
def write(name,h,body):
    doc=f'<svg xmlns="http://www.w3.org/2000/svg" {XLINK} width="1080" height="{h}" viewBox="0 0 1080 {h}"><title>{name}</title>{DEFS}<defs><filter id="cast" x="-25%" y="-150%" width="165%" height="450%"><feGaussianBlur stdDeviation="11"/></filter><filter id="contact" x="-15%" y="-80%" width="145%" height="350%"><feGaussianBlur stdDeviation="3.5"/></filter></defs>{body}</svg>'
    (SOURCE/f'{name}.svg').write_text(doc)
def rasterize(files):
    # Point the existing system renderer at the project's licensed local typeface.
    with tempfile.TemporaryDirectory() as td:
        config=Path(td)/'fonts.conf'
        config.write_text(f'<?xml version="1.0"?><!DOCTYPE fontconfig SYSTEM "urn:fontconfig:fonts.dtd"><fontconfig><include>/etc/fonts/fonts.conf</include><dir>{REPO}/brand/fonts</dir><cachedir>{td}/cache</cachedir></fontconfig>')
        env={**os.environ,'FONTCONFIG_FILE':str(config),'XDG_CACHE_HOME':td,'INKSCAPE_PROFILE_DIR':td}
        def render(p):
            subprocess.run(['inkscape',str(p),f'--export-filename={PNG}/{p.stem}.png'],env=env,check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
        with ThreadPoolExecutor(max_workers=2) as pool: list(pool.map(render,files))
def main():
    parser=argparse.ArgumentParser(); parser.add_argument('section',choices=('books','demo','cta','features','all'),default='all',nargs='?')
    section=parser.parse_args().section
    for p in [SOURCE,PNG,PREP]:p.mkdir(parents=True,exist_ok=True)
    if section in ['books','all']:
        for n in ['upright','stack','registers']:prepare_book(n)
    if section in ['demo','all']:device=project_screen()
    if section in ['cta','all']:logo_layer()
    files=[]
    for ratio,h in HEIGHTS.items():
        frames={}
        if section in ['books','all']:
            for k in ['01-books','02-one-school','03-parent']:frames[k]=book_frame(k,h)
        if section in ['demo','all']:
            for k in ['04-paper-to-screen','05-laptop']:frames[k]=demo_frame(k,h,device)
        if section in ['cta','all']:
            frames['09-action']=cta(h,False)
            if ratio=='9x16':frames['09-action-status']=cta(h,True)
        for k,data in frames.items():
            name=f'{k}_{ratio}';write(name,h,data);files.append(SOURCE/f'{name}.svg')
    rasterize(files)
    if section in ('features','all'):
        product=ART/'product'
        subprocess.run([sys.executable,str(product/'build-features.py')],check=True)
        for index,feature in enumerate(['fees','attendance','grades'],start=6):
            for ratio in HEIGHTS:
                for destination,extension in [(SOURCE,'svg'),(PNG,'png')]:
                    shutil.copy2(product/f'{feature}-{ratio}.{extension}',destination/f'{index:02}-{feature}_{ratio}.{extension}')
if __name__=='__main__':main()
