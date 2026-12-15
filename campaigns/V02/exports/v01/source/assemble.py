"""Join reusable picture segments without re-encoding and lay back the final mastered WAV."""
from pathlib import Path
import argparse,shutil,subprocess,wave

D=Path(__file__).resolve().parents[1]
ROOT=D.parents[3]
CACHE=ROOT/'.cache/v02-export'
PREVIEW=D.parents[1]/'previews/v01'
COUNT={'A':984,'B':966,'C':1038}
PLACEMENTS=['feed','reels','status']

def build(hook,placement):
    label='COREX_V02-'+hook+'_'+placement
    kind='status' if placement=='status' else 'main'
    audio=D/'audio'/(hook+'-'+kind)
    folder=D/('V02-'+hook)
    folder.mkdir(exist_ok=True)
    target=folder/(label+'.mp4')
    with wave.open(str(audio/'mix.wav')) as a:
        assert (a.getframerate(),a.getnchannels(),a.getnframes())==(48000,2,COUNT[hook]*1600)
    shutil.copyfile(audio/'captions.srt',target.with_suffix('.srt'))
    layout='feed' if placement=='feed' else 'portrait'
    ending='status' if kind=='status' else layout
    segments=[layout+'-'+hook,layout+'-body',ending+'-end']
    toc=CACHE/(label+'.txt')
    toc.write_text(''.join(f'file {s}.mp4\n' for s in segments))
    temp=target.with_suffix('.tmp.mp4')
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-f','concat','-safe','1','-i',str(toc),
                    '-i',str(audio/'mix.wav'),'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','224k','-ar','48000',
                    '-movflags','+faststart','-metadata','title=Corex Finance | '+hook+' | '+placement,str(temp)],check=True)
    temp.replace(target)
    print(target.name, target.stat().st_size,flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--hook',choices=COUNT)
    parser.add_argument('--placement',choices=PLACEMENTS)
    args=parser.parse_args()
    for h in [args.hook] if args.hook else COUNT:
        for p in [args.placement] if args.placement else PLACEMENTS:build(h,p)
