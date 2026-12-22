"""Generate Voice A timing reads for storyboard review. Uses the studio's verified local model."""
from pathlib import Path
import hashlib, json, subprocess, sys, tempfile
import numpy as np
P=Path(__file__).resolve().parent
root=P.parents[3]
sys.path.insert(0,str(root/'scripts'))
import corex_voice as voice
rate=voice.RATE
cache=root/'.cache/v03-c2'
cache.mkdir(exist_ok=True)
phrases={
  'ask':['Why is','History of Liberia','on my transcript?'],
  'admit':['The answer starts at admission,','when the registrar selects','the student’s program.'],
  'look':['Look under program requirements.'],
  'there':['There it is:'],
  'code':['HIST 101,','History of Liberia.'],
  'verify':['Now check the transcript.'],
  'same':['Same course code.','Same title.'],
  'try':['Want to try it yourself?'],
  'message':['Message COLLEGE on WhatsApp.'],
  'reply':['Reply COLLEGE.']
}
def spoken(t):
    return t.replace('COLLEGE','College').replace('HIST 101','H I S T one oh one').replace('’',"'").replace(':','.')
def synth():
    key, profile, overrides=voice.read_profile()
    assert key=='A' and profile['id']=='af_heart' and profile['speed']==.96
    engine=voice.Voice()
    parts={}
    for name,texts in phrases.items():
        inputs=list(map(spoken,texts))
        key=hashlib.sha256(json.dumps([inputs,profile,overrides]).encode()).hexdigest()
        tmp=cache/(key+'.npz')
        if not tmp.exists():
            raw,intervals=engine.render(inputs,profile,overrides)
            np.savez(tmp,raw=raw,cuts=json.dumps(intervals))
        buf=np.load(tmp)
        raw,cuts=buf['raw'],json.loads(str(buf['cuts']))
        level=np.sqrt((raw[:len(raw)//240*240].reshape(-1,240)**2).mean(axis=1))
        idx=np.flatnonzero(level>10**(-51/20))
        a,b=max(0,(idx[0]-4)*240),min(len(raw),(idx[-1]+7)*240)
        wave=raw[a:b].copy()
        wave[:240]*=np.linspace(0,1,240)
        wave[-240:]*=np.linspace(1,0,240)
        wave*=min(.84/max(abs(wave)),.09/np.sqrt(np.mean(wave**2)))
        cues=[dict(text=t,start=round(max(0,r['start_sample']-a)/rate,4),end=round(min(len(wave),r['end_sample']-a)/rate,4),phones=r['phones']) for t,r in zip(texts,cuts)]
        parts[name]=wave,cues
        print(name,len(wave)/rate,cues,flush=True)
        voice.save(cache/(name+'.wav'),wave)
    return parts

# Positions are 30 fps frame numbers. Both audition files follow the picture clock.
marks={'ask':7,'admit':125,'look':271,'there':327,'code':359,'verify':462,'same':525,
       'try':654,'message':705,'reply':705}
def assemble(name,parts):
    mix=np.zeros(813*(rate//30))
    info=[]
    end=0
    for item,start in marks.items():
        if item==('message' if name=='status' else 'reply'):continue
        wave,words=parts[item]
        idx=start*(rate//30)
        assert idx>=end
        end=idx+len(wave)
        mix[idx:end]=wave
        for w in words:
            info.append(dict(phrase=item,text=w['text'],phones=w['phones'],
                      start=round(float(start/30+w['start']),4),end=round(float(start/30+w['end']),4)))
    with tempfile.TemporaryDirectory() as tmp:
        file=Path(tmp)/'timing.wav'
        voice.save(file,mix)
        subprocess.run(['ffmpeg','-loglevel','error','-nostdin','-y','-i',str(file),
         '-af','loudnorm=I=-17:TP=-2.5:LRA=7','-ar','48000','-c:a','libmp3lame','-b:a','160k',
         '-metadata','title=Corex V03 · Voice A · '+name,str(P/('voice-'+name+'.mp3'))],check=True)
    return info
if __name__=='__main__':
    parts=synth()
    print('Writing narration timing for both full-length reads')
    (P/'timing.json').write_text(json.dumps({n:assemble(n,parts) for n in ['feed-reels','status']},ensure_ascii=False,indent=2)+'\n')
