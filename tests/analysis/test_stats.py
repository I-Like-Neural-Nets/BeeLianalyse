import numpy as np

from beelianalyse.analysis import stats


def test_stratified_permutation_detects_within_stratum_effect():
    rng = np.random.default_rng(1)
    n = 400
    strat = np.repeat(np.arange(40), 10)
    label = np.tile([True] * 3 + [False] * 7, 40)
    values = strat * 1.0 + label * 2 + rng.normal(0, 0.5, n)
    res = stats.stratified_permutation(values, label, strat, n_perm=300)
    assert res["p_perm"] < 0.01
    assert abs(res["diff_adjusted"] - 2) < 0.3
    # Etki yokken: ham fark tabaka bileşimiyle oluşur, düzeltilmiş fark ~0
    label2 = strat < 10
    values2 = strat * 1.0 + rng.normal(0, 0.5, n)
    strat2 = strat // 20  # iki büyük tabaka; etiket tabakayla karışık
    res2 = stats.stratified_permutation(values2, label2, strat2, n_perm=300)
    assert abs(res2["diff_observed"]) > 5
    assert abs(res2["diff_adjusted"]) < abs(res2["diff_observed"])
