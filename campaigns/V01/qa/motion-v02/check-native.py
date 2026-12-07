"""Run inside the Corex media workspace. Read released MP4s, check streams and sample decoded frames."""
from pathlib import Path
import hashlib
import json
import re
import subprocess
import numpy as np
from PIL import Image, ImageDraw

qa=Path(__file__).resolve().parent
post=qa.parents[1]
folder=post/'exports/v02'
timing=post/'previews/ai-v02'
report={}
for name in ('9x16','4x5','status'):
    path=folder/f'COREX_V01_v02_{name}.mp4'
    variant='status' if name=='status' else 'main'
    line=json.loads((timing/f'{variant}-timeline.json').read_text())
    cues=json.loads((timing/f'{variant}-cues.json').read_text())
    streams=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(path)]))
    v=next(s for s in streams['streams'] if s['codec_type']=='video')
    a=next(s for s in streams['streams'] if s['codec_type']=='audio')
    count=int(v['nb_frames'])
    assert tuple([v['codec_name'],v['pix_fmt'],v['width'],v['height'],v['avg_frame_rate']])==('h264','yuv420p',1080,1350 if name=='4x5' else 1920,'30/1')
    assert count==line['totalFrames']
    assert (a['codec_name'],a['channels'],a['sample_rate'])==('aac',2,'48000')
    proc=subprocess.run(['ffmpeg','-hide_banner','-nostdin','-xerror','-i',str(path),'-map','0:v','-map','0:a',
                         '-af','silencedetect=noise=-50dB:d=0.45,loudnorm=I=-15:TP=-1.5:LRA=9:print_format=json',
                         '-f','null','-'],capture_output=True,check=True)
    log=proc.stderr.decode()
    audio=json.loads(re.search(r'\{\s*"input_i".*?\}',log,re.S)[0])
    assert -16<=float(audio['input_i'])<=-14 and float(audio['input_tp'])<=-1
    # Decoding all frames to phone width permits whole-film uniform-frame checks and all exact sample choices.
    width=360
    height=v['height']//3
    proc=subprocess.Popen(['ffmpeg','-v','error','-nostdin','-threads','2','-i',str(path),'-an','-vf',
                          'scale=360:-1','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE)
    interval=sorted(set([0,12,30,45,60,count-1]+list(range(0,count,45))+[round((c['start']+c['end'])*15) for c in cues]))
    markers=set(line['sceneFrames'].values())|set(line['entryFrames'])|{line['secondHookFrame'],line['ctaFullFrame']}
    boundary=sorted({max(0,min(count-1,x+offset)) for x in markers for offset in (-1,0,6,12)})
    chosen=set(interval)|set(boundary)
    captures={}
    stddev=[]
    n=0
    while raw:=proc.stdout.read(width*height*3):
        assert len(raw)==width*height*3
        rgb=np.frombuffer(raw,dtype=np.uint8).reshape(height,width,3)
        stddev.append(rgb[::5,::5].std())
        if n in chosen:captures[n]=Image.frombytes('RGB',(width,height),raw)
        n+=1
    assert proc.wait()==0 and n==count and min(stddev)>3
    for group,frames,sz in [('phone',interval,360),('cuts',boundary,180)]:
        h=height*sz//360
        # Small pages keep each panel at native inspection size.
        columns=4 if group=='phone' else 6
        perpage=columns*(3 if group=='phone' else 4)
        for page,start in enumerate(range(0,len(frames),perpage),1):
            part=frames[start:start+perpage]
            sheet=Image.new('RGB',(columns*sz,((len(part)+columns-1)//columns)*(h+22)),'#dde6e4')
            pen=ImageDraw.Draw(sheet)
            for j,frame in enumerate(part):
                x,y=j%columns*sz,j//columns*(h+22)
                sheet.paste(captures[frame].resize((sz,h),Image.Resampling.LANCZOS),(x,y))
                pen.text((x+4,y+h+4),f'{name} | frame {frame} | {frame/30:.2f}s',fill='#173532')
            sheet.save(qa/f'{name}-{group}-{page}.jpg',quality=90)
    encoded=path.read_bytes()
    faststart=encoded.index(b'moov')<encoded.index(b'mdat')
    assert faststart
    audio_hash=subprocess.check_output(['ffmpeg','-v','error','-i',str(path),'-map','0:a:0','-c:a','copy',
                                        '-f','hash','-hash','sha256','-']).decode().strip()
    srt=(folder/f'{variant}.srt').read_text()
    approved=json.loads((post/'previews/motion-v01'/f'{variant}-cues.json').read_text())
    assert [c['text'] for c in cues]==[c['text'] for c in approved]
    data=srt.strip().split('\n\n')
    assert len(data)==len(cues)==11
    for i,(block,c) in enumerate(zip(data,cues),1):
        rows=block.splitlines()
        def stamp(t):
            m=round(t*1000)
            return f'{m//3600000:02}:{m//60000%60:02}:{m//1000%60:02},{m%1000:03}'
        assert rows[0]==str(i) and rows[1]==f'{stamp(c["start"])} --> {stamp(c["end"])}'
        assert '\n'.join(rows[2:])==c['text'] and len(rows)<=4
    report[name]={'file':path.name,'sha256':hashlib.sha256(encoded).hexdigest(),'bytes':len(encoded),
        'duration_sec':float(streams['format']['duration']),'count':n,'fps':v['r_frame_rate'],'width':v['width'],
        'height':v['height'],'video_codec':v['codec_name'],'pixel_format':v['pix_fmt'],'audio_codec':a['codec_name'],
        'channels':a['channels'],'audio_hz':a['sample_rate'],'audio_packet_hash':audio_hash,
        'LUFS':float(audio['input_i']),'peak_dBTP':float(audio['input_tp']),'loudness_range_LU':float(audio['input_lra']),
        'silence_events_below_minus50dB_450ms':re.findall(r'silence_(?:start|end): [0-9.]+',log),
        'minimum_sampled_spatial_stdev':round(float(min(stddev)),2),'faststart':faststart,
        'full_CTA_hold_s':round((count-line['ctaFullFrame'])/30,3),'phone_frames':interval,'boundary_frames':boundary}
    print(name,report[name]['LUFS'],report[name]['peak_dBTP'],n,flush=True)
assert report['9x16']['audio_packet_hash']==report['4x5']['audio_packet_hash']
(qa/'native-checks.json').write_text(json.dumps(report,indent=2)+'\n')
