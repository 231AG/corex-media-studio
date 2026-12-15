"""Render the approved Gate A layouts as portable, editable SVGs and full-size PNGs."""
import argparse
import base64
import os
import subprocess
import tempfile
from io import BytesIO
from pathlib import Path
from fontTools import subset
from fontTools.ttLib import TTFont

from layout import ROOT, cta, hook, solution

HERE=Path(__file__).resolve().parent.parent
FONT_DIR=ROOT/'brand/fonts'
FONT=next(FONT_DIR.glob('*.ttf'))
SCENES=['hook','papers','solution','demo','cta']


def font_style():
    font=TTFont(FONT,recalcTimestamp=False)
    options=subset.Options()
    options.flavor='woff'
    options.layout_features=['*']
    select=subset.Subsetter(options=options)
    select.populate(unicodes=list(range(32,256))+list(range(0x2000,0x2070)))
    select.subset(font)
    font.flavor='woff'
    buffer=BytesIO()
    font.save(buffer)
    data=base64.b64encode(buffer.getvalue()).decode()
    return f'<style>@font-face{{font-family:Inter;src:url(data:font/woff;base64,{data}) format("woff");font-weight:100 900}}</style>'


def inner(name,tall,status):
    if name=='papers':
        from papers import scene
        return scene(tall)
    if name=='demo':
        from proof import scene
        return scene(tall)
    if name=='cta':
        return cta(tall,status)
    return {'hook':hook,'solution':solution}[name](tall)


def render(names):
    prefix=font_style()
    for folder in ['svg','png']:
        (HERE/folder).mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        conf=Path(tmp)/'fonts.conf'
        conf.write_text(f'<fontconfig><dir>{FONT_DIR}</dir><cachedir>{tmp}/font-cache</cachedir></fontconfig>')
        env=dict(os.environ,FONTCONFIG_FILE=str(conf),XDG_CACHE_HOME=tmp,INKSCAPE_PROFILE_DIR=tmp)
        family=subprocess.check_output(['fc-match','-f','%{family}','Inter'],env=env,text=True)
        assert family.split(',')[0]=='Inter',family
        for variant in ['feed','portrait','status']:
            tall=variant!='feed'
            h=1920 if tall else 1350
            for index,name in enumerate(SCENES,1):
                if name not in names or (variant=='status' and name!='cta'):
                    continue
                body=inner(name,tall,variant=='status')
                title=f'Corex Finance · {name} · {variant}'
                svg=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" width="1080" height="{h}" viewBox="0 0 1080 {h}"><title>{title}</title>{prefix}{body}</svg>'
                stem=f'{variant}-{index:02d}-{name}'
                src=HERE/'svg'/f'{stem}.svg'
                src.write_text(svg)
                # Inkscape reads the local Inter face; browsers use the embedded copy.
                native=Path(tmp)/f'{stem}.svg'
                native.write_text(svg.replace(prefix,''))
                subprocess.run(['inkscape',str(native),'--export-filename='+str(HERE/'png'/f'{stem}.png')],check=True,env=env,stdout=subprocess.DEVNULL)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('scenes',nargs='*',default=SCENES)
    render(parser.parse_args().scenes)
