"""Ana ağda H1 ve H2 testlerini farklı gıda tanımlarıyla yineler.

Ham veri gerekmez; pipeline'ın yazdığı bitkiler_ana.csv yeterlidir.

    python -m beelianalyse.pipeline.label_sensitivity --out /tmp/deneme
"""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

from beelianalyse.analysis.label_variants import LABELS, label_variants
from beelianalyse.paths import FOOD_AUDIT_CSV, FOOD_KIND_CSV, RESULTS_DIR
from beelianalyse.pipeline.repeat_tests import repeat_tests


def run(plants: pd.DataFrame, audit: pd.DataFrame, kind: pd.DataFrame,
        n_perm: int = 2000) -> tuple[pd.DataFrame, pd.DataFrame]:
    labels = label_variants(plants, audit, kind)
    return repeat_tests([({"tanim": name, "aciklama": LABELS[name]},
                          plants.assign(_label=labels[name]), "_label", n_perm)
                         for name in LABELS])


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--n-perm", type=int, default=2000)
    ap.add_argument("--out", type=Path, default=RESULTS_DIR)
    a = ap.parse_args()
    plants = pd.read_csv(RESULTS_DIR / "tables" / "bitkiler_ana.csv")
    h1, h2 = run(plants, pd.read_csv(FOOD_AUDIT_CSV), pd.read_csv(FOOD_KIND_CSV), a.n_perm)
    tables = a.out / "tables"
    tables.mkdir(parents=True, exist_ok=True)
    h1.to_csv(tables / "duyarlilik_gida_h1.csv", index=False)
    h2.to_csv(tables / "duyarlilik_gida_h2.csv", index=False)


if __name__ == "__main__":
    main()
