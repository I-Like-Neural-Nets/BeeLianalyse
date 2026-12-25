"""Arı kaybı simülasyonları (proje metni 6.6-6.7).

Senaryolar:
1. random            : arı türleri rastgele sırayla çıkarılır (çok tekrar)
2. generalist_first  : en çok bitkiyle bağlantılı arılar önce (eşitlikler rastgele)
3. specialist_first  : en az bitkiyle bağlantılı arılar önce (eşitlikler rastgele)

Her çıkarma oranında (GRID: %0, %5, ..., %100) bitki başına kalan bağlantılar
yeniden hesaplanır ve şu ölçütler üretilir (6.7):
- connected : en az bir arı bağlantısını koruyan bitkilerin oranı
- retained  : bitkilerin başlangıç bağlantılarından koruduğu oranın ortalaması
- lost_half : başlangıç bağlantılarının yarısından fazlasını kaybeden bitkilerin oranı

Bitki düzeyinde ayrıca:
- robust      : bitkinin tüm bağlantılarını kaybettiği andaki çıkarılmış arı oranı (0-1)
- retained_auc: korunan bağlantı oranı eğrisinin altındaki alan (0-1)

Not: Rastgele kayıpta her bitkinin beklenen korunan bağlantı oranı, bağlantı
sayısından bağımsız olarak 1 - (çıkarılan oran)'dır; bitkiler arasındaki fark
yalnızca 'connected' ve 'lost_half' gibi eşik ölçütlerinde ortaya çıkar.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np

from beelianalyse.network.build import Incidence

GRID = np.round(np.linspace(0, 1, 21), 2)  # çıkarılan arı oranı
METRICS = ("connected", "retained", "lost_half")


def order_to_rank(order: np.ndarray) -> np.ndarray:
    rank = np.empty_like(order)
    rank[order] = np.arange(1, len(order) + 1)
    return rank


def random_order(inc: Incidence, rng: np.random.Generator) -> np.ndarray:
    return order_to_rank(rng.permutation(len(inc.bees)))


def generalist_first(inc: Incidence, rng: np.random.Generator) -> np.ndarray:
    tie = rng.random(len(inc.bees))
    return order_to_rank(np.lexsort((tie, -inc.bee_degree)))


def specialist_first(inc: Incidence, rng: np.random.Generator) -> np.ndarray:
    tie = rng.random(len(inc.bees))
    return order_to_rank(np.lexsort((tie, inc.bee_degree)))


SCENARIOS = {
    "random": random_order,
    "generalist_first": generalist_first,
    "specialist_first": specialist_first,
}


def death_step(inc: Incidence, rank: np.ndarray) -> np.ndarray:
    """Bitki başına son arı ortağının çıkarıldığı adım (= ortak rank'lerinin maksimumu)."""
    m = inc.m
    vals = rank[m.indices]
    out = np.zeros(m.shape[0], dtype=np.int64)
    nz = np.diff(m.indptr) > 0
    out[nz] = np.maximum.reduceat(vals, m.indptr[:-1][nz])
    return out


def remaining_links(inc: Incidence, rank: np.ndarray, grid: np.ndarray = GRID) -> np.ndarray:
    """(n_plants, len(grid)): her çıkarma oranında bitki başına kalan arı bağlantısı."""
    B = len(inc.bees)
    removed = np.rint(grid * B).astype(int)
    alive = rank[:, None] > removed[None, :]  # (B, G)
    return np.asarray(inc.m @ alive.astype(np.int32))


@dataclass
class SimResult:
    scenario: str
    n_rep: int
    robust: np.ndarray  # (P,) tekrar ortalaması
    retained: np.ndarray  # (P, G) tekrar ortalaması
    groups: dict[str, dict[str, np.ndarray]] = field(default_factory=dict)  # (n_rep, G)

    @property
    def retained_auc(self) -> np.ndarray:
        return np.trapezoid(self.retained, GRID, axis=1)

    def summary(self, group: str, metric: str) -> dict[str, np.ndarray]:
        """Tekrarlar üzerinden ortalama ve %95 belirsizlik aralığı."""
        a = self.groups[group][metric]
        return {"mean": a.mean(axis=0), "low": np.percentile(a, 2.5, axis=0),
                "high": np.percentile(a, 97.5, axis=0)}


def run(inc: Incidence, scenario: str, groups: dict[str, np.ndarray] | None = None,
        n_rep: int = 1, seed: int = 0, grid: np.ndarray = GRID) -> SimResult:
    rng = np.random.default_rng(seed)
    order_fn = SCENARIOS[scenario]
    B = len(inc.bees)
    deg = np.asarray(inc.m.sum(axis=1)).ravel().astype(float)
    groups = groups or {"all": np.ones(len(deg), bool)}
    out = {g: {k: np.empty((n_rep, len(grid))) for k in METRICS} for g in groups}
    robust_sum = np.zeros(len(deg))
    retained_sum = np.zeros((len(deg), len(grid)))
    for i in range(n_rep):
        rank = order_fn(inc, rng)
        robust_sum += death_step(inc, rank) / B
        rem = remaining_links(inc, rank, grid)
        frac = rem / deg[:, None]
        retained_sum += frac
        for g, mask in groups.items():
            out[g]["connected"][i] = (rem[mask] > 0).mean(axis=0)
            out[g]["retained"][i] = frac[mask].mean(axis=0)
            out[g]["lost_half"][i] = (frac[mask] < 0.5).mean(axis=0)
    return SimResult(scenario, n_rep, robust_sum / n_rep, retained_sum / n_rep, out)
