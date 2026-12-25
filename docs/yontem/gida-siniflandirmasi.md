# Gıda sınıflandırması

Bitkiler USDA GRIN-Global Taxonomy kullanım kayıtlarına göre üç sınıfa ayrılır
(`data/foodplants.py`, `network/labels.py`).

| Sınıf | Tanım |
|---|---|
| Gıda | GRIN'de doğrudan gıda kullanımı var: meyve, sebze, tahıl, baklagil, yağ, kuruyemiş, tohum, nişasta, şeker |
| Diğer | GRIN'de kayıtlı, hiçbir gıda kullanımı yok (5.364 bitkinin 2.800'ünde hiçbir kullanım kaydı yok) |
| Belirsiz | GRIN'de bulunamadı ya da yalnızca baharat, tatlandırıcı, içecek veya zamk kullanımı var |

## Karşılaştırma tanımları

- **`grp_ana`:** gıda ile diğer karşılaştırılır, belirsizler dışarıda kalır. Raporlar bunu kullanır.
- **`grp_genis`:** baharat ve içecek dahil her gıda kullanımı, geri kalan her şeyle karşılaştırılır.

## Denetim

`data/audit/` altındaki iki tablo elle denetim içindir: `gida_denetimi.csv` (örneklem ve bilinen
yanlışlar), `gida_urun_turu.csv` (yetiştirilen ürün ya da yabani). Ana analizi değiştirmezler; yalnızca
`pipeline/label_sensitivity.py` kullanır. Sonuçlar: [denetim raporu](../raporlar/06-gida-tanimi.md).

## Eşanlamlılar

Adlar GRIN'in kabul edilmiş adında birleştirilir. Alt tür ve varyete kullanımları tür düzeyine
taşınır; örneğin *Brassica oleracea* var. *capitata*, *Brassica oleracea* sayılır.
