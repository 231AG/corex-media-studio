"""Build the optional editor metadata and local, caption-free picture tracks."""
from pathlib import Path
import json,shutil
from assemble import D,ROOT,CACHE,COUNT,PLACEMENTS
from verify import stamp
editor=D/'remotion'
def build():
    profiles={}
    for name in COUNT:
        for placement in PLACEMENTS:
            layout='feed' if placement=='feed' else 'portrait'
            ending='status' if placement=='status' else layout
            kind=name+('-status' if placement=='status' else '-main')
            audio=D/'audio'/kind
            cues=[]
            for item in (audio/'captions.srt').read_text().strip().split('\n\n'):
                _,times,copy=item.split('\n',2)
                start,end=map(stamp,times.split(' --> '))
                if cues and start*1000/30-cues[-1]['endMs']<184:
                    cues[-1]['endMs']=round(start*1000/30)
                cues.append(dict(startMs=round(start*1000/30),endMs=round(end*1000/30),text=copy,timestampMs=None,confidence=None))
            profiles['V02-'+name+'-'+placement]=dict(height=1350 if layout=='feed' else 1920,
                frames=COUNT[name],opener=layout+'-'+name,body=layout+'-body',ending=ending+'-end',
                sound=kind,cues=cues)
    (editor/'edits.json').write_text(json.dumps(profiles,indent=2,ensure_ascii=False)+'\n')
    picture=editor/'picture'
    picture.mkdir(exist_ok=True)
    for name in sorted({config[k] for config in profiles.values() for k in ('opener','body','ending')}):
        src=CACHE/(name+'-clean.mp4')
        if src.exists():shutil.copyfile(src,picture/(name+'.mp4'))
        elif not (picture/(name+'.mp4')).exists():print('Missing clean picture',name)
if __name__=='__main__':build()
