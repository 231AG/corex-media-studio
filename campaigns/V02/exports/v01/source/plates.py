"""Isolate approved artwork groups using the local Inkscape renderer and Inter."""
import os, hashlib, tempfile, subprocess
from pathlib import Path
from functools import lru_cache
import xml.etree.ElementTree as ET
from PIL import Image

BASE=Path(__file__).resolve().parents[1]
ROOT=BASE.parents[3]
ART=BASE.parents[1]/'infographics/v02'
FONT=next((ROOT/'brand/fonts').glob('*.ttf'))
CACHE=ROOT/'.cache/v02-motion'
CACHE.mkdir(exist_ok=True,parents=True)
NAMES=['','01-a-visibility','02-paperwork','03-one-system','04-expense','05-invitation','01-b-reporting','01-c-channels']

@lru_cache(None)
def layer(i,name,placement="portrait"):
    src=ART/'svg'/f'{placement}-{NAMES[i]}.svg'
    raw=src.read_bytes()
    target=CACHE/(hashlib.sha256(raw+name.encode()).hexdigest()+'.png')
    if not target.exists():
        tree=ET.fromstring(raw)
        for obj in list(tree):
            if obj.tag.endswith('}style') or (obj.tag.endswith('}g') and obj.get('id')!=name):
                tree.remove(obj)
        with tempfile.TemporaryDirectory(dir=CACHE) as tmp:
            p=Path(tmp)
            (p/'src.svg').write_bytes(ET.tostring(tree))
            (p/'fonts.conf').write_text(f'<fontconfig><dir>{FONT.parent}</dir><cachedir>{tmp}/cache</cachedir></fontconfig>')
            env=dict(os.environ,FONTCONFIG_FILE=str(p/'fonts.conf'),XDG_CACHE_HOME=tmp,INKSCAPE_PROFILE_DIR=tmp)
            subprocess.run(['inkscape',str(p/'src.svg'),'--export-filename='+str(p/'out.png')],env=env,check=True,capture_output=True)
            (p/'out.png').replace(target)
    im=Image.open(target).convert('RGBA')
    box=im.getbbox()
    assert box,(i,name)
    return im.crop(box),box[0],box[1]

if __name__=='__main__':
    for placement in ['feed','portrait']:
      for i,n in enumerate(NAMES[1:],1):
        tree=ET.parse(ART/'svg'/f'{placement}-{n}.svg')
        for g in tree.getroot():
            if g.tag.endswith('}g'):
                name=g.get('id')
                im,x,y=layer(i,name,placement)
                print(placement,i,name,x,y,*im.size,flush=True)
