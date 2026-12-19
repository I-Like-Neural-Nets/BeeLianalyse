"""Bitkileri USDA GRIN Taxonomy kullanım verisine göre 'gıda' / 'diğer' olarak sınıflandırır.

Kaynak: USDA, Agricultural Research Service, GRIN-Global Taxonomy
(taxonomy_use tablosu, "World Economic Plants" kullanım kodları).
https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomysearcheco

Gıda tanımı (proje özetiyle uyumlu):
- economic_usage_code == FOOD (meyve, sebze, tahıl, baklagil, yağ, kuruyemiş,
  nişasta, tohum, içecek bazı, şeker ...)
- economic_usage_code == ADDITIVE ve usage_type in {flavoring, sweetener}
  (yenilebilir baharat / tatlandırıcı)
Yalnızca FORAGE (yem), ENVIRON (süs), MEDICINE (tıbbi) kullanımı olan bitkiler gıda değildir.

Eşanlamlılar: GRIN'in kabul edilmiş adı (current_taxonomy_species_id) üzerinden
birleştirilir; alt tür/varyete kullanımları tür düzeyine taşınır
(ör. Brassica oleracea var. capitata -> Brassica oleracea).
"""

from __future__ import annotations

import re
import shutil
import subprocess
import urllib.request
from pathlib import Path

import pandas as pd

from beelianalyse.data import RAW_DIR

GRIN_URL = "https://npgsweb.ars-grin.gov/gringlobal/uploads/documents/taxonomy_data.cab"
EXTERNAL_DIR = RAW_DIR.parent / "external" / "grin"
FOOD_CLASS_CSV = RAW_DIR.parent / "processed" / "plant_food_class.csv"

SPICE_TYPES = {"flavoring", "sweetener"}


def download_grin(dest: Path = EXTERNAL_DIR, force: bool = False) -> Path:
    """GRIN taxonomy arşivini indirir ve açar (7z veya cabextract gerekir)."""
    dest.mkdir(parents=True, exist_ok=True)
    if not force and (dest / "taxonomy_use.txt").exists():
        return dest
    cab = dest / "taxonomy_data.cab"
    urllib.request.urlretrieve(GRIN_URL, cab)
    if shutil.which("7z"):
        subprocess.run(["7z", "x", "-y", f"-o{dest}", str(cab)], check=True,
                       stdout=subprocess.DEVNULL)
    elif shutil.which("cabextract"):
        subprocess.run(["cabextract", "-q", "-d", str(dest), str(cab)], check=True)
    else:
        raise RuntimeError(".cab açmak için 7z veya cabextract kurun")
    cab.unlink()
    return dest


def _read(path: Path, **kw) -> pd.DataFrame:
    return pd.read_csv(path, sep="\t", encoding="utf-8-sig", na_values="\\N",
                       keep_default_na=False, quoting=3, dtype=str, **kw)


_HYBRID = re.compile(r"(?:^|\s)(?:×\s?|x\s)", re.IGNORECASE)


def binomial_key(name: str) -> str | None:
    """'Fragaria x ananassa var. y' -> 'fragaria ananassa'. Melez işaretlerini atar."""
    if not isinstance(name, str):
        return None
    s = _HYBRID.sub(" ", name.replace("×", " × ")).split()
    s = [w for w in s if w not in {"×", "x", "X"}]
    if len(s) < 2:
        return None
    return f"{s[0]} {s[1]}".lower()


def grin_tables(src: Path = EXTERNAL_DIR) -> tuple[pd.DataFrame, pd.DataFrame]:
    """(isim tablosu, gıda tablosu) döndürür; ikisi de kabul edilmiş binomiale göre."""
    sp = _read(src / "taxonomy_species.txt",
               usecols=["taxonomy_species_id", "current_taxonomy_species_id", "name"])
    sp["key"] = sp["name"].map(binomial_key)
    cur = sp.set_index("taxonomy_species_id")["key"]
    sp["accepted_key"] = sp["current_taxonomy_species_id"].map(cur).fillna(sp["key"])
    sp["is_accepted"] = sp["taxonomy_species_id"] == sp["current_taxonomy_species_id"]

    use = _read(src / "taxonomy_use.txt",
                usecols=["taxonomy_species_id", "economic_usage_code", "usage_type"])
    use = use.merge(sp[["taxonomy_species_id", "accepted_key"]], on="taxonomy_species_id")
    use["usage_type"] = use["usage_type"].fillna("").str.strip()

    is_food = use["economic_usage_code"].eq("FOOD")
    is_spice = use["economic_usage_code"].eq("ADDITIVE") & use["usage_type"].isin(SPICE_TYPES)
    food = (
        use[is_food | is_spice]
        .assign(cat=lambda d: d["usage_type"].where(d["usage_type"] != "", "food"))
        .groupby("accepted_key")["cat"]
        .agg(lambda c: ";".join(sorted(set(c))))
        .rename("food_uses")
        .reset_index()
    )
    other = (
        use[~(is_food | is_spice)]
        .groupby("accepted_key")["economic_usage_code"]
        .agg(lambda c: ";".join(sorted(set(c))))
        .rename("other_uses")
        .reset_index()
    )
    uses = food.merge(other, on="accepted_key", how="outer")

    # Bir binomial anahtarı birden çok kabul edilmiş ada gidiyorsa
    # (ör. homonimler), kendisi kabul edilmiş kaydı tercih et.
    names = (
        sp.dropna(subset=["key"])
        .sort_values("is_accepted", ascending=False)
        .drop_duplicates("key")[["key", "accepted_key"]]
    )
    return names, uses


def classify(plants: pd.Series, src: Path = EXTERNAL_DIR) -> pd.DataFrame:
    """GloBI tür adlarını sınıflandırır.

    Dönen sütunlar: plant_species, accepted_key, in_grin, is_food, food_uses, other_uses
    """
    names, uses = grin_tables(src)
    out = pd.DataFrame({"plant_species": pd.Series(plants).drop_duplicates().values})
    out["key"] = out["plant_species"].map(binomial_key)
    out = out.merge(names, on="key", how="left")
    out["in_grin"] = out["accepted_key"].notna()
    out["accepted_key"] = out["accepted_key"].fillna(out["key"])
    out = out.merge(uses, on="accepted_key", how="left")
    out["is_food"] = out["food_uses"].notna()
    return out.drop(columns="key")


def build_food_class(rebuild: bool = False) -> pd.DataFrame:
    from beelianalyse.load import load_interactions

    if FOOD_CLASS_CSV.exists() and not rebuild:
        return pd.read_csv(FOOD_CLASS_CSV)
    download_grin()
    d = load_interactions()
    plants = d.loc[d["plant_level"] == "species_level", "plant_species"]
    fam = (d.loc[d["plant_level"] == "species_level"]
           .groupby("plant_species", observed=True)["plant_family"].first().astype(str))
    out = classify(plants)
    out["plant_family"] = out["plant_species"].map(fam)
    FOOD_CLASS_CSV.parent.mkdir(parents=True, exist_ok=True)
    out.to_csv(FOOD_CLASS_CSV, index=False)
    return out


if __name__ == "__main__":
    t = build_food_class(rebuild=True)
    print(f"{len(t)} bitki türü; GRIN'de bulunan: {t.in_grin.sum()}; gıda: {t.is_food.sum()}")
