import pandas as pd

from beelianalyse.data import duplicates as dup


def _rec(rows, archive=None):
    cols = ["plant", "bee_species", "database", *dup.SOURCE_COLUMNS[:-1]]
    return pd.DataFrame(rows, columns=cols).assign(sourceArchiveURI=archive or "arşiv")


def test_observation_copies_need_same_number_and_pair():
    r = _rec([
        ("p", "a", "iNaturalist", "visits", 1, 1, "u1", None, "1"),
        ("p", "a", "iNaturalist", "visitsflowersof", 1, 1, "u1", None, "1"),  # kopya
        ("q", "a", "iNaturalist", "visits", 1, 1, "u1", None, "1"),  # başka bitki
        ("p", "a", "iNaturalist", "visits", 1, 1, "u2", None, "2"),  # başka gözlem
        ("p", "a", "Müze", "visits", 1, 1, "u1", None, "1"),  # başka kaynak
        ("p", "a", "Ağ", "visits", 1, 1, "c", None, None),
        ("p", "a", "Ağ", "visits", 1, 1, "c", None, None),  # numarasız: kopya sayılmaz
    ])
    assert dup.observation_copies(r).tolist() == [False, True] + [False] * 5
    assert dup.identical_rows(r).tolist() == [False] * 6 + [True]


def test_study_copies_keep_larger_copy_and_every_pair():
    groups = ((("X", "s1"), ("Y", "10.1/s1")),)
    net = ("visits", None, None)
    r = _rec([
        ("p", "a", "X", *net, "s1 2020", None, None),
        ("p", "a", "Y", *net, "ref", "10.1/s1", None),
        ("p", "a", "Y", *net, "ref", "10.1/s1", None),
        ("q", "a", "X", *net, "s1 2020", None, None),  # yalnızca X'te var
        ("p", "a", "X", *net, "s2", None, None),  # başka çalışma
    ])
    drop = dup.study_copies(r, groups)
    assert drop.tolist() == [True, False, False, False, False]
    kept = r[~drop].groupby(["plant", "bee_species"]).ngroups
    assert kept == r.groupby(["plant", "bee_species"]).ngroups


def test_archive_copies_keep_repeats_within_one_archive():
    row = ("p", "a", "Lanuza et al. 2025", "pollinates", 1, 1, "ref", None, None)
    only_fork = ("q", "a", *row[2:])
    other_db = ("p", "a", "Balfour et al. 2022", *row[3:])
    r = _rec([row, row, row, row, only_fork, other_db, other_db],
             ["asıl", "asıl", "çatal", "çatal", "çatal", "asıl", "çatal"])
    drop = dup.archive_copies(r)
    assert drop[:4].sum() == 2  # iki ziyaret bir arşivden kalır
    assert not drop[4:].any()  # yalnızca çatalda olan çift ve listede olmayan kaynak kalır
