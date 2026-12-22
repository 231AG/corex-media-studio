# Gate C v02 review

**Scope** — Static storyboard, proposed captions and voice samples, 21 December 2026. No animation, music, effects, final mix or platform upload. The previous Gate A, B and C v01 files were preserved.

- **Image evidence.** Compared the genuine [planning entry](../../infographics/v01/evidence/course.png) with the [PDF line](../../infographics/v01/evidence/pdf-course.png). Both read HIST 101 History of Liberia. Only the code and title are visible in the row crops. The Registrar form shows the blank Program control only. The campus is a fictional illustration.
- **Alignment.** In the 1080 px exports, the printed code spans x148–371 in feed and x181–384 in vertical in scenes 1, 3 and 4. Code center height differs by at most one pixel. The bracket remains fixed. Title spacing follows the original documents.
- **Mobile and platform checks.** Reviewed all 11 unique frames at 360 × 450 and 360 × 640. The [bounds](bounds.json) fit the two safe areas. Scenes 1–4 share a common vertical layout. The last two vertical stills are alternatives. The feed and Reels close uses the verified phone number. Status asks for a reply.
- **Timing.** Both MP3s decode to 1,300,800 samples per channel at 48 kHz. Each SRT contains 12 cues. Automated speech recognition recovered the course code as H-I-S-T-101 in both reads, and the words match after normalizing case, punctuation and spacing. The quiet interval after “There it is” is 0.406 seconds at a −43 dB threshold. Both voice-only reads measured −17.6 LUFS integrated with peak −2.9 dBFS. The intentional pauses on the question, comparison and closing card leave room for the viewer to read.
- **Independent review.** A separate reviewer checked the phone images, code alignment, caption timing and closing variants. No blocking issue found. Speech recognition does not verify subjective delivery. Naturalness needs a listening check. Motion, final mix and playback checks are pending approval.

## Rebuild

From the studio root, use the existing local environments. Run only on a revision copy when making changes. The approved source assets must remain available at their original paths.

```sh
p=campaigns/V03/planning/v02
.cache/corex-voice/env/bin/python "$p/read.py"
python "$p/cues.py"
python "$p/layouts.py"
python "$p/packet.py"
```
