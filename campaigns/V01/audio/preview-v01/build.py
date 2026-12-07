"""Build 30-second V01 guide mixes locally with Debian FFmpeg, NumPy and SciPy."""
from functools import lru_cache
from pathlib import Path
import json
import re
import subprocess

import numpy as np
from scipy import signal
from scipy.io import wavfile

OUT = Path(__file__).resolve().parent
RATE = 48000
SAMPLES = 30 * RATE
TIME = np.arange(SAMPLES) / RATE
CUES = [
    (0, 1.55, "Three record books."),
    (1.55, 2.85, "One school."),
    (3.10, 4.35, "A parent asks,"),
    (4.35, 7.45, "How is my child doing this term?"),
    (7.55, 10.15, "You open one book for fees,"),
    (10.20, 12.55, "another for attendance,"),
    (12.60, 14.95, "and a third for grades."),
    (15.35, 18.35, "In the Corex High School demo,"),
    (18.35, 21.35, "you can explore all three."),
    (23.15, 24.80, "Want to try it?"),
]
CLOSINGS = {
    "main": (24.90, 27.80, "Message SCHOOL on WhatsApp."),
    "status": (24.90, 26.70, "Reply SCHOOL."),
}


def save(name, data):
    if np.abs(data).max() >= 1:
        raise ValueError(f'{name} clips')
    wavfile.write(OUT / (name + '.wav'), RATE, np.round(data * 32767).astype('<i2'))


def measure(data):
    result = subprocess.run(
        ['ffmpeg', '-nostdin', '-hide_banner', '-i', 'pipe:0', '-af',
         'loudnorm=I=-15:TP=-1.5:LRA=9:print_format=json', '-f', 'null', '-'],
        input=wav_bytes(data), capture_output=True, check=True)
    info = json.loads(re.search(r'{\s*"input_i".*?}', result.stderr.decode(), re.S)[0])
    return {key: float(info['input_' + field]) for key, field in
            [('LUFS', 'i'), ('dBTP', 'tp'), ('LRA_LU', 'lra')]}


def wav_bytes(data):
    import io
    buffer = io.BytesIO()
    wavfile.write(buffer, RATE, data.astype('<f4'))
    return buffer.getvalue()


def stereo_empty():
    return np.zeros((SAMPLES, 2))


def add(bus, start, mono, pan):
    i = round(start * RATE)
    count = min(len(mono), SAMPLES - i)
    weight = np.array([np.cos(pan * np.pi / 2), np.sin(pan * np.pi / 2)])
    bus[i:i+count] += mono[:count,None] * weight


def music():
    bus = stereo_empty()
    # Fmaj9 and C6/9 share upper tones. Voice the keys around two octaves,
    # leaving room above them for consonants. Offsets mimic a soft rolled chord.
    events = [(3+1/3, [53,60,64,67], 4.2, .84),
              (8+1/3, [48,55,62,64], 5, .68),
              (12.5, [55,62], 2.2, .50),
              (15, [53,60,64,67], 6.0, 1),
              (23+1/3, [48,55,62,64], 6.6, .85),
              (27.5, [55,64], 2.5, .42)]
    for start, notes, duration, velocity in events:
        for j, midi in enumerate(notes):
            t = np.arange(round(duration * RATE))/RATE
            f = 440 * 2 ** ((midi-69)/12)
            phase = 2*np.pi*f*t
            body = np.sin(phase + .6*np.exp(-4*t)*np.sin(phase*2))
            tine = .09*np.exp(-2.7*t)*np.sin(phase*3.003)
            env = (1-np.exp(-t/.028))*np.exp(-t/2.5)
            env *= np.clip((duration-t)/.35, 0, 1)**2
            add(bus,start+.018*j,(body+tine)*env*.05*velocity,.35+.1*j)
    # The product proof has a 1.5-second reading pause before the CTA.
    bus *= np.clip((30-TIME)/.60, 0, 1)[:,None]
    return bus


def paper():
    bus = stereo_empty()
    rng = np.random.default_rng(163)
    for start, duration, peak, pan in [(.18,.29,.034,.40), (7.5,.44,.052,.57)]:
        t = np.arange(round(duration*RATE))/RATE
        u = t/duration
        noise = rng.normal(size=len(t))
        rustle = signal.sosfilt(signal.butter(2,[900,6100],btype='bandpass',fs=RATE,output='sos'),noise)
        env = np.sin(np.pi*u)**2 * (.3+.7*np.sin(np.pi*u*3.3)**4)
        tap = .46*np.sin(2*np.pi*(170*t+28*t*t))*np.exp(-t/.032)
        sound = env*rustle + tap*np.clip(t/.005,0,1)
        add(bus,start,sound*peak/np.max(np.abs(sound)),pan)
    return bus


@lru_cache(None)
def speak(cue):
    start, end, text = cue
    spoken = text.replace('SCHOOL','school').replace('WhatsApp','Whats App')
    result = subprocess.check_output(
        ['ffmpeg','-nostdin','-v','error','-f','lavfi','-i',f"flite=voice=slt:text='{spoken}'",
         '-af','highpass=f=78,acompressor=threshold=0.065:ratio=2.2:attack=8:release=110',
         '-ar',str(RATE),'-ac','1','-f','f32le','-'])
    voice = np.frombuffer(result,'<f4')
    active = np.flatnonzero(np.abs(voice)>.002)
    voice = voice[max(0,active[0]-240):min(len(voice),active[-1]+600)]
    # Keep adjacent cues close to their visual holds while maintaining pitch.
    speed = np.clip(len(voice)/RATE / (end-start-.07), .80, 1.5)
    result = subprocess.check_output(
        ['ffmpeg','-nostdin','-v','error','-f','f32le','-ar',str(RATE),'-ac','1','-i','pipe:0',
         '-af',f'atempo={speed:.6f}','-f','f32le','-'],input=voice.tobytes())
    voice = np.frombuffer(result,'<f4').astype(float)
    assert len(voice)/RATE <= end-start+.01, text
    voice *= min(2.8,.125 / np.sqrt(np.mean(voice**2)))
    fade = np.linspace(0,1,144)
    voice[:144] *= fade
    voice[-144:] *= fade[::-1]
    return voice


def narration(variant):
    stem = stereo_empty()
    timings = []
    for cue in CUES + [CLOSINGS[variant]]:
        start,end,text = cue
        voice = speak(cue)
        add(stem,start,voice,.5)
        timings.append(dict(start=start, speech_end=round(start+len(voice)/RATE,3),
                            caption_end=end, text=text))
    return stem, timings


def main():
    keys = music()
    keys *= 10**((-36-measure(keys)['LUFS'])/20)
    effects = paper()
    save('music', keys)
    save('paper-sfx', effects)
    report = {'music':measure(keys),'effects':measure(effects),'variants':{}}
    for variant in CLOSINGS:
        voice,timings = narration(variant)
        voice *= 10**((-16-measure(voice)['LUFS'])/20)
        voice = .71*np.tanh(voice/.71)
        save('guide-voice-'+variant,voice)
        mix = voice + keys + effects
        stats = measure(mix)
        gain_db = min(-15.25-stats['LUFS'], -1.5-stats['dBTP'])
        mix *= 10**(gain_db/20)
        save('preview-'+variant,mix)
        _, pcm = wavfile.read(OUT/('preview-'+variant+'.wav'))
        report['variants'][variant] = dict(guide=measure(voice), mix=measure(pcm/32768),
                                            bus_gain_db=round(gain_db,2),cues=timings)
    (OUT/'measurements.json').write_text(json.dumps(report,indent=2)+'\n')


if __name__ == '__main__':
    main()
