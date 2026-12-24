"""Generate the V04 timing reads and caption cues with the studio voice runtime."""
from pathlib import Path
import json
import math
import subprocess
import sys
import tempfile

import numpy as np

PLAN = Path(__file__).resolve().parent
ROOT = PLAN.parents[3]
sys.path.insert(0, str(ROOT / "scripts"))
import corex_voice as voice

FPS = 30
SAMPLES_PER_FRAME = voice.RATE // FPS
LINES = {
    "cover": ["Give someone your phone.", "Can they answer three questions", "about your website without your help?"],
    "identity": ["First, who are you?", "On the Corex homepage,", "the name is right at the top.", "Can a first-time visitor", "find yours just as easily?"],
    "offer": ["What do you offer?", "Software for schools,", "clinics and businesses.", "Could a visitor describe your work", "in one sentence?"],
    "contact": ["How do I contact you?", "Open Contact,", "then tap the WhatsApp button."],
    "message": ["Let's talk about your website.", "Message WEBSITE on WhatsApp."],
    "status_cover": ["Give someone your phone.", "Can they find how to reach you?"],
    "reply": ["Let's talk about your website.", "Reply WEBSITE."],
}
EDITS = {
    "feed-reels": ["cover", "identity", "offer", "contact", "message"],
    "status": ["status_cover", "contact", "reply"],
}


def produce():
    selection, profile, overrides = voice.read_profile()
    assert selection == "A" and profile["id"] == "af_heart" and profile["speed"] == 0.96
    engine = voice.Voice()
    takes = {}
    for scene, lines in LINES.items():
        script = [line.replace("WEBSITE", "website") for line in lines]
        wave, chunks = engine.render(script, profile, overrides)
        windows = wave[:len(wave) // 240 * 240].reshape(-1, 240)
        active = np.flatnonzero(np.sqrt(np.mean(windows ** 2, axis=1)) > 10 ** (-51 / 20))
        start = max(0, int(active[0] - 4) * 240)
        end = min(len(wave), int(active[-1] + 8) * 240)
        clip = wave[start:end].copy()
        clip[:240] *= np.linspace(0, 1, 240)
        clip[-240:] *= np.linspace(1, 0, 240)
        clip *= min(0.82 / np.max(abs(clip)), 0.09 / np.sqrt(np.mean(clip ** 2)))
        takes[scene] = (clip, [(line, max(0, c["start_sample"]-start), min(len(clip),c["end_sample"]-start)) for line,c in zip(lines,chunks)])
    plans = {}
    for name, sequence in EDITS.items():
        frames = 0
        scenes, cues, samples = [], [], []
        for scene in sequence:
            take, segments = takes[scene]
            lead = 4 if not frames else 5
            tail = 10 if scene in ("message","reply") else 6
            length = lead + math.ceil(len(take) / SAMPLES_PER_FRAME) + tail
            if scene in ("message","reply"):
                length = max(length,150)
            unit = np.zeros(length * SAMPLES_PER_FRAME, dtype=np.float32)
            unit[lead*SAMPLES_PER_FRAME:lead*SAMPLES_PER_FRAME+len(take)] = take
            samples.append(unit)
            offset = (frames + lead) / FPS
            for line, a, b in segments:
                cues.append(dict(text=line, start=round(offset+a/voice.RATE,3), end=round(offset+b/voice.RATE,3)))
            scenes.append(dict(scene=scene,start_frame=frames,end_frame_exclusive=frames+length,voice_start=round(offset,3),voice_end=round(offset+len(take)/voice.RATE,3)))
            frames += length
        filename = PLAN / f"voice-{name}.mp3"
        with tempfile.TemporaryDirectory() as folder:
            original = Path(folder)/"read.wav"
            voice.save(original,np.concatenate(samples))
            subprocess.run(["ffmpeg","-loglevel","error","-nostdin","-y","-i",str(original),"-af","loudnorm=I=-17:TP=-2.5:LRA=7","-ar","48000","-b:a","144k",str(filename)],check=True)
        def stamp(seconds):
            ms=round(seconds*1000)
            h,ms=divmod(ms,3600000)
            m,ms=divmod(ms,60000)
            sec,ms=divmod(ms,1000)
            return f"{h:02}:{m:02}:{sec:02},{ms:03}"
        (PLAN/f"captions-{name}.srt").write_text("\n\n".join(f"{i}\n{stamp(c['start'])} --> {stamp(c['end'])}\n{c['text']}" for i,c in enumerate(cues,1))+"\n")
        plans[name]=dict(fps=FPS,frames=frames,duration=round(frames/FPS,3),scenes=scenes,cues=cues)
        print(name,frames,frames/FPS,flush=True)
    (PLAN/"timing.json").write_text(json.dumps(plans,indent=2,ensure_ascii=False)+"\n")


if __name__=="__main__":
    produce()
