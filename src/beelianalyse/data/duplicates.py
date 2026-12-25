"""Aynı gözlemin birden çok kez sayıldığı kayıtlar.

Dört tür vardır. İlk üçü kesin kopyadır:
- arşiv kopyası    : bir kaynağın GitHub deposu ile o deponun çatalı (fork) ayrı ayrı okunmuş;
                     kaynağın tamamı iki kez girmiş (FORKED).
- gözlem kopyası   : aynı kaynakta aynı gözlem numarası (çoğunlukla iNaturalist; aynı gözlem
                     hem 'visits' hem 'visitsflowersof' olarak yazılmış).
- çalışma kopyası  : aynı araştırma iki ayrı derlemeye girmiş (SAME_STUDY).
- özdeş satır      : yukarıdakiler çıkarıldıktan sonra bütün bilgileri aynı kalan, gözlem
                     numarası olmayan satırlar. Veri setinde tarih bulunmadığı için ayrı günlerin
                     ziyaretleri de böyle görünür; kopya oldukları gösterilemez.

Fonksiyonlar network.build.records çıktısı üzerinde çalışır ve çıkarılacak satırlar için True
döndürür. Her arı-bitki çiftinin en az bir kaydı kalır; bağlantılar değişmez.
"""

from __future__ import annotations

import pandas as pd

SOURCE_COLUMNS = ["interactionTypeName", "x", "y", "referenceCitation", "referenceDoi",
                  "sourceCatalogNumber", "sourceArchiveURI"]

# Hem asıl deposundan hem çatalından okunmuş kaynaklar (adın başı)
FORKED = ("Lanuza et al. 2025", "Allen Perkins et al. 2022", "CaraDonna, 2020",
          "Seltmann et al. 2020", "Muschett", "Aubouin et al. 2025", "World Fair Pilot Data")

# Aynı araştırmanın farklı derlemelerdeki adları: (database, kaynak metninin ya da DOI'nin başı).
# Bitki-arı çiftlerinin örtüşmesiyle bulundu, kaynak adlarıyla doğrulandı.
SAME_STUDY = (
    (("CaraDonna, 2020", ""), ("Schwarz et al. 2021", "caradonna2017")),
    (("Lanuza et al. 2025", "10.1111/1365-2656.12158"), ("Schwarz et al. 2021", "benadi2014")),
    (("Lanuza et al. 2025", "10.1111/ele.12657"), ("Magrach et al. 2018", ""),
     ("Balfour et al. 2022", "a. magrach et al., 2018")),
    (("Lanuza et al. 2025", "10.1111/j.1365-2656.2008.01501.x"),
     ("Web of Life", "dupont & olesen(2009)")),
    (("Schwarz et al. 2021", "petanidou2008"), ("Web of Life", "petanidou, t. (1991)")),
    (("National Database Plant Pollinators", "clements, f.e. & long"),
     ("Web of Life", "clements, r. e., and f. l. long"),
     ("Miller, 2015b", "clements, r. e., and f. l. long")),
    (("Web of Life", "small, e. 1976"), ("Miller, 2015a", "small, e. 1976")),
    (("Web of Life", "mcmullen, c. k. 1993"), ("Miller, 2015a", "mccullen, c. k. 1993")),
    (("Muschett", "smith-ramirez et al. 2005"), ("Web of Life", "smith-ramírez c.")),
    (("Muschett", "arroyo et al. 1982"), ("Web of Life", "arroyo, m.t.k.")),
    (("Balfour et al. 2022", "l. v. dicks et al., 2002"), ("Web of Life", "dicks, lv")),
    (("Balfour et al. 2022", "l. g. carvalheiro et al., 2008"),
     ("World Fair Pilot Data", "worldfair pilot data from: visitationdata_luisa")),
    (("Balfour et al. 2022", "g. ballantyne et al., 2015"), ("Ballantyne et al. 2015", "")),
)


def with_source(rec: pd.DataFrame, d: pd.DataFrame) -> pd.DataFrame:
    """Kayıtlara, tekrarları tanımak için gereken kaynak sütunlarını ekler."""
    return rec.join(d.loc[rec.index, SOURCE_COLUMNS])


def observation_copies(rec: pd.DataFrame) -> pd.Series:
    """Aynı kaynakta aynı gözlem numarası ve aynı arı-bitki çifti."""
    key = ["database", "sourceCatalogNumber", "plant", "bee_species"]
    return rec["sourceCatalogNumber"].notna() & rec.duplicated(key)


def _smaller_copies(rec: pd.DataFrame, copy_no: pd.Series) -> pd.Series:
    """Her çift için en çok kaydı olan kopya dışındakiler. copy_no < 0 satırlara dokunulmaz."""
    drop = pd.Series(False, index=rec.index)
    m = copy_no >= 0
    if not m.any():  # boş tabloya sütun eklemek onu bütün satırlara genişletir
        return drop
    s = rec.loc[m, ["plant", "bee_species"]].assign(copy=copy_no[m])
    n = s.groupby(["plant", "bee_species", "copy"]).size().rename("n").reset_index()
    best = (n.sort_values(["n", "copy"], ascending=[False, True])
            .drop_duplicates(["plant", "bee_species"])
            .set_index(["plant", "bee_species"])["copy"])
    keep = best.reindex(pd.MultiIndex.from_frame(s[["plant", "bee_species"]])).to_numpy()
    drop[s.index] = s["copy"].to_numpy() != keep
    return drop


def archive_copies(rec: pd.DataFrame, forked=FORKED) -> pd.Series:
    """Aynı kaynağın ikinci arşivden gelen kayıtları."""
    drop = pd.Series(False, index=rec.index)
    db = rec["database"].astype(str)
    for name in forked:
        m = db.str.startswith(name)
        copy_no = pd.Series(-1, index=rec.index)
        copy_no[m] = pd.factorize(rec.loc[m, "sourceArchiveURI"], sort=True)[0]
        drop |= _smaller_copies(rec, copy_no)
    return drop


def study_copies(rec: pd.DataFrame, groups=SAME_STUDY) -> pd.Series:
    """Aynı araştırmanın birden çok derlemedeki kayıtları.

    Bir çift birden çok derlemede geçiyorsa en çok kaydı olan derlemeninkiler kalır.
    """
    drop = pd.Series(False, index=rec.index)
    db = rec["database"].astype(str)
    ref = rec["referenceCitation"].fillna("").astype(str)
    doi = rec["referenceDoi"].fillna("").astype(str)
    for group in groups:
        copy_no = pd.Series(-1, index=rec.index)
        for i, (name, start) in enumerate(group):
            copy_no[db.str.startswith(name) & (ref.str.startswith(start)
                                               | doi.str.startswith(start))] = i
        drop |= _smaller_copies(rec, copy_no)
    return drop


def definite_copies(rec: pd.DataFrame) -> pd.Series:
    """Arşiv, gözlem ve çalışma kopyaları; ana ağa girmeyen kayıtlar."""
    left = rec
    for rule in (archive_copies, observation_copies, study_copies):
        left = left[~rule(left)]
    return pd.Series(~rec.index.isin(left.index), index=rec.index)


def identical_rows(rec: pd.DataFrame) -> pd.Series:
    """Gözlem numarası olmayan ve bütün bilgileri aynı olan satırlar (ilki hariç)."""
    key = ["database", "plant", "bee_species", *SOURCE_COLUMNS]
    return rec["sourceCatalogNumber"].isna() & rec.duplicated(key)
