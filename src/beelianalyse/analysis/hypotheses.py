"""H1 ve H2 testlerinin tablo satırlarına dönüştürülmesi."""

from __future__ import annotations

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

from beelianalyse.analysis import simulate, stats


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
