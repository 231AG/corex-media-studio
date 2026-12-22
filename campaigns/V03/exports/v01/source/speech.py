"""Test the actual AAC mixes in mono and through a simulated small speaker."""
from pathlib import Path
import json,subprocess as s,hashlib,re
D=Path(__file__).resolve().parents[1]
R=D.parents[3]
store=R/'.cache/v03render'
files=[]
for k in ['feed','status']:
    f=D/f'COREX_V03_{k}.mp4'
    files.append(f)
    mono=store/(k+'-phone.wav')
    s.run(['ffmpeg','-v','error','-nostdin','-y','-i',f,'-vn','-af','highpass=f=270,lowpass=f=4400','-ac','1','-ar','16000',mono],check=True)
    files.append(mono)
def hash_audio(k):
    return hashlib.sha256(s.check_output(['ffmpeg','-v','error','-i',D/f'COREX_V03_{k}.mp4','-vn','-c:a','copy','-f','adts','-'])).hexdigest()
assert hash_audio('reels')==hash_audio('feed')
s.run([R/'.cache/voice-qa/bin/python',R/'scripts/audit-voice-read.py',*files,'--output',store/'recognition.json'],cwd=R,check=True)
def normalize(text):return re.sub('[^a-z0-9]','',text.lower())
summary=[]
for item in json.loads((store/'recognition.json').read_text()):
    f=Path(item['file'])
    cuefile='status' if 'status' in f.name else 'feed-reels'
    expected=' '.join(x['text'] for x in json.load(open(D/f'source/data/{cuefile}.json')))
    same=normalize(item['text'])==normalize(expected)
    summary.append({'test':f.name,'recovered':item['text'],'matches_normalized':same})
    print(f.name,same,item['text'])
(D/'qa/speech.json').write_text(json.dumps(summary,indent=2)+'\n')
