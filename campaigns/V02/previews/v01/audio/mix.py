"""Corex Finance, A preview. Original score, stems, narration edit and QA."""
from pathlib import Path
import hashlib
import json
import runpy

import numpy as np
from scipy import signal

OUT = Path(__file__).resolve().parent
studio = runpy.run_path(str(OUT.parents[4] / 'scripts/mix-ai-voice.py'))
measure, save, add, rms = (studio[n] for n in ('measure', 'save_wav', 'add_tone', 'active_rms'))
rate = 48000
length = 984 * 1600
clock = np.arange(length)/rate
beat = 25.6/44
tau = 2*np.pi
rng = np.random.default_rng(2310214)


def bus():
    return np.zeros((length, 2))


def time_axis(sec):
    return np.arange(round(sec*rate))/rate


def noise(t, lo, hi):
    f = signal.butter(2, [lo,hi], 'bandpass', fs=rate, output='sos')
    x = signal.sosfilt(f, rng.standard_normal(len(t)))
    return x/np.std(x)


def level(src, target):
    return src*10**((target-measure(src)['LUFS'])/20)


def key(midi, duration, bass=False):
    # A soft electric-piano tine and a shorter, gently saturated bass.
    t = time_axis(duration)
    ph = tau*440*2**((midi-69)/12)*t
    if bass:
        body = np.tanh(1.7*np.sin(ph)+.6*np.sin(ph*2.0)*np.exp(-4*t))
        decay, attack = .43, .011
    else:
        body = np.sin(ph+.45*np.sin(2.002*ph)*np.exp(-6*t))
        body += .13*np.sin(2.001*ph)*np.exp(-t*3)+.16*np.sin(.998*ph)
        decay, attack = .8, .012
    envelope = (1-np.exp(-t/attack))*np.exp(-t/decay)*np.minimum((duration-t)/.12,1)**2
    return body*envelope


def score():
    # 14 bars. The final 3 bars begin exactly at the brand invitation.
    keys, drums = bus(), bus()
    # root, comping voicing, answering note
    cm = (36,[55,58,62,63],67)
    ab = (32,[55,60,63,67],70)
    bb = (34,[53,58,60,62],65)
    eb = (39,[55,58,62,65],67)
    fm = (41,[56,60,63,67],68)
    last = (39,[55,58,60,65],67)
    progression = [cm,ab,eb,bb,cm,ab,eb,bb,fm,ab,bb,eb,ab,last]
    t = time_axis(.35)
    thud = np.sin(tau*(61*t+1.65*(1-np.exp(-t*39))))*np.minimum(t/.003,1)*np.exp(-t/.059)
    for bar, (root, chord, answer) in enumerate(progression):
        t0 = bar*4*beat+.012
        moving = 1 <= bar <= 7 or bar in (10,11)
        for i, n in enumerate(chord):
            add(keys, key(n, 2.35)*[.11,.086,.093,.102][i], t0+i*.013, .49+.18*i)
        add(keys, .235*key(root, beat*1.55, True), t0, np.pi/4)
        if moving:
            add(keys, .162*key(root+12, .44, True), t0+beat*1.77, .79)
            add(keys, .17*key(root+7, .59, True), t0+beat*2.52, .79)
            for i,n in enumerate(chord[1:]):
                add(keys, .071*key(n,.64), t0+beat*1.52+i*.009, 1.04-.22*i)
        if bar in (0,1,3,5,6,9,10,11,13):
            for i,n in enumerate((answer, chord[-2] if bar%2 else chord[-1])):
                add(keys, .109*key(n,1.25), t0+beat*(2.50+i*.52), .64+i*.31)
        if bar < 12:
            add(drums, thud*.23,t0,.785)
        if moving:
            add(drums, thud*.162,t0+2.5*beat,.785)
            # Short brushed accents. Narrow stereo image keeps a mono fold-down stable.
            for j in [1,3,5,7]:
                t = time_axis(.104)
                wave = noise(t,3900,8900)*np.minimum(t/.007,1)*np.exp(-t/.018)
                add(drums, wave*(.023 if j%4==1 else .014), t0+beat*(j*.5+.022), .56 if j%4==1 else .95)
            for j in (1,3):
                t = time_axis(.25)
                brush = (.026*noise(t,750,4500)+.077*np.sin(tau*t*249))*np.minimum(t/.004,1)*np.exp(-t/.035)
                add(drums, brush,t0+j*beat+.013,.82)
    for delay, gain in [(beat*.75,.115),(beat*1.5,.042)]:
        n = round(delay*rate)
        drums[n:] += keys[:-n,::-1]*gain
    bed = keys+drums
    bed *= (.5-.5*np.cos(np.pi*np.clip((32.8-clock)/1.15,0,1)))[:,None]
    return bed


def effects():
    out = bus()
    t = time_axis(.30)
    paper = noise(t,720,4800)*np.sin(np.pi*t/.30)**2*(.47+.53*np.sin(t*53)**2)
    add(out, .022*paper, 5.54, .72)
    t = time_axis(.137)
    land = (.117*np.sin(tau*(204*t-214*t*t))+.042*noise(t,320,2300))*np.exp(-t/.028)
    add(out, land*np.minimum(1,t/.003),5.748,.78)
    t = time_axis(.082)
    click = (.117*np.sin(tau*870*t)+.063*noise(t,1760,5800))*np.exp(-t/.010)
    add(out, click*np.minimum(1,t/.0008),18.1,.80)
    return out


# Each row maps timeline position to a span of source audio in seconds. The
# split is in the silent space after “money” to leave the filter action audible.
clips = [
    (.175, 'hook', .25, 3.70),
    (4.525, 'records', .25, 3.72),
    (9.275, 'solution', .25, 6.22),
    (16.17, 'fuel', .22, 1.65),
    (18.53, 'fuel', 1.8, 5.77),
    (25.62, 'invitation', .22, 6.05),
]


def dialogue():
    voice = bus()
    takes = json.loads((OUT/'narration.json').read_text())['takes']
    for name in takes:
        file = OUT/'takes'/f'{name}.wav'
        assert hashlib.sha256(file.read_bytes()).hexdigest()==takes[name]['sha256']
        raw = studio['run_ffmpeg'](['-v','error','-i',str(file),'-af',
                'highpass=f=72,acompressor=threshold=0.135:ratio=1.9:attack=7:release=85',
                '-ar',str(rate),'-ac','1','-f','f32le','pipe:1'])
        x = np.frombuffer(raw.stdout,'<f4').astype(float)
        x = level(np.column_stack([x,x])/np.sqrt(2),-15.0)[:,0]*np.sqrt(2)
        for at, source, a, b in clips:
            if name!=source:
                continue
            part = x[round(a*rate):round(b*rate)].copy()
            fade=np.linspace(0,1,576)
            part[:576]*=fade
            part[-576:]*=fade[::-1]
            add(voice,part,at,np.pi/4)
    return .80*np.tanh(voice/.80)


def mix():
    voice = dialogue()
    bed = score()
    duck = np.zeros(length)
    for start, name, a, b in clips:
        depth = 5 if (start>18) else 3.4
        ramp = np.clip(np.minimum((clock-start+.16)/.16,(start+b-a+.38-clock)/.38),0,1)
        duck = np.maximum(duck,depth*(.5-.5*np.cos(np.pi*ramp)))
    music = level(bed*(10**(-duck/20))[:,None],-30.4)
    sfx = effects()
    voice = level(voice,-15.28)
    mix = voice+music+sfx
    stats=measure(mix)
    correction=min(-15.1-stats['LUFS'],-1.8-stats['dBTP'])
    gain=10**(correction/20)
    outputs={'mix': mix,'voice':voice,'music':music,'sfx':sfx}
    report={'rate_hz':rate,'seconds':length/rate,'clips':clips}
    for name,pcm in outputs.items():
        save(OUT/(name+'.wav'),pcm*gain)
        report[name]=measure(pcm*gain)
    assert -16<=report['mix']['LUFS']<=-14 and report['mix']['dBTP']<=-1.5, report
    active = abs(voice[:,0])>.005
    report['active_voice_above_music_db']=round(rms(voice[active])-rms(music[active]),2)
    report['mono_fold_stereo']=measure(np.repeat(mix.mean(axis=1)[:,None],2,axis=1)*gain)
    print(report)
    (OUT/'measurements.json').write_text(json.dumps(report,indent=2)+'\n')


if __name__ == '__main__':
    mix()
