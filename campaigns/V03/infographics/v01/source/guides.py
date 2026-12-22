"""Generate internal overlay checks. These guides stay out of the review exports."""
from PIL import Image,ImageDraw
from pathlib import Path
base=Path(__file__).resolve().parent.parent/'review'
for fmt in ['feed','vertical','status']:
 files=sorted((base/'phone').glob(fmt+'*.png'))
 h=450 if fmt=='feed' else 640
 spread=Image.new('RGB',(len(files)*364,h),'#fff')
 for j,f in enumerate(files):
  im=Image.open(f).convert('RGB')
  x,y,right,bottom=(27,32,333,418) if fmt=='feed' else (40,84,320,523)
  d=ImageDraw.Draw(im,'RGBA')
  for area in [(0,0,360,y),(0,bottom,360,h),(0,y,x,bottom),(right,y,360,bottom)]:d.rectangle(area,fill=(5,22,40,105))
  d.rectangle((x,bottom-50,right,bottom),fill='#173532')
  for k in range(2):
   d.rounded_rectangle((x+30+20*k,bottom-39+20*k,right-30-20*k,bottom-32+20*k),3,'#edf6f4')
  spread.paste(im,(j*364,0))
 spread.save(base/(fmt+'-guides.png'))
