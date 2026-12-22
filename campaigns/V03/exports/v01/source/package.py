"""Build two separate owner downloads. Run after the playback and editorial checks."""
from pathlib import Path
import hashlib,zipfile,shutil,json
d=Path(__file__).resolve().parents[1]
c=d.parents[1]
root=d.parents[3]
out=Path('/workspace/V03-review/Delivery')
out.mkdir(exist_ok=True,parents=True)
def sha(x):return hashlib.sha256(x.read_bytes()).hexdigest()
def allfiles(q):
    return [p for p in sorted(q.rglob('*')) if p.is_file() and '__pycache__' not in p.parts]
def release(target,entries):
    files={str(label):file for label,file in entries}
    with zipfile.ZipFile(target,'w') as z:
        for name,file in sorted(files.items()):
            meta=zipfile.ZipInfo(name,(2026,12,21,0,0,0))
            meta.compress_type=zipfile.ZIP_DEFLATED if file.suffix not in ['.mp4','.png','.jpg','.zip','.pdf'] else zipfile.ZIP_STORED
            z.writestr(meta,file.read_bytes(),compresslevel=3)
    with zipfile.ZipFile(target) as z:
        assert z.testzip() is None
        for name,file in files.items():assert hashlib.sha256(z.read(name)).hexdigest()==sha(file)
    print(target.name,len(files),target.stat().st_size)
    return len(files)
def send(file):
    dest=out/file.name
    shutil.copyfile(file,dest)
    assert sha(file)==sha(dest)
pub=d/'COREX_V03_publication.zip'
studio=d/'COREX_V03_studio.zip'
package=[('posting.txt',d/'posting.txt')]
for sub in ['captions','covers']:
    package.extend((q.relative_to(d),q) for q in allfiles(d/sub))
package.extend(('videos/'+q.name,q) for q in sorted(d.glob('*.mp4')))
package.extend(('stills/'+q.name,q) for q in allfiles(c/'planning/v02/layouts'))
count=release(pub,package)
inputs=[]
for tree in [d/'remotion',d/'source',d/'audio',d/'qa',d/'captions',d/'covers',c/'planning/v02',c/'infographics/v01',c/'evidence',root/'brand',root/'docs/licenses/kokoro']:
    inputs.extend(allfiles(tree))
inputs.extend([c/f for f in ('HOW_TO_EXPORT_AND_POST.md','evidence.json','infographic-plan.md','brief.md','V03-Gate-A.pdf')])
inputs.extend([root/f for f in ('package.json','package-lock.json','docs/VOICE_RIGHTS.md','docs/AI_NARRATION.md','docs/TOOLCHAIN_AND_LICENSES.md','scripts/corex_voice.py','scripts/setup_corex_voice.py','scripts/corex-voice-models.json','scripts/corex-voice-linux-py312.txt','campaigns/V01/audio/ai-v01/voices.json','scripts/audit-voice-read.py')])
inputs.append(d/'posting.txt')
docs=release(studio,[(file.relative_to(root),file) for file in inputs])
manifest=d/'manifest.json'
payload={'campaign':'V03','gate':'D','revision':'v01','approval_basis':sha(c/'planning/v02/manifest.json'),
         'zip_counts':{'publication':count,'studio':docs},
         'files':{str(f.relative_to(root)):sha(f) for f in allfiles(d)+[c/'HOW_TO_EXPORT_AND_POST.md'] if f!=manifest}}
manifest.write_text(json.dumps(payload,indent=2)+'\n')
for f in [*d.glob('*.mp4'),pub,studio,d/'qa/review.md',d/'posting.txt',manifest]:send(f)
print('Checked',len(payload['files']),'files',sha(manifest))
