"""Zenodo veri setini (record 18303036) indirme ve doğrulama."""

from __future__ import annotations

import hashlib
import urllib.request
from pathlib import Path

RECORD_ID = "18303036"
BASE_URL = f"https://zenodo.org/api/records/{RECORD_ID}/files"
RAW_DIR = Path(__file__).resolve().parents[2] / "data" / "raw"

# Dosya adı -> md5 (Zenodo kaydındaki değerler)
FILES: dict[str, str] = {
    "GloBI_Curated.csv": "a8e280aad62f2f6d99ff00f84ef30cd1",
    "GloBI_taxonomic_review.csv": "128343e52804727e0f153b7b9107413f",
    "GloBI_bee_plant_Interactions_Summary.csv": "f90985e5df28f78f62119c7f399d7fd7",
}

# Not: GloBI_Curated.csv tamamen UTF-8 değil; okurken
# encoding="utf-8", errors="replace" (veya encoding_errors="replace") kullanın.
CSV_ENCODING = "utf-8"


def md5sum(path: Path, chunk: int = 1 << 20) -> str:
    h = hashlib.md5()
    with path.open("rb") as f:
        while block := f.read(chunk):
            h.update(block)
    return h.hexdigest()


def download(dest: Path = RAW_DIR, force: bool = False) -> list[Path]:
    """Eksik veya bozuk dosyaları indirir, md5 ile doğrular."""
    dest.mkdir(parents=True, exist_ok=True)
    paths = []
    for name, expected in FILES.items():
        path = dest / name
        if force or not path.exists() or md5sum(path) != expected:
            print(f"İndiriliyor: {name}")
            tmp = path.with_suffix(".part")
            urllib.request.urlretrieve(f"{BASE_URL}/{name}/content", tmp)
            if md5sum(tmp) != expected:
                tmp.unlink()
                raise RuntimeError(f"md5 uyuşmuyor: {name}")
            tmp.replace(path)
        else:
            print(f"Mevcut ve doğrulandı: {name}")
        paths.append(path)
    return paths


if __name__ == "__main__":
    download()
