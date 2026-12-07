"""Fit two V01 voice takes to the same picture edit, then export WAV, SRT and timing data."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import re
import subprocess

import numpy as np
from scipy import signal
from scipy.io import wavfile

FPS = 30
RATE = 48000
SAMPLES_PER_FRAME = RATE // FPS
SCENES = [(0, 2), (2, 4), (4, 7), (7, 9), (9, 11)]
NAMES = ['cover', 'question', 'entries', 'demo', 'action']


def run_ffmpeg(args, data=None):
    return subprocess.run(['ffmpeg', '-nostdin', '-hide_banner', *args], input=data,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)


def measure(stereo):
    result = run_ffmpeg(['-f', 'f32le', '-ar', str(RATE), '-ac', '2', '-i', 'pipe:0',
                         '-af', 'loudnorm=I=-15:TP=-1.5:LRA=9:print_format=json',
                         '-f', 'null', '-'], stereo.astype('<f4').tobytes())
    stats = json.loads(re.search(r'\{\s*"input_i".*?\}', result.stderr.decode(), re.S)[0])
    return {label: float(stats['input_' + field]) for label, field in
            [('LUFS', 'i'), ('dBTP', 'tp'), ('LRA_LU', 'lra')]}


def write_json(path, obj):
    temp = path.with_suffix('.tmp')
    temp.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n')
    temp.replace(path)


def save_wav(path, data):
    if not np.isfinite(data).all() or np.abs(data).max() > .99998:
        raise ValueError(f'Invalid or clipping audio: {path.name}')
    tmp = path.with_suffix('.tmp')
    wavfile.write(tmp, RATE, np.rint(data * 32767).astype('<i2'))
    tmp.replace(path)


def read_phrase(path, preserve_join=False):
    # Filter while retaining unvoiced consonants, allow small safety handles around the activity.
    filters = [] if preserve_join else ['-af', 'highpass=f=65']
    result = run_ffmpeg(['-v', 'error', '-i', str(path), *filters,
                         '-ar', str(RATE), '-ac', '1', '-f', 'f32le', '-'])
    samples = np.frombuffer(result.stdout, dtype='<f4').astype(float)
    hop = RATE // 200
    padded = np.pad(samples, (0, (-len(samples)) % hop))
    rms = np.sqrt(np.mean(padded.reshape(-1, hop) ** 2, axis=1))
    activity = np.flatnonzero(rms > max(.0004, rms.max() * .005))
    if not len(activity):
        raise ValueError(f'Empty or silent phrase: {path}')
    start = max(0, (activity[0] - 5) * hop)
    end = min(len(samples), (activity[-1] + 9) * hop)
    voice = samples[start:end].copy()
    fade = np.linspace(0, 1, min(144, len(voice) // 2))
    if not preserve_join or start > 0:
        voice[:len(fade)] *= fade
    if not preserve_join or end < len(samples):
        voice[-len(fade):] *= fade[::-1]
    return voice, {'file':path.name, 'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
                   'source_seconds': round(len(samples) / RATE, 5),
                   'source_in': round(start / RATE, 5), 'source_out': round(end / RATE, 5),
                   'used_seconds': round(len(voice) / RATE, 5)}


def layout(voices):
    # Never change the voice rate. Budget each scene from real phrase lengths and natural gaps.
    # Measured CTA alternatives share the same picture cut and all preceding starts.
    lead = np.array([.08, .12, .15, .40, .15])
    gaps = np.array([.30, .19, .32, .22, .31])
    tails = np.array([.35, .46, .72, 1.55, 2.23])
    durations = []
    for i, (a, b) in enumerate(SCENES):
        speech = max(sum(len(phrase) / RATE for phrase in take[a:b]) for take in voices.values())
        durations.append(speech + lead[i] + gaps[i] * (b-a-1) + tails[i])
    remaining = max(0, 30 - sum(durations))
    weights = np.array([.09, .15, .24, .32, .20])
    durations = np.asarray(durations) + remaining * weights
    cuts = np.rint(np.r_[0, np.cumsum(durations)] * FPS).astype(int)
    starts = {}
    for variant, take in voices.items():
        take_starts = []
        for i, (a, b) in enumerate(SCENES):
            count = b - a
            gap = gaps[i] + min(.27, remaining * weights[i] / (3 * (count - 1)))
            pos = cuts[i] * SAMPLES_PER_FRAME + round(lead[i] * RATE)
            for audio in take[a:b]:
                take_starts.append(pos)
                pos += len(audio) + round(gap * RATE)
            if pos - round(gap * RATE) > cuts[i+1] * SAMPLES_PER_FRAME:
                raise ValueError(f'Speech overlaps the end of {NAMES[i]}')
        starts[variant] = take_starts
    return cuts, starts


def conversational_layout(voices):
    # Inside each scene, the chunks come from one continuous neural utterance.
    # Rejoin adjacent samples. Only independent utterances receive an editorial breath.
    breathe = [0.34, 0.42, 0.38, 0.44]
    origin = round(.045 * RATE)
    cuts = [0]
    starts = {variant: [] for variant in voices}
    for scene, (first, last) in enumerate(SCENES):
        stops = []
        for variant, phrases in voices.items():
            position = origin
            for phrase in phrases[first:last]:
                starts[variant].append(position)
                position += len(phrase)
            stops.append(position)
        end = max(stops)
        if scene < len(breathe):
            origin = end + round(breathe[scene] * RATE)
            # Cut two frames before the upcoming line; this also gives the prior caption room.
            cuts.append(round(origin / SAMPLES_PER_FRAME) - 2)
        else:
            # Preserve the number as a reading hold, measured from its fully legible frame.
            full_cta = min(cuts[-1]+14, round(starts['main'][-1]/SAMPLES_PER_FRAME))
            cuts.append(max(math.ceil(end/SAMPLES_PER_FRAME)+30, full_cta+3*FPS))
    return np.array(cuts),starts


def stamp(seconds):
    ms = round(seconds * 1000)
    return f'{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}'


def export_cues(out, variant, text, positions, voices, cuts, word_offsets=None):
    cues = []
    for i, (value, start, voice) in enumerate(zip(text, positions, voices)):
        scene_end = next(cuts[k+1] for k, (a,b) in enumerate(SCENES) if a <= i < b)
        end = min(start+len(voice)+round(.1*RATE), scene_end*SAMPLES_PER_FRAME,
                  positions[i+1] if i+1 < len(positions) else cuts[-1]*SAMPLES_PER_FRAME)
        cues.append({'start': round(start/RATE, 3), 'end': round(end/RATE, 3), 'text': value})
    write_json(out/f'{variant}-cues.json', cues)
    (out/f'{variant}.srt').write_text('\n'.join(
        f'{i}\n{stamp(c["start"])} --> {stamp(c["end"])}\n{c["text"]}\n'
        for i,c in enumerate(cues, 1)))
    word_offsets = word_offsets or [0, 0, 0]
    emph = [round((positions[i]/RATE + offset)*FPS) for i, offset in zip((4,5,6),word_offsets)]
    timing = {'fps': FPS, 'totalFrames': int(cuts[-1]), 'sceneFrames': dict(zip(NAMES,map(int,cuts))),
              'secondHookFrame': round(positions[1]/SAMPLES_PER_FRAME), 'entryFrames': emph,
              'ctaFullFrame': min(int(cuts[4])+14, round(positions[-1]/SAMPLES_PER_FRAME))}
    write_json(out/f'{variant}-timeline.json', timing)
    return cues, timing


def add_tone(bus, mono, when, pan):
    start = round(when * RATE)
    part = mono[:len(bus)-start]
    bus[start:start+len(part)] += part[:, None] * [math.cos(pan), math.sin(pan)]


def score(cuts):
    duration = cuts[-1] / FPS
    _, question, entries, demo, action = cuts[:-1] / FPS
    music = np.zeros((int(cuts[-1]) * SAMPLES_PER_FRAME, 2))
    # Original F major nine / C six-nine electric-piano voicings. Each chord decays under speech.
    events = [(question+.22, [53,60,64,67], 4.0, .84),
              (entries+.42, [48,55,62,64], 4.8, .69),
              (demo-1.8, [55,62], 1.75, .42),
              (demo+.15, [53,60,64,67], 5.5, .88),
              (action+.24, [48,55,62,64], 5.7, .77),
              (duration-2.30, [55,64], 2.1, .32)]
    for start, notes, length, velocity in events:
        t = np.arange(round(length*RATE)) / RATE
        env = (1-np.exp(-t/.028))*np.exp(-t/2.3)*np.clip((length-t)/.32,0,1)**2
        for i, midi in enumerate(notes):
            p = 2 * np.pi * 440 * 2**((midi-69)/12) * t
            body = np.sin(p+.52*np.exp(-4*t)*np.sin(2*p))+.075*np.exp(-3*t)*np.sin(3.003*p)
            add_tone(music, body*env*.051*velocity, start+.018*i, .57+.12*i)
    music *= np.clip((duration-np.arange(len(music))/RATE)/.62,0,1)[:,None]
    effects = np.zeros_like(music)
    rng = np.random.default_rng(163)
    for start, span, volume in [(.18,.28,.026),(entries,.40,.044)]:
        t=np.arange(round(span*RATE))/RATE
        rustle=signal.sosfilt(signal.butter(2,[900,5800], btype='bandpass', fs=RATE,output='sos'),
                             rng.normal(size=len(t)))
        envelope=np.sin(np.pi*t/span)**2*(.3+.7*np.sin(3.3*np.pi*t/span)**4)
        sound=rustle*envelope+.30*np.sin(2*np.pi*171*t)*np.exp(-t/.031)*np.clip(t/.004,0,1)
        add_tone(effects,sound*(volume/np.abs(sound).max()),start,.74)
    return music, effects


def duck_score(music, takes, positions):
    # Use 10 ms gain automation, with 110 ms look-ahead and 370 ms recovery.
    # Both variants share a bed; a longer closing line keeps the bed low a little longer.
    t = np.arange(math.ceil(len(music) / 480) + 1) * .010
    activity = np.zeros_like(t)
    for variant, phrases in takes.items():
        for phrase, index in zip(phrases, positions[variant]):
            begin = index / RATE
            end = (index + len(phrase)) / RATE
            attack = np.clip((t - begin + .11)/.11, 0, 1)
            release = np.clip((end + .37 - t)/.37, 0, 1)
            activity = np.maximum(activity, np.minimum(attack, release))
    gain = 10 ** (-3.5 * activity / 20)
    music *= np.interp(np.arange(len(music))/RATE, t, gain)[:, None]


def narration(phrases, positions, length, preserve_join=False):
    voice=np.zeros(length)
    for phrase,start in zip(phrases,positions):
        voice[start:start+len(phrase)]=phrase
    result=run_ffmpeg(['-v','error','-f','f32le','-ar',str(RATE),'-ac','1','-i','pipe:0',
                  '-af',('highpass=f=65,' if preserve_join else '')+'acompressor=threshold=0.12:ratio=1.8:attack=7:release=95',
                  '-f','f32le','-'], voice.astype('<f4').tobytes())
    mono=np.frombuffer(result.stdout,'<f4').astype(float)
    return np.repeat((mono/np.sqrt(2))[:,None],2,axis=1)


def active_rms(data):
    return 20*np.log10(max(1e-12, np.sqrt(np.mean(data**2))))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--campaign', type=Path, default=Path('campaigns/V01'))
    parser.add_argument('--revision', choices=['ai-v01','ai-v02'], default='ai-v02')
    args=parser.parse_args()
    studio=args.campaign/'audio'/args.revision
    out=args.campaign/'previews'/args.revision
    smooth=args.revision=='ai-v02'
    if smooth:
        studio.mkdir(exist_ok=True,parents=True)
    chunks=args.campaign/'audio/ai-v01/chunks'
    out.mkdir(exist_ok=True,parents=True)
    text = {}
    source = {}
    voices = {}
    for variant in ('main','status'):
        # The previously approved caption text remains canonical; all old timing is discarded.
        old=args.campaign/'previews/motion-v01'/f'{variant}-cues.json'
        text[variant]=[cue['text'] for cue in json.loads(old.read_text())]
        paths=[chunks/f'{i:02}.wav' for i in range(1,11)] + [chunks/f'11-{variant}.wav']
        if len(text[variant]) != len(paths):
            raise ValueError('Expected eleven approved cues per V01 cut')
        voices[variant],source[variant]=zip(*(read_phrase(path,preserve_join=smooth) for path in paths))
    cuts,starts=conversational_layout(voices) if smooth else layout(voices)
    music,effects=score(cuts)
    duck_score(music, voices, starts)
    music *= 10**((-33.5-measure(music)['LUFS'])/20)
    save_wav(studio/'music.wav', music)
    save_wav(studio/'sfx.wav', effects)
    report={'sample_rate':RATE,'channels':2,'music':measure(music),'sfx':measure(effects),'variants':{}}
    for variant,take in voices.items():
        offsets_file=chunks/'emphasis-offsets.json'
        offsets=None
        if offsets_file.exists():
            raw_offsets=json.loads(offsets_file.read_text())
            offsets=[max(0, float(raw_offsets[n])-source[variant][j]['source_in'])
                     for n,j in zip(('fees','attendance','grades'),(4,5,6))]
        cues,timing=export_cues(out,variant,text[variant],starts[variant],take,cuts,offsets)
        voice=narration(take,starts[variant],len(music),preserve_join=smooth)
        voice *= 10**((-15.45-measure(voice)['LUFS'])/20)
        # Soft knee on rare peaks. Stems stay moderate and sum to the published mix.
        voice = .80*np.tanh(voice/.80)
        for _ in range(3):
            combined=voice+music+effects
            stats=measure(combined)
            if abs(stats['LUFS']+15.2)<.15 and stats['dBTP']<=-1.1: break
            gain=min(-15.2-stats['LUFS'], -1.35-stats['dBTP'])
            voice *= 10**(gain/20)
        combined=voice+music+effects
        save_wav(studio/f'voice-{variant}.wav',voice)
        save_wav(studio/f'mix-{variant}.wav',combined)
        _,pcm=wavfile.read(studio/f'mix-{variant}.wav')
        stats=measure(pcm/32768)
        if not (-16<=stats['LUFS']<=-14 and stats['dBTP']<=-1):
            raise ValueError(f'{variant} falls outside loudness target: {stats}')
        samples=np.arange(len(voice))
        active=np.zeros(len(voice),dtype=bool)
        for phrase,start in zip(take,starts[variant]):active|=(samples>=start)&(samples<start+len(phrase))
        report['variants'][variant]={'mix':stats,'voice':measure(voice),'frames':int(cuts[-1]),
            'speech_vs_music_dB_RMS':round(active_rms(voice[active])-active_rms(music[active]),2),
            'emphasis_reference':'word offsets from source' if offsets else 'measured phrase starts',
            'timeline':timing,'phrases':[dict(info, start=c['start'],speech_end=round((start+len(v))/RATE,3),
              caption_end=c['end'],text=c['text']) for info,c,start,v in zip(source[variant],cues,starts[variant],take)]}
    write_json(studio/'measurements.json',report)
    print(json.dumps({k:v['mix'] for k,v in report['variants'].items()}))

if __name__=='__main__':
    main()
