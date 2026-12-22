"""Validate every decoded frame against the renderer and keep evidence at phone size."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import numpy as np
import hashlib, json, subprocess as s, re
D=Path(__file__).resolve().parents[1]
C=D.parents[1]/'planning/v02'
cache=D.parents[3]/'.cache/v03render/full'
Q=D/'qa'
run=lambda args:s.check_output(list(map(str,args)))
def verify(kind):
    path=D/f'COREX_V03_{kind}.mp4'
    info=json.loads(run(['ffprobe','-v','error','-show_streams','-of','json',path]))
    v,a=info['streams']
    h=1350 if kind=='feed' else 1920
    assert (v['width'],v['height'],v['pix_fmt'],v['r_frame_rate'],v['codec_name'],v['nb_frames'])==(1080,h,'yuv420p','30/1','h264','813')
    assert (a['codec_name'],a['sample_rate'],a['channels'])==('aac','48000',2)
    assert float(v['duration'])==float(a['duration'])==27.1
    data=path.read_bytes()
    assert 0<data.find(b'moov')<data.find(b'mdat')
    pts=json.loads(run(['ffprobe','-v','error','-select_streams','v','-show_entries','frame=pts_time','-of','json',path]))['frames']
    assert len(pts)==813 and all(abs(float(f['pts_time'])-i/30)<.000001 for i,f in enumerate(pts))
    log=s.run(['ffmpeg','-hide_banner','-nostats','-xerror','-i',path,'-vn','-af','loudnorm=I=-15:TP=-1:LRA=8:print_format=json','-f','null','-'],stderr=s.PIPE,check=True).stderr.decode()
    levels=json.loads(re.search(r'[{][^{}]+[}]',log).group())
    assert -16<=float(levels['input_i'])<=-14 and float(levels['input_tp'])<=-1,levels
    out=s.Popen(['ffmpeg','-v','error','-xerror','-threads','2','-i',path,'-an','-vf','scale=360:-1:flags=lanczos','-pix_fmt','rgb24','-f','rawvideo','pipe:1'],stdout=s.PIPE)
    frames={}; ref={};delta=[];agreement={}; allsamples=set()
    cues=json.load(open(D/'source/data'/('status.json' if kind=='status' else 'feed-reels.json')))
    mids=[round((c['startMs']+c['endMs'])*.015) for c in cues]
    cuts=[0,22,36,49,89,119,120,157,269,270,309,325,339,354,449,450,461,600,644,645,728,780,812]
    hero=[50,157,421,541,797]
    allsamples=set(mids+cuts+hero+list(range(0,813,30)))
    for f in range(813):
        raw=out.stdout.read(360*(h//3)*3)
        array=np.frombuffer(raw,dtype=np.uint8).reshape(h//3,360,3)
        source=cache/kind/f'{f:04}.png'
        inode=source.stat().st_ino
        if inode not in ref:
            ref[inode]=np.array(Image.open(source).convert('RGB').resize((360,h//3),Image.Resampling.LANCZOS),dtype=np.int16)
        delta.append(round(float(np.abs(ref[inode]-array).mean()),3))
        if f in allsamples:frames[f]=Image.fromarray(array)
        if f in hero:
            idx=hero.index(f)+1
            label='feed' if kind=='feed' else 'status' if kind=='status' and idx==5 else 'vertical'
            plate=np.array(Image.open(C/f'phone/{label}-{idx:02}.png').convert('RGB'),dtype='int16')
            agreement[f]=round(float(np.abs(plate-array).mean()),3)
    assert not out.stdout.read(1) and out.wait()==0
    print(kind,'max pixel error',max(delta),'vs signed frames',agreement,'loudness',levels['input_i'],flush=True)
    assert max(delta)<4 and max(agreement.values())<4
    def sheet(tag,indices,width,cols):
        height=h*width//1080
        bg=Image.new('RGB',(cols*(width+6)+6,((len(indices)+cols-1)//cols)*(height+28)+6),'#dcebe8')
        draw=ImageDraw.Draw(bg)
        for i,num in enumerate(indices):
            x=6+i%cols*(width+6);y=6+i//cols*(height+28)
            draw.text((x,y),f'F{num:03d}    {num/30:.2f} s',fill='#173532')
            bg.paste(frames[num].resize((width,height),Image.Resampling.LANCZOS),(x,y+18))
        bg.save(Q/f'{kind}-{tag}.jpg',quality=93,subsampling=0)
    sheet('overview',hero,360,5)
    sheet('captions',mids,270,4)
    sheet('boundaries',cuts,180,6)
    sheet('intervals',sorted(set(list(range(0,813,30))+[812])),180,5)
    return dict(file=path.name,sha256=hashlib.sha256(data).hexdigest(),bytes=len(data),pixels=[1080,h],duration=27.1,frames=len(pts),fps=30,
                timestamps_ok=True,h264=True,faststart=True,audio='AAC-LC 48 kHz stereo',lufs=float(levels['input_i']),
                peak_dbtp=float(levels['input_tp']),worst_mean_rgb_error=max(delta),gate_c_mean_rgb_errors=agreement,caption_midpoints=mids)
results={}
for k in ['feed','reels','status']:
    results[k]=verify(k)
    (Q/'encoded.json').write_text(json.dumps(results,indent=2)+'\n')
