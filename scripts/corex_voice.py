"""Offline Kokoro narration. Run with the project-local voice environment."""
import argparse
import ctypes as ct
import hashlib
import json
from pathlib import Path
import re
import subprocess

import espeakng_loader
import numpy as np
import onnx
import onnxruntime as ort
from scipy.io import wavfile

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / '.cache/corex-voice/models'
OUT = ROOT / 'campaigns/V01/audio/ai-v01'
RATE = 24000
CATALOG = json.loads((OUT/'voices.json').read_text())
MODEL = json.loads((ROOT/'scripts/corex-voice-models.json').read_text())
ACTIVE = ROOT/'brand/voice/active.json'
# Periods and commas here affect prosody. Captions retain approved case.
GROUPS = [
    ['Three record books.', 'One school.'],
    ['A parent asks,', 'how is my child doing this term?'],
    ['You open one book for fees,', 'another for attendance,', 'and a third for grades.'],
    ['In the Corex High School demo,', 'you can explore all three.'],
    ['Want to try it?', 'Message SCHOOL on WhatsApp.'],
    ['Want to try it?', 'Reply SCHOOL.'],
]


def read_profile(choice=None):
    active = json.loads(ACTIVE.read_text()) if ACTIVE.exists() else {}
    selected = choice or active.get('choice','A')
    base = CATALOG['voices'][selected]
    if not choice and active:
        if active.get('model_revision',MODEL['revision']) != MODEL['revision']:
            raise ValueError('Selected model revision is unavailable')
        base = dict(base, **{k:active[k] for k in base.keys() & active.keys()})
    overrides = {**CATALOG['pronunciation_overrides'],**active.get('pronunciation_overrides',{})}
    return selected,base,overrides


class Voice:
    def __init__(self):
        for file, digest in MODEL['files'].items():
            with (ASSETS/file).open('rb') as f:
                if hashlib.file_digest(f,'sha256').hexdigest() != digest:
                    raise ValueError(f'Check model download for {file}')
        model = onnx.load(ASSETS/'onnx/model_quantized.onnx')
        # Expose its existing per-token frame count without modifying the network or weights.
        duration_name = '/encoder/Gather_output_0'
        model.graph.output.append(onnx.helper.make_tensor_value_info(duration_name,onnx.TensorProto.INT64,[None]))
        options = ort.SessionOptions()
        options.intra_op_num_threads = 2
        options.inter_op_num_threads = 1
        ort.set_seed(231)
        self.net = ort.InferenceSession(model.SerializeToString(),options,providers=['CPUExecutionProvider'])
        self.vocab = json.loads((ASSETS/'tokenizer.json').read_text())['model']['vocab']
        self.lib = espeakng_loader.load_library()
        self.lib.espeak_Initialize.argtypes = [ct.c_int,ct.c_int,ct.c_char_p,ct.c_int]
        if self.lib.espeak_Initialize(2,0,espeakng_loader.get_data_path().encode(),0) < 0:
            raise RuntimeError('eSpeak-NG initialization failed')
        self.lib.espeak_TextToPhonemes.argtypes = [ct.POINTER(ct.c_char_p),ct.c_int,ct.c_int]
        self.lib.espeak_TextToPhonemes.restype = ct.c_char_p

    def phones(self,text,locale,overrides):
        if self.lib.espeak_SetVoiceByName(('en-us' if locale=='en-us' else 'en').encode()):
            raise ValueError(locale)
        punctuation = r'[.!?,:;—…“”"]'
        rx = r'\b(?:'+ '|'.join(map(re.escape,overrides)) +r')\b|'+punctuation
        parts = []
        for part in re.split('('+rx+')',text):
            if not part.strip():
                if part: parts.append(' ')
                continue
            if part in overrides:
                parts.append(overrides[part])
            elif re.fullmatch(punctuation,part):
                parts.append(part)
            else:
                value = ct.c_char_p(part.strip().encode())
                phonemes = []
                while value.value:
                    phonemes.append(self.lib.espeak_TextToPhonemes(ct.byref(value),1,2).decode())
                p = ' '.join(phonemes).replace('r','ɹ').replace('ʲ','j').replace('x','k').replace('ɬ','l')
                parts.append((' ' if part[0].isspace() else '')+p+(' ' if part[-1].isspace() else ''))
        return ' '.join(''.join(ch for ch in ''.join(parts) if ch in self.vocab).split())

    def render(self,parts,profile,overrides):
        phrases = [self.phones(p,profile['locale'],overrides) for p in parts]
        phones = ' '.join(phrases)
        if not 1 <= len(phones) <= 510:
            raise ValueError('Synthesis requires 1–510 phoneme tokens per utterance')
        tokens = [0]+[self.vocab[ch] for ch in phones]+[0]
        table = np.fromfile(ASSETS/'voices'/f"{profile['id']}.bin",'<f4').reshape(-1,256)
        wave,counts = self.net.run(None,{'input_ids':np.array([tokens],np.int64),
            'style':table[len(phones)-1:len(phones)],'speed':np.array([profile['speed']],np.float32)})
        wave = wave.reshape(-1)
        counts = counts.reshape(-1)
        if len(counts)!=len(tokens) or not np.isfinite(wave).all():
            raise ValueError('Invalid model outputs')
        # The decoder upsamples each predicted frame by 600 samples at 24kHz.
        if abs(len(wave)-600*sum(counts))>600:
            raise ValueError('Unexpected decoder duration')
        bounds = np.r_[0,np.cumsum(counts)*600].astype(int)
        starts = [1]
        for p in phrases[:-1]:
            starts.append(starts[-1]+len(p)+1)
        cuts = [0]+[int((bounds[s]+bounds[s-1])//2) for s in starts[1:]]+[len(wave)]
        records = []
        for i,p in enumerate(phrases):
            record = {'text':parts[i],'phones':p,'start_sample':cuts[i],'end_sample':cuts[i+1]}
            for word in ['fees','attendance','grades']:
                if re.search(r'\b'+word+r'\b',parts[i],re.I):
                    match = p.rindex(' ')+1
                    record['noun'] = word
                    record['noun_offset_s'] = round((bounds[starts[i]+match]-cuts[i])/RATE,4)
            records.append(record)
        return wave,records


def save(path,wave):
    path.parent.mkdir(parents=True,exist_ok=True)
    wavfile.write(path,RATE,(np.clip(wave,-1,1)*32767).round().astype('<i2'))


def audition(engine,key):
    _,profile,overrides = read_profile(key)
    wave,_ = engine.render(['In the Corex High School demo, you can explore all three.', 'Want to try it?', 'Message SCHOOL on WhatsApp.'],profile,overrides)
    path = OUT/f'audition-{key}.wav'
    save(path,wave)
    subprocess.run(['ffmpeg','-y','-nostdin','-loglevel','error','-i',str(path),
        '-af','loudnorm=I=-16:TP=-2:LRA=8','-ar','48000','-c:a','libmp3lame','-q:a','2',
        str(path.with_suffix('.mp3'))],check=True)


def produce(engine,choice):
    selected,profile,overrides = read_profile(choice)
    for key in CATALOG['voices']: audition(engine,key)
    manifest = {'choice':selected,'profile':profile,'sample_rate_hz':RATE,'chunks':[]}
    index = 0
    for i,grp in enumerate(GROUPS):
        wave,records = engine.render(grp,profile,overrides)
        for j,r in enumerate(records):
            if i==5 and j==0: continue
            index += 1
            name = f'{index:02}.wav' if i<4 or (i==4 and j==0) else ('11-main.wav' if i==4 else '11-status.wav')
            save(OUT/'chunks'/name,wave[r['start_sample']:r['end_sample']])
            manifest['chunks'].append({**r,'file':name})
    offsets = {r['noun']: r['noun_offset_s'] for r in manifest['chunks'] if 'noun' in r}
    (OUT/'chunks'/'emphasis-offsets.json').write_text(json.dumps(offsets,indent=2)+'\n')
    (OUT/'chunks.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    group=parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--text')
    group.add_argument('--v01',action='store_true')
    parser.add_argument('--out',type=Path)
    parser.add_argument('--voice',choices=list(CATALOG['voices']))
    args=parser.parse_args()
    if args.text and not args.out: parser.error('--text requires --out')
    engine=Voice()
    if args.v01: produce(engine,args.voice)
    else:
        _,profile,overrides=read_profile(args.voice)
        paragraphs=[line.strip() for line in args.text.splitlines() if line.strip()]
        pieces=[]
        for line in paragraphs:
            if len(engine.phones(line,profile['locale'],overrides))<=510:
                units=[line]
            else:
                units=re.split(r'(?<=[.!?])\s+',line)
            for unit in units:
                if pieces: pieces.append(np.zeros(RATE//5,np.float32))
                pieces.append(engine.render([unit],profile,overrides)[0])
        save(args.out,np.concatenate(pieces))
