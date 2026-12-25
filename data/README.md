# Veri

**Kaynak:** Noori, S., Seltmann, K., Orr, M. (2026). *A curated and integrated dataset
for exploring global bee-plant interactions.* Zenodo. https://doi.org/10.5281/zenodo.18303036
— Lisans: CC BY 4.0

`data/raw/` git'e eklenmez. Yeniden indirmek için:

```bash
python -m beelianalyse.data.download
```

| Dosya | Boyut | Satır | İçerik |
|---|---|---|---|
| `GloBI_Curated.csv` | ~612 MB | 981.982 | Ana veri seti: arı–bitki etkileşim kayıtları |
| `GloBI_bee_plant_Interactions_Summary.csv` | 136 KB | 4.927 | Arı türü başına etkileşilen bitki tür/cins/familya sayısı |
| `GloBI_taxonomic_review.csv` | 9 KB | 78 | Familya/tribus bazında kayıt sayısı ve küresel kapsama yüzdesi |

`GloBI_Curated.csv` içinde ~1.000 geçersiz UTF-8 baytı var; okurken hata toleransı kullanın.

## Dış kaynak: USDA GRIN-Global Taxonomy

Gıda sınıflandırması için `taxonomy_use` tablosu kullanılır (`data/external/grin/`,
`python -m beelianalyse.data.foodplants` ile indirilir). Kaynak: USDA, Agricultural Research
Service, GRIN-Global. https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomysearcheco
Çıktı: `data/processed/plant_food_class.csv` (tür, kabul edilmiş ad, gıda kullanımları).

## Elle denetim

`data/audit/`: gıda sınıflandırmasının denetim tabloları. `onay` sütunu boş satırlar henüz
onaylanmamıştır. Açıklama: [`docs/raporlar/06-gida-tanimi.md`](../docs/raporlar/06-gida-tanimi.md).
