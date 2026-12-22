"""Gate C narration auditions and measured edit points. No picture or score."""
from pathlib import Path
import json, subprocess, sys, tempfile, math
import numpy as np
P = Path(__file__).resolve().parent
ROOT = P.parents[3]
sys.path.insert(0,str(ROOT/'scripts'))
import corex_voice as voice

# Each entry holds a caption phrase. Synthesize related phrases together.
speech = {
    'question': ['Does this course on the transcript', 'match the program requirements?'],
    'name': ['Let’s check History of Liberia.'],
    'admission': ['At admission,', 'the registrar chooses', 'the student’s program and start term', 'in Corex College.'],
    'plan': ['On the student’s course planning page,', 'look under program requirements.'],
    'found': ['There’s History of Liberia.'],
    'pdf': ['Now open the transcript.', 'The course name and code match.'],
    'both': ['In Corex College,', 'History of Liberia appears', 'in the program requirements', 'and on the transcript.'],
    'match': ['The course code matches, too.'],
    'invite': ['Try the College demo.'],
    'message': ['Message COLLEGE on WhatsApp.'],
    'reply': ['Reply COLLEGE.'],
}
# Frames before each utterance at 30 fps, measured from previous audio end.
edits = {
    'main': [('cover',[('question',5),('name',7)]), ('admission',[('admission',11)]),
             ('requirements',[('plan',11),('found',7)]), ('transcript',[('pdf',12)]),
             ('invitation',[('invite',12),('message',7)])],
    'status': [('cover',[('question',5)]), ('comparison',[('both',10),('match',7)]),
               ('invitation',[('invite',12),('reply',7)])],
}
rate = voice.RATE
step = rate//30

def measure(audio):
    blocks=audio[:len(audio)//240*240].reshape(-1,240)
    power=np.sqrt(np.mean(blocks**2,axis=1))
    active=np.flatnonzero(power>10**(-51/20))
    return max(0, (active[0]-4)*240),min(len(audio), (active[-1]+7)*240)

def synthesize():
    key, profile, overrides=voice.read_profile()
    assert key=='A' and profile['id']=='af_heart' and profile['speed']==0.96
    engine=voice.Voice()
    segments={}
    for name, phrases in speech.items():
        raw, timing=engine.render([s.replace('COLLEGE','College').replace('’',"'") for s in phrases],profile,overrides)
        a,b=measure(raw)
        samples=raw[a:b].copy()
        samples[:240] *= np.linspace(0,1,240)
        samples[-240:] *= np.linspace(1,0,240)
        rms=np.sqrt(np.mean(samples**2))
        samples *= min(.85/max(abs(samples)),.095/rms)
        words=[]
        for line,rec in zip(phrases,timing):
            start=max(0,int(rec['start_sample']-a))
            end=min(len(samples),int(rec['end_sample']-a))
            words.append(dict(text=line, phones=rec['phones'],start=start,end=end))
        segments[name]=(samples,words)
    return segments

def assemble(parts,cut):
    chunks,scenes,lines=[],[],[]
    pos=0
    for scene,items in edits[cut]:
        first=True
        for name,pad in items:
            samples,words=parts[name]
            pause=math.ceil(pos/step)*step-pos+step*pad
            chunks.append(np.zeros(pause))
            pos+=pause
            if first:
                scenes.append(dict(scene=scene,start_frame=0 if len(scenes)==0 else pos//step-6))
                first=False
            for item in words:
                lines.append(dict(phrase=name,caption=item['text'],phones=item['phones'],
                                  start_s=round((pos+item['start'])/rate,3),
                                  end_s=round((pos+item['end'])/rate,3)))
            chunks.append(samples)
            pos+=len(samples)
    frames=max(math.ceil(pos/step)+42,scenes[-1]['start_frame']+171)
    for j,s in enumerate(scenes):
        s['end_frame']=scenes[j+1]['start_frame'] if j+1<len(scenes) else frames
    # The last 1.4–3 s of the picture may be music only. Keep audition tail short.
    chunks.append(np.zeros(int(.25*rate)))
    audition=np.concatenate(chunks)
    with tempfile.TemporaryDirectory() as tmp:
        wav=Path(tmp)/'read.wav'
        voice.save(wav,audition)
        subprocess.run(['ffmpeg','-hide_banner','-nostdin','-loglevel','error','-y','-i',str(wav),
            '-af','loudnorm=I=-17:TP=-2.5:LRA=7','-ar','48000','-c:a','libmp3lame','-b:a','160k',
            '-metadata','title=V03 Voice A timing read · '+cut,str(P/f'voice-{cut}.mp3')],check=True)
    return dict(fps=30,frames=frames,spoken_end_s=round(pos/rate,3),scenes=scenes,lines=lines)

if __name__=='__main__':
    segments=synthesize()
    result={mode:assemble(segments,mode) for mode in edits}
    (P/'timing.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
