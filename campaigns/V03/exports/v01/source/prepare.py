"""Rebuild vector layers and captions from Gate C without changing the signed inputs."""
from pathlib import Path
import sys,json,hashlib,shutil
D=Path(__file__).resolve().parents[1]
C=D.parents[1]/'planning/v02'
root=D.parents[3]
for folder in (C,D.parents[1]/'infographics/v01'):
    for name,digest in json.load(open(folder/'manifest.json'))['files'].items():
        assert hashlib.sha256((root/name).read_bytes()).hexdigest()==digest,name
sys.path.insert(0,str(C))
import layouts
from artwork import text,rect,g,ink
timings=layouts.captions
layouts.captions={k:[] for k in timings}
out=D/'source/data'
out.mkdir(exist_ok=True)
for kind in ('feed','reels','status'):
    tall=kind!='feed'
    variant='status' if kind=='status' else 'feed-reels'
    basename='vertical' if tall else 'feed'
    x,r,cy=(127,950,1494) if tall else (90,990,1178)
    for scene in ([4] if kind=='status' else range(5)):
        name='status' if kind=='status' else basename
        frame=layouts.draw(tall,scene,kind=='status')
        assert 'id="caption"' not in frame
        (out/f'{name}-{scene}.svg').write_text(frame)
    data=[]
    subtitles=""
    for j,cue in enumerate(timings[variant]):
        a,b=cue['in'],cue['out']
        # Bridge tiny caption gaps within the same shot or up to a cut.
        b={265:270,357:359,446:450,699:705}.get(b,b)
        def stamp(frame):
            ms=round(frame*1000/30)
            return '00:00:%02d,%03d'%divmod(ms,1000)
        subtitles+=f'{j+1}\n{stamp(a)} --> {stamp(b)}\n'+'\n'.join(cue['lines'])+'\n\n'
        data.append(dict(text='\n'.join(cue['lines']),startMs=a*1000/30,endMs=b*1000/30,timestampMs=None,confidence=None))
    (out/f'{variant}.json').write_text(json.dumps(data,ensure_ascii=False,indent=1)+'\n')
    (D/'captions'/f'V03-{kind}.srt').write_text(subtitles)
