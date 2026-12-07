"""Build the V01 v03 soundtrack and SRTs from the saved lossless Voice A takes."""
from pathlib import Path
import hashlib
import json
import math
import runpy
import subprocess

import numpy as np
from scipy import signal

ROOT = Path(__file__).resolve().parents[1]
STUDIO = ROOT / 'campaigns/V01/audio/ai-v03'
EXPORT = ROOT / 'campaigns/V01/exports/v03'
GUIDE = ROOT / 'campaigns/V01/infographics/v03/audio-guide'
TIMING = json.loads((GUIDE/'timing-v01.json').read_text())
RATE = 48000
LENGTH = round(TIMING['picture_duration_s'] * RATE)
# Reuse the studio's audited PCM, pan and measurement routines.
audio = runpy.run_path(str(ROOT/'scripts/mix-ai-voice.py'))
measure, save, pan = (audio[n] for n in ('measure', 'save_wav', 'add_tone'))

def note(freq, seconds, low=False):
    """Original bell-soft electric piano, with a nearly pure bass fundamental."""
    t = np.arange(round(seconds * RATE)) / RATE
    phase = 2 * np.pi * freq * t
    attack = 1 - np.exp(-t / (.045 if low else .025))
    env = attack * np.exp(-t / (1.5 if low else 1.16)) * np.clip((seconds-t)/.20,0,1)**2
    return env * (np.sin(phase + .38*np.exp(-t*3.5)*np.sin(phase*2)) +
                  (.05 if low else .12)*np.sin(phase*2.003)*np.exp(-t*1.5))

def score():
    bed = np.zeros((LENGTH,2))
    # Voiced Dmaj9, Bm7, Gmaj9 and A6 colours; a D6/9 cadence resolves the invitation.
    phrases = [
        (.04, [50,57,61,64,66], 3.1, .75),
        (2.55, [47,54,57,62], 3.2, .74),
        (5.40, [43,54,57,59,62], 3.8, .91),
        (9.27, [45,52,57,61,66], 3.2, .79),
        (11.77,[47,54,57,62], 3.0, .73),
        (14.60,[43,50,54,59,62], 3.7, .85),
        (17.73,[45,52,59,61], 2.55,.74),
        (20.40,[50,57,59,64,66], 4.3,.94),
        (23.40,[57,64,66], 2.58,.55)]
    for start,chord,length,level in phrases:
        for i,midi in enumerate(chord):
            wave=note(440*2**((midi-69)/12),length,i==0)
            pan(bed,wave*level*(.19 if i==0 else .135),start+.029*i,.63+i*.065)
    # Two upper notes answer the lower voicing at the book opening and paper-to-UI match.
    for start,midi,level in [(1.47,69,.07),(6.29,66,.07),(24.10,69,.07)]:
        pan(bed,note(440*2**((midi-69)/12),min(1.85,26-start))*level,start,.86)
    bed*=np.clip((26-np.arange(LENGTH)/RATE)/.68,0,1)[:,None]
    return bed

def effects():
    bus=np.zeros((LENGTH,2))
    rng=np.random.default_rng(4602)
    def rustle(start,duration,amplitude,band,position):
        t=np.arange(round(duration*RATE))/RATE
        n=signal.sosfilt(signal.butter(2,band,'bandpass',fs=RATE,output='sos'),rng.normal(size=len(t)))
        env=np.sin(np.pi*t/duration)**2 * (.45+.55*np.sin(3*np.pi*t/duration)**2)
        part=n*env
        pan(bus,part*(amplitude/np.max(abs(part))),start,position)
    t=np.arange(round(.22*RATE))/RATE
    impact=np.sin(2*np.pi*(132*t-75*t*t))*np.exp(-t/.044)*np.minimum(t/.004,1)
    pan(bus,.066*impact,.12,.77)
    rustle(.10,.15,.036,[530,2350],.72)
    rustle(2.49,.32,.047,[750,4700],.68)
    rustle(5.37,.38,.041,[540,3350],.82)
    return bus

def read_lossless(variant):
    path=STUDIO/'source'/f'{variant}.wav'
    raw=subprocess.check_output(['ffmpeg','-v','error','-nostdin','-i',str(path),'-af',
             'highpass=f=65,acompressor=threshold=0.15:ratio=1.65:attack=10:release=95',
             '-ar',str(RATE),'-ac','1','-f','f32le','pipe:1'])
    voice=np.frombuffer(raw,'<f4').astype(float)
    return np.repeat((np.pad(voice,(0,LENGTH-len(voice)))/math.sqrt(2))[:,None],2,axis=1)

def srt(variant,cues):
    starts=['Three record books.','One school.','A parent asks,','“How is my child doing this term?”',
            'With Corex,','fees, attendance and grades\nare in one system.',
            'You can explain which fees\nare still due,','check the class register\nfor a particular day,',
            'and talk through progress\nin a subject like English,','without searching through\nthree separate books.',
            'Try the live demo,','or message SCHOOL on WhatsApp.' if variant=='main' else 'or reply SCHOOL.']
    assert len(starts)==len(cues)
    normalize=lambda text: ' '.join(''.join(c for c in text.lower().replace('\n',' ') if c.isalnum() or c==' ').split())
    stamp=audio['stamp']
    rows=[]
    for i,(text,cue) in enumerate(zip(starts,cues),1):
        assert normalize(text)==normalize(cue['text'])
        rows.append(f"{i}\n{stamp(cue['from_s'])} --> {stamp(cue['to_s'])}\n{text}\n")
    (EXPORT/f'{variant}.srt').write_text('\n'.join(rows))

def mix():
    EXPORT.mkdir(parents=True,exist_ok=True)
    variants=TIMING['voice_variants']
    music=score()
    # Both mixes retain the same music bed; duck for the longer closing line.
    takes={};positions={}
    for version,info in variants.items():
        positions[version]=[round(c['from_s']*RATE) for c in info['cues']]
        takes[version]=[range(round((c['to_s']-c['from_s'])*RATE)) for c in info['cues']]
    audio['duck_score'](music,takes,positions)
    music*=10**((-33.5-measure(music)['LUFS'])/20)
    sfx=effects()
    save(STUDIO/'music.wav',music);save(STUDIO/'sfx.wav',sfx)
    result={'sample_rate_hz':RATE,'duration_s':LENGTH/RATE,'music':measure(music),'sfx':measure(sfx),'variants':{}}
    for v,info in variants.items():
        voice=read_lossless(v)
        voice*=10**((-15.1-measure(voice)['LUFS'])/20)
        voice=.82*np.tanh(voice/.82)
        for _ in range(4):
            mixed=voice+music+sfx
            m=measure(mixed)
            gain=min(-15.15-m['LUFS'],-1.6-m['dBTP'])
            if abs(gain)<.08:break
            voice*=10**(gain/20)
        mixed=voice+music+sfx
        m=measure(mixed)
        assert -16<=m['LUFS']<=-14 and m['dBTP']<=-1.2,m
        save(STUDIO/f'voice-{v}.wav',voice);save(STUDIO/f'{v}.wav',mixed)
        mono=np.repeat(np.mean(mixed,axis=1)[:,None],2,axis=1)
        speech=np.abs(voice[:,0])>.007
        speech_rms=audio['active_rms'](voice[speech])
        separation=speech_rms-audio['active_rms'](music[speech])
        result['variants'][v]={'mix':m,'mono_duplicate_stereo':measure(mono),'voice':measure(voice),
            'active_voice_vs_music_db_rms':round(separation,2),'source_sha256':hashlib.sha256((STUDIO/'source'/f'{v}.wav').read_bytes()).hexdigest()}
        srt(v,info['cues'])
    (STUDIO/'measurements.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result))
if __name__=='__main__':mix()
