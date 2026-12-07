"""Finish the v03 picture masters with measured caption cues and the final stereo mix."""
import argparse
import json
import os
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
POST = ROOT / "campaigns/V01"
MOTION = POST / "revisions/v03/motion"
EXPORT = POST / "exports/v03"
GUIDE = POST / "infographics/v03/audio-guide/timing-v01.json"
FORMATS = ("4x5", "9x16", "status")
# Repeated lines are already burned into the approved headlines and end card.
# These captions supply all the additional speech. SRT retains every spoken line.
CAPTION_LINES = {
    2: ["A parent asks,"],
    4: ["With Corex,"],
    5: ["fees, attendance and grades", "are in one system."],
    6: ["You can explain which fees", "are still due,"],
    7: ["check the class register", "for a particular day,"],
    8: ["and talk through progress", "in a subject like English,"],
    9: ["without searching through", "three separate books."],
}

def ass_stamp(seconds):
    centis = round(seconds * 100)
    return f"{centis // 360000}:{centis // 6000 % 60:02}:{centis // 100 % 60:02}.{centis % 100:02}"

def write_captions(placement):
    guided = json.loads(GUIDE.read_text())
    cues = guided["voice_variants"]["status" if placement == "status" else "main"]["cues"]
    tall = placement != "4x5"
    height = 1920 if tall else 1350
    y = 629 if tall else 344
    header = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: {height}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Speech,Inter,50,&H00373C12,&H00373C12,&H00F2F8FA,&H00F2F8FA,0,0,0,0,100,100,0,0,1,0.85,0,8,72,72,0,1

[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
    lines = []
    for idx, segments in CAPTION_LINES.items():
        cue = cues[idx]
        assert " ".join(segments) == cue["text"]
        text = r"\N".join(segments)
        lines.append(f"Dialogue: 0,{ass_stamp(cue['from_s'])},{ass_stamp(cue['to_s'])},Speech,,0,0,0,,{{\\an8\\pos(540,{y})}}{text}")
    out = MOTION / f"captions-{placement}.ass"
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(header+"\n".join(lines)+"\n")
    return out

def main():
    arg = argparse.ArgumentParser(description=__doc__)
    arg.add_argument("placements", nargs="*", help="4x5, 9x16 or status; defaults to all")
    arg.add_argument("--captions-only", action="store_true")
    options = arg.parse_args()
    placements = options.placements or FORMATS
    if any(x not in FORMATS for x in placements):
        arg.error("Use 4x5, 9x16 or status")
    os.chdir(ROOT)
    EXPORT.mkdir(parents=True, exist_ok=True)
    # Fontconfig also caches system fallback faces used by libass.
    font_cache = ROOT / ".cache" / "v03-fonts"
    font_cache.mkdir(parents=True, exist_ok=True)
    environment = {**os.environ, "XDG_CACHE_HOME": str(font_cache)}
    for placement in placements:
        ass = write_captions(placement)
        if options.captions_only:
            continue
        silent = MOTION / f"picture-{placement}.mp4"
        audio = POST / "audio/ai-v03" / ("status.wav" if placement == "status" else "main.wav")
        out = EXPORT / f"COREX_V01_v03_{placement}.mp4"
        tmp = out.with_suffix(".tmp.mp4")
        try:
            subprocess.run([
                "ffmpeg","-nostdin","-loglevel","error","-y","-threads","2","-i",str(silent),"-i",str(audio),
                "-map","0:v:0","-map","1:a:0","-filter_threads","2",
                "-vf",f"ass={ass.relative_to(ROOT)}:fontsdir=brand/fonts",
                "-c:v","libx264","-preset","veryfast","-crf","17","-threads","3","-pix_fmt","yuv420p",
                "-c:a","aac","-b:a","192k","-ar","48000","-ac","2","-movflags","+faststart",str(tmp)
            ],check=True,env=environment)
            os.replace(tmp,out)
        finally:
            tmp.unlink(missing_ok=True)
if __name__=="__main__":
    main()
