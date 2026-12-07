"""Package v03 release candidates after the three finished exports pass QA."""
import hashlib
import json
import os
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
POST = ROOT / "campaigns/V01"
DELIVERY = POST / "exports/v03"
QA = POST / "revisions/v03/final-audit"
ARCHIVE = DELIVERY / "COREX_V01_v03_delivery.zip"

def sha(data):
    return hashlib.sha256(data).hexdigest()

def main():
    objects = {}
    def include(path, name=None, links=None):
        member = name or path.name
        if member in objects:
            raise ValueError(f"Duplicate delivery member {member}")
        data = path.read_bytes()
        if links:
            for old,new in links.items():
                data = data.replace(old.encode(),new.encode())
        objects[member] = (data, {"path": member, "bytes": len(data), "sha256": sha(data)})
        return objects[member][1]

    for key in ("4x5", "9x16", "status"):
        result = json.loads((QA / f"{key}-measurements.json").read_text())
        item = include(DELIVERY / result["file"])
        if not result["technical_targets_pass"] or item["sha256"] != result["sha256"]:
            raise RuntimeError(f"Final export missing a matching technical QA pass: {key}")
        item.update(placement=key, streams=result["streams"], frames=result["frame_count"],
                    loudness_lufs=result["lufs"], true_peak_dbtp=result["dbtp"],
                    faststart=result["faststart"], verified_decode=result["decoded_with_xerror"])
    for key in ("4x5", "9x16"):
        path = DELIVERY / f"COREX_V01_v03_cover_{key}.png"
        with Image.open(path) as cover:
            include(path).update(dimensions=list(cover.size))
    for filename in ["main.srt","status.srt","posting-captions.txt","voiceover-script.txt","README.md"]:
        include(DELIVERY / filename)
    include(QA / "owner-review.md","review/owner-review.md",links={
        "../../../infographics/v03/art/product/PROVENANCE.md":
            "https://github.com/231AG/corex-media-studio/blob/main/campaigns/V01/infographics/v03/art/product/PROVENANCE.md",
        "(check-exports.py)":
            "(https://github.com/231AG/corex-media-studio/blob/main/campaigns/V01/revisions/v03/final-audit/check-exports.py)",
    })
    for path in sorted(QA.iterdir()):
        if path.suffix in {".jpg", ".png", ".json"}:
            include(path, "review/" + path.name)
    include(POST / "infographics/v03/review/COREX_V01_v03_keyframes.pdf","review/keyframes.pdf")
    voice = json.loads((ROOT / "brand/voice/active.json").read_text())
    manifest = {"campaign":"V01","revision":"v03","gate":"D","owner_acceptance":"pending",
                "duration_seconds":26, "settled_cta_seconds":5.6, "voice":voice,
                "approved_keyframes_sha256":sha((POST/"infographics/v03/gate-b-manifest.json").read_bytes()),
                "files":[entry for _,entry in objects.values()]}
    manifest_path=DELIVERY / "manifest.json"
    manifest_path.write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+"\n")
    include(manifest_path)
    temporary=ARCHIVE.with_suffix(".zip.tmp")
    try:
        with ZipFile(temporary,"w",compression=ZIP_DEFLATED,compresslevel=3) as archive:
            for name,(data,_) in objects.items(): archive.writestr(name,data)
        with ZipFile(temporary) as archive:
            if set(archive.namelist())!=set(objects) or archive.testzip(): raise ValueError("Archive inventory mismatch")
            for name,(_,record) in objects.items():
                if sha(archive.read(name))!=record["sha256"]:raise ValueError(f"Archive hash mismatch: {name}")
        os.replace(temporary,ARCHIVE)
    finally:
        temporary.unlink(missing_ok=True)
    print(f"Verified {len(objects)} archive members in {ARCHIVE.name}")
if __name__=="__main__":
    main()
