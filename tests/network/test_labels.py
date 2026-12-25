import pandas as pd

from beelianalyse.network.labels import food_labels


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
