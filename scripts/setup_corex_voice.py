"""Install pinned Linux x86-64 CPU speech tools and verify every model file."""
import argparse
import hashlib
import json
import platform
import shutil
import subprocess
import sys
import tempfile
import urllib.request
import venv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / '.cache/corex-voice'
LOCK = ROOT / 'scripts/corex-voice-linux-py312.txt'
MODEL = json.loads((ROOT / 'scripts/corex-voice-models.json').read_text())


def digest(path):
    with path.open('rb') as source:
        return hashlib.file_digest(source, 'sha256').hexdigest()


def install_model(name, expected):
    dest = CACHE / 'models' / name
    if dest.is_file() and digest(dest) == expected:
        print('Verified', name)
        return
    dest.parent.mkdir(parents=True, exist_ok=True)
    url = f"https://huggingface.co/{MODEL['repository']}/resolve/{MODEL['revision']}/{name}?download=true"
    with tempfile.NamedTemporaryFile(dir=dest.parent, delete=False) as temp:
        candidate = Path(temp.name)
    try:
        with urllib.request.urlopen(url, timeout=120) as response, candidate.open('wb') as handle:
            shutil.copyfileobj(response, handle)
        if digest(candidate) != expected:
            raise ValueError('SHA-256 mismatch for ' + name)
        candidate.replace(dest)
    finally:
        candidate.unlink(missing_ok=True)
    print('Downloaded and verified', name)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--venv', type=Path, default=CACHE / 'env')
    parser.add_argument('--wheelhouse', type=Path, help='Use previously downloaded wheels without network access to PyPI.')
    args = parser.parse_args()
    if (sys.version_info[:2],platform.system(),platform.machine()) != ((3,12),'Linux','x86_64'):
        raise SystemExit('This signed-off package lock targets Python 3.12 on Linux x86-64.')
    venv.EnvBuilder(with_pip=True).create(args.venv)
    python = str(args.venv.absolute()/'bin/python')
    cmd = [python,'-m','pip','--isolated','install','--disable-pip-version-check','--no-cache-dir',
           '--only-binary=:all:','--require-hashes','-r',str(LOCK)]
    if args.wheelhouse:
        cmd += ['--no-index','--find-links',str(args.wheelhouse)]
    else:
        cmd += ['--index-url','https://pypi.org/simple']
    subprocess.run(cmd,check=True)
    subprocess.run([python,'-m','pip','check'],check=True)
    for name, expected in MODEL['files'].items():
        install_model(name,expected)
    subprocess.run([python,'-c','from corex_voice import Voice; Voice(); print("Local CPU voice engine ready.")'],
                   check=True,cwd=ROOT/'scripts')


if __name__ == '__main__':
    main()
