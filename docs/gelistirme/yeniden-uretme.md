# Sonuçları yeniden üretme

`data/processed/plant_food_class.csv` depoda olduğu için GRIN'i indirmek gerekmez.

```bash
python -m beelianalyse.data.download  # ham veriyi indir, md5 doğrula
python -m beelianalyse.data.load      # CSV -> parquet
python -m beelianalyse.pipeline       # tüm analiz -> results/ (4 çekirdekte ~1,5 dakika)

# duyarlılık analizleri; ana komuttan sonra çalıştırılır
python -m beelianalyse.pipeline.label_sensitivity
python -m beelianalyse.pipeline.duplicate_sensitivity
```

Varyantlar ayrı süreçlerde çalışır; bellek yetmezse `--workers 1` verin.

Zenodo'ya erişilemiyorsa ham veri `data-v1` GitHub sürümünden alınabilir (`.gz` dosyaları,
`SHA256SUMS` ile). Dosyalar açılıp `data/raw/` altına konur.

## Gıda sınıflandırmasını yenilemek

```bash
python -m beelianalyse.data.foodplants
```

`.cab` arşivini açmak için `7z` veya `cabextract` gerekir. GRIN sürümü sabitlenmediği için sonuç
depodaki tablodan farklı çıkabilir.

## Hızlı deneme

```bash
python -m beelianalyse.pipeline --n-rand 10 --n-perm 20 --variants ana --out /tmp/deneme
```

**Dikkat:** `--out` verilmezse `results/` altındaki tabloların üzerine yazılır.
