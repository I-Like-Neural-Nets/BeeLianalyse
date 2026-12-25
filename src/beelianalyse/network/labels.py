"""Bitkilerin gıda / diğer / belirsiz etiketleri (6.3)."""

from __future__ import annotations

import numpy as np
import pandas as pd

# Doğrudan gıda kullanımları (6.3)
CORE_FOOD_USES = {
    "fruit", "fruits", "vegetable", "cereal", "pseudocereal", "pulse", "nut",
    "oil/fat", "seeds", "starch", "sugar", "food",
}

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
