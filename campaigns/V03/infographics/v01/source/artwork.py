"""Corex V03. Edit text or layers here and run python source/artwork.py."""
from pathlib import Path
from io import BytesIO
import html,base64,json,sys
from PIL import Image
from fontTools.ttLib import TTFont
from fontTools import subset
from playwright.sync_api import sync_playwright
from campus import campus
P=Path(__file__).resolve().parent.parent
B=P.parents[3]/'brand'
for d in ('png','svg','review/phone'): (P/d).mkdir(exist_ok=True,parents=True)
def uri(data,mime='image/png'):
 return 'data:'+mime+';base64,'+base64.b64encode(data).decode()
font=TTFont(B/'fonts/Inter[opsz,wght].ttf')
sf=subset.Subsetter();sf.populate(unicodes=[*range(32,127),183,8226,8217]);sf.subset(font)
buf=BytesIO();font.save(buf)
tt=uri(buf.getvalue(),'font/ttf')
jpeg=uri((B/'Corex-Digital-Solutions-owner-original.jpg').read_bytes(),'image/jpeg')
ink='#173532';teal='#064843';pale='#EDF6F4';orange='#EF6C2F'
build=campus()
defs=f'''<defs><style>@font-face{{font-family:Inter;src:url({tt});font-weight:100 900}}text{{font-family:Inter,sans-serif;font-optical-sizing:auto}}</style>
<linearGradient id="cloth"><stop stop-color="#042f2c"/><stop offset=".33" stop-color="#0a5953"/><stop offset=".87" stop-color="#064843"/><stop offset="1" stop-color="#042724"/></linearGradient>
<linearGradient id="gutter"><stop stop-color="#94aca5"/><stop offset=".21" stop-color="#c9d8d3"/><stop offset=".6" stop-color="#e6ece9"/><stop offset="1" stop-color="#fafbf7" stop-opacity="0"/></linearGradient>
<linearGradient id="sky" x1="0" x2="0" y1="0" y2="1"><stop stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#c5e4d9"/></linearGradient>
<pattern id="weave" width="5" height="6" patternUnits="userSpaceOnUse"><path d="M0 1H5 M2 0V6" stroke="#fff" opacity=".07"/><path d="M0 4H5" stroke="#001410" opacity=".14"/></pattern>
<filter id="shadow" x="-30%" y="-40%" width="160%" height="200%"><feDropShadow dx="0" dy="12" stdDeviation="14" flood-color="#0e3534" flood-opacity=".13"/></filter>
<pattern id="fine" patternUnits="userSpaceOnUse" width="8" height="8"><path d="M0 1H8" stroke="#064843" stroke-width="1.1" opacity=".17"/></pattern>
</defs>'''
def rect(x,y,w,h,c,other=''):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" {other}/>'
def path(d,c,other=''):return f'<path d="{d}" fill="{c}" {other}/>'
def stroke(d,c=teal,w=2,other=''):return path(d,'none',f'stroke="{c}" stroke-width="{w}" '+other)
def g(id,s,style=''):return f'<g id="{id}" {style}>{s}</g>'
def rule(x,y,xx,c='#a9c8c0',w=2):return stroke(f'M{x} {y}H{xx}',c,w)
def text(t,x,y,sz,b=600,c=ink,ls=-.018,anchor='start'):
 return f'<text x="{x}" y="{y}" font-size="{sz}" font-weight="{b}" fill="{c}" letter-spacing="{ls*sz:.2f}" text-anchor="{anchor}">{html.escape(t)}</text>'
def head(lines,x,y,size,step):
 return g('headline',''.join(text(t,x,y+i*step,size,770,teal if i>0 else ink,-.026) for i,t in enumerate(lines)))
def proof(name,x,y,w,crop=None):
 f=P/'evidence'/(name+'.png')
 a,h=Image.open(f).size
 k=w/(crop or a)
 return f'<svg id="source-{name}" data-proof="{name}" x="{x}" y="{y}" width="{w}" height="{k*h}" viewBox="0 0 {crop or a} {h}" overflow="hidden"><image href="{uri(f.read_bytes())}" width="{a}" height="{h}"/></svg>'
def logo(x,y,w):
 return f'<svg id="owner-logo" x="{x}" y="{y}" width="{w}" height="{w*236/660}" viewBox="77 262 660 236" overflow="hidden"><image href="{jpeg}" width="828" height="775"/></svg>'
def mark(x,y,h):
 return g('margin-index',stroke(f'M{x+19} {y}H{x}v{h}h19',orange,10,'stroke-linejoin="round" stroke-linecap="round"'))
def icon(kind,x,y,sz=64):
 d={'cap':'M3 24L33 10L63 24L33 38Z M14 30V46Q33 59 52 46V30 M62 25V43 M60 47H64',
 'person':'M23 35a11 11 0 1 0 0-22a11 11 0 1 0 0 22 M4 55q1-15 19-15q17 0 19 15 M51 15V35 M41 25H61',
 'book':'M32 18Q18 9 4 15V52Q18 46 32 55Q46 46 60 52V15Q46 9 32 18V55 M13 25L23 27M13 34L23 36M41 27L51 25M41 36L51 34',
 'pdf':'M13 6H40L53 19V58H13Z M39 6V20H53M22 30H44M22 39H44M22 48H36'}[kind]
 return g('editorial-icon',stroke(d,teal,4.4,'stroke-linejoin="round" stroke-linecap="round"'),f'transform="translate({x} {y}) scale({sz/66})"')
def binding(h,t):
 w=57 if t else 42
 return g('binding',rect(0,0,w,h,'url(#cloth)')+rect(0,0,w,h,'url(#weave)')+stroke(f'M{w-12} 0V{h}','#95b8a9',1.8,'stroke-dasharray="11 7" opacity=".7"')+rect(w,0,w*.91,h,'url(#gutter)'))
def city(h,t,kind):
 large=kind=='cover'
 scale=(1.145 if t else 1.015) if large else (1.12 if t else .92)
 if kind not in ['cover','invitation']:scale=.87 if t else .71
 if kind=='admission':scale=.84 if t else .70
 y=h-467*scale
 alpha=1 if large else (.94 if kind=='invitation' else .16)
 x=565-scale*540
 return g('campus',rect(0,y-90,1080,h-y+90,'url(#sky)')+rect(0,y+110,1080,h-y-110,'url(#fine)')+g('facade',build,f'transform="translate({x} {y}) scale({scale})"'),f'opacity="{alpha}"')
def sheet(x,y,w,h,fold=0):
 # The turned edge is part of the external paper, never inside the application.
 d=f'M{x} {y}h{w}v{h-fold}l{-fold} {fold}H{x}Z'
 return g('paper',path(d,'#fff','filter="url(#shadow)"')+path(d,'none','stroke="#d8e6e0" stroke-width="2"')+(path(f'M{x+w-fold} {y+h}v{-fold}h{fold}Z','#d9e9e3') if fold else ''))
def folio(t,k,sy,x,r):
 role='Registrar · Demo' if k=='admission' else 'Student · Demo'
 ic={'admission':'person','requirements':'book','transcript':'pdf','comparison':'book'}[k]
 return g('role',icon(ic,x,sy+14,61)+text(role,x+81,sy+62,44,620,teal,-.012)+logo(r-272,sy-3,272)+rule(x,sy+117,r))
def draw(t,k):
 h=1920 if t else 1350
 x=127 if t else 90
 r=950 if t else 990
 a=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="{h}" viewBox="0 0 1080 {h}">',defs,rect(0,0,1080,h,'#fff'),rect(0,0,1080,h,'#fdfbf5','opacity=".52"') if k=='cover' else '',city(h,t,k),binding(h,t)]
 add=a.append
 if k=='cover':
  y=277 if t else 108
  add(g('product',icon('cap',x,y-4,72)+text('Corex College & University',x+94,y+52,47,660,teal,-.012)+rule(x,y+104,r)))
  y=574 if t else 365
  add(head(['From admission','to transcript.'],x-3,y,108 if t else 119,116 if t else 126))
  cy=969 if t else 680
  add(g('opening-line',rule(x,cy-112,r)+rule(x,cy+112,r)+mark(x+3,cy-51,102)+g('course-pixels',proof('pdf-course',x+61,cy-(r-x-64)*.059,r-x-64),'style="mix-blend-mode:multiply"')))
 elif k=='invitation':
  y=300 if t else 110
  add(logo(x-6,y,475 if t else 395))
  add(rule(x,y+(225 if t else 182),r))
  add(head(['Try the','College demo.'],x-2,724 if t else 446,117 if t else 125,123 if t else 130))
  cy=1066 if t else 744
  if status:
   add(g('reply',mark(x+7,cy-79,116)+text('Reply COLLEGE',x+59,cy+9,86,760,teal,-.024)+text('corexlr.com',x+61,cy+119,58,550)))
  else:
   add(g('message',mark(x+7,cy-62,92)+text('Message ',x+50,cy+4,50 if t else 54,520)+text('COLLEGE',x+(272 if t else 288),cy+4,50 if t else 54,800,teal)+text('•',x+(521 if t else 558),cy+4,43,600,teal)+text('corexlr.com',x+(559 if t else 593),cy+4,49 if t else 53,620,teal)))
   add(text('WhatsApp +231 770 021 026',x+50,cy+99,52 if t else 56,570,ink,-.012))
 else:
  add(folio(t,k,260 if t else 102,x,r))
  lines={'admission':['Where the','record begins.'],'requirements':['Is this course','required?'],'transcript':['Same course.','On the transcript.'],'comparison':['Same course.','Two places.']}[k]
  f=100 if t else 109
  if k=='transcript': f=99 if t else 108
  if k=='admission': f=93 if t else 93
  add(head(lines,x-2,(535 if t else 341) if k!='admission' else (501 if t else 319),f,f+6))
  if k=='admission':
   add(g('guidance',text('Choose a program and a start term.',x,697 if t else 506,48 if t else 49,470,ink,-.013)))
   y=769 if t else 537
   w=818 if t else 864
   add(sheet(x-29,y,r-x+58,643 if t else 582,28))
   add(g('admit-heading',rect(x-27,y+2,r-x+54,124 if t else 93,'#f6faf9')+proof('admit',x+60,y+(20 if t else 9),464 if t else 420,1048)))
   add(proof('program-compact' if t else 'program',x+(3 if t else 18),y+(153 if t else 108),w))
   add(proof('start-term-compact' if t else 'start-term',x+(3 if t else 18),y+(402 if t else 341),w))
   add(mark(x+7,y+(37 if t else 23),46))
  elif k=='comparison':
   add(sheet(94,776,899,627,48))
   add(g('compare-one',text('Program requirements',x+43,884,46,620,teal,-.03)+proof('course',x+23,897,755)))
   add(rule(x+43,1089,r-40))
   add(g('compare-two',text('Academic transcript',x+43,1193,46,620,teal,-.03)+proof('pdf-course',x+43,1244,730)))
   add(mark(x+2,925,411))
  else:
   y=768 if t else 553
   w=r-x+60
   hh=524 if t else 416
   add(sheet(x-30,y,w,hh,54))
   if k=='requirements':
    add(rect(x-28,y+2,w-4,161 if t else 135,'#f6faf9'))
    add(proof('requirements',x+60,y+(39 if t else 26),640))
   else:
    add(proof('pdf-title',x+60,y+(33 if t else 21),596))
   add(rule(x+10,y+(164 if t else 138),r-10))
   cy=y+(321 if t else 261)
   add(mark(x+7,cy-51,102))
   ww=r-x-55
   if k=='requirements':add(proof('course',x+37,cy-(ww+1)*.104,ww+1))
   else:add(proof('pdf-course',x+61,cy-ww*.059,ww-9))
 add('</svg>')
 return ''.join(a)
jobs={'feed':['cover','admission','requirements','transcript','invitation'],'vertical':['cover','admission','requirements','transcript','invitation'],'status':['cover','comparison','invitation']}
def render():
 global status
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
    art=draw(t,k)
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
