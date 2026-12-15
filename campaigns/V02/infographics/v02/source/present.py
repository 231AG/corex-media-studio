"""Prepare the static review presentation and the portable full-resolution artwork archive."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

from PIL import Image, ImageDraw, ImageFont
from reportlab.pdfgen.canvas import Canvas
from build import FONT_DIR, HERE, SCENES, frames

NAMES={'01-a-visibility':'A · Visibility','01-b-reporting':'B · Reporting','01-c-channels':'C · Payment channels',
       '02-paperwork':'Scattered records','03-one-system':'One system','04-expense':'Fuel expense','05-invitation':'Try the demo'}
FONT=next(FONT_DIR.glob('*.ttf'))
REVIEW=HERE/'review'


def review_pdf():
    out=Canvas(str(REVIEW/'V02-refined-keyframes.pdf'),invariant=True,pageCompression=1)
    out.setTitle('Corex Finance · Refined static keyframes')
    for placement,scene,stem in frames():
        w,h=(360,450) if placement=='feed' else (360,640)
        out.setPageSize((w,h))
        out.bookmarkPage(stem)
        out.addOutlineEntry(f'{placement.capitalize()} / {NAMES[scene]}',stem)
        out.drawImage(str(HERE/'png'/f'{stem}.png'),0,0,width=w,height=h)
        out.showPage()
    out.save()


def contact_sheet():
    surface=Image.new('RGB',(1612,1708),'#F3F3ED')
    pen=ImageDraw.Draw(surface)
    def txt(x,y,copy,size,color='#173532'):
        pen.text((x,y),copy,font=ImageFont.truetype(str(FONT),size),fill=color)
    def plate(x,y,placement,scene,caption,w):
        im=Image.open(HERE/'png'/f'{placement}-{scene}.png').convert('RGB')
        h=round(im.height*w/im.width)
        surface.paste(im.resize((w,h),Image.Resampling.LANCZOS),(x,y))
        txt(x,y+h+9,caption,18)
    txt(32,22,'Corex Finance   /   Refined static keyframes',39)
    txt(32,88,'Facebook and LinkedIn feed',23)
    for i,scene in enumerate(SCENES[:5]):
        plate(32+312*i,128,'feed',scene,NAMES[scene],292)
    txt(32,552,'Reels and WhatsApp Status',23)
    for i,scene in enumerate(SCENES[:5]):
        plate(32+312*i,596,'portrait',scene,'Reels ending' if i==4 else NAMES[scene],278)
    txt(32,1162,'Alternate openings and Status ending',23)
    for i,(placement,scene,label) in enumerate([
        ('feed',SCENES[5],'B · Feed'),('portrait',SCENES[5],'B · Portrait'),
        ('feed',SCENES[6],'C · Feed'),('portrait',SCENES[6],'C · Portrait'),('status',SCENES[4],'Status ending')]):
        plate(32+312*i,1212,placement,scene,label,249)
    surface.save(REVIEW/'V02-contact-sheet.jpg',quality=94,subsampling=0)


def artwork_zip():
    with ZipFile(HERE/'V02-refined-artwork.zip','w',ZIP_DEFLATED) as archive:
        for _,_,stem in frames():
            for ext in ('png','svg'):
                path=HERE/ext/f'{stem}.{ext}'
                archive.write(path,path.relative_to(HERE))
        archive.write(FONT_DIR/'OFL.txt','font/OFL.txt')
        archive.write(FONT,'font/Inter.ttf')
        archive.writestr('READ-ME.txt','V02 Corex Finance / Gate 2 review\nChoose A, B or C for frame 01. Use shared scenes 02 through 05 in that format. Status uses portrait 01–04 followed by status-05. Full-resolution PNGs are in png/. Layered SVGs embed their source images for editing. The studio Inter font and license are included.\n')


if __name__=='__main__':
    REVIEW.mkdir(exist_ok=True)
    review_pdf()
    contact_sheet()
    artwork_zip()
