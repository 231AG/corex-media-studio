"""Package approved-for-review PNGs as a phone-readable storyboard and three placement folders."""
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile, ZIP_STORED
import json
import fitz
from PIL import Image

ROOT=Path(__file__).resolve().parent
REPO=ROOT.parents[3]
OUT=ROOT/'review'
PICS=ROOT/'png'
SERIES=['01-books','02-one-school','03-parent','04-paper-to-screen','05-laptop','06-fees','07-attendance','08-grades','09-action']
LABELS=['Three record books','One school','A parent’s question','Paper into the system','The High School demo','Fees','Attendance','Grades','Try the live demo']
TEAL=(.025,.25,.23)
INK=(.12,.23,.21)
MUTED=(.28,.38,.35)
FONT=next((REPO/'brand/fonts').glob('*.ttf'))
DATA=json.loads((ROOT/'audio-guide/timing-v01.json').read_text())
TIMES=[cue['from_s'] for cue in DATA['visual_cues'][:len(SERIES)]]+[DATA['picture_duration_s']]
def path(stem,ratio):
    return PICS/f'{stem}_{ratio}.png'
def pdf_text(pg,x,y,content,size,color=INK):
    pg.insert_text((x,y),content,fontname='InterReview',fontfile=str(FONT),fontsize=size,color=color)
def add_page(doc,heading,sub,w=760,h=710):
    pg=doc.new_page(width=w,height=h)
    pg.draw_line((36,30),(w-36,30),color=TEAL,width=1)
    pdf_text(pg,36,52,'Corex Digital Solutions   /   High School Management System',11,MUTED)
    pdf_text(pg,36,94,heading,30,TEAL)
    pdf_text(pg,36,121,sub,13,MUTED)
    return pg
def picture(pg,photo,rect):
    with Image.open(photo) as im:
        buf=BytesIO();im.convert('RGB').save(buf,'JPEG',quality=91,subsampling=0,optimize=True)
    pg.insert_image(rect,stream=buf.getvalue(),keep_proportion=True)
def fit_png(pdf):
    pg=add_page(pdf,'The static keyframes','Feed sequence   ·   V01 v03   ·   Gate 2 review',760,1040)
    for i,stem in enumerate(SERIES):
        col,row=i%3,i//3
        x,y=36+col*232,143+row*288
        picture(pg,path(stem,'4x5'),fitz.Rect(x,y,x+209,y+261.25))
        pdf_text(pg,x,y+275,f'{i+1:02}   {LABELS[i]}',11)
    pdf_text(pg,36,1020,'The following pages show each feed and vertical frame side by side. The last page compares the two closing invitations.',10,MUTED)
def main():
    OUT.mkdir(exist_ok=True)
    doc=fitz.open(); fit_png(doc);toc=[[1,'Feed sequence',1]]
    for i,(stem,label) in enumerate(zip(SERIES,LABELS)):
        detail=f'{TIMES[i]:.2f}–{TIMES[i+1]:.2f} s   ·   Voice A timing guide'
        if i==8:detail='20.00–26.00 s   ·   Settled card from 20.40 s, giving 5.60 seconds to read'
        pg=add_page(doc,label,detail)
        # The vertical image stays at full phone height on the spread.
        for x,w,h,tag,ratio in [(36,345,431.25,'Facebook / LinkedIn feed    4:5','4x5'),(423,282,501.33,'Vertical Reels    9:16','9x16')]:
            pdf_text(pg,x,154,tag,12,TEAL)
            picture(pg,path(stem,ratio),fitz.Rect(x,173,x+w,173+h))
        toc.append([1,label,len(doc)])
    pg=add_page(doc,'WhatsApp Status','Frames 1–8 share the vertical artwork. The final frame invites a reply.')
    for x,n,tag in [(43,'09-action','Reels · Message SCHOOL'),(420,'09-action-status','Status · Reply SCHOOL')]:
        pdf_text(pg,x,154,tag,12,TEAL)
        picture(pg,path(n,'9x16'),fitz.Rect(x,173,x+282,674.33))
    toc.append([1,'Status closing variation',len(doc)])
    doc.set_toc(toc)
    doc.set_metadata({'title':'Corex High School · V01 v03 static keyframes','author':'Corex Digital Solutions'})
    doc.subset_fonts(); doc.save(OUT/'COREX_V01_v03_keyframes.pdf',deflate=True,garbage=4);doc.close()
    # All three placement folders are complete, including shared vertical shots.
    with ZipFile(OUT/'COREX_V01_v03_full-resolution-PNGs.zip','w',compression=ZIP_STORED) as archive:
        for folder,ratio in [('Feed-4x5','4x5'),('Reels-9x16','9x16'),('WhatsApp-Status-9x16','9x16')]:
            for i,stem in enumerate(SERIES):
                selected='09-action-status' if folder.startswith('WhatsApp') and i==8 else stem
                archive.write(path(selected,ratio),f'{folder}/{selected}.png')
if __name__=='__main__':main()
