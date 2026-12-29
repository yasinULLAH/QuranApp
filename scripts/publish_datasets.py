import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST_PATH = ROOT / "scripts" / "kaggle_manifest.json"
DATASET_SLUG = "faiq-ul-bayan-quran-studio"
DATASET_TITLE = "Faiq-ul-Bayan Quran Studio — Complete Archive"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def zip_dir(src_dir: Path, out_zip: Path) -> None:
    with zipfile.ZipFile(out_zip, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for item in sorted(src_dir.rglob("*")):
            if item.is_file():
                zf.write(item, item.relative_to(src_dir))


def stage_packages(stage_dir: Path, zip_data: bool) -> dict:
    preserved_release = stage_dir / "release"
    backup_release = None
    if preserved_release.exists():
        backup_release = stage_dir.parent / "_release_preserve_tmp"
        if backup_release.exists():
            shutil.rmtree(backup_release)
        shutil.move(str(preserved_release), str(backup_release))
    if stage_dir.exists():
        shutil.rmtree(stage_dir)
    stage_dir.mkdir(parents=True, exist_ok=True)
    if backup_release and backup_release.exists():
        shutil.move(str(backup_release), str(stage_dir / "release"))

    info = {"files": {}}

    rel_dir = stage_dir / "release"
    if rel_dir.exists():
        for item in sorted(rel_dir.iterdir()):
            if item.is_file():
                info["files"][f"release/{item.name}"] = {"size": item.stat().st_size, "sha256": sha256_file(item)}

    for name in ["index.html", "faiq_ul_bayan_quran_app.html", "manifest.json", "version.json", "README.md", "faiq_ul_bayan_quran_complete.sqlite"]:
        src = ROOT / name
        if src.exists():
            dst = stage_dir / name
            shutil.copy2(src, dst)
            info["files"][name] = {"size": dst.stat().st_size, "sha256": sha256_file(dst)}

    for folder in ["data", "pages", "source"]:
        src = ROOT / folder
        if not src.exists():
            continue
        if zip_data:
            out_zip = stage_dir / f"{folder}.zip"
            zip_dir(src, out_zip)
            info["files"][out_zip.name] = {"size": out_zip.stat().st_size, "sha256": sha256_file(out_zip)}
        else:
            dst = stage_dir / folder
            shutil.copytree(src, dst)
            count = sum(1 for p in dst.rglob("*") if p.is_file())
            total = sum(p.stat().st_size for p in dst.rglob("*") if p.is_file())
            info["files"][folder] = {"files": count, "size": total}

    return info


def get_kaggle_username() -> str:
    cred_path = Path.home() / ".kaggle" / "credentials.json"
    if cred_path.exists():
        data = json.loads(cred_path.read_text(encoding="utf-8"))
        if data.get("username"):
            return data["username"]
    kaggle_json = Path.home() / ".kaggle" / "kaggle.json"
    if kaggle_json.exists():
        data = json.loads(kaggle_json.read_text(encoding="utf-8"))
        if data.get("username"):
            return data["username"]
    return os.environ.get("KAGGLE_USERNAME", "")


def publish_kaggle(stage_dir: Path, dry_run: bool, force: bool) -> None:
    meta_info = {}
    for item in sorted(stage_dir.rglob("*")):
        if item.is_file() and item.name != "dataset-metadata.json":
            rel = item.relative_to(stage_dir).as_posix()
            meta_info[rel] = sha256_file(item)

    fingerprint = hashlib.sha256(json.dumps(meta_info, sort_keys=True).encode("utf-8")).hexdigest()
    prev = {}
    if MANIFEST_PATH.exists():
        prev = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))

    if not force and prev.get("fingerprint") == fingerprint:
        print("Kaggle dataset fingerprint unchanged. Skipping upload.")
        return

    username = get_kaggle_username() or "yasinullah"
    dataset_meta = {
        "title": DATASET_TITLE,
        "id": f"{username}/{DATASET_SLUG}",
        "licenses": [{"name": "CC0-1.0"}],
    }
    (stage_dir / "dataset-metadata.json").write_text(json.dumps(dataset_meta, indent=2), encoding="utf-8")

    if dry_run:
        print(f"DRY RUN: would publish {dataset_meta['id']} (fingerprint {fingerprint})")
        return

    status = subprocess.run(["kaggle", "datasets", "status", dataset_meta["id"]], capture_output=True, text=True)
    if status.returncode == 0:
        cmd = ["kaggle", "datasets", "version", "-p", str(stage_dir), "-m", f"Sync {fingerprint[:10]}", "--dir-mode", "zip"]
    else:
        cmd = ["kaggle", "datasets", "create", "-p", str(stage_dir), "--dir-mode", "zip"]

    res = subprocess.run(cmd)
    if res.returncode != 0:
        sys.exit(res.returncode)

    MANIFEST_PATH.write_text(json.dumps({"id": dataset_meta["id"], "fingerprint": fingerprint, "files": meta_info}, indent=2), encoding="utf-8")
    print(f"Updated {MANIFEST_PATH}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--stage-only", metavar="DIR")
    parser.add_argument("--zip-data", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()

    stage_dir = Path(args.stage_only) if args.stage_only else (ROOT / "_stage_kaggle")
    info = stage_packages(stage_dir, zip_data=args.zip_data)
    print(json.dumps(info, indent=2))

    if args.stage_only:
        return

    publish_kaggle(stage_dir, dry_run=args.dry_run, force=args.force)


if __name__ == "__main__":
    main()
