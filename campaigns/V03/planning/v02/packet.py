"""Owner storyboard and still layout sheets, no video."""
import io,json,zipfile
from pathlib import Path
import fitz
from PIL import Image,ImageDraw,ImageFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.utils import simpleSplit
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from fontTools.ttLib import TTFont as Font
from fontTools.varLib.instancer import instantiateVariableFont
P=Path(__file__).resolve().parent
font=P.parents[3]/'brand/fonts/Inter[opsz,wght].ttf'
for k,w in [('Regular',450),('Bold',720)]:
    f=instantiateVariableFont(Font(font),{'opsz':17,'wght':w})
    for n in f['name'].names:
        if n.nameID in (4,6):n.string=('College-'+k).encode(n.getEncoding())
    b=io.BytesIO()
    f.save(b)
    b.seek(0)
    pdfmetrics.registerFont(TTFont(k,b))
teal='#064843';ink='#173532';mid='#365e5b';pale='#e8f2ef';orange='#ef6c2f'
names=['The question','Admission','The discovery','The match','The invitation']
times=['0–4 s','4–9 s','9–15 s','15–21.5 s','21.5–27.1 s']
voices=['Why is History of Liberia on my transcript?',
        'The answer starts at admission, when the registrar selects the student’s program.',
        'Look under program requirements. There it is: HIST 101, History of Liberia.',
        'Now check the transcript. Same course code. Same title.',
        'Want to try it yourself? Message COLLEGE on WhatsApp.']
reply='Want to try it yourself? Reply COLLEGE.'
notes=['Start on the real transcript. Draw the bracket as the student says “History of Liberia.”',
       'Show the Program selector without clicking. This blank form is a separate registrar example.',
       'Move from the heading to the course. Pause after “There it is.” The bracket lands just before the code.',
       'Cut both the heading and row together. One soft page turn. Hold the bracket still so the match is visible on mute.',
       'Leave the logo and invitation still for all 5.6 seconds.']
def font_at(px,b=True):
    f=ImageFont.truetype(str(font),px)
    f.set_variation_by_axes([16,720 if b else 480])
    return f
def draw_grid(vert):
    label='vertical' if vert else 'feed'
    heights=640 if vert else 450
    w=1160
    pitch=heights+75
    image=Image.new('RGB',(w,143+pitch*2),pale)
    draw=ImageDraw.Draw(image)
    def text(x,y,s,size,b=True,color=teal):
        draw.text((x,y),s,fill=color,font=font_at(size,b),anchor='lt')
    text(25,22,'COREX     /     V03      •      GATE C     /     02',20)
    text(25,59,'One line has a history',39)
    text(768,30,'Reels + Status' if vert else 'Facebook + LinkedIn',30)
    text(768,74,('9:16' if vert else '4:5')+'    /    27.1 seconds',23,False)
    for i in range(6):
        x=22+378*(i%3);y=137+(i//3)*pitch
        if i==5 and not vert:
            text(x+21,y+84,'The visual match',30)
            text(x+21,y+150,'HIST 101 stays in place',25,False)
            text(x+21,y+185,'as the requirements',25,False)
            text(x+21,y+220,'page cuts to the',25,False)
            text(x+21,y+255,'academic transcript.',25,False)
            continue
        title=names[i] if i<4 else ('Reels' if vert and i==4 else 'Status' if vert else 'Invitation')
        text(x,y,'0'+str(min(i+1,5))+'   '+title,22)
        duration=times[min(i,4)]
        draw.text((x+360,y),duration,fill=mid,font=font_at(21,False),anchor='rt')
        fname='status-05' if i==5 else label+'-0'+str(i+1)
        image.paste(Image.open(P/'phone'/(fname+'.png')),(x,y+38))
    image.save(P/(label+'-preview.png'))
for t in [False,True]:draw_grid(t)
doc=P/'V03-Gate-C-v02.pdf'
W,H=552,850
c=Canvas(str(doc),pagesize=(W,H),invariant=1)
c.setTitle('One line has a history   /   V03  •  Gate C  •  v02')
c.setAuthor('Corex Media Studio')
def rect(x,y,w,h,col):
    c.setFillColor(col);c.rect(x,H-y-h,w,h,stroke=0,fill=1)
def tx(s,x,y,sz=12,b=False,col=ink,width=0):
    style='Bold' if b else 'Regular'
    c.setFont(style,sz)
    c.setFillColor(col)
    for ln in simpleSplit(s,style,sz,width or W-26-x):
        c.drawString(x,H-y,ln)
        y+=sz*1.24
    return y
rect(0,0,W,6,teal)
tx('COREX   /   COLLEGE & UNIVERSITY',24,34,10,True,teal)
tx('V03    /    GATE C    /    v02',386,34,10,True,teal)
tx('One line has a history',24,74,26,True,teal)
tx('27.1 seconds    /    5 scenes    /    Voice A    /    Static storyboard for approval',24,100,12,True,mid)
for i in range(5):
    y=122+124*i
    rect(24,y,504,1,'#c0d8d1')
    c.drawImage(str(P/'layouts'/('feed-0'+str(i+1)+'.png')),24,H-y-114,83,103.75)
    tx(times[i]+'     /     '+names[i].upper(),124,y+21,11,True,teal)
    end=tx('“'+voices[i]+'”',124,y+44,14,True)
    if i==4:end=tx('Status    “'+reply+'”',124,end+2,12,True,teal)
    end=tx(notes[i],124,end+5,11.8,False,mid)
    assert end<=y+127,(i,end-y)
rect(24,748,504,75,pale)
tx('What to listen for',36,770,12,True,teal)
tx('Voice A says the letters H, I, S, T, then “one oh one”. Music and the single page turn are planned for production. Both sample reads follow the full picture clock.',36,792,11.4,False,mid,481)
c.showPage()
for name in ['feed','vertical']:
    f=P/(name+'-preview.png')
    w,h=Image.open(f).size
    c.setPageSize((w/2,h/2))
    c.drawImage(str(f),0,0,w/2,h/2)
    c.showPage()
c.save()
with fitz.open(doc) as out:
    assert len(out)==3
    for i,page in enumerate(out):page.get_pixmap(matrix=fitz.Matrix(1.2,1.2)).save('/workspace/scratch/v3cr/p'+str(i)+'.png')
with zipfile.ZipFile(P/'V03-review-v02.zip','w',compression=zipfile.ZIP_DEFLATED) as z:
    for file in [doc,*sorted(P.glob('*-preview.png')),*sorted(P.glob('voice-*.mp3')),*sorted(P.glob('*.srt')),*sorted((P/'layouts').glob('*.png'))]:
        z.write(file,file.relative_to(P))
