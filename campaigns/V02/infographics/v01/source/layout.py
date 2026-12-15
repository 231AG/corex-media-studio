"""Editable SVG layouts for the V02 static sequence."""
from base64 import b64encode
from io import BytesIO
from pathlib import Path
from html import escape
from PIL import Image

ROOT = Path(__file__).resolve().parents[5]
TEAL = "#064843"
INK = "#173532"
PALE = "#EDF6F4"
ORANGE = "#EF6C2F"
WHITE = "#FFFFFF"
MINT = "#AFD6CA"


def group(name, contents, attrs=""):
    return f'<g id="{name}" inkscape:groupmode="layer" inkscape:label="{name}" {attrs}>{contents}</g>'


def rect(x, y, w, h, color):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}"/>'


def path(d, fill="none", stroke="none", width=1):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>'


def words(x, y, copy, size, weight, color, track=0):
    return f'<text x="{x}" y="{y}" font-family="Inter" font-size="{size}" font-weight="{weight}" letter-spacing="{track}" fill="{color}">{escape(copy)}</text>'


def lines(x, y, values, size, leading, weight, color, track=0):
    return ''.join(words(x, y + i * leading, t, size, weight, color, track) for i,t in enumerate(values))


def mark(kind, x, y, dim, color):
    drawings = {
        'cash': 'M4 18 L50 11 L54 38 L8 45 Z M13 49 L58 42 L57 32 M23 29 C22 20 35 18 36 27 C37 36 24 39 23 29 Z M10 23 L15 22 M43 34 L48 33',
        'bank': 'M5 23 L30 8 L55 23 Z M9 49 H51 M5 55 H55 M14 28 V42 M25 28 V42 M36 28 V42 M47 28 V42',
        'mobile': 'M18 6 H43 Q47 6 47 11 V51 Q47 56 42 56 H18 Q14 56 14 51 V11 Q14 6 18 6 Z M24 12 H37 M26 49 H35'
    }
    return f'<g transform="translate({x} {y}) scale({dim/62:.4f})">{path(drawings[kind], stroke=color, width=3.6)}</g>'


def paper_edge(h, tall):
    """Fanned page edges, a quiet reference to the ledger in the next frame."""
    y = h - (350 if tall else 240)
    drawing = path(f'M-30 {h+8} Q380 {h-25} 745 {y+115} Q955 {y+40} 1100 {y-70} V{h+8}Z', '#09514B')
    for k in range(10):
        a=k*14
        drawing += path(f'M{-50+a*1.4} {h+18+a*.3:.1f} Q520 {h-40+a:.1f} 795 {y+110+a:.1f} Q963 {y+40+a:.1f} 1110 {y-70+a:.1f}',stroke='#377169',width=1.6)
    return group('Ledger-page-edges', drawing)


def hook(tall):
    h=1920 if tall else 1350
    g=group('Deep-teal-paper',rect(0,0,1080,h,TEAL))+paper_edge(h,tall)
    labels=[('cash','Cash.'),('bank','Bank.'),('mobile','Mobile money.')]
    if tall:
        for i,(kind,label) in enumerate(labels):
            y=351+145*i
            item=mark(kind,125,y-45,58,MINT)+words(225,y+4,label,60,570,WHITE,-1.6)
            item+=path(f'M125 {y+46} H947',stroke='#39736C',width=2)
            g+=group('Payment-'+kind,item)
        x,y,size,gap=122,1001,101,108
    else:
        for (kind,label),x in zip(labels,[82,360,625]):
            g+=group('Payment-'+kind,mark(kind,x,222,63,MINT)+words(x,362,label,49,590,WHITE,-1.6))
        g+=group('Method-baseline',path('M83 418 H997',stroke='#39736C',width=2))
        x,y,size,gap=80,675,110,116
    g+=group('Question',lines(x,y,['Can you account','for it all?'],size,gap,720,WHITE,-5))
    g+=group('Orange-rule',rect(x+3,y+gap+46,122,9,ORANGE))
    return g


def solution(tall):
    h=1920 if tall else 1350
    g=group('Paper-ground',rect(0,0,1080,h,PALE))
    # Broad open ledger, with exposed leaves along its base and a bound cloth edge.
    x,y,w,b=(65,686,950,688) if tall else (32,552,1016,478)
    shadow=rect(x+4,y+14,w,b,'#CFDFDA')+rect(x+1,y+8,w,b,'#DDE9E5')
    paper=rect(x,y,w,b,'#FFFEFA')+rect(x,y,17,b,TEAL)+rect(x+17,y,4,b,'#B1C7BB')
    for offset in [5,10]: paper+=path(f'M{x+20} {y+b+offset} H{x+w-2}',stroke='#AFC6BB',width=1.5)
    g+=group('Ledger-leaves',shadow+paper)
    if tall:
        g+=group('Headline',lines(120,390,['Bring your','financial records','together.'],86,92,710,INK,-4))
        xs,ys,dy,marksize,fs=127,784,92,51,47
    else:
        g+=group('Headline',lines(80,229,['Bring your financial','records together.'],88,94,710,INK,-4))
        xs,ys,dy,marksize,fs=88,682,110,50,44
    for i,(kind,label) in enumerate([('cash','Cash'),('bank','Bank'),('mobile','Mobile money')]):
        base=ys+i*dy
        end=927 if tall else 459
        g+=group('Ledger-'+kind,mark(kind,xs,base-38,marksize,TEAL)+words(xs+78,base,label,fs,540,INK,-1.4)+path(f'M{xs} {base+25} H{end}',stroke='#A9C1B8',width=2))
    if tall:
        g+=group('Product-rule',rect(126,1074,92,7,ORANGE))
        g+=group('Product-name',lines(126,1183,['Corex Finance','Management System.'],64,70,680,TEAL,-2.7))
    else:
        g+=group('Product-rule',rect(504,650,6,260,ORANGE))
        g+=group('Product-name',lines(546,735,['Corex Finance','Management','System.'],57,64,680,TEAL,-2.2))
    return g


def owner_logo(x,y,w):
    original=ROOT/'brand/Corex-Digital-Solutions-owner-original.jpg'
    # Remove only the outer white canvas; keep the owner artwork intact.
    with Image.open(original) as source:
        logo=source.crop((79,262,735,499))
        buf=BytesIO()
        logo.save(buf,format='PNG')
    data=b64encode(buf.getvalue()).decode()
    return f'<image id="Owner-original-lockup" x="{x}" y="{y}" width="{w}" height="{w*237/656}" xlink:href="data:image/png;base64,{data}"/>'


def cta(tall,status):
    h=1920 if tall else 1350
    x=120 if tall else 80
    split=1120 if tall else 827
    g=group('Brand-background',rect(0,0,1080,h,TEAL))
    g+=group('Detachable-contact-panel',rect(0,split,1080,h-split,WHITE))
    # Die-cut paper margin, like the edge of a receipt, remains separate for animation.
    cuts=''.join(path(f'M{n} {split} l12 -9 12 9 Z',WHITE) for n in range(-8,1080,24))
    g+=group('Receipt-edge',cuts)
    if tall:
        g+=group('Invitation',words(x,391,'Don’t just take our word for it.',45,500,'#D1E8E0',-1.3))
        g+=group('Primary-action',lines(x,596,['Try the','live demo.'],105,110,700,WHITE,-5))
        y=871
    else:
        g+=group('Invitation',words(x,212,'Don’t just take our word for it.',45,500,'#D1E8E0',-1.3))
        g+=group('Primary-action',lines(x,408,['Try the live demo.'],96,104,700,WHITE,-4.8))
        y=595
    g+=group('Destination',words(x,y,'corexlr.com',65,600,WHITE,-2.2)+rect(x,y+20,355,6,ORANGE)
             +path(f'M{x+393} {y-11} l40 -40 m-32 0 h32 v32',stroke=ORANGE,width=6))
    if tall:
        g+=group('Official-logo',owner_logo(108,1176,330))
        msg='Reply FINANCE.' if status else 'Message FINANCE on WhatsApp.'
        secondary=words(x,1404,msg,45,580,INK,-1.5)
        if not status: secondary+=words(x,1477,'+231 770 021 026',43,500,TEAL,-.8)
    else:
        g+=group('Official-logo',owner_logo(709,948,285))
        secondary=words(x,984,'Message FINANCE',46,600,INK,-1.5)+words(x,1042,'on WhatsApp.',46,600,INK,-1.5)
        secondary+=words(x,1119,'+231 770 021 026',42,500,TEAL,-.8)
    return g+group('Secondary-action',secondary)
