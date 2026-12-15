"""Validate each packet's display time independently from browser scheduling."""
from assemble import D,COUNT,PLACEMENTS
from fractions import Fraction
import json,subprocess
def packets(f):
    data=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=time_base:packet=pts,duration','-of','json',str(f)]))
    tb=Fraction(data['streams'][0]['time_base'])
    pts=sorted(int(p['pts'])*tb for p in data['packets'])
    assert pts==[Fraction(n,30) for n in range(len(pts))]
    assert all(int(p['duration'])*tb==Fraction(1,30) for p in data['packets'])
    return len(pts)
if __name__=='__main__':
    counts={}
    for h in COUNT:
        for k in PLACEMENTS:
            f=D/('V02-'+h)/('COREX_V02-'+h+'_'+k+'.mp4')
            counts[f.name]=packets(f)
            assert counts[f.name]==COUNT[h]
    print(sum(counts.values()),'consecutive display times')
    (D/'qa/timestamps.json').write_text(json.dumps({'interval':'1/30 s','verified_packets':counts},indent=2)+'\n')
