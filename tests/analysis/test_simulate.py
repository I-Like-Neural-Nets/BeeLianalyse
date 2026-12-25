import numpy as np

from beelianalyse.analysis import simulate
from tests.helpers import toy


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
