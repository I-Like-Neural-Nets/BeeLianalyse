"""Tüm analizi çalıştırır: python -m beelianalyse.pipeline

Proje metnindeki bölümlere karşılık gelen çıktılar (results/ altında):

7.1  tables/veri_temizleme.csv, veri_ozeti.csv, etkilesim_tipleri.csv, gecersiz_isimler.csv,
     kaynak_cins_dolulugu.csv
7.2  tables/h1_baglanti.csv                 (H1: bağlantı sayısı karşılaştırmaları)
     figures/baglanti_<varyant>.png
7.3- tables/h2_kirilganlik.csv             (H2: bitki düzeyi dayanıklılık testleri)
7.5  tables/h2_egriler.csv                  (her çıkarma oranında grup ölçütleri ve %95 aralık)
     figures/simulasyon_<varyant>.png
7.6  aynı tablolarda varyant sütunu: bal arısı hariç, kaynak/kayıt kontrolleri, bölgesel (ek)
     tables/bitkiler_<varyant>.csv         (bitki bitki tüm ölçütler)
"""

from __future__ import annotations

import argparse
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

from beelianalyse.analysis import simulate, stats
from beelianalyse.analysis.hypotheses import curve_rows, h1_tests, h2_tests
from beelianalyse.data import overview
from beelianalyse.data.foodplants import build_food_class
from beelianalyse.data.load import BROAD_TYPES, CORE_TYPES, load_interactions
from beelianalyse.network.build import Incidence, edges, plant_table, records
from beelianalyse.network.labels import food_labels
from beelianalyse.network.spec import NetworkSpec
from beelianalyse.paths import RESULTS_DIR
from beelianalyse.pipeline.variants import FOOD_DEFS, MAIN_DROP, VARIANTS
from beelianalyse.reporting.plots import plot_degree, plot_simulation

SCENARIO_REPS = {"random": None, "generalist_first": 100, "specialist_first": 100}
REPORT_AT = (0.25, 0.5, 0.75)


def run_variant(d, food, labels, spec, n_rand, n_perm):
    rec = records(d, food, spec)
    e = edges(d, food, spec, rec=rec)
    p = plant_table(e, labels, rec=rec)
    inc = Incidence(e, p["plant"])
    p["rarefied_degree_10"] = p["plant"].map(stats.rarefied_degree(e, n=10))

    groups = {g: (p["food_class"] == g).to_numpy() for g in ("gida", "diger", "belirsiz")}
    groups["genis_gida"] = p["grp_genis"].to_numpy()
    groups["genis_diger"] = ~p["grp_genis"].to_numpy()
    sims = {}
    for sc, reps in SCENARIO_REPS.items():
        res = simulate.run(inc, sc, groups, n_rep=reps or n_rand, seed=1)
        p[f"robust_{sc}"] = res.robust
        p[f"retained_auc_{sc}"] = res.retained_auc
        for x in REPORT_AT:
            i = int(np.argmin(np.abs(simulate.GRID - x)))
            p[f"retained_{sc}_{int(x * 100)}"] = res.retained[:, i]
        sims[sc] = res

    h1, h2 = [], []
    for col in FOOD_DEFS:
        base = {"variant": spec.name, "food_def": col, "n_plants_network": len(p),
                "n_bees": len(inc.bees)}
        h1.append(h1_tests(p, e, col, n_perm, base))
        h2.extend(h2_tests(p, col, sims, n_perm, base))
    curves = curve_rows(sims, {"variant": spec.name})
    return p, e, inc, pd.DataFrame(h1), pd.DataFrame(h2), pd.DataFrame(curves), sims


_data: dict = {}  # her işçi süreçte bir kez yüklenen veri


def _load_data():
    food = build_food_class()
    _data.update(d=load_interactions(), food=food, labels=food_labels(food))


def _variant_job(job):
    """Bir varyantı çalıştırır, tablosunu ve grafiklerini yazar; ortak tablolara girecek
    satırları döndürür."""
    (spec, desc, exploratory), n_rand, n_perm, out = job
    d = _data["d"]
    p, e, inc, h1, h2, cv, sims = run_variant(
        d, _data["food"], _data["labels"], spec, n_rand, n_perm)
    for t in (h1, h2, cv):
        t.insert(1, "ek_analiz", exploratory)
    tables, figures = out / "tables", out / "figures"
    p.to_csv(tables / f"bitkiler_{spec.name}.csv", index=False)
    plot_degree(p, figures / f"baglanti_{spec.name}.png", f"Bağlantı sayısı: {desc}")
    plot_simulation(sims, figures / f"simulasyon_{spec.name}.png",
                    f"Arı kaybı simülasyonları: {desc}")
    if spec.name == "ana":
        overview.network_summary(d, p, e, len(inc.bees)).to_csv(
            tables / "veri_ozeti.csv", index=False)
    return h1, h2, cv


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--n-rand", type=int, default=1000, help="rastgele senaryo tekrarı")
    ap.add_argument("--n-perm", type=int, default=2000, help="permütasyon sayısı")
    ap.add_argument("--variants", nargs="*", default=None)
    ap.add_argument("--workers", type=int, default=4, help="aynı anda çalışan varyant sayısı")
    ap.add_argument("--out", type=Path, default=RESULTS_DIR, help="çıktı klasörü")
    a = ap.parse_args(argv)

    out = a.out
    tables, figures = out / "tables", out / "figures"
    tables.mkdir(parents=True, exist_ok=True)
    figures.mkdir(parents=True, exist_ok=True)
    d = load_interactions()
    food = build_food_class()

    # 7.1 Veri setinin genel özellikleri
    overview.cleaning_steps(d, food, drop_databases=MAIN_DROP).to_csv(
        tables / "veri_temizleme.csv", index=False)
    overview.genus_filling(records(d, food, NetworkSpec(drop_copies=False))).to_csv(
        tables / "kaynak_cins_dolulugu.csv", index=False)
    overview.interaction_types(d).to_csv(tables / "etkilesim_tipleri.csv", index=False)
    overview.invalid_names(d).to_csv(tables / "gecersiz_isimler.csv", index=False)

    chosen = [v for v in VARIANTS if not a.variants or v[0].name in a.variants]
    jobs = [(v, a.n_rand, a.n_perm, out) for v in chosen]
    h1s, h2s, cvs, meta_variants = [], [], [], {}
    with ProcessPoolExecutor(a.workers, initializer=_load_data) as pool:
        for (spec, desc, exploratory), (h1, h2, cv) in zip(chosen, pool.map(_variant_job, jobs),
                                                           strict=True):
            print(f"[{spec.name}] {desc}", flush=True)
            h1s.append(h1)
            h2s.append(h2)
            cvs.append(cv)
            meta_variants[spec.name] = {"aciklama": desc, "ek_analiz": exploratory}
            # Her varyanttan sonra yaz: çalıştırma yarıda kalırsa bitenler kaybolmasın
            pd.concat(h1s).to_csv(tables / "h1_baglanti.csv", index=False)
            pd.concat(h2s).to_csv(tables / "h2_kirilganlik.csv", index=False)
            pd.concat(cvs).to_csv(tables / "h2_egriler.csv", index=False)
    meta = {"n_rand": a.n_rand, "n_perm": a.n_perm, "deterministik_senaryo_tekrari": 100,
            "ana_etkilesim_tipleri": sorted(CORE_TYPES),
            "genis_etkilesim_tipleri": sorted(BROAD_TYPES),
            "ana_agdan_cikarilan_kaynaklar": list(MAIN_DROP),
            "kesin_kopyalar_cikarildi": True,
            "karsilastirma_tanimlari": FOOD_DEFS, "varyantlar": meta_variants}
    (out / "run_meta.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False))
    print("Bitti:", out)
