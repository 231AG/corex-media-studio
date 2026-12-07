"""Build the original Corex tabletop and laptop plates locally.

Run with python build-set.py (Pillow, numpy, scipy, Inkscape). Edit the set
lighting and device geometry here. laptop.svg retains each vector object.
"""
from __future__ import annotations
import json
import math
from pathlib import Path
import subprocess
from xml.sax.saxutils import escape

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import gaussian_filter, gaussian_filter1d

OUT = Path(__file__).resolve().parent
SIDE = 1920
HORIZON = 1280
SCREEN = [[285, 91], [1515, 91], [1510, 870], [290, 870]]


def environment():
    rng = np.random.default_rng(124)
    h, w = SIDE, SIDE
    y, x = np.mgrid[:h, :w].astype('f')
    xx = x / w
    yy = y / h
    # Late morning window light from the upper left. Leave the central
    # wall clear so the labels and the illustrated objects can carry meaning.
    wall_base = np.array([249, 246, 238], dtype='f')
    side_light = 4 * np.exp(-((xx - .45) / .48) ** 2 - ((yy - .11) / .8) ** 2)
    corner = 6 * (xx-.47) ** 2 + 4 * ((yy-.22) / .9) ** 2
    wall = wall_base + (side_light - corner)[:, :, None]
    noise = rng.normal(0, .34, (h,w)).astype('f')
    wall += noise[:, :, None]
    shadows = Image.new('L', (w,h)); draw=ImageDraw.Draw(shadows)
    # Leaf silhouettes act as light modulation on the plaster, not a pattern.
    for center in ((1940,-25), (1980,170), (1900,310), (-235,815)):
        for _ in range(15):
            cx,cy = np.array(center) + rng.normal(0,[92,105])
            length,width = rng.uniform(50,140), rng.uniform(11,30)
            ang = rng.normal(-.65,.36)
            a=np.array([math.cos(ang),math.sin(ang)]); b=np.array([-a[1],a[0]])
            pts=[np.array([cx,cy])+t*a*length+math.sin(math.pi*(t+1)/2)*width*k*b
                 for k,ts in [(1,np.linspace(-1,1,16)),(-1,np.linspace(1,-1,16))] for t in ts]
            draw.polygon([tuple(v) for v in pts], fill=int(rng.integers(24,58)))
    sh = np.asarray(shadows.filter(ImageFilter.GaussianBlur(19)),dtype='f') / 255
    wall -= sh[:,:,None] * np.array([73,59,78],dtype='f')
    # Render flat-sawn, light ash planks receding toward the wall. Long
    # annual rings, latewood pores and small board-to-board tone changes.
    band = h-HORIZON
    gy,gx = np.mgrid[:band,:w].astype('f')
    grain_noise=gaussian_filter(rng.normal(size=(band,w)).astype('f'),(1.4,28))
    pores=gaussian_filter(rng.normal(size=(band,w)).astype('f'),(.32,2.6))
    timber=np.zeros((band,w,3),dtype='f')
    edges=[0,81,201,390,band]
    for i,(start,stop) in enumerate(zip(edges,edges[1:])):
        sy=gy[start:stop]-start; sx=gx[start:stop]
        height=stop-start
        slow=np.interp(np.linspace(0,1,w),np.linspace(0,1,28),rng.uniform(-1,1,28))
        signal=gaussian_filter1d(slow,22)[None,:]
        axis=(i*.35+sx/w)*1.75
        flow=sy + 6*np.sin(axis*3+.75) + 9*np.sin(axis*1.7 + sy/height*.5) + 2.6*signal + sy*.006*np.sin(sx/125)
        period=5.6+i*.75
        angle=flow/period * (2*math.pi)
        # Individual lines are irregular. A few faint cathedral arcs
        # create long concave grain rather than perfectly straight bands.
        line=(.5+.5*np.sin(angle+2.25*np.sin(flow/31)))**7
        center=(i%3-.3)*810
        radial=np.sqrt(((sx-center)*.033)**2+(sy-height*1.35)**2)
        ripple=(.5+.5*np.sin(radial/(2.2+.2*i)+.6*signal))**10
        grain= -2.8*line - 2.4*ripple + 12*grain_noise[start:stop] + 1.3*pores[start:stop]
        grain+=2.1*np.sin(flow/18)+.8*np.sin(sx/243+sy/38)
        grain+=rng.uniform(-1.4,1.4)+rng.normal(0,.35,sy.shape)
        plank=np.array([223,196,162],dtype='f') + (5 - 4 * i)
        v=plank+grain[:,:,None]*np.array([.72,1.02,1.29],dtype='f')
        v += (7*np.exp(-((sx/w-.46)/.52)**2) - 3*np.abs(sx/w-.4))[:,:,None]
        if i>0:
            v-=np.exp(-sy[:,:,None]/.83)*[20,24,27]
            v+=np.exp(-((sy[:,:,None]-2.4)/1.15)**2)*[6,6,6]
        timber[start:stop]=v
    # Optical softness at the distant horizon and fine material detail near camera.
    far=gaussian_filter(timber,(4,4,0))
    mix=np.exp(-gy/99)[:,:,None]
    timber=timber*(1-mix)+far*mix
    wall[HORIZON:]=timber
    base=Image.fromarray(np.uint8(np.clip(wall,0,255)))
    across=base.filter(ImageFilter.GaussianBlur(7))
    mask=np.uint8(255*np.exp(-((y-HORIZON)/11)**2))
    base=Image.composite(across,base,Image.fromarray(mask))
    base.save(OUT/'desk.png',optimize=True)


def foliage():
    """A separate defocused edge accent; all central wall pixels are clear."""
    rng=np.random.default_rng(205)
    layers=[]
    for start,end,reach,blur,colors in [
        ((1960,-65),(1732,193),123,14,((84,103,57),(150,163,99))),
        ((-78,1944),(159,1764),136,13,((64,84,50),(125,145,77))),
        ((-46,1952),(94,1793),89,8,((48,69,47),(105,126,66)))]:
        layer=Image.new('RGBA',(SIDE,SIDE));draw=ImageDraw.Draw(layer)
        start,end=np.array(start,dtype='f'),np.array(end,dtype='f')
        direction=(end-start)/np.linalg.norm(end-start)
        norm=np.array([-direction[1],direction[0]])
        draw.line((tuple(start),tuple(end)),fill=(85,99,68,180),width=6)
        for j,t in enumerate(np.linspace(.08,1,9)):
            p=start+(end-start)*t
            flip=1 if j%2 else -1
            heading=direction*.62+norm*.79*flip
            if j==8:heading=direction*.95+norm*.15
            a=heading/np.linalg.norm(heading)
            b=np.array([-a[1],a[0]])
            length=reach*(.65+.27*math.sin(t*math.pi))*rng.uniform(.85,1.13)
            radius=length*.245
            endp=p+length*a
            twist=rng.uniform(-.15,.15)
            def point(u,k):
                mid=p+length*u*a+b*(length*twist*u*u)
                return tuple(mid+b*radius*k*(math.sin(u*math.pi)**.68)*(1-.33*u))
            for k,c in ((1,colors[0]),(-1,colors[1])):
                v=rng.uniform(-9,8)
                col=tuple(min(255,max(0,round(z+v))) for z in c)+(237,)
                pts=[point(u,k) for u in np.linspace(0,1,30)]+[point(u,0) for u in np.linspace(1,0,28)]
                draw.polygon(pts,fill=col)
            draw.line([point(u,0) for u in np.linspace(.015,.97,18)],fill=(*colors[0],198),width=2)
        layers.append(layer.filter(ImageFilter.GaussianBlur(blur)))
    final=Image.new('RGBA',(SIDE,SIDE))
    for im in layers:final.alpha_composite(im)
    final.save(OUT/'leaf-edge.png',optimize=True)


def define_grad(name, opts, stops):
    values=''.join(f'<stop offset="{at}%" stop-color="{col}"/>' for at,col in stops)
    return f'<linearGradient id="{name}" {opts}>{values}</linearGradient>'


def device():
    vertical='x1="0%" y1="0%" x2="0%" y2="100%"'
    horizontal='x1="0%" y1="0%" x2="100%" y2="0%"'
    diag='x1="0%" y1="0%" x2="100%" y2="100%"'
    gradients=[
        ('outer',diag,[(0,'#dde4e2'),(5,'#a9b6b7'),(28,'#7b8688'),(51,'#a3afb0'),(77,'#505b5e'),(100,'#28363b')]),
        ('shell',vertical,[(0,'#3d484c'),(2,'#253034'),(17,'#13191b'),(88,'#101617'),(99,'#343e40'),(100,'#202a2c')]),
        ('glass',diag,[(0,'#36474a'),(50,'#29383b'),(100,'#182729')]),
        ('deck',diag,[(0,'#98a4a6'),(8,'#b6c2c3'),(37,'#d7dfdf'),(63,'#bcc6c6'),(84,'#a2abad'),(100,'#899597')]),
        ('front',vertical,[(0,'#f0f4f2'),(9,'#c6cbcb'),(24,'#a7b0b2'),(73,'#7c878a'),(100,'#596267')]),
        ('hinge',vertical,[(0,'#1b2326'),(24,'#0e1315'),(63,'#333c3e'),(89,'#626a6b'),(100,'#333b3d')]),
        ('well',vertical,[(0,'#6f7a7b'),(17,'#889394'),(82,'#a3aeae'),(100,'#c9d3d3')]),
        ('key',vertical,[(0,'#435054'),(15,'#353e41'),(71,'#242d2f'),(100,'#151d1f')]),
        ('track',diag,[(0,'#c6cfcf'),(43,'#d1d8d8'),(100,'#b8c2c2')])
    ]
    out=['<svg xmlns="http://www.w3.org/2000/svg" width="1800" height="1200" viewBox="0 0 1800 1200"><defs>']
    out.extend(define_grad(*g) for g in gradients)
    out.append('<filter id="shadow" x="-20%" y="-95%" width="140%" height="290%"><feGaussianBlur stdDeviation="15"/></filter></defs>')
    out.append('<g id="contact-shadow"><ellipse cx="900" cy="1146" rx="699" ry="18" fill="#271b10" opacity=".25" filter="url(#shadow)"/></g>')
    # The tiny taper of the screen is physical perspective, deliberately
    # specified four points so the compositor can insert native UI exactly.
    out.append('''<g id="display-body">
    <path d="M273 52 Q243 52 243 80 L249 875 Q249 906 276 916 L1524 916 Q1550 907 1551 875 L1557 80 Q1557 52 1527 52 Z" fill="url(#outer)" stroke="#566065" stroke-width="2"/>
    <path d="M275 57 Q249 57 249 83 L255 875 Q256 902 280 910 L1520 910 Q1545 903 1545 875 L1551 83 Q1551 57 1526 57 Z" fill="url(#shell)"/>
    <path d="M286 60 L1516 60" stroke="#b5c2c3" opacity=".3" stroke-width="1.7"/>
    <path d="M281 87 L1519 87 L1514 874 L286 874 Z" fill="#080e10"/>
    </g>
    <g id="screen-aperture"><path d="M285 91 L1515 91 L1510 870 L290 870 Z" fill="url(#glass)"/></g>
    <g id="camera"><circle cx="900" cy="73" r="5.6" fill="#101719"/><circle cx="900" cy="73" r="3.2" fill="#283638"/><circle cx="899.5" cy="72.5" r="1.65" fill="#48616c"/><circle cx="919" cy="73" r="1.65" fill="#3f4a49"/></g>
    <g id="chassis"><path d="M251 908 Q254 904 269 904 H1531 Q1545 904 1549 909 L1731 1109 L1728 1121 Q1721 1140 1687 1147 Q1680 1149 1663 1149 H137 Q115 1149 107 1146 Q76 1139 72 1120 L69 1109 Z" fill="url(#front)" stroke="#858f8f" stroke-width="2"/>
    <path d="M251 909 Q254 905 269 905 H1531 Q1545 905 1549 910 L1727 1103 Q1739 1116 1721 1118 H77 Q60 1116 73 1103 Z" fill="url(#deck)" stroke="#bdc9c9" stroke-width="2"/>
    <path d="M77 1118 H1721" fill="none" stroke="#eff2f1" stroke-width="2"/><path d="M113 1140 Q134 1146 157 1146 H1645 Q1673 1146 1689 1141" fill="none" stroke="#515e60" stroke-opacity=".55" stroke-width="1.6"/>
    <path d="M449 904 H1351 L1369 924 H431 Z" fill="url(#hinge)"/>
    </g>''')
    # Project a normalized keyboard plane onto the perspective deck.
    def xy(x, y):
        left=335-y*.53
        right=1465+y*.53
        return left+(right-left)*x,930+y
    def polygon(points,style):
        data=' '.join(f'{x:.2f},{y:.2f}' for x,y in points)
        return f'<polygon points="{data}" {style}/>'
    def surface(x1,y1,x2,y2,style):
        return polygon([xy(x1,y1),xy(x2,y1),xy(x2,y2),xy(x1,y2)],style)
    out.append('<g id="keyboard">')
    out.append(surface(-.005,-1,1.005,110,'fill="url(#well)" stroke="#798587" stroke-width="1.6"'))
    rows=[
        (list('')+['esc']+['F'+str(i) for i in range(1,13)]+['◁','▷','⌁'],[1]*16),
        (['~','1','2','3','4','5','6','7','8','9','0','–','+','delete'],[1]*13+[1.9]),
        (['tab','Q','W','E','R','T','Y','U','I','O','P','[',']','\\'],[1.45]+[1]*12+[1.45]),
        (['caps','A','S','D','F','G','H','J','K','L',';',"'","return"],[1.85]+[1]*11+[2.05]),
        (['shift','Z','X','C','V','B','N','M',',','.','/','shift'],[2.35]+[1]*10+[2.55]),
        (['fn','ctrl','alt','cmd','','cmd','alt','◀','▲','▼','▶'],[1,1,1,1.35,5,1.35,1,.8,.8,.8,.8])
    ]
    ys=[(1,11),(14,29),(32,47),(50,65),(68,84),(87,105)]
    for row,(names,weights) in enumerate(rows):
        total=sum(weights);cursor=0
        top,bottom=ys[row]
        for name,weight in zip(names,weights):
            x1=cursor/total+.0025;cursor+=weight;x2=cursor/total-.0025
            out.append(surface(x1,top+.8,x2,bottom+1.7,'fill="#657273"'))
            out.append(surface(x1,top,x2,bottom,'fill="url(#key)" stroke="#222c2d" stroke-width="1.2" stroke-linejoin="round"'))
            xstart,ystart=xy(x1+.001,top+.9);xend,_=xy(x2-.001,top+.9)
            out.append(f'<path d="M{xstart:.2f} {ystart:.2f} H{xend:.2f}" stroke="#909b9c" opacity=".4" stroke-width="1"/>')
            # Key legends are compressed in depth along with the key plane.
            if name:
                tx,ty=xy((x1+x2)/2,(top+bottom)/2+1.1)
                out.append(f'<text transform="translate({tx:.2f} {ty:.2f}) scale(1 .55)" font-family="DejaVu Sans" font-size="{10 if row==0 else 12}" fill="#d1d7d6" text-anchor="middle">{escape(name)}</text>')
    out.append('</g><g id="speaker-grilles" fill="#687476" opacity=".72">')
    for row in range(20):
        for i in range(7):
            for u in (-.048 + i*.0037,1.026+i*.0037):
                x,y=xy(u+(row%2)*.0016,5+row*4.9)
                out.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="1.2" ry=".7"/>')
    out.append('''</g><g id="trackpad">
    <path d="M682 1049 Q681 1047 686 1047 H1113 Q1118 1047 1119 1049 L1137 1096 Q1138 1100 1133 1100 H667 Q662 1100 663 1096 Z" fill="url(#track)" stroke="#899697" stroke-width="1.6"/>
    <path d="M666 1100 H1134" stroke="#f1f4f2" stroke-width="1.2"/>
    <path d="M779 1118 H1021 Q1018 1126 1006 1127 H794 Q783 1126 779 1118 Z" fill="#929c9d" opacity=".8"/></g></svg>''')
    svg=OUT/'laptop.svg'
    svg.write_text(''.join(out))
    subprocess.run(['inkscape',str(svg),'--export-type=png','--export-filename='+str(OUT/'laptop.png'),'--export-width=1800'],check=True)
    (OUT/'screen-quad.json').write_text(json.dumps({
        'asset':'laptop.png','canvas':[1800,1200],
        'screen_corners_top_left_clockwise':SCREEN,
        'desk_canvas':[1920,1920],'desk_horizon_y':HORIZON,
        'origin':'Top left. Coordinates are pixels at source resolution.'
    },indent=2)+'\n')


if __name__ == '__main__':
    environment()
    foliage()
    device()
