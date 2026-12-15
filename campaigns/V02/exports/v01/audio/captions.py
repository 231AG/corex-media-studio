"""Fit alternative first phrases and the Status invitation to the checked Voice A takes."""
from pathlib import Path

OUT = Path(__file__).resolve().parent
MASTER = OUT.parents[2] / 'previews/v01/audio'
SHIFTS = {'A': 0, 'B': -600, 'C': 1800}


def parse(timestamp):
    hh, mm, ss = timestamp.split(':')
    return int(hh)*3600000 + int(mm)*60000 + int(ss.replace(',',''))


def stamp(milliseconds):
    sec, ms = divmod(milliseconds,1000)
    assert 0<=sec<60
    return f'00:00:{sec:02d},{ms:03d}'


def build():
    base=[]
    for block in (MASTER/'captions.srt').read_text().strip().split('\n\n'):
        number, times, text=block.split('\n',2)
        base.append((*map(parse,times.split(' --> ')),text))
    hooks={
        'A':base[:2],
        'B':[(230,1620,'Could you show\nwhat came in'),
             (1640,3290,'and what went out\nthis month?')],
        'C':[(230,1790,'Cash. Mobile money.'),
             (1810,3170,'Bank transfers.'),
             (3220,4690,'Can you account for\nevery payment'),
             (4710,6060,'your business receives?')]
    }
    for hook, shift in SHIFTS.items():
        for version in ['main','status']:
            cues=base[2:]
            if version=='status':
                cues[-2]=(27390,29470,'or reply FINANCE\nto this status.')
                cues[-1]=(29650,31650,'Corex Digital Solutions.')
            seq=hooks[hook]+[(a+shift,b+shift,t) for a,b,t in cues]
            dest=OUT/f'{hook}-{version}'
            dest.mkdir(exist_ok=True)
            blocks=[]
            last=0
            for i,(a,b,t) in enumerate(seq,1):
                assert last<=a<b and b-a>=1000
                assert len(t.splitlines())<=2 and max(map(len,t.splitlines()))<=29
                last=b
                blocks.append(f'{i}\n{stamp(a)} --> {stamp(b)}\n{t}')
            (dest/'captions.srt').write_text('\n\n'.join(blocks)+'\n')


if __name__=='__main__':
    build()
