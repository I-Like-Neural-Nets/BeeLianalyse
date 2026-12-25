# Gıda sınıflandırmasının denetimi

Bütün karşılaştırmalar GRIN'den gelen "gıda" ve "diğer" etiketlerine dayanıyor. Burada iki soru
soruldu: etiketler ne kadar doğru, yanlışlar sonucu değiştirir mi?

> Bitkilerin değerlendirmesi yapay zekâ yardımıyla hazırlanmış bir taslaktır. Denetim tablolarındaki
> `onay` sütunu bir proje üyesi tarafından doldurulmadan kesinleşmiş sayılmaz.

## Etiketler ne kadar doğru?

100 bitki rastgele seçildi (tohum 2026); bunlara, en çok
kaydı olan bitkiler taranırken bulunan beş yanlış eklendi ([`gida_denetimi.csv`](../../data/audit/gida_denetimi.csv)).

| Rastgele örneklem | Uygun | Sınırda | Yanlış |
|---|---|---|---|
| Gıda (50) | 44 | 6 | 0 |
| Diğer, kullanım kaydı var (25) | 22 | 3 | 0 |
| Diğer, kullanım kaydı yok (25) | 21 | 3 | 1 |

- **Yenen bazı bitkiler "diğer" sayılıyor:** böğürtlen (*Rubus fruticosus*), *Camassia leichtlinii*,
  *Crataegus monogyna*, *Claytonia virginica*, *Montia fontana*. Aynı cinsten yakın türlerin çoğu "gıda".
- **Peygamber çiçeği (*Centaurea cyanus*) "gıda" sayılıyor;** çiçeği yalnızca süsleme ve çay için
  kullanılıyor.
- **"Diğer" grubunun yarısından çoğu belirsiz.** 5.364 bitkinin 2.800'ünün GRIN'de hiçbir kullanım
  kaydı yok. Kayıt olmaması, bitkinin yenmediğini göstermez.
- **"Gıda" grubu karışık.** 401 bitkinin 166'sı yetiştirilen ürün, 235'i yabani ya da az kullanılan
  bitki ([`gida_urun_turu.csv`](../../data/audit/gida_urun_turu.csv)).

## Sonuç değişiyor mu?

Ana ağdaki testler yedi etiket tanımıyla yinelendi. Ağ ve simülasyon aynı kaldı, yalnızca etiketler
değişti.

**H1** ([`duyarlilik_gida_h1.csv`](../../results/tables/duyarlilik_gida_h1.csv))

| Tanım | Gıda / diğer | Permütasyon farkı, p | NB oranı [%95 GA], p | + kaynak sayısı, p |
|---|---|---|---|---|
| Ana tanım | 401 / 5.364 | 0,065, p < 0,001 | 1,09 [1,01–1,18], p = 0,02 | 1,01, p = 0,77 |
| Yanlışlar düzeltilmiş | 405 / 5.359 | 0,069, p < 0,001 | 1,09 [1,01–1,17], p = 0,04 | 1,00, p = 0,92 |
| Kullanım kaydı olmayanlar dışarıda | 401 / 2.564 | 0,039, p = 0,03 | 1,07 [0,98–1,16], p = 0,12 | 1,01, p = 0,84 |
| Yalnız sebze olanlar dışarıda | 302 / 5.364 | 0,049, p = 0,02 | 1,08 [0,99–1,19], p = 0,10 | 1,01, p = 0,86 |
| Yetiştirilen ürünler | 166 / 5.364 | 0,072, p = 0,02 | 1,11 [0,99–1,25], p = 0,07 | 1,02, p = 0,73 |
| Yetiştirilen ürünler, kayıtsızlar dışarıda | 166 / 2.564 | 0,043, p = 0,10 | 1,09 [0,96–1,24], p = 0,19 | 1,02, p = 0,75 |
| Yabani ve az kullanılanlar | 235 / 5.364 | 0,050, p = 0,04 | 1,08 [1,01–1,15], p = 0,03 | 1,01, p = 0,85 |

**H2** ([`duyarlilik_gida_h2.csv`](../../results/tables/duyarlilik_gida_h2.csv)): bağlantı ve kayıt
sayısı kontrol edildiğinde hiçbir tanımda gıda bitkileri lehine kayda değer bir dayanıklılık farkı yok. "Önce
genelci arılar" senaryosunda katsayılar −0,015 ile +0,029 arasında, en küçük p değeri 0,15. Rastgele
senaryoda bazı katsayılar anlamlı, ama yok denecek kadar küçük ve yönleri tutarsız: dayanıklılıkta
yaklaşık −0,008, korunan bağlantıda +0,001.

## Yargı

- **H2 sağlam:** hiçbir etiket tanımı onu desteklemiyor.
- **H1 etikete duyarlı:** regresyondaki fark, yedi tanımın dördünde anlamlılığını yitiriyor (kullanım
  kaydı olmayanlar çıkınca %7, p = 0,12). H1 için "zayıf destek" ifadesi korunmalı.
- **Yetiştirilen ürünlerde fark biraz daha büyük** (%11), yabani gıda bitkilerinde %8; ürünlerdeki fark
  az sayıda bitki yüzünden anlamlı değil. Güven aralıkları örtüştüğü için bu bir bulgu değil.

Yeniden üretmek için: `python -m beelianalyse.pipeline.label_sensitivity`
