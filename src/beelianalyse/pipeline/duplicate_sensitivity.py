"""Ana ağda tekrarlı kayıtları çıkarmak H1 ve H2'yi ne kadar değiştiriyor?

Ana analiz "kesin" senaryosudur: kesin kopyalar çıkarılmış, özdeş satırlar bırakılmıştır.

Tekrarlar yalnızca kayıt sayısını etkiler; bağlantılar, dolayısıyla simülasyonlar aynı kalır.
Bu yüzden dayanıklılık sütunları pipeline'ın yazdığı bitkiler_ana.csv dosyasından alınır.

    python -m beelianalyse.pipeline.duplicate_sensitivity --out /tmp/deneme
"""

from __future__ import annotations

import argparse
from dataclasses import replace
from pathlib import Path

import pandas as pd

from beelianalyse.analysis import stats
from beelianalyse.data import duplicates as dup
from beelianalyse.data.foodplants import build_food_class
from beelianalyse.data.load import load_interactions
from beelianalyse.network.build import edges, plant_table, records
from beelianalyse.network.labels import food_labels
from beelianalyse.paths import RESULTS_DIR
from beelianalyse.pipeline.repeat_tests import repeat_tests
from beelianalyse.pipeline.variants import VARIANTS


def scenarios(rec: pd.DataFrame) -> dict[str, tuple[str, pd.DataFrame]]:
    """Ad -> (açıklama, kalan kayıtlar); her adım bir öncekinin üzerine uygulanır."""
    archive = rec[~dup.archive_copies(rec)]
    obs = archive[~dup.observation_copies(archive)]
    study = obs[~dup.study_copies(obs)]
    strict = study[~dup.identical_rows(study)]
    return {
        "tum_kayitlar": ("Bütün kayıtlar", rec),
        "arsiv": ("Arşiv kopyaları çıkarılmış", archive),
        "gozlem": ("Arşiv ve gözlem kopyaları çıkarılmış", obs),
        "kesin": ("Bütün kesin kopyalar çıkarılmış (ana analiz)", study),
        "ozdes_satir": ("Özdeş satırlar da çıkarılmış (üst sınır)", strict),
    }


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--n-perm", type=int, default=2000)
    ap.add_argument("--out", type=Path, default=RESULTS_DIR)
    a = ap.parse_args()
    d, food = load_interactions(), build_food_class()
    labels, spec = food_labels(food), replace(VARIANTS[0][0], drop_copies=False)
    main_table = pd.read_csv(RESULTS_DIR / "tables" / "bitkiler_ana.csv").set_index("plant")
    robust = main_table.filter(regex="^(robust|retained)")

    counts, jobs = [], []
    for name, (desc, rec) in scenarios(dup.with_source(records(d, food, spec), d)).items():
        e = edges(d, food, spec, rec=rec)
        p = plant_table(e, labels, rec=rec)
        if not p.set_index("plant")["degree"].equals(main_table["degree"]):
            raise RuntimeError(f"{name}: bağlantılar bitkiler_ana.csv ile aynı değil")
        p["rarefied_degree_10"] = p["plant"].map(stats.rarefied_degree(e, n=10))
        p = p.merge(robust, left_on="plant", right_index=True)
        base = {"senaryo": name, "aciklama": desc}
        by_class = p.groupby("food_class")["n_records"].sum()
        counts.append(base | {"kayit": len(rec), "baglanti": len(e)} | by_class.to_dict())
        jobs.append((base, p, "grp_ana", a.n_perm))
    h1, h2 = repeat_tests(jobs)

    tables = a.out / "tables"
    tables.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(counts).to_csv(tables / "duyarlilik_tekrar_kayit.csv", index=False)
    h1.to_csv(tables / "duyarlilik_tekrar_h1.csv", index=False)
    h2.to_csv(tables / "duyarlilik_tekrar_h2.csv", index=False)


if __name__ == "__main__":
    main()
