"""Arı-bitki iki parçalı ağının kurulması ve bitki düzeyi ölçütler."""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass

import numpy as np
import pandas as pd
from scipy import sparse

from beelianalyse.load import BINOMIAL, CORE_TYPES

APIS = "Apis mellifera"

# trophiCH (İsviçre besin ağı) derlemesi. Bir arıyı çoğu zaman bir cinsin bütün türlerine
# bağlar (bkz. overview.genus_filling); tür düzeyinde gözlem gibi ele alınamayacağı için
# ana analize girmez, yalnızca duyarlılık varyantında kullanılır.
REJI_CHACKO = "Reji Chacko et al. 2024"

# Doğrudan gıda kullanımları (6.3)
CORE_FOOD_USES = {
    "fruit", "fruits", "vegetable", "cereal", "pseudocereal", "pulse", "nut",
    "oil/fat", "seeds", "starch", "sugar", "food",
}


@dataclass(frozen=True)
class NetworkSpec:
    """Hangi kayıtlardan ağ kurulacağını tanımlar."""

    name: str = "core"
    types: frozenset[str] = CORE_TYPES
    region: str | None = None
    drop_bees: tuple[str, ...] = ()
    drop_databases: tuple[str, ...] = ()
    min_records: int = 1  # bitki başına en az kayıt


# Tek başına gıda sayılmayan, sınır durumundaki kullanımlar (6.3): baharat, içecek, zamk
BORDERLINE_USES = {"flavoring", "sweetener", "beverage base", "gum/mucilage"}

FOOD_CLASSES = ("gida", "diger", "belirsiz")


def food_labels(food: pd.DataFrame) -> pd.DataFrame:
    """foodplants.classify çıktısından kabul edilmiş ad başına etiket tablosu.

    food_class (proje metni 6.3):
    - gida     : GRIN'de doğrudan gıda kullanımı var (meyve, sebze, tahıl, baklagil,
                 yağ, kuruyemiş, tohum, nişasta, şeker)
    - diger    : GRIN'de kayıtlı, hiçbir gıda kullanımı yok (yalnızca süs, tıbbi, yem ...)
    - belirsiz : GRIN'de bulunamadı (doğrulanamadı) veya yalnızca baharat/içecek/zamk
                 kullanımı var; ana karşılaştırmada ayrı tutulur
    Karşılaştırma sütunları:
    - grp_ana   : gida=True, diger=False, belirsiz=NA
    - grp_genis : baharat/içecek dahil her gıda kullanımı=True, geri kalan her şey=False
    """
    f = food.copy()
    uses = f["food_uses"].fillna("").str.split(";")
    f["core"] = uses.map(lambda u: bool(CORE_FOOD_USES.intersection(u)))
    t = (
        f.groupby("accepted_key")
        .agg(core=("core", "any"), any_food=("is_food", "any"),
             in_grin=("in_grin", "any"), plant_family=("plant_family", "first"),
             food_uses=("food_uses", "first"), other_uses=("other_uses", "first"))
        .reset_index()
        .rename(columns={"accepted_key": "plant"})
    )
    t["food_class"] = np.where(
        t["core"], "gida",
        np.where(~t["in_grin"] | t["any_food"], "belirsiz", "diger"))
    t["grp_ana"] = t["food_class"].map({"gida": True, "diger": False}).astype("boolean")
    t["grp_genis"] = t["any_food"].astype(bool)
    return t.drop(columns=["core", "any_food"])


def records(d: pd.DataFrame, food: pd.DataFrame, spec: NetworkSpec) -> pd.DataFrame:
    """Ağa giren kayıtlar (filtrelenmiş), kabul edilmiş bitki adıyla."""
    m = (d["plant_level"] == "species_level") & d["interactionTypeName"].isin(spec.types)
    m &= d["bee_species"].str.match(BINOMIAL, na=False)
    m &= d["plant_species"].str.match(BINOMIAL, na=False)
    if spec.region is not None:
        m &= (d["region"] == spec.region).fillna(False)
    if spec.drop_databases:
        m &= ~d["database"].isin(spec.drop_databases)
    if spec.drop_bees:
        m &= ~d["bee_species"].isin(spec.drop_bees)
    sub = d.loc[m, ["plant_species", "bee_species", "database"]]
    name_map = food.drop_duplicates("plant_species").set_index("plant_species")["accepted_key"]
    sub = sub.assign(plant=sub["plant_species"].map(name_map)).dropna(subset=["plant"])
    if spec.min_records > 1:
        keep = sub.groupby("plant")["plant"].transform("size") >= spec.min_records
        sub = sub[keep]
    return sub


def edges(d: pd.DataFrame, food: pd.DataFrame, spec: NetworkSpec,
          rec: pd.DataFrame | None = None) -> pd.DataFrame:
    """Bitki - arı türü kenar listesi. Aynı çiftin tekrarlı kayıtları tek bağlantıdır
    (6.2); ham kayıt sayısı n_records, farklı kaynak sayısı n_sources olarak saklanır."""
    rec = records(d, food, spec) if rec is None else rec
    return (
        rec.groupby(["plant", "bee_species"], observed=True)
        .agg(n_records=("database", "size"), n_sources=("database", "nunique"))
        .reset_index()
    )


def plant_table(e: pd.DataFrame, labels: pd.DataFrame,
                rec: pd.DataFrame | None = None) -> pd.DataFrame:
    """Bitki başına: bağlantı sayısı (degree), kayıt ve kaynak sayısı, Apis payı, etiketler."""
    apis = e[e["bee_species"] == APIS].set_index("plant")["n_records"]
    p = (
        e.groupby("plant")
        .agg(degree=("bee_species", "nunique"), n_records=("n_records", "sum"))
        .reset_index()
    )
    if rec is not None:
        src = rec.groupby("plant", observed=True)["database"].nunique()
        p["n_sources"] = p["plant"].map(src).fillna(1).astype(int)
    p["apis_records"] = p["plant"].map(apis).fillna(0).astype(int)
    p["apis_share"] = p["apis_records"] / p["n_records"]
    p["only_apis"] = (p["degree"] == 1) & (p["apis_records"] > 0)
    p = p.merge(labels, on="plant", how="left")
    p["plant_family"] = p["plant_family"].fillna("unknown")
    p["food_class"] = p["food_class"].fillna("belirsiz")
    p["grp_genis"] = p["grp_genis"].fillna(False).astype(bool)
    p["in_grin"] = p["in_grin"].fillna(False).astype(bool)
    return p


class Incidence:
    """Seyrek bitki x arı matrisi; satırlar plant_table ile aynı sırada."""

    def __init__(self, e: pd.DataFrame, plants: Iterable[str]):
        self.plants = pd.Index(list(plants))
        self.bees = pd.Index(sorted(e["bee_species"].unique()))
        r = self.plants.get_indexer(e["plant"])
        c = self.bees.get_indexer(e["bee_species"])
        ok = r >= 0
        self.m = sparse.csr_matrix(
            (np.ones(ok.sum(), dtype=np.int8), (r[ok], c[ok])),
            shape=(len(self.plants), len(self.bees)),
        )
        self.m.sum_duplicates()
        self.m.data[:] = 1
        self.bee_degree = np.asarray(self.m.sum(axis=0)).ravel()
