"""Ana ağda H1 ve H2 testlerini farklı gıda tanımlarıyla yineler.

Ham veri gerekmez; pipeline'ın yazdığı bitkiler_ana.csv yeterlidir.

    python -m beelianalyse.pipeline.label_sensitivity --out /tmp/deneme
"""

from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import pandas as pd

from beelianalyse.analysis.hypotheses import h1_tests, h2_tests
from beelianalyse.analysis.label_variants import LABELS, label_variants
from beelianalyse.paths import FOOD_AUDIT_CSV, FOOD_KIND_CSV, RESULTS_DIR

SCENARIOS = ("random", "generalist_first", "specialist_first")


def _one(job: tuple[str, pd.DataFrame, int]) -> tuple[dict, list[dict]]:
    name, p, n_perm = job
    base = {"tanim": name, "aciklama": LABELS[name]}
    return h1_tests(p, None, "_label", n_perm, base), h2_tests(p, "_label", SCENARIOS, n_perm, base)


def run(plants: pd.DataFrame, audit: pd.DataFrame, kind: pd.DataFrame,
        n_perm: int = 2000, workers: int = 4) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Tanımlar birbirinden bağımsızdır; ayrı süreçlerde çalışır."""
    labels = label_variants(plants, audit, kind)
    jobs = [(name, plants.assign(_label=labels[name]), n_perm) for name in LABELS]
    with ProcessPoolExecutor(workers) as pool:
        done = list(pool.map(_one, jobs))
    return pd.DataFrame([h1 for h1, _ in done]), pd.DataFrame([r for _, h2 in done for r in h2])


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
