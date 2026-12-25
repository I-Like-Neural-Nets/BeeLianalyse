"""H1 ve H2 testlerini bitki tablosunun farklı hâlleriyle yineler (duyarlılık analizleri)."""

from __future__ import annotations

from concurrent.futures import ProcessPoolExecutor

import pandas as pd

from beelianalyse.analysis.hypotheses import h1_tests, h2_tests

SCENARIOS = ("random", "generalist_first", "specialist_first")

Job = tuple[dict, pd.DataFrame, str, int]  # (satır etiketi, bitkiler, gıda sütunu, permütasyon)


def _one(job: Job) -> tuple[dict, list[dict]]:
    base, p, col, n_perm = job
    return h1_tests(p, None, col, n_perm, base), h2_tests(p, col, SCENARIOS, n_perm, base)


def repeat_tests(jobs: list[Job], workers: int = 4) -> tuple[pd.DataFrame, pd.DataFrame]:
    """İşler birbirinden bağımsızdır; ayrı süreçlerde çalışır."""
    with ProcessPoolExecutor(workers) as pool:
        done = list(pool.map(_one, jobs))
    return pd.DataFrame([h1 for h1, _ in done]), pd.DataFrame([r for _, h2 in done for r in h2])
