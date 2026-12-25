"""Projede kullanılan dosya ve klasör yolları (tek yerden yönetilir)."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = ROOT / "data"
RAW_DIR = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"
GRIN_DIR = DATA_DIR / "external" / "grin"

INTERACTIONS_PARQUET = PROCESSED_DIR / "interactions.parquet"
FOOD_CLASS_CSV = PROCESSED_DIR / "plant_food_class.csv"

# Gıda sınıflandırmasının elle denetimi
AUDIT_DIR = DATA_DIR / "audit"
FOOD_AUDIT_CSV = AUDIT_DIR / "gida_denetimi.csv"
FOOD_KIND_CSV = AUDIT_DIR / "gida_urun_turu.csv"

RESULTS_DIR = ROOT / "results"
