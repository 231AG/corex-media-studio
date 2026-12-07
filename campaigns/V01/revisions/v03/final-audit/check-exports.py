"""Inspect the delivered v03 MP4s. Run from any directory after the final mux."""
import argparse
import hashlib
import json
import re
import struct
import subprocess
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent
CAMPAIGN = OUT.parents[2]
REPO = CAMPAIGN.parents[1]
EXPORTS = CAMPAIGN / "exports/v03"
GRAPHICS = CAMPAIGN / "infographics/v03"
GUIDE = json.loads((GRAPHICS / "audio-guide/timing-v01.json").read_text())
CUES = [cue["from_frame"] for cue in GUIDE["visual_cues"]]
PLACEMENTS = ["4x5", "9x16", "status"]
FIELD_NAMES = ("codec_name", "width", "height", "pix_fmt", "field_order",
               "r_frame_rate", "avg_frame_rate", "duration", "nb_frames", "sample_rate",
               "channel_layout", "channels", "start_time", "profile", "bit_rate")
FONT = ImageFont.truetype(str(next((REPO / "brand/fonts").glob("*.ttf"))), 14)

def digest(file):
    return hashlib.sha256(file.read_bytes()).hexdigest()

def container_atoms(path):
    atoms = []
    with path.open("rb") as f:
        while header := f.read(8):
            length, name = struct.unpack(">I4s", header)
            head = 8
            if length == 1:
                length, = struct.unpack(">Q", f.read(8))
                head = 16
            atoms.append(name.decode("ascii"))
            if not length:
                break
            if length < head:
                raise ValueError(f"Invalid MP4 box in {path.name}")
            f.seek(length - head, 1)
    return atoms

def sheet(path, samples, cols=5, w=158):
    height = max(round(im.height * w / im.width) for _, im in samples)
    output = Image.new("RGB", (cols * (w+8) + 8, ((len(samples)+cols-1)//cols)*(height+30)+8), "#edf2ed")
    d = ImageDraw.Draw(output)
    for i,(label,im) in enumerate(samples):
        x = 8 + i%cols*(w+8)
        y = 8 + i//cols*(height+30)
        small = im.copy()
        small.thumbnail((w,height),Image.Resampling.LANCZOS)
        output.paste(small,(x,y))
        d.text((x,y+height+4),label,fill="#154239",font=FONT)
    output.save(path,quality=89,optimize=True)

def validate_captions(variant):
    voice = "status" if variant=="status" else "main"
    file = EXPORTS/f"{voice}.srt"
    cues = GUIDE["voice_variants"][voice]["cues"]
    blocks = file.read_text().strip().split("\n\n")
    if len(cues)!=len(blocks):
        raise ValueError(f"Unexpected cue count in {file.name}")
    def seconds(t):
        h,m,rest = t.replace(",",".").split(":")
        return int(h)*3600+int(m)*60+float(rest)
    def words(t):
        return re.findall(r"[\w]+",t.casefold().replace("’","").replace("'",""))
    for i,(block,cue) in enumerate(zip(blocks,cues),1):
        number,span,*lines = block.splitlines()
        start,end = map(seconds,span.split(" --> "))
        if int(number)!=i or len(lines)>2 or not 0<=start<end<=26.0:
            raise ValueError(f"Invalid SRT cue {i}")
        if max(abs(cue["from_s"]-start),abs(cue["to_s"]-end))>.0011 or words(" ".join(lines))!=words(cue["text"]):
            raise ValueError(f"Timing or word mismatch in {file.name}, cue {i}")
    return {"file":file.name,"sha256":digest(file),"cue_count":len(cues),"matched_timing_and_words":True,"final_cue":cues[-1]["text"]}

def audio_similarity(path,variant):
    ref = CAMPAIGN/"audio/ai-v03"/("status.wav" if variant=="status" else "main.wav")
    def mono(file):
        raw=subprocess.check_output(["ffmpeg","-hide_banner","-loglevel","error","-nostdin","-i",str(file),"-map","0:a:0","-ac","1","-ar","16000","-f","f32le","pipe:1"])
        return np.frombuffer(raw,dtype="<f4")
    decoded,source=mono(path),mono(ref)
    n=min(len(decoded),len(source))
    return {"reference":ref.name,"compared_samples":n,"mono_sample_rate":16000,
            "waveform_correlation":round(float(np.corrcoef(decoded[:n],source[:n])[0,1]),7)}

def inspect_video(variant):
    path = EXPORTS / f"COREX_V01_v03_{variant}.mp4"
    probe = json.loads(subprocess.check_output(["ffprobe","-v","error","-show_streams","-show_format","-of","json",str(path)]))
    streams = {entry["codec_type"]:{k:entry[k] for k in FIELD_NAMES if k in entry} for entry in probe["streams"]}
    v,a = streams["video"],streams["audio"]
    h = 450 if variant=="4x5" else 640
    boundary = sorted({max(0,min(779,n+k)) for n in CUES for k in (-1,0,6)}|{779})
    # The key frames additionally show mid-transition, sample details and caption placements.
    detailed = [0,15,54,102,174,222,313,386,501,570,612,779]
    sample_set = set(range(0,780,30)) | set(boundary) | set(detailed)
    frames = {}
    changes = []
    count = 0
    black = []
    block = 360*h*3
    with tempfile.TemporaryFile() as log:
        cmd = ["ffmpeg","-nostdin","-hide_banner","-xerror","-threads","2","-filter_threads","1","-i",str(path),
               "-map","0:v:0","-vf",f"blackdetect=d=0.033:pix_th=0.02,scale=360:{h}:flags=area",
               "-pix_fmt","rgb24","-threads","1","-f","rawvideo","pipe:1",
               "-map","0:a:0","-af","silencedetect=n=-40dB:d=0.22,ebur128=peak=true","-f","null","-"]
        p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=log)
        prior = None
        while True:
            payload = p.stdout.read(block)
            if not payload:
                break
            if len(payload) != block:
                raise ValueError("Short raw-video frame")
            img = Image.frombytes("RGB",(360,h),payload)
            if count in sample_set:
                frames[count] = img
            tiny = np.asarray(img.resize((90,h//4),Image.Resampling.BOX),dtype=np.int16)
            if tiny.max()<20:
                black.append(count)
            if prior is not None:
                changes.append(float(np.abs(tiny-prior).mean()))
            count += 1
            prior = tiny
        rc = p.wait()
        log.seek(0)
        info = log.read().decode(errors="replace")
    if rc:
        raise RuntimeError(info[-2200:])
    summary = info.rsplit("Summary:",1)[1]
    lufs = float(re.search(r"\bI:\s+(-?[\d.]+) LUFS",summary).group(1))
    tp = float(re.search(r"\bPeak:\s+(-?[\d.]+) dBFS",summary).group(1))
    quiet = [float(s) for s in re.findall(r"silence_duration: ([\d.]+)",info)]
    atoms = container_atoms(path)
    faststart = atoms.index("moov") < atoms.index("mdat")
    cuts = {f"{start:03}-{end-1:03}":round(sum(changes[start:end-1]),3)
            for start,end in zip(CUES,CUES[1:]+[780])}
    hold = {"from_frame":612,"to_frame":779,"max_adjacent_MAD_90px":round(max(changes[612:]),4),
            "first_vs_last_MAD_360px":round(float(np.abs(np.asarray(frames[612],dtype=np.int16)-np.asarray(frames[779],dtype=np.int16)).mean()),4)}
    ref = GRAPHICS/"png"/("09-action-status_9x16.png" if variant=="status" else f"09-action_{variant}.png")
    refim = Image.open(ref).convert("RGB").resize((360,h),Image.Resampling.LANCZOS)
    hold["final_vs_approved_MAD_360px"] = round(float(np.abs(np.asarray(frames[779],dtype=np.int16)-np.asarray(refim,dtype=np.int16)).mean()),3)
    is_clean = v["codec_name"]=="h264" and v["pix_fmt"]=="yuv420p" and v["width"]==1080 and v["height"]==h*3 and v["avg_frame_rate"]=="30/1" and v["r_frame_rate"]=="30/1" and count==780 and a["codec_name"]=="aac" and a["channels"]==2 and a["sample_rate"]=="48000" and not black and faststart and -16 <= lufs <= -14 and tp <= -1 and abs(float(a["duration"])-26)<0.04
    sheet(OUT/f"{variant}-seconds.jpg",[(f"{n/30:.0f} s",frames[n]) for n in range(0,780,30)]+[("Last frame",frames[779])])
    sheet(OUT/f"{variant}-boundaries.jpg",[(f"f{n} · {n/30:.2f} s",frames[n]) for n in boundary],cols=6,w=160)
    sheet(OUT/f"{variant}-phone.jpg",[(f"f{n} · {n/30:.2f} s",frames[n]) for n in detailed],cols=3,w=360)
    return dict(file=path.name,bytes=path.stat().st_size,sha256=digest(path),streams=streams,
                frame_count=count,decoded_with_xerror=True,container_atoms=atoms,faststart=faststart,
                sidecar=validate_captions(variant),audio_source_comparison=audio_similarity(path,variant),
                lufs=lufs,dbtp=tp,full_mix_silence_durations_s=quiet,black_frames=black,
                black_intervals=re.findall(r"black_start:([^\n]+)",info),cta_stability=hold,
                within_scene_sum_of_adjacent_frame_MAD=cuts,technical_targets_pass=is_clean)

def frame_at(path,t,w):
    raw = subprocess.check_output(["ffmpeg","-v","error","-threads","2","-ss",str(t),"-i",str(path),"-frames:v","1","-vf",f"scale={w}:-2","-f","image2pipe","-c:v","png","-threads","1","-"])
    from io import BytesIO
    return Image.open(BytesIO(raw)).convert("RGB")
def compare():
    scenes=[("Books",.5,.5),("Records",8,3.8),("Demo",11.5,10.4),("Grades",12,17),("Invitation",15.5,23)]
    samples=[]
    for rev,column in (("v02",1),("v03",2)):
        op=CAMPAIGN/f"exports/{rev}/COREX_V01_{rev}_4x5.mp4"
        for scene in scenes:
            n=scene[column];samples.append((f"{rev}  {n:g}s   {scene[0]}",frame_at(op,n,222)))
    sheet(OUT/"v02-v03-comparison.jpg",samples,cols=5,w=209)

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("variants",nargs="*",metavar="PLACEMENT",help="4x5, 9x16 or status; defaults to all")
    args=parser.parse_args()
    if any(v not in PLACEMENTS for v in args.variants):
        parser.error("Unknown placement")
    for variant in args.variants or PLACEMENTS:
        result=inspect_video(variant)
        (OUT/f"{variant}-measurements.json").write_text(json.dumps(result,indent=2)+"\n")
        print(variant, result["technical_targets_pass"],result["lufs"],result["dbtp"],result["cta_stability"],flush=True)
    if all((OUT/f"{v}-measurements.json").exists() for v in PLACEMENTS):
        compare()
