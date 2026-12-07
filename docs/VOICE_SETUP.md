# Local English voice setup

Corex uses Kokoro-82M v1.0 locally on CPU. This workspace targets Debian 13 x86-64, Python 3.12 and its existing FFmpeg installation. The model, tokenizer and three voice presets total about 94 MB. The first setup also downloads the pinned Python wheels. Allow about 1 GB for setup and temporary files.

Run these commands from /workspace/corex-media-studio. Model downloads come from a public versioned repository. Speech synthesis works offline after setup.

```sh
python3 scripts/setup_corex_voice.py
.cache/corex-voice/env/bin/python scripts/corex_voice.py --text "Explore the Corex High School demo." --out /tmp/corex-voice-check.wav
```

The installer creates a project-local virtual environment inside .cache/corex-voice, permits binary wheels only, verifies their SHA-256 hashes with pip, and verifies the hashes of all five model assets before loading the engine. The runtime uses CPU ONNX Runtime, eSpeak-NG for phonemes and ordinary stock voice embeddings. FFmpeg converts local audio files. The inference code exposes the model's existing duration output to align captions. Text and generated audio stay local.

A fresh environment can reuse verified cached assets and wheels. From the same project directory:

```sh
python3 scripts/setup_corex_voice.py --venv .cache/corex-voice/verification-env --wheelhouse .cache/corex-voice/wheels
```

The model checksum file is [corex-voice-models.json](../scripts/corex-voice-models.json). The [Python package lock](../scripts/corex-voice-linux-py312.txt) pins the full Linux CPU environment. Use a separate lock for other platforms. The [voice rights record](VOICE_RIGHTS.md) covers the model, preset sources and training-data attributions.

On 1 December 2026 a fresh, isolated virtual environment installed all 14 locked wheels from the local wheelhouse. Their individual digests were matched to the files published on PyPI. The installer reported a consistent dependency set, verified all five model files, and loaded the CPU inference session successfully. The environment used 552 MiB, the optional wheel cache 101 MiB and the model directory 90 MiB. Checksums also passed for all four archived model and license notices.
