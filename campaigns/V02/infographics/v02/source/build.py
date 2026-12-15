"""Build the 15 unique full-resolution artworks in the Gate 2 review."""
import argparse
import os
import subprocess
import sys
import tempfile
from pathlib import Path

HERE=Path(__file__).resolve().parents[1]
BASE=HERE.parent/'v01'/'source'
sys.path.append(str(BASE))
from render import FONT_DIR, font_style
from openings import channels, invitation, visibility
from body import papers, solution

SCENES=('01-a-visibility','02-paperwork','03-one-system','04-expense','05-invitation','01-b-reporting','01-c-channels')


def artwork(scene,tall,status):
    if scene in ('04-expense','01-b-reporting'):
        from product import expense,report
        return expense(tall) if scene=='04-expense' else report(tall)
    if scene=='05-invitation':
        return invitation(tall,status)
    return {'01-a-visibility':visibility,'01-c-channels':channels,'02-paperwork':papers,'03-one-system':solution}[scene](tall)


def frames():
    for placement in ('feed','portrait','status'):
        for scene in SCENES:
            if placement!='status' or scene=='05-invitation':
                yield placement,scene,f'{placement}-{scene}'


def render(selected):
    face=font_style()
    for subdir in ('png','svg'):
        (HERE/subdir).mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        conf=Path(tmp)/'fonts.conf'
        conf.write_text(f'<fontconfig><dir>{FONT_DIR}</dir><cachedir>{tmp}/font-cache</cachedir></fontconfig>')
        env=dict(os.environ,FONTCONFIG_FILE=str(conf),XDG_CACHE_HOME=tmp,INKSCAPE_PROFILE_DIR=tmp)
        assert subprocess.check_output(['fc-match','-f','%{family}','Inter'],env=env,text=True).split(',')[0]=='Inter'
        for placement,scene,stem in frames():
            if selected and scene not in selected: continue
            tall=placement!='feed'
            height=1920 if tall else 1350
            body=artwork(scene,tall,placement=='status')
            head=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" width="1080" height="{height}" viewBox="0 0 1080 {height}"><title>Corex Finance · {stem}</title>'
            (HERE/'svg'/f'{stem}.svg').write_text(head+face+body+'</svg>')
            native=Path(tmp)/f'{stem}.svg'
            native.write_text(head+body+'</svg>')
            subprocess.run(['inkscape',str(native),'--export-filename='+str(HERE/'png'/f'{stem}.png')],env=env,check=True,stdout=subprocess.DEVNULL)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('scenes',nargs='*',help='Optional scene IDs')
    render(parser.parse_args().scenes)
