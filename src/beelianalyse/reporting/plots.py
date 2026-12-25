"""results/figures altındaki grafikler."""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from beelianalyse.analysis import simulate  # noqa: E402

SCENARIO_TR = {"random": "Rastgele kayıp", "generalist_first": "En fazla bağlantılı arılar önce",
               "specialist_first": "En az bağlantılı arılar önce"}
METRIC_TR = {"connected": "En az bir bağlantısı kalan bitki (%)",
             "retained": "Korunan başlangıç bağlantısı (%)",
             "lost_half": "Bağlantılarının >%50'sini kaybeden bitki (%)"}
COLORS = {"gida": "#d95f02", "diger": "#7f7f7f", "belirsiz": "#9ecae1"}
GROUP_TR = {"gida": "gıda", "diger": "diğer", "belirsiz": "belirsiz"}


def plot_degree(p: pd.DataFrame, path: Path, title: str):
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
    for g in ("diger", "belirsiz", "gida"):
        s = p[p["food_class"] == g]
        x = np.sort(s["degree"].to_numpy())
        axes[0].step(x, np.arange(1, len(x) + 1) / len(x), where="post", color=COLORS[g],
                     lw=2, label=f"{GROUP_TR[g]} (n={len(s)})")
        axes[1].scatter(s["n_records"], s["degree"], s=6, alpha=0.35, color=COLORS[g],
                        label=GROUP_TR[g])
    for ax in axes:
        ax.set_xscale("log")
        ax.grid(alpha=0.3)
    axes[0].set_xlabel("Bağlantı sayısı (farklı arı türü)")
    axes[0].set_ylabel("Birikimli oran (bitkiler)")
    axes[0].legend()
    axes[1].set_yscale("log")
    axes[1].set_xlabel("Kayıt sayısı (gözlem yoğunluğu)")
    axes[1].set_ylabel("Bağlantı sayısı")
    axes[1].legend(markerscale=3)
    fig.suptitle(title)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def plot_simulation(sims, path: Path, title: str):
    """Satırlar: ölçütler (6.7); sütunlar: senaryolar (6.6). Bant: %95 belirsizlik aralığı."""
    fig, axes = plt.subplots(3, 3, figsize=(14, 11), sharex=True)
    x = simulate.GRID * 100
    for j, sc in enumerate(simulate.SCENARIOS):
        for i, metric in enumerate(simulate.METRICS):
            ax = axes[i, j]
            for g in ("gida", "diger", "belirsiz"):
                sm = sims[sc].summary(g, metric)
                ls = "--" if g == "belirsiz" else "-"
                ax.plot(x, sm["mean"] * 100, color=COLORS[g], lw=2, ls=ls, label=GROUP_TR[g])
                ax.fill_between(x, sm["low"] * 100, sm["high"] * 100, color=COLORS[g],
                                alpha=0.25, lw=0)
            ax.grid(alpha=0.3)
            if i == 0:
                ax.set_title(f"{SCENARIO_TR[sc]}\n(n={sims[sc].n_rep} tekrar)")
            if j == 0:
                ax.set_ylabel(METRIC_TR[metric])
            if i == 2:
                ax.set_xlabel("Çıkarılan arı türü (%)")
    axes[0, 0].legend()
    fig.suptitle(title)
    fig.tight_layout()
    fig.savefig(path, dpi=130)
    plt.close(fig)
