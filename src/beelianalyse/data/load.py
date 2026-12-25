"""GloBI_Curated.csv dosyasını okuyup analiz için sade bir parquet tabloya çevirir."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from beelianalyse.paths import INTERACTIONS_PARQUET, PROCESSED_DIR, RAW_DIR

COLUMNS = [
    "id",
    "bee_species",
    "bee_genus",
    "bee_family",
    "interactionTypeName",
    "plant_species",
    "plant_genus",
    "plant_family",
    "plant_level",
    "x",
    "y",
    "database",
    "referenceCitation",
    "referenceDoi",
    "sourceArchiveURI",
    "sourceCatalogNumber",
    "bee_endemic",
    "plant_endemic",
]

# Ana analizde tozlaşmaya en yakın etkileşim tipleri
CORE_TYPES = frozenset({"visitsflowersof", "pollinates", "visits"})
# Duyarlılık analizinde eklenen, çoğunlukla müze örneklerinden gelen tipler
BROAD_TYPES = CORE_TYPES | {"interactswith", "hashost"}

# Geçerli bilimsel ad biçimi: "Cins tür"; bitkilerde melez işareti (×) ve tireye izin verilir
BINOMIAL = r"^[A-Z][a-z]+ ×?[a-z][a-z\-]+$"


def coord_valid(x: pd.Series, y: pd.Series) -> pd.Series:
    """Temel koordinat denetimi: eksik değil, geçerli aralıkta, (0, 0) değil.

    Not: Bu denetim koordinatın gerçekten doğru yerde olduğunu kanıtlamaz (6.9);
    bölgesel analizler bu yüzden yalnızca ek analiz olarak raporlanır.
    """
    ok = x.notna() & y.notna() & x.between(-180, 180) & y.between(-90, 90)
    return ok & ~((x == 0) & (y == 0))


def region_of(x: pd.Series, y: pd.Series) -> pd.Series:
    """Koordinatlardan kaba kıta ataması (enlem/boylam kutuları)."""
    r = pd.Series(pd.NA, index=x.index, dtype="string")
    r[(x > -170) & (x < -50) & (y > 7)] = "N_America"
    r[(x > -90) & (x < -30) & (y <= 7)] = "S_C_America"
    r[(x > -25) & (x < 60) & (y > 35)] = "Europe"
    r[(x > -20) & (x < 55) & (y <= 35)] = "Africa_MidEast"
    r[(x >= 60) & (x < 150) & (y > -10)] = "Asia"
    r[(x > 110) & (x < 180) & (y <= -10)] = "Oceania"
    return r


def build_interactions(csv: Path = RAW_DIR / "GloBI_Curated.csv") -> pd.DataFrame:
    df = pd.read_csv(
        csv,
        usecols=COLUMNS,
        dtype=str,
        na_values=["NA", ""],
        keep_default_na=False,
        encoding="utf-8",
        encoding_errors="replace",
    )
    for c in df.columns:
        df[c] = df[c].str.strip()
    df["x"] = pd.to_numeric(df["x"], errors="coerce")
    df["y"] = pd.to_numeric(df["y"], errors="coerce")
    for c in ("bee_endemic", "plant_endemic"):
        df[c] = df[c].map({"TRUE": True, "FALSE": False}).astype("boolean")
    df["coord_valid"] = coord_valid(df["x"], df["y"])
    df["region"] = region_of(df["x"], df["y"]).where(df["coord_valid"])
    for c in ("bee_family", "interactionTypeName", "plant_family", "plant_level",
              "database", "region"):
        df[c] = df[c].astype("category")
    return df


def load_interactions(rebuild: bool = False) -> pd.DataFrame:
    if not rebuild and INTERACTIONS_PARQUET.exists():
        df = pd.read_parquet(INTERACTIONS_PARQUET)
        if set(COLUMNS) <= set(df.columns):  # eski sürümden kalan tabloda yeni sütunlar yoktur
            return df
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    build_interactions().to_parquet(INTERACTIONS_PARQUET, index=False)
    return pd.read_parquet(INTERACTIONS_PARQUET)


if __name__ == "__main__":
    d = load_interactions(rebuild=True)
    print(d.shape)
    print(d.dtypes)
