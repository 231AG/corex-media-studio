"""Render each software close-up from the original, privacy-reviewed demo pixels."""
from pathlib import Path
from base64 import b64encode
import html, os, subprocess, tempfile
from PIL import Image
BASE=Path(__file__).resolve().parent
REPO=BASE.parents[5]
CAP=BASE/'captures'
TEAL='#064843'
INK='#123C37'
def text(x,y,content,size,weight=500,color=INK,space=0):
    return f'<text x="{x}" y="{y}" font-family="Inter" font-weight="{weight}" font-size="{size}" letter-spacing="{space}" fill="{color}">{html.escape(content)}</text>'
def pic(path,x,y,w,h):
    # SVG retains the authentic screenshot as its own embedded image layer.
    orig=Image.open(path)
    scale=min(w/orig.width,h/orig.height)
    W,H=orig.width*scale,orig.height*scale
    url='data:image/png;base64,'+b64encode(path.read_bytes()).decode()
    return f'<image x="{x+(w-W)/2:.1f}" y="{y+(h-H)/2:.1f}" width="{W:.1f}" height="{H:.1f}" xlink:href="{url}"/>'
def icon(n,x,y):
    paths={
      'fees':'<ellipse cx="20" cy="11" rx="12" ry="4.5"/><path d="M8 11v7c0 6 24 6 24 0v-7M8 18v7c0 6 24 6 24 0v-7"/>',
      'attendance':'<rect x="7" y="8" width="26" height="25" rx="3"/><path d="M7 15h26m-19-11v8m12-8v8m-13 9h3m5 0h3m-11 6h3"/>',
      'grades':'<path d="M4 11c5-1 10-1 16 3 6-4 11-4 16-3v19c-5-1-10-1-16 3-6-4-11-4-16-3zM20 14v19"/>'}
    return f'<g transform="translate({x} {y}) scale(1.25)" fill="none" stroke="{TEAL}" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round">{paths[n]}</g>'
def make(n,ratio):
    tall=ratio=='9x16';h=1920 if tall else 1350
    if n=='fees':
        category='Fees'; head=['See what’s due.']; proof='Open invoices and balances'; course='Sample fee records'; source='fee-balances-final.png'
    elif n=='attendance':
        category='Attendance';head=['Find a class','register.'] if tall else ['Find a class register.'];proof='Class and date';course='Grade 7 A';source='attendance-register.png'
    else:
        category='Grades';head=['Follow progress','in English.'] if tall else ['Follow progress in English.'];proof='English grade book';course='Grade 7 A';source='grade-period-final.png'
    x=96 if tall else 82
    y=285 if tall else 102
    headline_y=(480 if tall else 287)
    if n=='fees' and tall: headline_y=514
    headsize=90 if tall else (75 if n=='grades' else 86)
    plate_y=755 if tall else 495
    if n=='attendance': plate_h=580 if tall else 510
    else: plate_h=665 if tall else 610
    plate_w=1080-2*x
    bottom=plate_y+plate_h
    art=['<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1080" height="%d" viewBox="0 0 1080 %d">'%(h,h)]
    art.append('''<defs><linearGradient id="paper" x2=".93" y2="1" gradientUnits="objectBoundingBox"><stop stop-color="#FFFDF8"/><stop offset="1" stop-color="#F3EFE5"/></linearGradient><linearGradient id="edge" x2=".8" y2="1"><stop stop-color="#E2EAE1"/><stop offset="1" stop-color="#C9D9D2"/></linearGradient><filter id="soft" x="-.15" y="-.2" width="1.3" height="1.5"><feGaussianBlur stdDeviation="15"/></filter></defs>''')
    art.append(f'<g id="background"><rect width="1080" height="{h}" fill="url(#paper)"/></g>')
    art.append(f'<g id="category">{icon(n,x-5,y-32)}{text(x+55,y+4,category,37,600)}</g>')
    title=''.join(text(x,headline_y+line*103,s,headsize,740,INK,-3) for line,s in enumerate(head))
    rule_y=headline_y+(len(head)-1)*103+27
    art.append(f'<g id="headline">{title}<path d="M{x} {rule_y} q92 -14 176 -4 q-96 0 -174 9z" fill="#EF6C2F"/></g>')
    art.append(f'<g id="paper-layers"><rect x="{x+7}" y="{plate_y+14}" width="{plate_w-4}" height="{plate_h}" rx="17" fill="#526C5D" opacity=".19" filter="url(#soft)"/><rect x="{x+8}" y="{plate_y+13}" width="{plate_w-8}" height="{plate_h}" rx="16" fill="url(#edge)"/><rect x="{x}" y="{plate_y}" width="{plate_w}" height="{plate_h}" rx="15" fill="#FFF" stroke="#C3D1C9" stroke-width="2"/></g>')
    art.append(f'<g id="proof-caption">{text(x+42,plate_y+83,proof,49 if n!="fees" else 47,650,INK,-1.3)}{text(x+42,plate_y+139,course,36,480,"#47645C")}</g>')
    art.append(f'<g id="authentic-demo-detail">{pic(CAP/source,x+34,plate_y+171,plate_w-68,plate_h-209)}</g>')
    art.append(f'<g id="source-credit"><line x1="{x}" y1="{bottom+69}" x2="{x+40}" y2="{bottom+69}" stroke="#DF682D" stroke-width="4"/>{text(x+59,bottom+81,"High School demo · Admin view",35,540,TEAL,-.4)}</g></svg>')
    path=BASE/f'{n}-{ratio}.svg';path.write_text(''.join(art));return path
def run():
    with tempfile.TemporaryDirectory() as tmp:
        config=Path(tmp)/'fonts.conf'
        config.write_text(f'<?xml version="1.0"?><!DOCTYPE fontconfig SYSTEM "urn:fontconfig:fonts.dtd"><fontconfig><include>/etc/fonts/fonts.conf</include><dir>{REPO}/brand/fonts</dir><cachedir>{tmp}/cache</cachedir></fontconfig>')
        env={**os.environ,'FONTCONFIG_FILE':str(config),'XDG_CACHE_HOME':tmp}
        for n in ('fees','attendance','grades'):
            for ratio in ('4x5','9x16'):
                path=make(n,ratio)
                subprocess.run(['inkscape',str(path),'--export-filename='+str(path.with_suffix('.png'))],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE,env=env)
if __name__=='__main__':run()
