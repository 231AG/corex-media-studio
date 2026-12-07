# Stock speech model and voice record

Corex V01 uses the public Kokoro-82M v1.0 weights from Hexgrad and the ONNX Community conversion. Both model cards identify Apache-2.0. That license permits commercial use of the model under its terms. Hexgrad expressly welcomes production and commercial deployments. Corex uses standard shipped voice embeddings and original advertising copy. No company assets, personal recordings, service credentials or narration text are sent to a TTS provider. [Upstream model card](https://huggingface.co/hexgrad/Kokoro-82M/blob/f3ff3571791e39611d31c381e3a41a3af07b4987/README.md) · [ONNX release](https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX/tree/1939ad2a8e416c0acfeecc08a694d14ef25f2231) · [Apache License 2.0](licenses/kokoro/Apache-2.0.txt)

| Audition | Stock preset | Language in upstream release | Original PyTorch preset hash prefix in upstream voice table |
|---|---|---|---|
| A | af_heart | American English | 0ab5709b |
| B | am_michael | American English | 9a443b79 |
| C | bf_emma | British English | d0a423de |

All three appear in the original voice table and ONNX release. Their separate ONNX files have exact SHA-256 values in the [asset manifest](../scripts/corex-voice-models.json). Hexgrad documents corpus-level provenance and labels for each preset. The release documents no separate per-preset restriction for these three. Individual performer identities, contracts and complete preset-specific training sets are not disclosed. Accordingly, describe the voices as synthetic English and let the owner judge fit and pronunciation. Do not identify a real speaker or imply a local narrator recorded them. [Upstream voice table](https://huggingface.co/hexgrad/Kokoro-82M/blob/f3ff3571791e39611d31c381e3a41a3af07b4987/VOICES.md)

Hexgrad describes permissive, public-domain and synthetic source material and credits two training sources. Koniwa’s tnc uses CC BY 3.0 and the SIWIS French speech database uses CC BY 4.0. Those upstream attributions, source links and revision snapshots are preserved in [the model notices](licenses/kokoro/HEXGRAD-MODEL-CARD.md). Corex generated new utterances from text; it used no audio clips from those datasets.

The publisher’s Apache-2.0 declarations cover licensed model materials. A release license cannot establish an individual endorsement, name or likeness release. The campaign's planned use is ordinary generated narration for Corex. Review any newly added voice against its publisher's terms before adding it to the catalog.

ONNX and ONNX Runtime ship with Apache-2.0 and MIT licensing respectively. The eSpeak-NG engine is GPL-licensed and the bundled data and wrapper retain their own notices. NumPy and SciPy use BSD-style licenses. Installed distributions retain their bundled license terms in the private local environment. The project publishes media outputs separately from its toolchain. [ONNX](https://github.com/onnx/onnx) · [ONNX Runtime](https://github.com/microsoft/onnxruntime) · [eSpeak-NG](https://github.com/espeak-ng/espeak-ng) · [eSpeak-NG loader](https://pypi.org/project/espeakng-loader/)
