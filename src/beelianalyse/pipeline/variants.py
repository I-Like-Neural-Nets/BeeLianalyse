"""Çalıştırılan ağ varyantları ve gıda karşılaştırma tanımları."""

from __future__ import annotations

from beelianalyse.data.load import BROAD_TYPES
from beelianalyse.network.spec import APIS, REJI_CHACKO, NetworkSpec

# Ana ağa ve ondan türeyen varyantlara girmeyen kaynaklar
MAIN_DROP = (REJI_CHACKO,)

# (spec, açıklama, ek analiz mi)
VARIANTS = [
    (NetworkSpec("ana", drop_databases=MAIN_DROP), "Ana analiz", False),
    (NetworkSpec("apis_haric", drop_bees=(APIS,), drop_databases=MAIN_DROP),
     "Bal arısı hariç (6.8)", False),
    (NetworkSpec("genis_etkilesim", types=BROAD_TYPES, drop_databases=MAIN_DROP),
     "interactswith/hashost dahil", False),
    (NetworkSpec("genis_etkilesim_apis_haric", types=BROAD_TYPES, drop_bees=(APIS,),
                 drop_databases=MAIN_DROP),
     "interactswith/hashost dahil, bal arısı hariç", False),
    (NetworkSpec("en_az_5_kayit", min_records=5, drop_databases=MAIN_DROP),
     "En az 5 kaydı olan bitkiler", False),
    (NetworkSpec("reji_chacko_dahil"),
     "Reji Chacko (trophiCH) derlemesi dahil", False),
    (NetworkSpec("kuzey_amerika", region="N_America", drop_databases=MAIN_DROP),
     "Kuzey Amerika (koordinatlı kayıtlar; ek analiz)", True),
    (NetworkSpec("avrupa", region="Europe", drop_databases=MAIN_DROP),
     "Avrupa (koordinatlı kayıtlar; ek analiz)", True),
]

# Karşılaştırma tanımları: sütun -> açıklama
FOOD_DEFS = {
    "grp_ana": "gıda vs diğer (belirsizler hariç)",
    "grp_genis": "baharat/içecek dahil gıda vs geri kalan her şey",
}
