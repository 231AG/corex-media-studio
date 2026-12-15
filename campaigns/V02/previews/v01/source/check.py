"""Check the actual 9:16 mux and extract the review plates directly from it."""
from pathlib import Path
import hashlib,json,subprocess,statistics
from PIL import Image,ImageDraw,ImageFont,ImageStat
from layers import BASE,FONT
from motion import CUES,subplate,FPS,FRAMES
f=BASE/'COREX_V02-A_preview_v01.mp4'
out=BASE/'qa'
p=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(f)]))
v,a=p['streams']
assert (v['width'],v['height'],v['codec_name'],v['pix_fmt'],v['r_frame_rate'],v['nb_frames'])==(1080,1920,'h264','yuv420p','30/1','984')
assert (a['codec_name'],a['channels'],a['sample_rate'])==('aac',2,'48000')
assert abs(float(p['format']['duration'])-32.8)<.01
assert len(CUES)==13
boxes=[]
for j,(s,e,lines) in enumerate(CUES):
    x,y,r,b=subplate(j).getbbox()
    boxes.append([x+120,1406+y,r+120,b+1406])
    assert b+1406<=1570 and r+120<=960 and len(lines)<=2
am=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',str(f),'-vn','-af','loudnorm=I=-15:TP=-1:LRA=7:print_format=json','-f','null','-'],capture_output=True,check=True,text=True).stderr
stats=json.loads(am[am.rindex('{'):am.rindex('}')+1])
assert -16<=float(stats['input_i'])<=-14 and float(stats['input_tp'])<=-1
times=[0,1.3,2.9,4.7,5.5,6.9,8.5,9.35,10.8,12,14.5,15.6,16.42,17.2,17.85,18.1,19.36,20.4,21.5,23.9,25.6,26.9,28.7,32.6]
sel={round(t*FPS):i for i,t in enumerate(times)}
review=Image.new('RGB',(4*284,6*534),'#f2f4f3')
font=ImageFont.truetype(str(FONT),17)
seq=[]
with subprocess.Popen(['ffmpeg','-v','error','-xerror','-i',str(f),'-vf','scale=360:640:flags=lanczos','-pix_fmt','rgb24','-f','rawvideo','pipe:1'],stdout=subprocess.PIPE) as proc:
    for n in range(FRAMES):
        im=Image.frombytes('RGB',(360,640),proc.stdout.read(360*640*3))
        seq.append(ImageStat.Stat(im.convert('L')).stddev[0])
        if n in sel:
            i=sel[n]; x,y=284*(i%4)+6,534*(i//4)+4
            review.paste(im.resize((270,480),Image.Resampling.LANCZOS),(x,y))
            ImageDraw.Draw(review).text((x,y+488),f'{n/FPS:05.2f} s',fill='#064843',font=font)
    assert not proc.stdout.read() and proc.wait()==0
assert min(seq)>4
review.save(out/'sequence.jpg',quality=94,subsampling=0)
checks=dict(file=f.name,sha256=hashlib.sha256(f.read_bytes()).hexdigest(),bytes=f.stat().st_size,duration_s=p['format']['duration'],frames=len(seq),minimum_luma_stddev=min(seq),picture={k:v[k] for k in ('width','height','codec_name','profile','pix_fmt','r_frame_rate','duration','color_space')},audio={k:a[k] for k in ('codec_name','sample_rate','channels','duration','bit_rate')},audio_measurements={k:s for k,s in stats.items() if k.startswith('input')},caption_boxes=boxes)
(out/'technical.json').write_text(json.dumps(checks,indent=2)+'\n')
print(checks)
