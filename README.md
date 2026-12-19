# BeeLianalyse

## Kurulum

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## Kullanım

```bash
beelianalyse
# veya
python -m beelianalyse
```

## Testler

```bash
pytest
```

## Analiz (gıda bitkileri ve arı ağı)

```bash
python -m beelianalyse.data        # Zenodo veri setini indir ve doğrula
python -m beelianalyse.load        # CSV -> data/processed/interactions.parquet
python -m beelianalyse.foodplants  # GRIN'i indir, bitkileri gıda/diğer/belirsiz olarak sınıflandır
python -m beelianalyse.pipeline    # tüm analiz -> results/  (hızlı deneme: --n-rand 10 --n-perm 20 --variants ana)
```

| Modül | Görev | Proje metni |
|---|---|---|
| `data.py` | Zenodo dosyalarını indirir, md5 doğrular | 6.1 |
| `load.py` | CSV'yi temizler, koordinat denetimi, parquet | 6.2, 6.9 |
| `overview.py` | Temizleme dökümü, etkileşim tipleri, geçersiz adlar | 6.2, 7.1 |
| `foodplants.py` | USDA GRIN ile gıda sınıflandırması, eşanlamlı birleştirme | 6.3 |
| `network.py` | İki parçalı ağ, gıda/diğer/belirsiz etiketleri, varyantlar | 6.4, 6.5 |
| `simulate.py` | 3 arı kaybı senaryosu ve 3 ölçüt, %95 belirsizlik aralığı | 6.6, 6.7 |
| `stats.py` | Mann-Whitney, KS, NB regresyon, permütasyon, seyreltme, eşleştirme | 6.8 |
| `pipeline.py` | Tüm varyantları çalıştırır, tablo ve grafik üretir | 7.1–7.6 |

Çıktılar (`results/`): `tables/veri_*.csv` (7.1), `h1_baglanti.csv` (7.2),
`h2_kirilganlik.csv` ve `h2_egriler.csv` (7.3–7.5), varyant sütunu (7.6),
`bitkiler_<varyant>.csv`, `figures/baglanti_*.png`, `figures/simulasyon_*.png`.
Bölgesel varyantlar `ek_analiz=True` olarak işaretlidir (6.9).
.cab arşivini açmak için sistemde `7z` veya `cabextract` olmalı.
