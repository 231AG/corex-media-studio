"""Reproduce all six finished English versions from the approved A stems and three new takes."""
import hashlib
import json
import runpy
from pathlib import Path
import numpy as np
from scipy.io import wavfile
from captions import OUT, MASTER, SHIFTS, build

score = runpy.run_path(str(MASTER/'mix.py'))
save, measure, add, rms, key, level = [score[k] for k in ('save','measure','add','rms','key','level')]
rate = 48000


def ix(seconds):
    return round(seconds*rate)


def stem(name):
    hz, data = wavfile.read(MASTER/(name+'.wav'))
    assert hz==rate and data.shape==(984*1600,2)
    return data.astype('float64')/32767


def replacement(name, a, b):
    # Identical Voice A treatment to Gate 3. Work on one complete utterance at a time.
    src = OUT/'takes'/(name+'.wav')
    rec = json.loads((OUT/'narration.json').read_text())['takes'][name]
    assert hashlib.sha256(src.read_bytes()).hexdigest()==rec['sha256']
    raw = score['studio']['run_ffmpeg'](['-v','error','-i',str(src),'-af',
        'highpass=f=72,acompressor=threshold=0.135:ratio=1.9:attack=7:release=85',
        '-ar',str(rate),'-ac','1','-f','f32le','pipe:1'])
    mono = np.frombuffer(raw.stdout,'<f4').astype(float)
    part = level(np.column_stack((mono,mono))/np.sqrt(2),-15.0)[ix(a):ix(b)].copy()
    ramp = np.linspace(0,1,576)[:,None]
    part[:576]*=ramp
    part[-576:]*=ramp[::-1]
    return .8*np.tanh(part/.80)


def bed_for(h, bed):
    # Match the approved score at the second bar and leave its tempo, fades and ducking intact.
    if h=='A':
        return bed.copy()
    if h=='B':
        # Remove 600 ms from the sustained Cm chord using a short equal-power blend.
        tail = bed[ix(.6):].copy()
        a,b=ix(.36),ix(.78)
        blend=np.linspace(0,np.pi/2,b-a)[:,None]
        tail[:a]=bed[:a]
        tail[a:b]=bed[a:b]*np.cos(blend)+tail[a:b]*np.sin(blend)
        return tail
    # A three-beat Eb pickup before the first Cm, entirely under the spoken opening.
    upbeat = np.zeros((ix(1.8),2))
    for j,n in enumerate((55,58,62,65)):
        add(upbeat,.09*key(n,1.7),.012+j*.013,.49+.18*j)
    add(upbeat,.22*key(39,.88,True),.012,np.pi/4)
    add(upbeat,.087*key(67,.88),.645,.64)
    add(upbeat,.073*key(62,.50),1.232,.94)
    upbeat[-ix(.15):]*=np.linspace(1,0,ix(.15))[:,None]
    upbeat*=10**((rms(bed[:ix(1.8)])-rms(upbeat))/20)
    return np.concatenate([upbeat,bed])


def render():
    build()
    voice,music,sfx,mix=[stem(n) for n in ['voice','music','sfx','mix']]
    # Match original dialogue gain, without second-pass normalization of the shared body.
    original=score['dialogue']()
    gain=np.sum(original*voice)/np.sum(original*original)
    assert np.max(np.abs(original*gain-voice))<.00005
    takes={'B':replacement('B',.25,3.14)*gain,
           'C':replacement('C',.25,6.09)*gain,
           'Status':replacement('Status',.22,6.05)*gain}
    results={}
    for hook in ('C','B','A'):
        shift=SHIFTS[hook]
        delta=ix(shift/1000)
        count=len(voice)+delta
        bed=bed_for(hook,music)
        fx=np.zeros_like(bed)
        fx[ix(4)+delta:]=sfx[ix(4):]
        assert len(bed)==count
        for variant in ['main','status']:
            name=f'{hook}-{variant}'
            dest=OUT/name
            speech=np.zeros_like(bed)
            speech[ix(4)+delta:]=voice[ix(4):]
            if hook=='A':
                speech[:ix(4)]=voice[:ix(4)]
            else:
                start=ix(.175)
                speech[start:start+len(takes[hook])]=takes[hook]
            if variant=='status':
                start=ix(25.62)+delta
                speech[start:]=0
                speech[start:start+len(takes['Status'])]=takes['Status']
            final=speech+bed+fx
            # The approved primary and all unchanged spans keep the original PCM samples.
            begin=0 if hook=='A' else ix(4.35)
            end=ix(25.62) if variant=='status' else len(voice)
            final[begin+delta:end+delta]=mix[begin:end]
            assert np.max(np.abs(final-speech-bed-fx))<.00005
            for track,data in [('voice',speech),('music',bed),('sfx',fx),('mix',final)]:
                save(dest/f'{track}.wav',data)
                if name=='A-main':
                    assert (dest/f'{track}.wav').read_bytes()==(MASTER/f'{track}.wav').read_bytes()
            stats=measure(final)
            active=abs(speech[:,0])>.005
            stats.update(seconds=count/rate,frames=count//1600,rate_hz=rate,channels=2,
                         dialogue_margin_db=round(rms(speech[active])-rms(bed[active]),2),
                         mono_fold=measure(np.repeat(final.mean(axis=1)[:,None],2,axis=1)))
            assert -16<=stats['LUFS']<=-14 and stats['dBTP']<=-1.5 and stats['dialogue_margin_db']>13
            results[name]=stats
            print(name,stats,flush=True)
    (OUT/'measurements.json').write_text(json.dumps(results,indent=2)+'\n')


if __name__=='__main__':
    render()
