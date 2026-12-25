import pandas as pd

from beelianalyse.network.build import edges, records
from beelianalyse.network.spec import NetworkSpec


def test_records_drop_copies_before_min_records():
    cols = ["plant_species", "bee_species", "database", "interactionTypeName",
            "sourceCatalogNumber"]
    rows = [("Malus domestica", "Apis mellifera", "iNaturalist", "visits", "1"),
            ("Malus domestica", "Apis mellifera", "iNaturalist", "visitsflowersof", "1"),
            ("Pyrus communis", "Apis mellifera", "iNaturalist", "visits", "2"),
            ("Pyrus communis", "Osmia cornuta", "iNaturalist", "visits", "3")]
    d = pd.DataFrame(rows, columns=cols).assign(
        plant_level="species_level", x=None, y=None, referenceCitation=None, referenceDoi=None,
        sourceArchiveURI=None)
    food = pd.DataFrame({"plant_species": ["Malus domestica", "Pyrus communis"],
                         "accepted_key": ["malus domestica", "pyrus communis"]})
    assert len(records(d, food, NetworkSpec(drop_copies=False))) == 4
    assert len(records(d, food, NetworkSpec())) == 3
    assert len(edges(d, food, NetworkSpec())) == 3
    kept = records(d, food, NetworkSpec(min_records=2))
    assert set(kept["plant"]) == {"pyrus communis"}
