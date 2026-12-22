"""Local 1x HTML video playback. Measures browser presentation, not human hearing."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import base64,json,sys
D=Path(__file__).resolve().parents[1]
report=D/'qa/playback.json'
results=json.loads(report.read_text()) if report.exists() else {}
with sync_playwright() as w:
    b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--disable-dev-shm-usage','--autoplay-policy=no-user-gesture-required'])
    for key in sys.argv[1:] or ['feed','reels','status','feed-muted']:
        layout=key.split('-')[0]
        height=450 if layout=='feed' else 640
        src=D/f'COREX_V03_{layout}.mp4'
        p=b.new_page(viewport={'width':360,'height':height})
        p.set_default_timeout(45000)
        p.set_content(f'<style>body{{margin:0}}</style><video width="360" height="{height}" preload="auto"></video>')
        p.evaluate("""async ([data,mute])=>{
         const v=document.querySelector('video');
         const bytes=Uint8Array.from(atob(data),c=>c.charCodeAt(0));
         v.src=URL.createObjectURL(new Blob([bytes],{type:'video/mp4'}));v.muted=mute;
         await v.play();
        }""",[base64.b64encode(src.read_bytes()).decode(),key.endswith('muted')])
        p.wait_for_function('document.querySelector("video").ended')
        check=p.evaluate("""()=>{const v=document.querySelector('video'),q=v.getVideoPlaybackQuality();
         return {duration:v.duration,rate:v.playbackRate,muted:v.muted,audioBytes:v.webkitAudioDecodedByteCount,
         width:v.videoWidth,height:v.videoHeight,frames:q.totalVideoFrames,dropped:q.droppedVideoFrames,ended:v.ended,error:v.error}}""")
        print(key,check,flush=True)
        results.setdefault(key,[]).append(check)
        report.write_text(json.dumps(results,indent=2)+'\n')
        p.close()
    b.close()
