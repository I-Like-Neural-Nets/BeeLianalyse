import numpy as np
import pandas as pd

from beelianalyse import overview, simulate, stats
from beelianalyse.foodplants import binomial_key
from beelianalyse.network import REJI_CHACKO, Incidence, NetworkSpec, food_labels, records
from beelianalyse.pipeline import VARIANTS


def toy():
    # P1: A ; P2: A,B ; P3: A,B,C
    e = pd.DataFrame({"plant": ["P1", "P2", "P2", "P3", "P3", "P3"],
                      "bee_species": ["A", "A", "B", "A", "B", "C"],
                      "n_records": 1})
    return Incidence(e, ["P1", "P2", "P3"])


def test_binomial_key():
    assert binomial_key("Fragaria x ananassa") == "fragaria ananassa"
    assert binomial_key("Fragaria ×ananassa") == "fragaria ananassa"
    assert binomial_key("Brassica oleracea var. capitata") == "brassica oleracea"
    assert binomial_key("Rosa") is None


def test_death_step_generalist_first():
    inc = toy()
    # bee degree: A=3, B=2, C=1 -> sıra A,B,C
    rank = simulate.generalist_first(inc, np.random.default_rng(0))
    assert list(rank) == [1, 2, 3]
    assert list(simulate.death_step(inc, rank)) == [1, 2, 3]


def test_random_expectation_is_k_over_k_plus_1():
    inc = toy()
    r = simulate.run(inc, "random", n_rep=20000, seed=0)
    # B=3: k=1 -> E[max]/3 = 2/3; k=2 -> (8/3)/3; k=3 -> 1
    np.testing.assert_allclose(r.robust, [2 / 3, 8 / 9, 1.0], atol=0.01)


def test_remaining_links_and_group_metrics():
    inc = toy()
    grid = np.array([0, 1 / 3, 2 / 3, 1])
    rank = simulate.generalist_first(inc, np.random.default_rng(0))  # A, B, C
    rem = simulate.remaining_links(inc, rank, grid)
    # P1(A): 1,0,0,0 ; P2(A,B): 2,1,0,0 ; P3(A,B,C): 3,2,1,0
    np.testing.assert_array_equal(rem, [[1, 0, 0, 0], [2, 1, 0, 0], [3, 2, 1, 0]])
    res = simulate.run(inc, "generalist_first", n_rep=1, grid=grid)
    g = res.groups["all"]
    np.testing.assert_allclose(g["connected"][0], [1, 2 / 3, 1 / 3, 0])
    # korunan oran: P1 0, P2 1/2, P3 2/3 -> ortalama 7/18
    np.testing.assert_allclose(g["retained"][0][1], (0 + 0.5 + 2 / 3) / 3)
    # yarıdan fazlasını kaybeden (korunan < 0.5): P1 evet, P2 hayır (tam yarı), P3 hayır
    np.testing.assert_allclose(g["lost_half"][0][1], 1 / 3)


def test_random_retained_fraction_is_degree_independent():
    inc = toy()
    res = simulate.run(inc, "random", n_rep=5000, seed=0, grid=np.array([0, 1 / 3, 2 / 3, 1]))
    # her bitki için beklenen korunan oran = 1 - çıkarılan oran
    np.testing.assert_allclose(res.retained[:, 1], [2 / 3] * 3, atol=0.02)


def test_food_labels_three_classes():
    food = pd.DataFrame({
        "plant_species": ["Malus domestica", "Rosa rugosa", "Thymus vulgaris", "Xus yus"],
        "accepted_key": ["malus domestica", "rosa rugosa", "thymus vulgaris", "xus yus"],
        "in_grin": [True, True, True, False],
        "is_food": [True, False, True, False],
        "food_uses": ["fruit", None, "flavoring", None],
        "other_uses": [None, "ENVIRON", "MEDICINE", None],
        "plant_family": ["Rosaceae", "Rosaceae", "Lamiaceae", "X"],
    })
    t = food_labels(food).set_index("plant")
    assert t.loc["malus domestica", "food_class"] == "gida"
    assert t.loc["rosa rugosa", "food_class"] == "diger"
    assert t.loc["thymus vulgaris", "food_class"] == "belirsiz"  # yalnızca baharat
    assert t.loc["xus yus", "food_class"] == "belirsiz"  # GRIN'de yok
    assert bool(t.loc["thymus vulgaris", "grp_genis"]) is True
    assert pd.isna(t.loc["xus yus", "grp_ana"])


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


def toy_interactions():
    rows = [("Osmia mus", f"Rubus {s}", REJI_CHACKO) for s in ("aa", "bb", "cc", "dd", "ee")]
    rows += [("Osmia mus", "Rubus aa", "iNaturalist"),
             ("Apis mellifera", "Rubus bb", "iNaturalist")]
    d = pd.DataFrame(rows, columns=["bee_species", "plant_species", "database"])
    d["plant_level"] = "species_level"
    d["interactionTypeName"] = "pollinates"
    food = pd.DataFrame({"plant_species": d["plant_species"].unique()})
    food["accepted_key"] = food["plant_species"].str.lower()
    return d, food


def test_only_the_sensitivity_variant_uses_reji_chacko():
    d, food = toy_interactions()
    for spec, _, _ in VARIANTS:
        if spec.region is not None:
            assert REJI_CHACKO in spec.drop_databases
            continue
        used = set(records(d, food, spec)["database"])
        assert (REJI_CHACKO in used) == (spec.name == "reji_chacko_dahil"), spec.name


def test_cleaning_steps_reports_dropped_source():
    d, food = toy_interactions()
    t = overview.cleaning_steps(d, food, drop_databases=(REJI_CHACKO,)).set_index("adim")
    assert t.loc["Etkileşim tipi uygun", "kalan_kayit"] == 7
    assert t.loc["Kaynak uygun", "kalan_kayit"] == 2


def test_genus_filling_flags_fully_linked_genera():
    d, food = toy_interactions()
    t = overview.genus_filling(records(d, food, NetworkSpec()))
    r = t.set_index("database").loc[REJI_CHACKO]
    assert r["baglanti"] == 5
    assert r["tum_turlere_bagli_oran"] == 1.0
