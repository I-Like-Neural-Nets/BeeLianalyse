# Kod yapısı

```text
src/beelianalyse/
├── paths.py              dosya ve klasör yolları
├── data/                 veri
│   ├── download.py       Zenodo'dan indirme, md5 doğrulama
│   ├── load.py           CSV okuma, koordinat denetimi, parquet
│   ├── foodplants.py     GRIN ile gıda sınıflandırması
│   ├── duplicates.py     tekrarlı kayıtları bulma
│   └── overview.py       temizleme dökümü, kaynak denetimi
├── network/              ağ
│   ├── spec.py           ağa hangi kayıtların gireceği
│   ├── labels.py         gıda / diğer / belirsiz etiketleri
│   └── build.py          bağlantılar, bitki tablosu, matris
├── analysis/             hesaplamalar
│   ├── simulate.py       arı kaybı senaryoları
│   ├── stats.py          istatistiksel testler
│   ├── hypotheses.py     H1 ve H2 sonuç satırları
│   └── label_variants.py gıda etiketinin farklı tanımları
├── reporting/
│   └── plots.py          grafikler
└── pipeline/
    ├── variants.py       çalıştırılan varyantlar
    ├── run.py            tüm analizin akışı
    ├── repeat_tests.py   testleri farklı bitki tablolarıyla yineleyen ortak kod
    ├── label_sensitivity.py      gıda tanımı duyarlılığı
    └── duplicate_sensitivity.py  tekrarlı kayıt duyarlılığı
```

`tests/` aynı klasörleri izler; ortak örnek veriler `tests/helpers.py` içindedir.

## Bağımlılık yönü

`paths` → `data` → `network` → `analysis` → `reporting` → `pipeline`. Bir modül yalnızca
solundakileri kullanır; ortak bir şey gerekiyorsa sola taşınır.

## Yeni kod nereye?

- Yeni varyant: `pipeline/variants.py`
- Yeni test ya da ölçüt: `analysis/`
- Yeni grafik: `reporting/plots.py`
- Yeni veri kaynağı: `data/` altında ayrı bir dosya
