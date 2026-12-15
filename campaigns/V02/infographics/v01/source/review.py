"""Build the owner's phone-friendly PDF and contact sheet from the actual PNGs."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from reportlab.pdfgen.canvas import Canvas

HERE=Path(__file__).resolve().parent.parent
ROOT=HERE.parents[3]
FONT=next((ROOT/'brand/fonts').glob('*.ttf'))
NAMES=['hook','papers','solution','demo','cta']
TITLES=['The question','The paperwork','One ledger','The transaction','The invitation']


def frames():
    for placement in ['feed','portrait','status']:
        for i,name in enumerate(NAMES,1):
            if placement!='status' or i==5:
                yield placement,i,HERE/'png'/f'{placement}-{i:02d}-{name}.png'


def reviewer_pdf():
    out=Canvas(str(HERE/'review/V02-static-review.pdf'),pageCompression=1,invariant=True)
    out.setTitle('Corex Finance · V02 · Static artwork')
    for placement,i,p in frames():
        width,height=(360,450) if placement=='feed' else (360,640)
        out.setPageSize((width,height))
        key=p.stem
        out.bookmarkPage(key)
        out.addOutlineEntry(f'{placement.capitalize()} · {TITLES[i-1]}',key)
        out.drawImage(str(p),0,0,width=width,height=height,mask='auto')
        out.showPage()
    out.save()


def contact_sheet():
    bg='#F6F7F3'
    sheet=Image.new('RGB',(1548,1084),bg)
    draw=ImageDraw.Draw(sheet)
    large=ImageFont.truetype(str(FONT),34)
    small=ImageFont.truetype(str(FONT),19)
    draw.text((32,19),'Corex Finance     /     V02 static artwork',font=large,fill='#173532')
    draw.text((32,73),'Facebook and LinkedIn feed',font=small,fill='#365D56')
    draw.text((32,475),'Reels and WhatsApp Status',font=small,fill='#365D56')
    for placement,i,p in frames():
        col=i-1 if placement!='status' else 5
        x=32+col*250
        y=112 if placement=='feed' else 514
        img=Image.open(p).convert('RGB')
        img.thumbnail((234,420),Image.Resampling.LANCZOS)
        sheet.paste(img,(x,y))
        label=TITLES[i-1] if placement!='status' else 'Status ending'
        if i==5 and placement=='portrait':label='Reels ending'
        draw.text((x,y+img.height+9),label,font=small,fill='#365D56')
    sheet=sheet.crop((0,0,1548,993))
    sheet.save(HERE/'review/contact-sheet.jpg',quality=95,subsampling=0)


if __name__=='__main__':
    reviewer_pdf()
    contact_sheet()
