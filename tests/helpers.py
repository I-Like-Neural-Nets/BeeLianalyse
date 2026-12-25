"""Testlerde ortak kullanılan küçük örnek veriler."""

import pandas as pd

from beelianalyse.network.build import Incidence
from beelianalyse.network.spec import REJI_CHACKO


def toy():
    # P1: A ; P2: A,B ; P3: A,B,C
    e = pd.DataFrame({"plant": ["P1", "P2", "P2", "P3", "P3", "P3"],
                      "bee_species": ["A", "A", "B", "A", "B", "C"],
                      "n_records": 1})
    return Incidence(e, ["P1", "P2", "P3"])


def toy_interactions():
    rows = [("Osmia mus", f"Rubus {s}", REJI_CHACKO) for s in ("aa", "bb", "cc", "dd", "ee")]
    rows += [("Osmia mus", "Rubus aa", "iNaturalist"),
             ("Apis mellifera", "Rubus bb", "iNaturalist")]
    d = pd.DataFrame(rows, columns=["bee_species", "plant_species", "database"])
    d["plant_level"] = "species_level"
    d["interactionTypeName"] = "pollinates"
    for c in ("x", "y", "referenceCitation", "referenceDoi", "sourceCatalogNumber",
              "sourceArchiveURI"):
        d[c] = None
    food = pd.DataFrame({"plant_species": d["plant_species"].unique()})
    food["accepted_key"] = food["plant_species"].str.lower()
    return d, food
