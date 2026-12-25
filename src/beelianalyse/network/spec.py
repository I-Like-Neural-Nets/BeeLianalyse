"""Hangi kayıtların ağa gireceğini tanımlayan ayarlar."""

from __future__ import annotations

from dataclasses import dataclass

from beelianalyse.data.load import CORE_TYPES

APIS = "Apis mellifera"

# trophiCH (İsviçre besin ağı) derlemesi. Bir arıyı çoğu zaman bir cinsin bütün türlerine
# bağlar (bkz. overview.genus_filling); tür düzeyinde gözlem gibi ele alınamayacağı için
# ana analize girmez, yalnızca duyarlılık varyantında kullanılır.
REJI_CHACKO = "Reji Chacko et al. 2024"


@dataclass(frozen=True)
class NetworkSpec:
    """Hangi kayıtlardan ağ kurulacağını tanımlar."""

    name: str = "core"
    types: frozenset[str] = CORE_TYPES
    region: str | None = None
    drop_bees: tuple[str, ...] = ()
    drop_databases: tuple[str, ...] = ()
    min_records: int = 1  # bitki başına en az kayıt (kopyalar çıkarıldıktan sonra)
    drop_copies: bool = True  # kesin kopya kayıtları çıkar (data/duplicates.py)
