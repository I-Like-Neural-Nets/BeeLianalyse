"""H1 ve H2 için istatistiksel karşılaştırmalar.

Kayıt yoğunluğu, gözlenen bağlantı sayısını güçlü biçimde belirler. Bu yüzden
her karşılaştırma ham haliyle ve kayıt sayısı + familya kontrol edilerek verilir:
- stratified_permutation: gıda etiketleri familya x kayıt sayısı dilimi içinde karıştırılır
- nb_glm: degree ~ gıda + log(kayıt), familya düzeyinde kümelenmiş standart hata
- rarefied_degree: her bitkiden eşit sayıda kayıt çekilerek bağlantı sayısı
- matched_pairs: aynı familyada, kayıt sayısı en yakın gıda-dışı bitkiyle eşleştirme
"""

from __future__ import annotations

import warnings

import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from scipy import stats


def describe(p: pd.DataFrame, value: str, group: str) -> pd.DataFrame:
    g = p.groupby(group)[value]
    out = pd.DataFrame({
        "n": g.size(),
        "mean": g.mean(),
        "median": g.median(),
        "q25": g.quantile(0.25),
        "q75": g.quantile(0.75),
    })
    if value == "degree":
        out["share_degree1"] = p.groupby(group)["degree"].apply(lambda s: (s == 1).mean())
    return out


def record_bins(n_records: pd.Series, n_bins: int = 10) -> pd.Series:
    return pd.qcut(np.log(n_records), q=n_bins, labels=False, duplicates="drop")


def strata(p: pd.DataFrame, n_bins: int = 10) -> np.ndarray:
    """Familya x kayıt-dilimi; tek elemanlı tabakalar karıştırmaya katkı vermez."""
    b = record_bins(p["n_records"], n_bins).astype(str)
    return (p["plant_family"].astype(str) + "|" + b).to_numpy()


def stratified_permutation(values: np.ndarray, label: np.ndarray, strat: np.ndarray,
                           n_perm: int = 2000, seed: int = 0) -> dict:
    """Ortalama farkı (gıda - diğer) için tabakalı permütasyon testi.

    Tabaka içinde etiketler karıştırıldığından, aynı familyada ve benzer kayıt
    yoğunluğundaki bitkiler karşılaştırılmış olur. 'diff_expected' permütasyon
    dağılımının ortalamasıdır; 'diff_adjusted' = gözlenen - beklenen.
    """
    rng = np.random.default_rng(seed)
    values = np.asarray(values, float)
    label = np.asarray(label, bool)
    obs = values[label].mean() - values[~label].mean()
    _, inv = np.unique(strat, return_inverse=True)
    base = np.argsort(inv, kind="stable")  # tabakaya göre sıralı konumlar
    lab_sorted = label[base]
    n1 = label.sum()
    null = np.empty(n_perm)
    for i in range(n_perm):
        # tabaka içinde rastgele sıra: etiketler aynı tabakadaki konumlara dağıtılır
        shuffled = np.lexsort((rng.random(len(inv)), inv))
        lab = np.empty_like(label)
        lab[shuffled] = lab_sorted
        null[i] = values[lab].mean() - values[~lab].mean()
    p = (np.sum(np.abs(null - null.mean()) >= abs(obs - null.mean())) + 1) / (n_perm + 1)
    food_per = np.bincount(inv, weights=label)
    size_per = np.bincount(inv)
    mixed = (food_per > 0) & (food_per < size_per)
    return {
        "diff_observed": obs,
        "diff_expected": null.mean(),
        "diff_adjusted": obs - null.mean(),
        "p_perm": p,
        "n_food": int(n1),
        "n_food_in_mixed_strata": int(food_per[mixed].sum()),
    }


def nb_glm(p: pd.DataFrame, food_col: str = "is_food", sources: bool = False) -> dict:
    """Negatif binom GLM, familya kümelenmiş SE. Katsayı = log(oran).

    sources=True ise farklı veri kaynağı sayısı da kontrol edilir (6.8).
    """
    df = p.assign(food=p[food_col].astype(int), log_rec=np.log(p["n_records"]))
    formula = "degree ~ food + log_rec"
    if sources:
        df["log_src"] = np.log(df["n_sources"])
        formula += " + log_src"
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        # alpha'yı önce ML ile tahmin et
        nb = smf.negativebinomial(formula, df).fit(disp=0)
        alpha = float(nb.params["alpha"])
        m = smf.glm(formula, df,
                    family=sm.families.NegativeBinomial(alpha=alpha)).fit(
            cov_type="cluster", cov_kwds={"groups": pd.factorize(df["plant_family"])[0]})
    b = m.params["food"]
    lo, hi = m.conf_int().loc["food"]
    return {"rate_ratio": np.exp(b), "rr_low": np.exp(lo), "rr_high": np.exp(hi),
            "p": m.pvalues["food"], "alpha": alpha, "n": int(m.nobs)}


def rarefied_degree(e: pd.DataFrame, n: int = 20, reps: int = 20,
                    seed: int = 0) -> pd.Series:
    """En az n kaydı olan bitkiler için n kayıtlık alt örneklemde beklenen arı tür sayısı."""
    rng = np.random.default_rng(seed)
    out = {}
    for plant, g in e.groupby("plant"):
        counts = g["n_records"].to_numpy()
        if counts.sum() < n:
            continue
        pool = np.repeat(np.arange(len(counts)), counts)
        out[plant] = np.mean([len(np.unique(rng.choice(pool, n, replace=False)))
                              for _ in range(reps)])
    return pd.Series(out, name=f"rarefied_degree_{n}")


def matched_pairs(p: pd.DataFrame, value: str, food_col: str = "is_food",
                  seed: int = 0) -> dict:
    """Her gıda bitkisini aynı familyadan, log(kayıt) farkı en küçük gıda-dışı
    bitkiyle eşleştirir (yerine koymadan). Wilcoxon işaretli sıra testi."""
    rng = np.random.default_rng(seed)
    pairs = []
    for _, g in p.groupby("plant_family"):
        f = g[g[food_col]]
        o = g[~g[food_col]].copy()
        if f.empty or o.empty:
            continue
        o["lr"] = np.log(o["n_records"])
        for idx in rng.permutation(f.index):
            if o.empty:
                break
            j = (o["lr"] - np.log(f.at[idx, "n_records"])).abs().idxmin()
            if abs(o.at[j, "lr"] - np.log(f.at[idx, "n_records"])) <= np.log(2):
                pairs.append((f.at[idx, value], o.at[j, value]))
                o = o.drop(j)
    a = np.array(pairs)
    if len(a) < 5:
        return {"n_pairs": len(a)}
    w = stats.wilcoxon(a[:, 0], a[:, 1])
    return {"n_pairs": len(a), "median_food": np.median(a[:, 0]),
            "median_other": np.median(a[:, 1]),
            "mean_diff": float((a[:, 0] - a[:, 1]).mean()), "p_wilcoxon": w.pvalue}


def two_sample(p: pd.DataFrame, value: str, food_col: str = "is_food") -> dict:
    a = p.loc[p[food_col], value]
    b = p.loc[~p[food_col], value]
    mw = stats.mannwhitneyu(a, b, alternative="two-sided")
    ks = stats.ks_2samp(a, b)
    return {"median_food": a.median(), "median_other": b.median(),
            "mean_food": a.mean(), "mean_other": b.mean(),
            "p_mannwhitney": mw.pvalue,
            "cliffs_delta": 2 * mw.statistic / (len(a) * len(b)) - 1,
            "ks_D": ks.statistic, "p_ks": ks.pvalue}
