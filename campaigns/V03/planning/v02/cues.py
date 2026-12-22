"""Caption proposal on the exact 30 fps timebase, matched to the two narration reads."""
from pathlib import Path
import json
P=Path(__file__).resolve().parent
clock=json.loads((P/'timing.json').read_text())
common=[
(7,89,'Why is History of Liberia|on my transcript?'),
(125,185,'The answer starts|at admission,'),
(185,226,'when the registrar selects'),
(226,265,'the student’s program.'),
(270,326,'Look under program|requirements.'),
(326,357,'There it is:'),
(359,446,'HIST 101,|History of Liberia.'),
(462,512,'Now check the transcript.'),
(525,564,'Same course code.'),
(564,600,'Same title.'),
(654,699,'Want to try it yourself?')]
def stamp(f):
    ms=round(f*1000/30)
    return '00:00:%02d,%03d'%divmod(ms,1000)
cues={}
for k,lines in clock.items():
    readings=common+([(705,759,'Message COLLEGE|on WhatsApp.')] if k=='feed-reels' else [(705,743,'Reply COLLEGE.')])
    assert ' '.join(r[2].replace('|',' ') for r in readings)==' '.join(w['text'] for w in lines)
    cues[k]=[{'in':a,'out':b,'lines':s.split('|')} for a,b,s in readings]
    srt=''
    for j,(a,b,s) in enumerate(readings):
        assert b-a>=30 and b<=813 and (j==0 or readings[j-1][1]<=a)
        assert len(s)*30/(b-a)<20
        srt+=f'{j+1}\n{stamp(a)} --> {stamp(b)}\n'+s.replace('|','\n')+'\n\n'
    (P/('captions-'+k+'.srt')).write_text(srt)
(P/'cues.json').write_text(json.dumps(cues,ensure_ascii=False,indent=2)+'\n')
