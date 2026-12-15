"""Verify shared dialogue, matching delivery streams, and generated subtitles."""
from pathlib import Path
from scipy.io import wavfile
import numpy as np
import json,subprocess,hashlib,re
from captions import OUT, MASTER, SHIFTS


def read(path):
    rate,data=wavfile.read(path)
    assert rate==48000 and data.shape[1]==2
    return data.astype(np.int32)


def soundtrack(path):
    return hashlib.sha256(subprocess.check_output(['ffmpeg','-v','error','-i',str(path),'-vn','-c:a','copy','-f','adts','pipe:1'])).hexdigest()


def words(s):
    return re.findall(r'[a-z]+',s.lower().replace('’','').replace("'","").replace('3,300','three thousand three hundred'))


master=read(MASTER/'mix.wav')
approved={k:v['text'] for k,v in json.loads((MASTER/'narration.json').read_text())['takes'].items()}
new={k:v['text'] for k,v in json.loads((OUT/'narration.json').read_text())['takes'].items()}
result={}
for h,ms in SHIFTS.items():
    delta=ms*48
    hashes={}
    for p in ['feed','reels','status']:
        path=OUT.parent/f'V02-{h}'/f'COREX_V02-{h}_{p}.mp4'
        hashes[p]=soundtrack(path)
    assert hashes['feed']==hashes['reels']!=hashes['status']
    for v in ['main','status']:
        name=f'{h}-{v}'
        mix,voice,music,fx=[read(OUT/name/(x+'.wav')) for x in ('mix','voice','music','sfx')]
        assert len(mix)==len(master)+delta
        a=round(4.35*48000);b=round(25.62*48000)
        assert np.array_equal(mix[a+delta:b+delta],master[a:b])
        diff=int(np.max(abs(mix-voice-music-fx)))
        assert diff<=1
        script=[new.get(h,approved['hook']),approved['records'],approved['solution'],approved['fuel'],new['Status'] if v=='status' else approved['invitation']]
        assert words(' '.join(script))==words((OUT/name/'captions.srt').read_text())
        result[name]=dict(samples_per_channel=len(mix),peak_stem_sum_error_lsb=diff,shared_body_pcm_match=True,captions_match_script=True,
                          aac_adts_sha256={p:hs for p,hs in hashes.items() if (v=='status')==(p=='status')})

# Compare actual decoded spans with the approved source, independent of text recognition.
for name,report in result.items():
    h,v=name.split('-')
    p='reels' if v=='main' else 'status'
    path=OUT.parent/f'V02-{h}'/f'COREX_V02-{h}_{p}.mp4'
    data=subprocess.check_output(['ffmpeg','-v','error','-i',str(path),'-vn','-ac','1','-ar','48000','-f','f32le','pipe:1'])
    decoded=np.frombuffer(data,'<f4')
    source=read(OUT/name/'mix.wav').mean(axis=1)/32768
    spans={'amount_and_currency':(20,22.5),'dollars_tail':(21.74,22.35),'invitation':(27.35,29.5),'signature':(29.6,31.31)}
    corr={}
    for label,(a,b) in spans.items():
        span=slice(round(a*48000)+SHIFTS[h]*48,round(b*48000)+SHIFTS[h]*48)
        s=source[span]
        x=decoded[span]
        r=np.sum(s*x)/np.sqrt(np.sum(s*s)*np.sum(x*x))
        corr[label]=round(float(r),6)
        assert r>.97
    report['decoded_vs_source_correlations']=corr
(OUT/'edit-checks.json').write_text(json.dumps(result,indent=2)+'\n')
