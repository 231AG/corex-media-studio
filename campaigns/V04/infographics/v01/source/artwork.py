"""Corex V04 • Generate editable SVG and PNG infographics from the same layers."""
from pathlib import Path
from io import BytesIO
import html,base64,json,sys
from PIL import Image
from fontTools.ttLib import TTFont
from fontTools import subset
from playwright.sync_api import sync_playwright
P=Path(__file__).resolve().parent.parent
B=P/'brand' if (P/'brand').is_dir() else next(parent/'brand' for parent in P.parents if (parent/'brand').is_dir())
for d in ('png','svg','review/phone'): (P/d).mkdir(exist_ok=True,parents=True)
def uri(data,mime='image/png'):
 return 'data:'+mime+';base64,'+base64.b64encode(data).decode()
font=TTFont(B/'fonts/Inter[opsz,wght].ttf')
sf=subset.Subsetter();sf.populate(unicodes=[*range(32,127),183,8226,8217]);sf.subset(font)
buf=BytesIO();font.save(buf)
tt=uri(buf.getvalue(),'font/ttf')
jpeg=uri((B/'Corex-Digital-Solutions-owner-original.jpg').read_bytes(),'image/jpeg')
ink='#173532';teal='#064843';pale='#EDF6F4';orange='#EF6C2F'
def rect(x,y,w,h,c,other=''):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" {other}/>'
def path(d,c,other=''):return f'<path d="{d}" fill="{c}" {other}/>'
def stroke(d,c=teal,w=2,other=''):return path(d,'none',f'stroke="{c}" stroke-width="{w}" '+other)
def g(id,s,style=''):return f'<g id="{id}" {style}>{s}</g>'
def rule(x,y,xx,c='#a9c8c0',w=2):return stroke(f'M{x} {y}H{xx}',c,w)
def text(t,x,y,sz,b=600,c=ink,ls=-.018,anchor='start'):
 return f'<text x="{x}" y="{y}" font-size="{sz}" font-weight="{b}" fill="{c}" letter-spacing="{ls*sz:.2f}" text-anchor="{anchor}">{html.escape(t)}</text>'
def logo(x,y,w):
 return f'<svg id="owner-logo" x="{x}" y="{y}" width="{w}" height="{w*236/660}" viewBox="77 262 660 236" overflow="hidden"><image href="{jpeg}" width="828" height="775"/></svg>'
white='#FFFFFF'
defs=f"""<defs>
<style>@font-face{{font-family:Inter;src:url({tt});font-weight:100 900}}text{{font-family:Inter,sans-serif;font-optical-sizing:none;font-variation-settings:"opsz" 16}}</style>
<pattern id="dots" width="32" height="32" patternUnits="userSpaceOnUse"><circle cx="8" cy="8" r="2.5" fill="#77AFA6"/></pattern>
<linearGradient id="fade" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="white" stop-opacity="0"/><stop offset="1" stop-color="white"/></linearGradient>
<mask id="dotmask" maskContentUnits="objectBoundingBox"><rect width="1" height="1" fill="url(#fade)"/></mask>
<pattern id="edge" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(32)"><path d="M1 0V8" stroke="#073D38" stroke-width="2"/></pattern>
</defs>"""
cap='stroke-linecap="round" stroke-linejoin="round"'
def proof(name,x,y,w):
 f=P/'evidence'/(name+'.png')
 a,h=Image.open(f).size
 assert w<=a
 mask=''
 if name=='whatsapp':
  # Follow the native 10 CSS pixel corner radius. Exclude the page beneath the button.
  mask='<clipPath id="native-button"><rect x="%.4f" y="%.4f" width="%.4f" height="%.4f" rx="%.4f"/></clipPath>'%(x+w/a,y+w/a,1263*w/a,218*w/a,50*w/a)
 tag='clip-path="url(#native-button)"' if mask else ''
 return mask+f'<image {tag} id="source-{name}" data-proof="{name}" x="{x}" y="{y}" width="{w}" height="{w*h/a}" href="{uri(f.read_bytes())}"/>'
def globe(x,y,size,col):
 return f'<g transform="translate({x} {y}) scale({size/48})" fill="none" stroke="{col}" stroke-width="3.3"><circle cx="24" cy="24" r="21"/><ellipse cx="24" cy="24" rx="10" ry="21"/><path d="M3 24H45M7 11Q24 17 41 11M7 37Q24 31 41 37"/></g>'
def cursor(tx,ty,s,reverse=False):
 # A folded pointer, print-style lower edge and three short click lines.
 outline='M0 0 L224 114 L129 134 L182 219 L134 248 L81 161 L23 233 Z'
 side='M0 0 L23 233 L81 161 L134 248 L182 219 L170 236 L122 265 L71 181 L11 250 L-12 17 Z'
 color='#062F2D';face=white if reverse else teal
 edge='#94CCBC' if reverse else '#7FB4A7'
 strokeopt=f'stroke="{color}" stroke-width="6" '+cap
 body=path(side,edge,strokeopt)+path(side,'url(#edge)')
 body+=path('M129 134L224 114L212 131L138 147Z',edge,strokeopt)
 body+=path(outline,face,strokeopt)
 body+=path('M0 0 L129 134 L182 219 L134 248 L81 161 L23 233Z','#D5EAE5' if reverse else '#0C625B')
 body+=stroke(outline,color,6,cap)
 body+=stroke('M-32 -32l-43 -43M-45 11l-47 4M14 -42l6 -48',white if reverse else teal,9,cap)
 return g('pointer',body,f'transform="translate({tx} {ty}) scale({s}) rotate(-7)"')
def footer(h,dark,k):
 t=h==1920
 grid=rect(0,h-560,1080,560,'url(#dots)','mask="url(#dotmask)" opacity=".46"')
 # The pointer moves closer to the answer as the visitor finds the contact link.
 tx,ty,zoom,loop={
  'cover':(602,1180,1.65,0) if t else (650,904,1.25,0),
  'identity':(787,1190,1.03,1) if t else (811,880,.89,1),
  'offer':(682,1245,1.05,2) if t else (724,953,.91,2),
  'contact':(729,1290,1.08,3) if t else (808,956,.9,3),
  'invitation':(720,1350,1.10,4) if t else (734,973,.93,4)
 }[k]
 v=ty+zoom*203
 ex=tx+zoom*145
 if loop==0:
  trace=f'M-40 {h-145}C170 {h-97} 523 {v-183} 333 {v-220}C110 {v-257} 238 {h+94} {ex} {v}'
 elif loop==1:
  trace=f'M-30 {h-145}C161 {h-289} 433 {h-172} 530 {h-137}S970 {h-57} {ex} {v}'
 elif loop==2:
  trace=f'M-42 {h-50}C211 {h-77} 303 {h-393} 433 {h-217}S799 {h+1} {ex} {v}'
 elif loop==3:
  trace=f'M-30 {h-144}C230 {h-235} 556 {h-43} 721 {h-85}Q943 {h-136} {ex} {v}'
 else:
  trace=f'M-45 {h-141}C164 {h-54} 522 {h-351} 329 {h-362 if t else h-288} C103 {h-366 if t else h-228} 343 {h+162} {ex} {v}'
 trail=stroke(trace,'#A3CDC2' if dark else '#58978E',5,cap+' stroke-dasharray="11 16"')
 return g('page-foot',grid+g('journey',trail)+cursor(tx,ty,zoom,dark))
def lines(words,x,y,size,step,weight,col,spacing=-.04):
 return ''.join(text(v,x,y+j*step,size,weight,col,spacing) for j,v in enumerate(words))
def index(i,x,y):
 return g('index', ''.join(rect(x,y+32*j,40 if i==j+1 else 24,10,orange if i==j+1 else '#AFD1CB') for j in range(3))+text(f'0{i}',x+56,y+68,82,670,teal,-.048))
def source(x,y,label):
 return g('credit',globe(x,y-37,44,teal)+text(label,x+64,y,40,560,teal,-.015))
def draw(t,k,status):
 h=1920 if t else 1350
 x=120 if t else 88
 r=1080-x
 dark=k=='cover'
 layers=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="{h}" viewBox="0 0 1080 {h}" role="img" aria-label="Corex website test · {k}">',defs]
 add=layers.append
 add(g('paper',rect(0,0,1080,h,teal if dark else white)))
 add(footer(h,dark,k))
 if dark:
  y=342 if t else 186
  add(g('topic',globe(x,y-43,52,white)+text('Your website',x+72,y,46,610,white,-.025)+rule(x,y+55,r,'#427B74',2)))
  base=y+(230 if t else 194)
  add(g('start-index',rect(x,base-65,12,78,orange)))
  add(g('headline',lines(['Can visitors','answer these','three questions?'],x+44,base,88,98,755,white,-.035)))
  add(g('challenge',text('Give someone your phone.',x+44,base+344,46,450,pale,-.023)+text('No hints.',x+44,base+410,46,720,white,-.023)))
 elif k=='invitation':
  y=298 if t else 120
  add(logo(x,y,468 if t else 420))
  add(g('separator',rule(x,y+(238 if t else 190),r)))
  base=y+(428 if t else 342)
  add(g('headline',lines(['Let’s talk about','your website.'],x,base,88,96,740,teal)))
  if status:
   add(g('cta',rect(x,base+310,11,86,orange)+text('Reply',x+41,base+380,70,540,ink,-.04)+text('WEBSITE',x+256,base+380,76,790,teal,-.04)))
  else:
   by=base+(282 if t else 232)
   add(g('channel',text('WhatsApp',x,by,44,580,ink,-.02)))
   add(g('cta',text('Message',x,by+90,51,540,ink,-.033)+text('WEBSITE',x+222,by+90,57,800,teal,-.032)+rect(x+225,by+109,242,9,orange)))
   add(g('domain',text('•',x+498,by+88,45,480,teal)+text('corexlr.com',x+546,by+90,47,590,ink,-.031)))
   add(g('phone',text('+231 770 021 026',x,by+225,61,670,teal,-.02)))
 else:
  i=['identity','offer','contact'].index(k)+1
  # Pale question strip and separate white area for source excerpts.
  split=716 if t else 454
  add(g('question-paper',rect(0,0,1080,split,pale)))
  add(index(i,x,313 if t else (212 if i==1 else 170)))
  qx=x if t else x+204
  base=549 if t else 235
  ask=[['Who are you?'],['What do you','offer?'],['How do I','contact you?']][i-1]
  add(g('headline',lines(ask,qx,base+(44 if i==1 else 0),88,94,740,teal,-.038)))
  a=x if t else qx
  if i==1:
   y=split+(176 if t else 141)
   add(g('identity',proof('identity',a,y,740 if t else 650)))
   add(source(a,y+(304 if t else 267),'Corex homepage'))
  elif i==2:
   y=split+(194 if t else 164)
   add(g('quotation',lines(['Software for schools,','clinics and businesses.'],a,y,64 if t else 60,82 if t else 75,550,ink,-.024)))
   add(source(a,y+(185 if t else 172),'Corex homepage'))
  else:
   y=split+(74 if t else 28)
   a=x if t else qx
   add(g('path',stroke(f'M{a+27} {y+97} h-24 v199 h24','#518980',4,cap)))
   add(proof('contact',a+31,y,343))
   add(proof('whatsapp',a+55,y+230,770 if t else 643))
   add(source(a,y+464,'Corex website'))
 add('</svg>')
 return ''.join(layers)
jobs={'feed':['cover','identity','offer','contact','invitation'],'reels':['cover','identity','offer','contact','invitation'],'status':['cover','contact','invitation']}
def render():
 qa={}
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--disable-dev-shm-usage'])
  for fmt,seq in jobs.items():
   t=fmt!='feed';status=fmt=='status'
   h=1920 if t else 1350
   page=b.new_page(viewport=dict(width=1080,height=h))
   for i,k in enumerate(seq):
    name=f'{fmt}-{i:02d}-{k}'
    if len(sys.argv)>1 and not any(a in name for a in sys.argv[1:]):continue
    art=draw(t,k,status)
    src=P/'svg'/(name+'.svg');src.write_text(art)
    page.set_content('<style>body{margin:0}</style>'+art)
    page.evaluate('document.fonts.ready')
    assert page.evaluate('document.fonts.check("700 60px Inter")')
    qa[name]=page.locator('text,[data-proof],#owner-logo').evaluate_all('''els=>els.map(el=>{let {x,y,right,bottom}=el.getBoundingClientRect();if(el.tagName.toLowerCase()==='svg'){x=+el.getAttribute('x');y=+el.getAttribute('y');right=x+(+el.getAttribute('width'));bottom=y+(+el.getAttribute('height'))}return [el.textContent || el.id,...[x,y,right,bottom].map(Math.round)]})''')
    for label,x,y,rx,by in qa[name]:
     assert (120 if t else 80)<=x<rx<=(960 if t else 1000) and (250 if t else 96)<=y<by<=h-(502 if t else 248),(name,label,x,y,rx,by)
    print(name,'verified',flush=True)
    page.screenshot(path=str(P/'png'/(name+'.png')))
    with Image.open(P/'png'/(name+'.png')) as im:
     im.resize((360,h//3),Image.Resampling.LANCZOS).save(P/'review/phone'/(name+'.png'))
   page.close()
  b.close()
 if len(sys.argv)==1:(P/'review/bounds.json').write_text(json.dumps(qa,indent=1)+'\n')
if __name__=='__main__':render()
