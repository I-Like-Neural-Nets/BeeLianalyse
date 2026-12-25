# BeeLianalyse

Gıda bitkileri (insan gıdası olarak kullanılan bitkiler) arı–bitki etkileşim ağında diğer
bitkilerden farklı mı? Proje iki hipotezi sınar.

| Hipotez | Sonuç |
|---|---|
| **H1:** Gıda bitkileri daha çok arı türüyle bağlantılı | **Zayıf destek.** Medyan 5'e 3; farkın çoğu daha sık gözlenmelerinden geliyor. Aynı kayıt sayısında yaklaşık %11 fazlalık kalıyor, veri kaynağı sayısı da kontrol edilince ya da GRIN'de kullanım kaydı olmayan bitkiler çıkarılınca bu fark anlamlı değil. |
| **H2:** Gıda bitkileri arı kaybına daha dayanıklı | **Desteklenmiyor.** Aynı sayıda arı ortağı olan bitkiler arasında anlamlı fark yok. |

Ayrıntılar: [`docs/`](docs/README.md) · Yapılacaklar: [`PLAN.md`](PLAN.md) · Geçmiş:
[`DEVLOG.md`](DEVLOG.md)

**Veri:** GloBI tabanlı küratörlü arı–bitki etkileşim veri seti (Noori, Seltmann ve Orr 2026,
Zenodo, CC BY 4.0) ve gıda sınıflandırması için USDA GRIN-Global Taxonomy. Bkz.
[`data/README.md`](data/README.md).

## Kurulum

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## Kullanım

```bash
python -m beelianalyse.data.download  # ham veriyi indir ve doğrula
python -m beelianalyse.data.load      # CSV -> parquet
python -m beelianalyse.pipeline       # tüm analiz -> results/
```

Son komut `results/` altındaki tabloların üzerine yazar. Denemeler için ayrı klasör ve hızlı ayarlar:
[Yeniden üretme](docs/gelistirme/yeniden-uretme.md).

## Testler

```bash
pytest
ruff check src tests
```

## Klasörler

| Yol | İçerik |
|---|---|
| `src/beelianalyse/` | Kod ([yapısı](docs/gelistirme/kod-yapisi.md)) |
| `tests/` | Testler, kodla aynı klasör düzeninde |
| `data/` | Veri açıklaması ve işlenmiş gıda sınıflandırması |
| `results/` | Üretilen tablolar ve grafikler ([açıklaması](docs/gelistirme/ciktilar.md)) |
| `docs/` | Raporlar, yöntem ve geliştirme belgeleri |
