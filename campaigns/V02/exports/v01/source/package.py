"""Build the two handoff archives. Run after review from a studio working copy."""
from assemble import D,ROOT,COUNT,PLACEMENTS
import json,zipfile,hashlib,csv
from pathlib import Path
from urllib.parse import urlparse,parse_qs
from PIL import Image
C=D.parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def items(folder):
    return [f for f in sorted(folder.rglob('*')) if f.is_file() and '__pycache__' not in f.parts and f.suffix not in ('.pyc','.zip')]
def add(archive,files):
    temp=archive.with_suffix('.tmp.zip')
    assert len(files)==len(set(files.values()))
    with zipfile.ZipFile(temp,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
        for f,arc in files.items():
            assert f.is_file() and not f.is_symlink() and '..' not in Path(arc).parts,f
            z.write(f,str(arc))
    with zipfile.ZipFile(temp) as z:
        assert set(z.namelist())==set(map(str,files.values()))
        for f,arc in files.items():assert z.read(str(arc))==f.read_bytes(),arc
    temp.replace(archive)
    print(archive.name,len(files),archive.stat().st_size,sha(archive),flush=True)
def build():
    post={D/'posting/START-HERE.txt':'START-HERE.txt'}
    for h in COUNT:
        for place in PLACEMENTS:
            rec=json.loads((D/'qa'/f'{h}-{place}.json').read_text())
            vid=D/('V02-'+h)/rec['name']
            assert sha(vid)==rec['sha256']
            for p in (vid,vid.with_suffix('.srt')):post[p]=p.relative_to(D)
    for f in items(D/'posting'):
        if f.name!='START-HERE.txt':post[f]=f.relative_to(D)
    for f in items(C/'infographics/v02/png'):post[f]='infographics/'+f.name
    assert len([x for x in post if x.suffix=='.png'])==21
    for f in post:
        if f.suffix=='.png':
            with Image.open(f) as im:
                assert im.size in [(1080,1350),(1080,1920)]
                im.verify()
    links=list(csv.DictReader((D/'posting/campaign-links.csv').open(encoding='utf-8-sig')))
    assert len(set(r['accountant_demo'] for r in links))==len(links)==15
    for r in links:
        u=urlparse(r['accountant_demo'])
        q=parse_qs(u.query)
        assert u.hostname=='demo-finance.corexlr.com' and u.path=='/login' and q['role']==['accountant'] and q['utm_content']==[r['variant'].lower()]
        assert q['utm_source']==[r['platform']] and q['utm_term']==[r['placement']]
        assert (D/r['variant']/r['video']).is_file()
        if r['placement']=='status':assert not r['whatsapp_inquiry']
        else:assert r['whatsapp_inquiry'].startswith('https://wa.me/231770021026?text=') and 'FINANCE' in r['whatsapp_inquiry']
    add(D/'COREX_V02_publication.zip',post)
    sources=[C/'DELIVERY.md',C/'HOW_TO_EXPORT_AND_POST.md',C/'refinement-audit.md',C/'infographic-plan-v02.md',C/'brief.md',
             ROOT/'brand/Corex-Digital-Solutions-owner-original.jpg',ROOT/'brand/voice/active.json',ROOT/'docs/VOICE_RIGHTS.md',
             ROOT/'campaigns/V01/audio/ai-v01/voices.json']
    for path in [C/'planning/refinement-v01',C/'infographics/v01/source',C/'infographics/v02',C/'evidence',
                 C/'previews/v01/audio',C/'previews/v01/proof',C/'previews/v01/source',ROOT/'brand/fonts',
                 ROOT/'docs/licenses/kokoro',D/'remotion',D/'audio',D/'source',D/'qa',D/'posting']:
        sources.extend(items(path))
    sources.extend((ROOT/'assets/screenshots/raw').glob('V02*.png'))
    for file in ['mix-ai-voice.py','corex_voice.py','setup_corex_voice.py','corex-voice-linux-py312.txt','corex-voice-models.json','audit-voice-read.py']:
        sources.append(ROOT/'scripts'/file)
    assert len(list((D/'remotion/picture').glob('*.mp4')))==11
    add(D/'COREX_V02_studio.zip',{f:f.relative_to(ROOT) for f in sources})
if __name__=='__main__':build()
