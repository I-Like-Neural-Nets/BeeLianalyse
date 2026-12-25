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
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
import statsmodels.formula.api as smf  # noqa: E402

from beelianalyse import overview, simulate, stats  # noqa: E402
from beelianalyse.foodplants import build_food_class  # noqa: E402
from beelianalyse.load import BROAD_TYPES, CORE_TYPES, load_interactions  # noqa: E402
from beelianalyse.network import (  # noqa: E402
    APIS,
    REJI_CHACKO,
    Incidence,
    NetworkSpec,
    edges,
    food_labels,
    plant_table,
    records,
)

RESULTS = Path(__file__).resolve().parents[2] / "results"

# Ana ağa ve ondan türeyen varyantlara girmeyen kaynaklar
MAIN_DROP = (REJI_CHACKO,)

# (spec, açıklama, ek analiz mi)
VARIANTS = [
    (NetworkSpec("ana", drop_databases=MAIN_DROP), "Ana analiz", False),
    (NetworkSpec("apis_haric", drop_bees=(APIS,), drop_databases=MAIN_DROP),
     "Bal arısı hariç (6.8)", False),
    (NetworkSpec("genis_etkilesim", types=BROAD_TYPES, drop_databases=MAIN_DROP),
     "interactswith/hashost dahil", False),
    (NetworkSpec("genis_etkilesim_apis_haric", types=BROAD_TYPES, drop_bees=(APIS,),
                 drop_databases=MAIN_DROP),
     "interactswith/hashost dahil, bal arısı hariç", False),
    (NetworkSpec("en_az_5_kayit", min_records=5, drop_databases=MAIN_DROP),
     "En az 5 kaydı olan bitkiler", False),
    (NetworkSpec("reji_chacko_dahil"),
     "Reji Chacko (trophiCH) derlemesi dahil", False),
    (NetworkSpec("kuzey_amerika", region="N_America", drop_databases=MAIN_DROP),
     "Kuzey Amerika (koordinatlı kayıtlar; ek analiz)", True),
    (NetworkSpec("avrupa", region="Europe", drop_databases=MAIN_DROP),
     "Avrupa (koordinatlı kayıtlar; ek analiz)", True),
]

# Karşılaştırma tanımları: sütun -> açıklama
FOOD_DEFS = {
    "grp_ana": "gıda vs diğer (belirsizler hariç)",
    "grp_genis": "baharat/içecek dahil gıda vs geri kalan her şey",
}
SCENARIO_REPS = {"random": None, "generalist_first": 100, "specialist_first": 100}
SCENARIO_TR = {"random": "Rastgele kayıp", "generalist_first": "En fazla bağlantılı arılar önce",
               "specialist_first": "En az bağlantılı arılar önce"}
METRIC_TR = {"connected": "En az bir bağlantısı kalan bitki (%)",
             "retained": "Korunan başlangıç bağlantısı (%)",
             "lost_half": "Bağlantılarının >%50'sini kaybeden bitki (%)"}
COLORS = {"gida": "#d95f02", "diger": "#7f7f7f", "belirsiz": "#9ecae1"}
GROUP_TR = {"gida": "gıda", "diger": "diğer", "belirsiz": "belirsiz"}
REPORT_AT = (0.25, 0.5, 0.75)


def comparison_frame(p: pd.DataFrame, col: str) -> pd.DataFrame:
    """Karşılaştırmaya giren bitkiler; '_food' boolean sütunu ile."""
    s = p[p[col].notna()].copy()
    s["_food"] = s[col].astype(bool)
    return s


def h1_tests(p, e, col, n_perm, base):
    s = comparison_frame(p, col)
    strat = stats.strata(s)
    row = dict(base, n_food=int(s["_food"].sum()), n_other=int((~s["_food"]).sum()))
    row.update({f"ham_{k}": v for k, v in stats.two_sample(s, "degree", "_food").items()})
    row["ham_share_deg1_food"] = (s.loc[s["_food"], "degree"] == 1).mean()
    row["ham_share_deg1_other"] = (s.loc[~s["_food"], "degree"] == 1).mean()
    row["ham_median_records_food"] = s.loc[s["_food"], "n_records"].median()
    row["ham_median_records_other"] = s.loc[~s["_food"], "n_records"].median()
    perm = stats.stratified_permutation(np.log(s["degree"]), s["_food"], strat, n_perm=n_perm)
    row.update({f"perm_{k}": v for k, v in perm.items()})
    row.update({f"nb_{k}": v for k, v in stats.nb_glm(s, "_food").items()})
    row.update({f"nb_kaynak_{k}": v
                for k, v in stats.nb_glm(s, "_food", sources=True).items()})
    sr = s.dropna(subset=["rarefied_degree_10"])
    if sr["_food"].sum() >= 5:
        row.update({f"seyrek10_{k}": v for k, v in
                    stats.two_sample(sr, "rarefied_degree_10", "_food").items()})
        row["seyrek10_n_plants"] = len(sr)
    row.update({f"eslesme_{k}": v
                for k, v in stats.matched_pairs(s, "degree", "_food").items()})
    return row


def h2_tests(p, col, sims, n_perm, base):
    s = comparison_frame(p, col)
    strat = stats.strata(s)
    rows = []
    for sc in sims:
        for metric in ("robust", "retained_auc"):
            c = f"{metric}_{sc}"
            r = dict(base, scenario=sc, metric=metric)
            r.update(stats.two_sample(s, c, "_food"))
            r.update({f"perm_{k}": v for k, v in stats.stratified_permutation(
                s[c], s["_food"], strat, n_perm=n_perm).items()})
            m = smf.ols(f"{c} ~ food + np.log(degree) + np.log(n_records)",
                        s.assign(food=s["_food"].astype(int))).fit(
                cov_type="cluster", cov_kwds={"groups": pd.factorize(s["plant_family"])[0]})
            r["ayni_baglanti_coef"] = m.params["food"]
            r["ayni_baglanti_p"] = m.pvalues["food"]
            rows.append(r)
    return rows


def curve_rows(sims, base):
    rows = []
    for sc, res in sims.items():
        for g in res.groups:
            for metric in simulate.METRICS:
                sm = res.summary(g, metric)
                for i, x in enumerate(simulate.GRID):
                    rows.append(dict(base, scenario=sc, group=g, metric=metric,
                                     removed=x, mean=sm["mean"][i], low=sm["low"][i],
                                     high=sm["high"][i], n_rep=res.n_rep))
    return rows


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


def plot_degree(p: pd.DataFrame, path: Path, title: str):
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
    for g in ("diger", "belirsiz", "gida"):
        s = p[p["food_class"] == g]
        x = np.sort(s["degree"].to_numpy())
        axes[0].step(x, np.arange(1, len(x) + 1) / len(x), where="post", color=COLORS[g],
                     lw=2, label=f"{GROUP_TR[g]} (n={len(s)})")
        axes[1].scatter(s["n_records"], s["degree"], s=6, alpha=0.35, color=COLORS[g],
                        label=GROUP_TR[g])
    for ax in axes:
        ax.set_xscale("log")
        ax.grid(alpha=0.3)
    axes[0].set_xlabel("Bağlantı sayısı (farklı arı türü)")
    axes[0].set_ylabel("Birikimli oran (bitkiler)")
    axes[0].legend()
    axes[1].set_yscale("log")
    axes[1].set_xlabel("Kayıt sayısı (gözlem yoğunluğu)")
    axes[1].set_ylabel("Bağlantı sayısı")
    axes[1].legend(markerscale=3)
    fig.suptitle(title)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def plot_simulation(sims, path: Path, title: str):
    """Satırlar: ölçütler (6.7); sütunlar: senaryolar (6.6). Bant: %95 belirsizlik aralığı."""
    fig, axes = plt.subplots(3, 3, figsize=(14, 11), sharex=True)
    x = simulate.GRID * 100
    for j, sc in enumerate(simulate.SCENARIOS):
        for i, metric in enumerate(simulate.METRICS):
            ax = axes[i, j]
            for g in ("gida", "diger", "belirsiz"):
                sm = sims[sc].summary(g, metric)
                ls = "--" if g == "belirsiz" else "-"
                ax.plot(x, sm["mean"] * 100, color=COLORS[g], lw=2, ls=ls, label=GROUP_TR[g])
                ax.fill_between(x, sm["low"] * 100, sm["high"] * 100, color=COLORS[g],
                                alpha=0.25, lw=0)
            ax.grid(alpha=0.3)
            if i == 0:
                ax.set_title(f"{SCENARIO_TR[sc]}\n(n={sims[sc].n_rep} tekrar)")
            if j == 0:
                ax.set_ylabel(METRIC_TR[metric])
            if i == 2:
                ax.set_xlabel("Çıkarılan arı türü (%)")
    axes[0, 0].legend()
    fig.suptitle(title)
    fig.tight_layout()
    fig.savefig(path, dpi=130)
    plt.close(fig)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--n-rand", type=int, default=1000, help="rastgele senaryo tekrarı")
    ap.add_argument("--n-perm", type=int, default=2000, help="permütasyon sayısı")
    ap.add_argument("--variants", nargs="*", default=None)
    ap.add_argument("--out", type=Path, default=RESULTS, help="çıktı klasörü")
    a = ap.parse_args(argv)

    out = a.out
    tables, figures = out / "tables", out / "figures"
    tables.mkdir(parents=True, exist_ok=True)
    figures.mkdir(parents=True, exist_ok=True)
    d = load_interactions()
    food = build_food_class()
    labels = food_labels(food)

    # 7.1 Veri setinin genel özellikleri
    overview.cleaning_steps(d, food, drop_databases=MAIN_DROP).to_csv(
        tables / "veri_temizleme.csv", index=False)
    overview.genus_filling(records(d, food, NetworkSpec())).to_csv(
        tables / "kaynak_cins_dolulugu.csv", index=False)
    overview.interaction_types(d).to_csv(tables / "etkilesim_tipleri.csv", index=False)
    overview.invalid_names(d).to_csv(tables / "gecersiz_isimler.csv", index=False)

    h1s, h2s, cvs, meta_variants = [], [], [], {}
    for spec, desc, exploratory in VARIANTS:
        if a.variants and spec.name not in a.variants:
            continue
        print(f"[{spec.name}] {desc}", flush=True)
        p, e, inc, h1, h2, cv, sims = run_variant(d, food, labels, spec, a.n_rand, a.n_perm)
        for t in (h1, h2, cv):
            t.insert(1, "ek_analiz", exploratory)
        p.to_csv(tables / f"bitkiler_{spec.name}.csv", index=False)
        plot_degree(p, figures / f"baglanti_{spec.name}.png", f"Bağlantı sayısı: {desc}")
        plot_simulation(sims, figures / f"simulasyon_{spec.name}.png",
                        f"Arı kaybı simülasyonları: {desc}")
        if spec.name == "ana":
            overview.network_summary(d, p, e, len(inc.bees)).to_csv(
                tables / "veri_ozeti.csv", index=False)
        h1s.append(h1)
        h2s.append(h2)
        cvs.append(cv)
        meta_variants[spec.name] = {"aciklama": desc, "ek_analiz": exploratory}
        # Her varyanttan sonra yaz: çalıştırma yarıda kalırsa biten varyantlar kaybolmasın
        pd.concat(h1s).to_csv(tables / "h1_baglanti.csv", index=False)
        pd.concat(h2s).to_csv(tables / "h2_kirilganlik.csv", index=False)
        pd.concat(cvs).to_csv(tables / "h2_egriler.csv", index=False)
    meta = {"n_rand": a.n_rand, "n_perm": a.n_perm, "deterministik_senaryo_tekrari": 100,
            "ana_etkilesim_tipleri": sorted(CORE_TYPES),
            "genis_etkilesim_tipleri": sorted(BROAD_TYPES),
            "ana_agdan_cikarilan_kaynaklar": list(MAIN_DROP),
            "karsilastirma_tanimlari": FOOD_DEFS, "varyantlar": meta_variants}
    (out / "run_meta.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False))
    print("Bitti:", out)


if __name__ == "__main__":
    main()
