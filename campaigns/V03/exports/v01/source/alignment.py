"""Verify the course and marker coordinates in encoded, full-resolution frames."""
import json,subprocess
import numpy as np
from pathlib import Path
d=Path(__file__).resolve().parents[1]
report={}
for name in ('feed','reels','status'):
    src=d/f'COREX_V03_{name}.mp4'
    x,y,width=(148,810,224) if name=='feed' else (181,1069,204)
    records={}
    for f in [50,449,450]:
        raw=subprocess.check_output(['ffmpeg','-v','error','-threads','2','-ss',str(f/30),'-i',str(src),'-an','-frames:v','1','-pix_fmt','rgb24','-f','rawvideo','pipe:1'])
        im=np.frombuffer(raw,dtype='uint8').reshape((-1,1080,3))
        data=im[y-61:y+61,x-50:x+width+14]
        orange=(data[:,:,0]>180)&(data[:,:,1]<170)&(data[:,:,2]<105)
        dark=data.mean(axis=2)<95
        def bounds(mask):
            yy,xx=np.where(mask)
            return [int(xx.min()+x-50),int(yy.min()+y-61),int(xx.max()+x-50),int(yy.max()+y-61)]
        records[f]={'code':bounds(dark),'marker':bounds(orange)}
    print(name,records)
    for field in ('code','marker'):
        assert np.ptp([r[field] for r in records.values()],axis=0).max()<=2
    report[name]=records
(d/'qa/alignment.json').write_text(json.dumps(report,indent=2)+'\n')
