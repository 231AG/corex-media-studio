"""Local-only 1x HTML5 playback test of the actual mux. No remote network requests."""
from pathlib import Path
import json,base64
from playwright.sync_api import sync_playwright
d=Path(__file__).resolve().parents[1]
src=d/'COREX_V02-A_preview_v01.mp4'
with sync_playwright() as w:
    b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--disable-dev-shm-usage','--autoplay-policy=no-user-gesture-required'])
    p=b.new_page(viewport={'width':360,'height':640})
    p.set_default_timeout(50000)
    p.set_content('<style>body{margin:0}</style><video width="360" height="640" preload="auto"></video>')
    p.evaluate("""data => {
        let bytes=Uint8Array.from(atob(data),c=>c.charCodeAt(0));
        document.querySelector('video').src=URL.createObjectURL(new Blob([bytes],{type:'video/mp4'}));
    }""",base64.b64encode(src.read_bytes()).decode())
    p.evaluate("""async()=>{let v=document.querySelector('video');v.muted=false;await v.play()}""")
    for s in [2.5,5.42,9.8,12.6,17.8,21.4,28.7,32.0]:
        p.wait_for_function('t => document.querySelector("video").currentTime>=t',arg=s)
        p.screenshot(path=str(Path('/tmp')/f'v02-html-{s}.png'))
    p.wait_for_function('document.querySelector("video").ended')
    result=p.evaluate("""()=>{let v=document.querySelector('video'),q=v.getVideoPlaybackQuality();
        return {duration:v.duration,rate:v.playbackRate,muted:v.muted,audioBytes:v.webkitAudioDecodedByteCount,
        width:v.videoWidth,height:v.videoHeight,frames:q.totalVideoFrames,dropped:q.droppedVideoFrames,ended:v.ended,error:v.error}}""")
    print(result)
    (d/'qa/playback.json').write_text(json.dumps(result,indent=2)+'\n')
    b.close()
