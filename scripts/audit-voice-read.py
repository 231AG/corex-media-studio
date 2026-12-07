"""Cross-check local speech with an independent offline English recognizer."""
import argparse
import json
from pathlib import Path
import subprocess

import numpy as np
from faster_whisper import WhisperModel

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("files", nargs="+", type=Path)
parser.add_argument("--model", type=Path, default=Path(".cache/voice-qa/model"))
parser.add_argument("--output", type=Path, required=True)
args = parser.parse_args()
engine = WhisperModel(str(args.model), device="cpu", compute_type="int8", cpu_threads=2,
                      local_files_only=True)
results = []
for file in args.files:
    samples = subprocess.check_output([
        "ffmpeg", "-v", "error", "-nostdin", "-i", str(file),
        "-ac", "1", "-ar", "16000", "-f", "f32le", "pipe:1",
    ])
    segments, _ = engine.transcribe(np.frombuffer(samples, "<f4"), language="en",
                                    beam_size=4, condition_on_previous_text=False,
                                    word_timestamps=True)
    phrases = list(segments)
    results.append({
        "file": str(file),
        "text": " ".join(s.text.strip() for s in phrases),
        "words": [{"word": w.word.strip(), "start": w.start, "end": w.end}
                  for s in phrases for w in s.words],
    })
args.output.parent.mkdir(parents=True, exist_ok=True)
args.output.write_text(json.dumps(results, indent=2, ensure_ascii=False) + "\n")
