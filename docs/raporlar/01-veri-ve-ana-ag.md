# Veri ve ana ağ

> **Durum notu.** `results/` 25 Aralık 2026'da tam bir çalıştırmayla üretildi: 8 varyantın hepsi,
> 1000 rastgele tekrar, 2000 permütasyon (`run_meta.json`). O gün **ana analiz iki kez değişti:**
> önce Reji Chacko ve ark. 2024 derlemesi, sonra [kopya kayıtlar](07-tekrarli-kayitlar.md) çıkarıldı. Önceki ana ağ `reji_chacko_dahil`
> varyantı olarak duruyor. [İlk analiz raporu](arsiv/ilk-analiz.md) daha eski bir çalıştırmaya ait;
> güncel sayılar bu klasördeki numaralı raporlarda ve `results/tables/` altında.
>
> Permütasyon p değerleri en küçük 1/2001 ≈ 0,0005 olabilir; tabloda "<0,001" olarak verildi.
> Çok sayıda test yapıldığından (8 varyant × 2 gıda tanımı × birden çok test) tek tek p < 0,05
> sonuçları değil, varyantlar arasında tutarlı olan örüntüler yorumlanmalı.

| Adım | Kalan kayıt |
|---|---|
| Ham veri | 981.982 |
| Geçerli ad biçimi | 981.968 |
| Bitki tür düzeyinde tanımlı | 649.649 |
| Ana analizdeki etkileşim tipleri (`visitsflowersof`, `pollinates`, `visits`) | 373.958 |
| Reji Chacko ve ark. 2024 çıkarıldıktan sonra | 264.649 |
| Kopya kayıtlar çıkarıldıktan sonra | 230.231 |

Bu kayıtlar **51.937 benzersiz arı–bitki bağlantısına** indirgenir. Ana ağda **3.538 arı türü** ve
**7.757 bitki türü** var (eşanlamlılar birleştirilmiş):

- **Gıda:** 401 bitki
- **Diğer:** 5.364 bitki
- **Belirsiz:** 1.992 bitki. Bunların 1.847'si GRIN'de bulunamadı; 145'inin yalnızca baharat, içecek
  ya da zamk kullanımı var.

En sık etkileşim tipi `interactswith` (453.388 kayıt). Bu tip çoğunlukla müze örneklerinden geldiği
ve tozlaşmayı göstermediği için yalnızca `genis_etkilesim` varyantlarında kullanıldı.

**Reji Chacko ve ark. 2024 neden çıkarıldı?** Bu kaynak (trophiCH) İsviçre için bir besin ağı
derlemesi. [Yöntemine](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12241358/) göre "A türü B
cinsiyle beslenir" gibi kaba kayıtlardan tür düzeyinde bağlantılar türetiliyor; tür düzeyindeki
bağlantıların yaklaşık %30'u ampirik olarak belgeli. Veri de bunu gösteriyor:

- **Ağdaki ağırlığı:** Dahil edildiğinde 109.582 bağlantının 57.645'i (%53) yalnızca bu kaynaktan geliyor.
- **Cins düzeyinde dolgu:** Bu kaynakta en az 5 türü olan bir cinse bağlı arılar, %60 oranında
  cinsin bütün türlerine bağlı. iNaturalist'te bu oran %0,1 ([`tables/kaynak_cins_dolulugu.csv`](../../results/tables/kaynak_cins_dolulugu.csv)).
- **Örnek:** *Osmia mustelina* bu kaynakta 957 bitkiye, diğer kaynaklarda toplam 3 bitkiye bağlı.

GloBI kayıtlarında türetilmiş ve belgeli bağlantılar ayırt edilemediği için kaynak bütünüyle
çıkarıldı; bu, gerçekten gözlenmiş bir kısım bağlantının da kaybı demek.
