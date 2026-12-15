"""Play one representative of each layout at normal speed in local headless Chromium."""
from pathlib import Path
import json,base64
from playwright.sync_api import sync_playwright
d=Path(__file__).resolve().parents[1]
results={}
with sync_playwright() as w:
    b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--disable-dev-shm-usage','--autoplay-policy=no-user-gesture-required'])
    for h,k in [('B','feed'),('C','status'),('A','reels')]:
        src=d/('V02-'+h)/('COREX_V02-'+h+'_'+k+'.mp4')
        height=450 if k=='feed' else 640
        p=b.new_page(viewport={'width':360,'height':height})
        p.set_default_timeout(60000)
        p.set_content(f'<style>body{{margin:0}}</style><video width="360" height="{height}" preload="auto"></video>')
        p.evaluate("""async data => {
            const bytes=Uint8Array.from(atob(data),c=>c.charCodeAt(0));
            const v=document.querySelector('video');
            v.src=URL.createObjectURL(new Blob([bytes],{type:'video/mp4'}));
            v.muted=false;
            await v.play();
        }""",base64.b64encode(src.read_bytes()).decode())
        p.wait_for_function('document.querySelector("video").ended')
        result=p.evaluate("""()=>{const v=document.querySelector('video'),q=v.getVideoPlaybackQuality();
            return {duration:v.duration,rate:v.playbackRate,muted:v.muted,audioBytes:v.webkitAudioDecodedByteCount,
            width:v.videoWidth,height:v.videoHeight,frames:q.totalVideoFrames,dropped:q.droppedVideoFrames,ended:v.ended,error:v.error}}""")
        print(src.name,result,flush=True)
        results[src.name]=result
        p.close()
        (d/'qa/playback.json').write_text(json.dumps(results,indent=2)+'\n')
    b.close()
