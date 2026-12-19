"""Veri inceleme ve temizleme dökümü (proje metni 6.2 ve 7.1).

Üretilen tablolar:
- veri_temizleme.csv   : adım adım kalan kayıt sayısı
- veri_ozeti.csv       : ana ağdaki arı/bitki/kayıt/bağlantı sayıları ve grup büyüklükleri
- etkilesim_tipleri.csv: etkileşim tiplerine göre kayıt sayıları ve ana analize girip girmediği
- gecersiz_isimler.csv : biçimi geçersiz bilimsel adlar
"""

from __future__ import annotations

import pandas as pd

from beelianalyse.load import BINOMIAL, CORE_TYPES


def cleaning_steps(d: pd.DataFrame, food: pd.DataFrame, types=CORE_TYPES) -> pd.DataFrame:
    rows = []

    def add(step, mask, note=""):
        rows.append({"adim": step, "kalan_kayit": int(mask.sum()), "aciklama": note})

    m = pd.Series(True, index=d.index)
    add("Ham veri", m)
    m &= d["bee_species"].notna()
    add("Arı tür adı olan", m, "arı adı eksik kayıtlar çıkarıldı")
    m &= d["plant_species"].notna()
    add("Bitki adı olan", m, "bitki adı eksik kayıtlar çıkarıldı")
    m &= d["bee_species"].str.match(BINOMIAL, na=False)
    m &= d["plant_species"].str.match(BINOMIAL, na=False) | (d["plant_level"] == "genus_level")
    add("Geçerli ad biçimi", m, "'Cins tür' biçimine uymayan adlar çıkarıldı")
    m &= d["plant_level"] == "species_level"
    add("Bitki tür düzeyinde", m, "yalnızca cins düzeyinde tanımlanmış bitkiler çıkarıldı")
    m &= d["interactionTypeName"].isin(types)
    add("Etkileşim tipi uygun", m, "ana analiz: " + ", ".join(sorted(types)))
    sub = d.loc[m]
    pairs = sub.groupby(["plant_species", "bee_species"], observed=True).ngroups
    rows.append({"adim": "Benzersiz arı-bitki çifti (bağlantı)", "kalan_kayit": pairs,
                 "aciklama": f"{int(m.sum()) - pairs} tekrarlı kayıt tek bağlantıya indirildi; "
                             "ham kayıt sayıları ayrıca saklandı"})
    return pd.DataFrame(rows)


def interaction_types(d: pd.DataFrame, types=CORE_TYPES) -> pd.DataFrame:
    t = d["interactionTypeName"].value_counts().rename("kayit").reset_index()
    t.columns = ["etkilesim_tipi", "kayit"]
    t["ana_analizde"] = t["etkilesim_tipi"].isin(types)
    return t


def invalid_names(d: pd.DataFrame) -> pd.DataFrame:
    out = []
    for col in ("bee_species", "plant_species"):
        s = d[col].dropna()
        if col == "plant_species":
            s = s[d.loc[s.index, "plant_level"] == "species_level"]
        bad = s[~s.str.match(BINOMIAL)]
        vc = bad.value_counts().rename("kayit").reset_index()
        vc.columns = ["ad", "kayit"]
        vc.insert(0, "sutun", col)
        out.append(vc)
    return pd.concat(out, ignore_index=True)


def network_summary(d: pd.DataFrame, p: pd.DataFrame, e: pd.DataFrame,
                    n_bees: int) -> pd.DataFrame:
    rows = [
        ("Ana ağdaki kayıt sayısı", int(e["n_records"].sum())),
        ("Ana ağdaki benzersiz bağlantı (arı-bitki çifti)", len(e)),
        ("Arı türü", n_bees),
        ("Bitki türü (eşanlamlılar birleştirilmiş)", len(p)),
        ("Gıda bitkisi", int((p["food_class"] == "gida").sum())),
        ("Diğer bitki", int((p["food_class"] == "diger").sum())),
        ("Belirsiz / doğrulanamayan bitki", int((p["food_class"] == "belirsiz").sum())),
        ("  - GRIN'de bulunamayan", int(((p["food_class"] == "belirsiz") & ~p["in_grin"]).sum())),
        ("  - yalnızca baharat/içecek/zamk kullanımı",
         int(((p["food_class"] == "belirsiz") & p["in_grin"]).sum())),
        ("Ham veride geçerli koordinatlı kayıt", int(d["coord_valid"].sum())),
        ("Ham veride koordinatı olup geçersiz (ör. 0,0)",
         int((d["x"].notna() & ~d["coord_valid"]).sum())),
    ]
    return pd.DataFrame(rows, columns=["olcut", "deger"])
