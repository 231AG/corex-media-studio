"""Package only reviewed artwork. Keep the Gate A manifest immutable."""
import json,hashlib,zipfile,io,xml.etree.ElementTree as tree,base64
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import fitz
from artwork import P,B,jobs
Q=P/'review'
paths={fmt:[P/'png'/f'{fmt}-{i:02d}-{k}.png' for i,k in enumerate(seq)] for fmt,seq in jobs.items()}
def font(size,weight):
 f=ImageFont.truetype(str(B/'fonts/Inter[opsz,wght].ttf'),size)
 f.set_variation_by_axes([18,weight])
 return f
def put(im,xy,txt,sz,wt=620,color='#064843'):
 ImageDraw.Draw(im).text(xy,txt,font=font(sz,wt),fill=color,anchor='lt')
def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def readpng(file):
 with Image.open(file) as im:
  im.load()
  return im.convert('RGB')
def validate():
 boxes=json.loads((Q/'bounds.json').read_text())
 for fmt,files in paths.items():
  t=fmt!='feed'
  for f in files:
   assert readpng(f).size==(1080,1920 if t else 1350)
   root=tree.parse(P/'svg'/(f.stem+'.svg')).getroot()
   for el in root.iter():
    if 'data-proof' in el.attrib or el.get('id')=='owner-logo':
     expected=B/'Corex-Digital-Solutions-owner-original.jpg' if el.get('id')=='owner-logo' else P/'evidence'/(el.get('data-proof')+'.png')
     assert base64.b64decode(el[0].attrib['href'].split(',')[1])==expected.read_bytes()
   for label,x,y,rx,by in boxes[f.stem]:
    assert (120 if t else 80)<=x<rx<=(960 if t else 1000) and (250 if t else 96)<=y<by<=(1418 if t else 1102)
   if 'invitation' in f.name:
    copy=' '.join(label for label,*_ in boxes[f.stem])
    assert 'corexlr.com' in copy
    assert ('Reply COLLEGE' in copy and '+231' not in copy) if fmt=='status' else ('COLLEGE' in copy and '+231 770 021 026' in copy)
 print('13 outputs and safe boundaries passed. All sources and logo match byte for byte.')
def sheet():
 # Wide contact sheet at 360 px per tile, plus compact mobile-friendly proof strips.
 w=1960
 im=Image.new('RGB',(w,2168),'#e5eeeb')
 put(im,(44,36),'V03    /    College & University',44,740)
 put(im,(1545,46),'GATE B     /     ARTWORK   01',24)
 for fmt,y,name in [('feed',140,'01    Facebook + LinkedIn     /     4:5'),('vertical',674,'02    Reels     /     9:16'),('status',1398,'03    WhatsApp Status     /     9:16')]:
  put(im,(44,y),name,29)
  for i,f in enumerate(paths[fmt]):
   im.paste(readpng(Q/'phone'/f.name),(44+i*378,y+54))
  if fmt!='vertical':
   gap=18
   ff=paths[fmt]
   grid=Image.new('RGB',((360+gap)*3+gap,(450+gap)*2+gap if fmt=='feed' else 640+2*gap),'#e5eeeb')
   for j,file in enumerate(ff):
    grid.paste(readpng(Q/'phone'/file.name),(gap+(j%3)*(360+gap),gap+(j//3)*(450+gap)))
   if fmt=='feed':
    put(grid,(798,539),'V03   /   COREX',22,680)
    put(grid,(798,603),'College &',48,740)
    put(grid,(798,661),'University',48,740)
    put(grid,(798,773),'Facebook + LinkedIn',24,560)
    put(grid,(798,816),'1080 × 1350',24,560)
   grid.save(Q/(fmt+'-preview.png'))
 put(im,(1256,1634),'One line has',66,740)
 put(im,(1256,1715),'a history.',66,740)
 put(im,(1256,1845),'HIST 101    /    History of Liberia',28)
 im.save(Q/'V03-contact-sheet.png')
def pdf():
 doc=fitz.open()
 toc=[]
 for fmt,files in paths.items():
  toc.append([1,{'feed':'Facebook and LinkedIn','vertical':'Vertical','status':'WhatsApp Status'}[fmt],len(doc)+1])
  for f in files:
   a,b=readpng(f).size
   page=doc.new_page(width=a/2,height=b/2)
   page.insert_image(page.rect,filename=str(f))
   toc.append([2,f.stem.split('-')[-1].capitalize(),len(doc)])
 doc.set_toc(toc)
 doc.set_metadata(dict(title='V03  /  College & University  /  Static review',author='Corex Media Studio'))
 doc.save(Q/'V03-artwork.pdf',garbage=4,deflate=True,no_new_id=True)
 doc.close()
 with fitz.open(Q/'V03-artwork.pdf') as d:
  assert len(d)==13
  for page,f in zip(d,sum(paths.values(),[])):
   pix=page.get_pixmap(matrix=fitz.Matrix(2,2))
   assert pix.samples==readpng(f).tobytes(),f
 print('All 13 PDF pages reproduce the PNGs at full resolution.')
def bundle(filename,entries):
 with zipfile.ZipFile(P/filename,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
  for f,n in entries:
   inf=zipfile.ZipInfo(n,(2026,12,20,0,0,0));inf.compress_type=zipfile.ZIP_DEFLATED
   z.writestr(inf,f.read_bytes())
 with zipfile.ZipFile(P/filename) as z:
  assert z.testzip() is None
  assert len(z.namelist())==len(entries)
 print(filename,len(entries))
if __name__=='__main__':
 validate();sheet();pdf()
 bundle('V03-PNG.zip',[(f,fmt+'/'+f.name) for fmt,files in paths.items() for f in files])
 bundle('V03-editable.zip',[(f,'svg/'+f.name) for f in sorted((P/'svg').glob('*.svg'))]+[(f,'evidence/'+f.name) for f in sorted((P/'evidence').glob('*png'))]+[(B/'fonts'/name,name) for name in ('Inter[opsz,wght].ttf','OFL.txt','SOURCE.txt')])
