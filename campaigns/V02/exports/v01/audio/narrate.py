"""Reproduce the approved English takes with the project Kokoro runtime."""
import hashlib
import json
from pathlib import Path
import sys

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[4]
sys.path.insert(0, str(ROOT / 'scripts'))
import corex_voice as cv

LINES = {
    'B': 'Could you show what came in and what went out this month?',
    'C': 'Cash. Mobile money. Bank transfers. Can you account for every payment your business receives?',
    'Status': 'Try the live demo today, or reply FINANCE to this status. Corex Digital Solutions.',
}


def main():
    choice, profile, dictionary = cv.read_profile()
    assert choice == 'A' and profile['id'] == 'af_heart' and profile['speed'] == .96
    (OUT/'takes').mkdir(exist_ok=True)
    engine = cv.Voice()
    data = {'voice': profile, 'revision': cv.MODEL['revision'], 'takes': {}}
    for key, line in LINES.items():
        wave, (rec,) = engine.render([line], profile, dictionary)
        file = OUT / 'takes' / f'{key}.wav'
        cv.save(file, wave)
        rec['sha256'] = hashlib.sha256(file.read_bytes()).hexdigest()
        data['takes'][key] = rec
    (OUT/'narration.json').write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')


if __name__ == '__main__':
    main()
