"""Verify every encoded picture, audio stream and subtitle file. Save phone-size proof."""
from assemble import D,ROOT,COUNT,PLACEMENTS
import json,hashlib,subprocess,re,sys
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
QA=D/'qa'
QA.mkdir(exist_ok=True)
font=ImageFont.truetype(str(next((ROOT/'brand/fonts').glob('*.ttf'))),16)
def stamp(s):
    h,m,x=map(float,s.replace(',','.').split(':'))
    return round((h*3600+m*60+x)*30)
def check(h,p):
    name='COREX_V02-'+h+'_'+p
    f=D/('V02-'+h)/(name+'.mp4')
    meta=json.loads(subprocess.check_output(['ffprobe','-v','error','-print_format','json','-show_streams','-show_format',str(f)]))
    v,a=meta['streams']
    count=COUNT[h];offset=count-984
    H=450 if p=='feed' else 640
    assert (v['width'],v['height'],v['codec_name'],v['pix_fmt'],v['avg_frame_rate'],v['r_frame_rate'],int(v['nb_frames']))==(1080,H*3,'h264','yuv420p','30/1','30/1',count)
    assert (a['codec_name'],a['sample_rate'],a['channels'])==('aac','48000',2)
    for s in (v,a,meta['format']): assert abs(float(s['duration'])-count/30)<.002
    assert f.read_bytes().find(b'moov')<f.read_bytes().find(b'mdat')
    sub=f.with_suffix('.srt')
    kind=h+('-status' if p=='status' else '-main')
    assert sub.read_bytes()==(D/'audio'/kind/'captions.srt').read_bytes()
    assert ('reply FINANCE' in sub.read_text())==(p=='status')
    pts={};end=0
    for cue in sub.read_text().strip().split('\n\n'):
        j,tc,*lines=cue.splitlines()
        start,b=map(stamp,tc.split(' --> '))
        assert start>=end and start<b<=count and 1<=len(lines)<=2
        end=b
        pts[(start+b)//2]=int(j)
    assert len(pts)==(15 if h=='C' else 13)
    measure=subprocess.run(['ffmpeg','-hide_banner','-nostats','-xerror','-i',str(f),'-vn','-af','loudnorm=I=-15:TP=-1:LRA=7:print_format=json','-f','null','-'],text=True,capture_output=True,check=True).stderr
    stats=json.loads(measure[measure.rindex('{'):measure.rindex('}')+1])
    lu,tp=map(float,[stats['input_i'],stats['input_tp']])
    assert -16<=lu<=-14 and tp<=-1
    marks=[0, min(84,114+offset)]+[round(x*30)+offset for x in [5.55,8.84,12.8,17.32,18.1,21.76,28.76,32.4]]
    sheet=Image.new('RGB',(5*366,2*(H+38)),'#f3f2ed')
    low=255; spread=[];hold=None;drift=0
    with subprocess.Popen(['ffmpeg','-loglevel','error','-xerror','-threads','2','-filter_threads','1','-i',str(f),'-an','-vf',f'scale=360:{H}:flags=bicubic','-pix_fmt','rgb24','-f','rawvideo','pipe:1'],stdout=subprocess.PIPE) as dec:
        for i in range(count):
            data=dec.stdout.read(360*H*3)
            pixels=np.frombuffer(data,np.uint8).reshape(H,360,3)
            low=min(low,int(np.ptp(pixels[::8,::8,1])))
            if i in pts:
                y=367 if H==450 else 469
                caption=pixels[y:y+52,40:320,1]
                ink=caption>175 if i<119+offset else caption<145
                spread.append(int(ink.sum()))
            if i>=count-162:
                portion=pixels[:360 if H==450 else 453,::3,1].astype('int16')
                if hold is None:hold=portion
                drift=max(drift,float(np.abs(portion-hold).mean()))
            if i in marks:
                j=marks.index(i)
                x,y=(j%5)*366+3,(j//5)*(H+38)+3
                sheet.paste(Image.fromarray(pixels),(x,y))
                ImageDraw.Draw(sheet).text((x+6,y+H+6),f'{h}  /  {p}    {i/30:.2f} s',fill='#064843',font=font)
        assert not dec.stdout.read(1) and dec.wait()==0
    assert drift<1.5 and low>15 and min(spread)>90,(name,drift,low,spread)
    sheet.save(QA/(h+'-'+p+'.jpg'),quality=93,subsampling=0)
    summary=dict(name=f.name,sha256=hashlib.sha256(f.read_bytes()).hexdigest(),bytes=f.stat().st_size,height=H*3,width=1080,frames=count,fps=30,duration=count/30,video='H.264 yuv420p',audio='AAC 48 kHz stereo',LUFS=lu,dBTP=tp,captions=len(pts),min_caption_ink_pixels=min(spread),min_frame_green_range=low,settled_cta_frames=162,cta_max_mean_green_drift=round(drift,3))
    (QA/(h+'-'+p+'.json')).write_text(json.dumps(summary,indent=2)+'\n')
    print(f.name,count,lu,tp,flush=True)
if __name__=='__main__':
    for h in COUNT:
        for p in PLACEMENTS:
            if len(sys.argv)==1 or h+'-'+p in sys.argv[1:]:check(h,p)
