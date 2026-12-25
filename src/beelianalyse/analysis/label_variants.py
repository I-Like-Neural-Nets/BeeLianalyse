"""Gıda etiketinin farklı tanımları; duyarlılık analizi için.

Her tanım, bitkiler_<varyant>.csv tablosuna uygulanan bir etikettir:
True = gıda, False = diğer, NA = karşılaştırma dışı.
"""

from __future__ import annotations

import pandas as pd

LABELS = {
    "ana": "Ana tanım",
    "denetim": "Denetimde bulunan yanlışlar düzeltilmiş",
    "kayitsiz_disarida": "GRIN'de kullanım kaydı olmayan bitkiler dışarıda",
    "yalniz_sebze_disarida": "Tek gıda kullanımı sebze olan bitkiler dışarıda",
    "urun": "Gıda = yalnızca yetiştirilen ürünler",
    "urun_kayitsiz_disarida": "Yetiştirilen ürünler; kullanım kaydı olmayanlar dışarıda",
    "yabani": "Gıda = yalnızca yabani ya da az kullanılan gıda bitkileri",
}


def label_variants(p: pd.DataFrame, audit: pd.DataFrame, kind: pd.DataFrame) -> pd.DataFrame:
    """Bitki tablosuyla aynı sırada, her tanım için bir sütun döndürür."""
    base = p["food_class"].map({"gida": True, "diger": False}).astype("boolean")
    no_use = p["food_class"].eq("diger") & p["other_uses"].isna()
    only_vegetable = base.fillna(False) & p["food_uses"].eq("vegetable")
    kinds = p["plant"].map(kind.set_index("plant")["tur"])
    wrong = audit[audit["degerlendirme"] == "yanlis"].set_index("plant")["oneri"]
    fix = p["plant"].map(wrong)

    out = pd.DataFrame(index=p.index)
    out["ana"] = base
    out["denetim"] = (base.mask(fix.eq("gida"), True).mask(fix.eq("diger"), False)
                      .mask(fix.eq("belirsiz"), pd.NA))
    out["kayitsiz_disarida"] = base.mask(no_use, pd.NA)
    out["yalniz_sebze_disarida"] = base.mask(only_vegetable, pd.NA)
    out["urun"] = base.mask(kinds.eq("yabani_az"), pd.NA)
    out["urun_kayitsiz_disarida"] = out["urun"].mask(no_use, pd.NA)
    out["yabani"] = base.mask(kinds.eq("urun"), pd.NA)
    return out
