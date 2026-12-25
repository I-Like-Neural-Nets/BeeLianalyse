from beelianalyse.data import overview
from beelianalyse.network.build import records
from beelianalyse.network.spec import REJI_CHACKO, NetworkSpec
from tests.helpers import toy_interactions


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
