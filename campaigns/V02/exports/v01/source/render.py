"""Corex Finance, final editions. Original SVG plates on the studio's 30 fps motion clock."""
import math,re,sys,subprocess
from functools import lru_cache
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import argparse
import plates
from plates import BASE,ROOT,FONT
PREVIEW=BASE.parents[1]/'previews/v01'
CACHE=ROOT/'.cache/v02-export'
CACHE.mkdir(parents=True,exist_ok=True)
cli=argparse.ArgumentParser()
cli.add_argument('placement',choices=['feed','portrait','status'])
cli.add_argument('section',choices=['A','B','C','body','end'])
cli.add_argument('--sample',action='store_true')
cli.add_argument('--clean',action='store_true',help='Generate optional uncaptioned picture segments for editing')
opts=cli.parse_args()
FEED=opts.placement=='feed'
STATUS=opts.placement=='status'
assert not STATUS or opts.section=='end'
HOOK=opts.section if opts.section in ('A','B','C') else 'A'
OFFSET={'A':0,'B':-18,'C':54}[HOOK]
def layer(i,k):
    return plates.layer(i,k,'status' if STATUS and i==5 else 'feed' if FEED else 'portrait')


SIZE=(1080,1350 if FEED else 1920)
FPS=30
FRAMES=984+OFFSET
TEAL='#064843'
MINT='#edf6f4'
ORANGE='#ef6c2f'
INK='#173532'
AA=Image.Resampling.LANCZOS

def step(t,a,b):
    x=max(0,min(1,(t-a)/(b-a)))
    return x*x*(3-2*x)
def lerp(a,b,m):
    return a+(b-a)*m

def paste(bg,img,x,y,alpha=1):
    if alpha<=0:return
    mask=img.getchannel('A')
    if alpha<1:mask=mask.point(lambda p:round(p*alpha))
    bg.paste(img,(round(x),round(y)),mask)

def put(bg,i,k,dx=0,dy=0,alpha=1,scale=1,expose=1):
    if alpha<=0 or expose<=0:return
    im,x,y=layer(i,k)
    if scale!=1:
        w,h=im.size
        im=im.resize((round(w*scale),round(h*scale)),AA)
        x+=(w-im.width)*.5;y+=(h-im.height)*.5
    if expose<1:im=im.crop((0,0,max(1,round(im.width*expose)),im.height))
    paste(bg,im,x+dx,y+dy,alpha)

def rise(bg,i,k,t,start,duration=.46,by=42,dy=0):
    p=step(t,start,start+duration)
    put(bg,i,k,dy=dy+by*(1-p),alpha=p)

def hook(t):
    im=Image.new('RGB',SIZE,TEAL)
    idx={'A':1,'B':6,'C':7}[HOOK]
    put(im,idx,'Ledger-page-edges',dx=82*(1-step(t,0,3.95+OFFSET/FPS)))
    if HOOK=='B':
        put(im,6,'Monthly-question',dy=14*(1-step(t,0,.48)))
        put(im,6,'Orange-rule',expose=step(t,1.46,1.90))
        for k in ('Demo-source-label','Report-ground','Real-monthly-report'):
            put(im,6,k,dy=(-81 if FEED else 0)+18*(1-step(t,0,.44)))
        return im
    if HOOK=='C':
        for k,a in zip(('Channel-cash','Channel-mobile','Channel-bank'),(.05,.83,1.66)):
            z=step(t,a,a+.38)
            put(im,7,k,alpha=.26+.74*z,dy=18*(1-z))
        if FEED:put(im,7,'Ledger-line')
        put(im,7,'Accountability-question',dy=18*(1-step(t,2.65,3.09)))
        put(im,7,'Orange-rule',expose=step(t,2.9,3.38))
        return im
    for j,k in enumerate(['Method-cash','Method-mobile','Method-bank']):
        p=step(t,.16*j,.16*j+.38)
        put(im,1,k,dy=(1-p)*24,alpha=.36+.64*p)
    put(im,1,'Opening-question',dy=-12*step(t,1.87,2.33))
    # The full question is present from frame zero. Shift emphasis with the second phrase.
    q=step(t,0,.56)
    put(im,1,'Main-question',dy=(1-q)*36,alpha=.86+.14*q)
    put(im,1,'Orange-rule',expose=step(t,2.07,2.53))
    return im

@lru_cache(None)
def desk():
    return layer(2,'Warm-desk')[0].convert('RGB')

@lru_cache(None)
def slip(k):
    im,x,y=layer(2,k)
    w,h=im.size
    if FEED:
        return im.resize((round(w*.80),round(h*.80)),AA),690+.80*(x+w/2-690),350+.80*(y+h/2-350)
    return im.resize((round(w*.83),round(h*.83)),AA),540+.83*(x+w/2-540),680+.83*(y+h/2-680)

def records(t):
    # Separate slips settle on the desk, then turn level before expanding into ledger leaves.
    m=step(t,8.36,9.29)
    bg=desk().copy() if m==0 else Image.blend(desk(),Image.new('RGB',SIZE,MINT),m)
    leave=step(t,8.32,8.78)
    for k,s in [('Problem',4.12),('Methods',4.43)]:
        if FEED and k=='Methods':leave=step(t,8.19,8.56)
        show=step(t,s,s+.42)
        put(bg,2,k,dy=52*(1-show)-32*leave,alpha=show*(1-leave))
    papers=[('Cash-book','Cash-leaf',-534,28,-8.5),('Bank-advice','Bank-slip',522,78,6.8),('Thermal-receipt','Thermal-sheet',-530,-60,-4)]
    for j,(paper,leaf,dx,dy,angle) in enumerate(papers):
        if FEED:
            dx,dy,angle=[(-114,-44,-9),(520,69,7),(460,8,-4.5)][j]
        enter=step(t,4.39+j*.36,5.03+j*.36)
        if not enter:continue
        a=step(t,8.11+.12*j,8.96+.12*j)
        b=step(t,8.84+.115*j,9.49+.115*j)
        stock,lx,ly=layer(3,leaf)
        s,cx,cy=slip(paper)
        cx=lerp(cx,lx+stock.width/2,a)+dx*(1-enter)
        cy=lerp(cy,ly+stock.height/2,a)+dy*(1-enter)
        if b<1:
            rotation=angle*a+(1-enter)*(-5 if j==1 else 4)
            if rotation:s=s.rotate(rotation,Image.Resampling.BICUBIC,expand=True)
            paste(bg,s,cx-s.width/2,cy-s.height/2,min(1,enter*4)*(1-step(b,0,.53)))
        if b:
            width=round(lerp(392,stock.width,b))
            page=stock if b==1 else stock.resize((width,stock.height),AA)
            paste(bg,page,cx-width/2,cy-page.height/2,step(b,0,.53))
    return bg

def system(t):
    if t<9.78:bg=records(t)
    else:
        bg=Image.new('RGB',SIZE,MINT)
        for leaf in ('Cash-leaf','Bank-slip','Thermal-sheet'):put(bg,3,leaf)
    rise(bg,3,'Payment-question',t,8.86,.54)
    rise(bg,3,'Benefit',t,9.42,.56)
    put(bg,3,'Continuous-ledger-rule',expose=step(t,9.15,9.84))
    put(bg,3,'Demo-source',expose=step(t,9.69,10.26))
    # Reveal the original income row with the page, keeping its type and currency intact.
    reveal=step(t,10.21,10.88)
    put(bg,3,'Native-transaction',alpha=reveal,dy=round(28*(1-reveal)))
    line=step(t,11.12,11.78)
    if line:
        x=round((120 if FEED else 132)+(652 if FEED else 632)*step(t,12.70,13.52))
        length=round(111*line+32*step(t,12.70,13.52))
        y=977 if FEED else 1208
        ImageDraw.Draw(bg).rectangle((x,y,x+length,y+6),fill=ORANGE)
    return bg

@lru_cache(None)
def capture(key,w):
    im=Image.open(PREVIEW/'proof'/(key+'.png')).convert('RGBA')
    return im.resize((w,round(im.height*w/im.width)),AA)

@lru_cache(None)
def pointer():
    im=Image.new('RGBA',(156,192))
    d=ImageDraw.Draw(im)
    points=[(11,9),(21,149),(56,119),(84,177),(114,162),(85,107),(133,101),(11,9)]
    d.polygon(points,fill=INK)
    d.line(points,fill='white',width=10,joint='curve')
    return im.resize((52,64),AA)

def controls(bg,t):
    target=step(t,18.17,18.49)
    x1,x2,y1,w1,w2=(80,427,582,327,470) if FEED else (120,440,845,300,437)
    button_y=716 if FEED else 979
    if t>=17.53:put(bg,4,'Actual-filters')
    else:
        paste(bg,capture('type-neutral',w1),x1,y1)
        paste(bg,capture('account-neutral' if t<16.97 else 'account-selected',w2),x2,y1)
    if target==1:return
    btn=capture('filter-button',156)
    press=step(t,18.00,18.1)-step(t,18.1,18.2)
    if press:btn=btn.resize((round(156-7*press),round(92-4*press)),AA)
    paste(bg,btn,x1+3*press,button_y+2*press,1-target)
    # Small pointer traces the actions observed on the real Accountant form.
    keys=[(16.02,796,1110),(16.80,833,893),(17.02,833,893),(17.46,379,894),
          (17.56,379,894),(18.00,235,1031),(18.49,235,1031)]
    if FEED:
        keys=[(16.02,796,847),(16.80,849,634),(17.02,849,634),(17.46,373,634),
              (17.56,373,634),(18.00,195,768),(18.49,195,768)]
    for (s,x,y),(e,xx,yy) in zip(keys,keys[1:]):
        if s<=t<e:
            p=step(t,s,e)
            paste(bg,pointer(),lerp(x,xx,p),lerp(y,yy,p)+5*press,step(t,16.04,16.34)*(1-target))
    for x,w,s,e in [(x2,w2,16.64,17.27),(x1,w1,17.28,17.86),(x1,156,17.90,18.32)]:
        a=step(t,s,s+.14)-step(t,e-.14,e)
        if a>0:
            y=button_y+102 if w==156 else y1+(104 if FEED else 97)
            ImageDraw.Draw(bg).rectangle((x,y,x+round(w*a),y+4),fill=ORANGE)

def transaction(t):
    bg=Image.new('RGB',SIZE,MINT)
    rise(bg,4,'Demo-source-label',t,15.36,.42,24)
    rise(bg,4,'Outflow-question',t,15.49,.43,40)
    put(bg,4,'Product-closeup-ground')
    if FEED:ImageDraw.Draw(bg).rectangle((0,1100,1080,1145),fill=MINT)
    put(bg,4,'Real-screen-title')
    controls(bg,t)
    hit=step(t,18.37,18.82)
    if hit:
        put(bg,4,'Genuine-result',dy=17*(1-hit),alpha=hit)
        put(bg,4,'Selected-result',alpha=step(t,18.64,18.98))
    q=step(t,19.87,20.70)
    if q>0:
        # Magnification originates at the signed cell of this row.
        amount,x,y=layer(4,'Signed-amount-closeup')
        k=lerp(.505 if FEED else .445,.90 if FEED else 1,q)
        if q<1 or FEED:amount=amount.resize((round(amount.width*k),round(amount.height*k)),AA)
        cx=lerp(839 if FEED else 785,x+amount.width/2,q)
        cy=lerp(768 if FEED else 1023,y+amount.height/2-(18 if FEED else 0),q)+60*math.sin(math.pi*q)
        paste(bg,amount,cx-amount.width/2,cy-amount.height/2,step(q,0,.14))
    return bg

def invitation(t):
    bg=Image.new('RGB',SIZE,TEAL)
    for k,s,dy in [('Preamble',25.33,-12),('Invitation',25.54,-37),('Direct-demo-address',26.10,-51)]:
        rise(bg,5,k,t,s,.48,47,dy)
    # Leave a dedicated caption lane between the contact block and platform overlays.
    p=step(t,25.14,25.88)
    for k in ['Contact-paper','Receipt-edge']:put(bg,5,k,dy=(532-626*p) if FEED else 820-929*p)
    rise(bg,5,'Official-logo',t,26.37,.52,28,-105 if FEED else -142)
    rise(bg,5,'Secondary-action',t,26.78,.61,33,-105 if FEED else -142)
    return bg

def stamp(ts):
    h,m,s=ts.replace(',','.').split(':')
    return round((3600*int(h)+60*int(m)+float(s))*FPS)
def subtitles():
    cues=[]
    srt=BASE/'audio'/(HOOK+('-status' if STATUS else '-main'))/'captions.srt'
    if HOOK=='A' and not STATUS:srt=PREVIEW/'audio/captions.srt'
    for chunk in srt.read_text().strip().split('\n\n'):
        _,time,*lines=chunk.splitlines()
        start,end=map(stamp,time.split(' --> '))
        if cues and start-cues[-1][1]<=5:cues[-1][1]=start
        cues.append([start,end,lines])
    return cues
CUES=subtitles()

@lru_cache(None)
def subplate(index):
    start,end,lines=CUES[index]
    color='white' if start<119+OFFSET else INK
    size=54
    while True:
        font=ImageFont.truetype(str(FONT),size)
        font.set_variation_by_axes([14,575])
        if max(font.getlength(l) for l in lines)<=818:break
        size-=1
    assert size>=46 and len(lines)<=2
    sub=Image.new('RGBA',(840,156))
    draw=ImageDraw.Draw(sub)
    for j,l in enumerate(lines):
        draw.text((420,77+(j-(len(lines)-1)*.5)*65),l,font=font,fill=color,anchor='mm')
    return sub

def sweep(a,b,p):
    # A single horizontal receipt edge passes upward between the dark and light sections.
    seam=round(SIZE[1]+14-(SIZE[1]+28)*p)
    if seam<0:return b
    if seam>=SIZE[1]:return a
    a.paste(b.crop((0,seam,1080,SIZE[1])),(0,seam))
    ImageDraw.Draw(a).rectangle((0,seam-5,1080,seam),fill=ORANGE)
    return a

def picture(t):
    local=t+OFFSET/FPS
    start=4.24 if HOOK=='C' else 3.96
    if t<start:return hook(local)
    if t<4.50:return sweep(hook(local),records(t),step(t,start,4.50))
    if t<15.27:return system(t)
    if t<15.92:
        # Lift the paper edge to reveal the next view while holding the background still.
        first=system(t)
        second=transaction(t)
        y=round((1160 if FEED else 1290)-(1070 if FEED else 1060)*step(t,15.27,15.92))
        first.paste(second.crop((0,y,1080,SIZE[1])),(0,y))
        return first
    if t<25.02:return transaction(t)
    if t<25.61:return sweep(transaction(t),invitation(t),step(t,25.02,25.61))
    return invitation(t)

def frame(n):
    bg=picture((n-OFFSET)/FPS)
    if opts.clean:return bg
    for j,(start,end,lines) in enumerate(CUES):
        if start<=n<end:
            fade=1
            if not j or start-CUES[j-1][1]>=4:fade=min(fade,(n-start+1)/3)
            if j+1==len(CUES) or CUES[j+1][0]-end>=4:fade=min(fade,(end-n)/3)
            paste(bg,subplate(j),120,1101 if FEED else 1406,fade)
    return bg

def encode():
    name=opts.placement+'-'+opts.section
    lo,hi={'body':(135,750),'end':(750,984)}.get(opts.section,(0,135+OFFSET))
    if opts.sample:
        moments={'body':[4.93,5.5,6.48,8.6,9.6,11.97,14.6,15.68,16.8,17.56,18.10,19.45,20.23,21,24],
                 'end':[25.7,26.86,27.65,29.2,30.2,32.4],
                 'A':[1,2.6],'B':[.1,1,2.82,3.35],'C':[.45,1.1,2.33,4.4,5.58,6.03]}[opts.section]
        for t in moments:
            frame(round(t*FPS)).resize((360,SIZE[1]//3),AA).save(CACHE/f'{name}-{t:05.2f}.jpg',quality=96)
        return
    output=CACHE/(name+('-clean' if opts.clean else '')+'.mp4')
    tmp=output.with_suffix('.tmp.mp4')
    cmd=['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pixel_format','rgb24','-s',f'1080x{SIZE[1]}','-r','30','-i','-',
         '-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-threads','3','-preset','veryfast','-crf','15',
         '-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-g','60','-an',str(tmp)]
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as ff:
        for n in range(lo,hi):
            ff.stdin.write(frame(n).tobytes())
        ff.stdin.close()
        if ff.wait():raise RuntimeError('Video encoding failed')
    tmp.replace(output)
    print('Rendered',output.name,hi-lo,flush=True)
if __name__=='__main__':encode()
