"""Static review frames, with movable layers from the approved artwork."""
from pathlib import Path
import sys,json,hashlib,base64
from PIL import Image
from playwright.sync_api import sync_playwright
here=Path(__file__).resolve().parent
approved=here.parents[1]/'infographics/v01'
sys.path.insert(0,str(approved/'source'))
import artwork as art
from artwork import g,head,text,proof,rule,logo,rect,stroke,city,folio,binding,sheet,ink,teal,orange
captions=json.loads((here/'cues.json').read_text())
snap=[50,157,421,541,797]
def draw(t,idx,status=False):
    h=1920 if t else 1350
    x=127 if t else 90
    r=950 if t else 990
    label=['transcript','admission','requirements','transcript','invitation'][idx]
    out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="{h}" viewBox="0 0 1080 {h}">',art.defs,rect(0,0,1080,h,'white')]
    add=out.append
    # Keep the same etched campus and binding across the two native layouts.
    add(city(h,t,'invitation' if idx==4 else 'admission' if idx==1 else 'transcript'))
    add(binding(h,t))
    if idx<4:
        add(folio(t,label,260 if t else 102,x,r))
        if idx==0:
            add(head(['Why is this course','on my transcript?'],x-2,533 if t else 340,94 if t else 100,105 if t else 111))
        elif idx==1:
            add(head(['Start with the','student’s program.'],x-2,533 if t else 340,90 if t else 98,105 if t else 111))
        elif idx==2:
            add(head(['There it is.'],x-2,606 if t else 413,139 if t else 144,148))
        elif idx==3:
            add(head(['Same code.','Same course.'],x-2,533 if t else 340,111 if t else 115,115 if t else 122))
        y=773 if t else 553
        w=r-x+60
        bar=152 if t else 134
        if idx==1:
            add(sheet(x-30,y,w,476 if t else 426,38))
            add(rect(x-28,y+2,w-4,bar-2,'#f6faf9'))
            add(proof('admit',x+18,y+(30 if t else 22),484,1048))
            add(rule(x-8,y+bar,r+8))
            add(proof('program-compact' if t else 'program',x+(3 if t else 18),y+(198 if t else 170),818 if t else 864))
        else:
            add(sheet(x-30,y,w,465 if t else 406,43))
            if idx==2:
                add(rect(x-28,y+2,w-4,bar-2,'#f6faf9'))
                add(proof('requirements',x+42,y+(34 if t else 23),646))
            else:
                add(proof('pdf-title',x+42,y+(24 if t else 16),601))
            add(rule(x+10,y+bar,r-10))
            # Actual ink of the H, including source whitespace. Keep the width
            # of HIST 101 constant. Preserve the two distinct source spacings.
            left,mid,span=(181,1069,204) if t else (148,810,224)
            file,a,b,c=(('course',55,103.5,295) if idx==2 else ('pdf-course',31,73,314))
            scale=span/c
            ww=Image.open(art.P/'evidence'/(file+'.png')).width
            add(proof(file,left-scale*a,mid-scale*b,ww*scale))
            add(g('one-index',stroke(f'M{left+span+5} {mid-50}H{left-34}v100H{left+span+5}',orange,8,'stroke-linecap="round" stroke-linejoin="round"')))
    else:
        y=294 if t else 104
        add(logo(x-6,y,471 if t else 410))
        add(rule(x,y+(232 if t else 192),r))
        add(head(['Try the Corex','College demo.'],x-2,718 if t else 444,113 if t else 119,124 if t else 127))
        cy=1064 if t else 741
        if status:
            add(g('reply',text('Reply COLLEGE',x,cy,87,740,teal,-.022)+text('for the demo.',x,cy+96,68,560,ink,-.015)))
        else:
            add(g('write',text('Message COLLEGE',x,cy,77 if t else 81,730,teal,-.021)+text('WhatsApp +231 770 021 026',x,cy+95,51 if t else 56,560,ink,-.01)))
    # Optional caption track, separate from artwork. The CTA preview shows
    # the final, caption-free hold. See the SRT for the spoken invitation.
    preview='status' if status else 'feed-reels'
    cue=next((c for c in captions[preview] if c['in']<=snap[idx]<c['out']),None)
    if cue:
        cy=1494 if t else 1178
        sh=142 if len(cue['lines'])==2 else 92
        add(g('caption',rect(x,cy-sh/2,r-x,sh,ink)+''.join(text(line,(x+r)/2,cy+16+(j-(len(cue['lines'])-1)/2)*54,46,620,'white',-.01,'middle') for j,line in enumerate(cue['lines']))))
    return ''.join(out)+'</svg>'
def generate():
    bounds={}
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--disable-dev-shm-usage'])
        for layout in ['feed','vertical','status']:
            t=layout!='feed'
            h=1920 if t else 1350
            p=browser.new_page(viewport={'width':1080,'height':h})
            for idx in ([4] if layout=='status' else range(5)):
                name=f'{layout}-{idx+1:02d}'
                svg=draw(t,idx,layout=='status')
                p.set_content('<style>body{margin:0}</style>'+svg)
                p.evaluate('document.fonts.ready')
                assert p.evaluate('document.fonts.check("700 60px Inter")')
                bounds[name]=p.locator('text,[data-proof],#owner-logo,#one-index').evaluate_all("""els=>els.map(e=>{
                let {x,y,right,bottom}=e.getBoundingClientRect()
                if (e.tagName.toLowerCase()==='svg'){x=+e.getAttribute('x');y=+e.getAttribute('y');right=x+(+e.getAttribute('width'));bottom=y+(+e.getAttribute('height'))}
                return [e.textContent||e.id,...[x,y,right,bottom].map(Math.round)]})""")
                for l,a,b,c,d in bounds[name]:
                    if a<(120 if t else 80) or b<(250 if t else 96) or c>(960 if t else 1000) or d>(1570 if t else 1254):
                        print(name,'CHECK',l,a,b,c,d,flush=True)
                p.screenshot(path=str(here/f'layouts/{name}.png'))
                with Image.open(here/f'layouts/{name}.png') as im:
                    im.resize((360,h//3),Image.Resampling.LANCZOS).save(here/f'phone/{name}.png')
            p.close()
        browser.close()
    (here/'bounds.json').write_text(json.dumps(bounds,ensure_ascii=False,indent=1)+'\n')
if __name__=='__main__':generate()
