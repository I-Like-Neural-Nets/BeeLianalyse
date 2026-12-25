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
| Ana tanım | 401 / 5.364 | 0,072, p < 0,001 | 1,11 [1,03–1,19], p = 0,007 | 1,04, p = 0,35 |
| Yanlışlar düzeltilmiş | 405 / 5.359 | 0,078, p < 0,001 | 1,10 [1,02–1,19], p = 0,012 | 1,03, p = 0,42 |
| Kullanım kaydı olmayanlar dışarıda | 401 / 2.564 | 0,035, p = 0,054 | 1,07 [0,99–1,16], p = 0,095 | 1,02, p = 0,62 |
| Yalnız sebze olanlar dışarıda | 302 / 5.364 | 0,070, p = 0,002 | 1,11 [1,02–1,21], p = 0,021 | 1,04, p = 0,33 |
| Yetiştirilen ürünler | 166 / 5.364 | 0,107, p = 0,001 | 1,15 [1,03–1,29], p = 0,016 | 1,07, p = 0,23 |
| Yetiştirilen ürünler, kayıtsızlar dışarıda | 166 / 2.564 | 0,060, p = 0,034 | 1,11 [0,99–1,26], p = 0,083 | 1,05, p = 0,37 |
| Yabani ve az kullanılanlar | 235 / 5.364 | 0,048, p = 0,054 | 1,07 [1,00–1,15], p = 0,048 | 1,01, p = 0,74 |

**H2** ([`duyarlilik_gida_h2.csv`](../../results/tables/duyarlilik_gida_h2.csv)): bağlantı ve kayıt
sayısı kontrol edildiğinde hiçbir tanımda gıda bitkileri lehine kayda değer bir dayanıklılık farkı yok. "Önce
genelci arılar" senaryosunda katsayılar −0,015 ile +0,026 arasında, en küçük p değeri 0,19. Rastgele
senaryoda bazı katsayılar anlamlı, ama yok denecek kadar küçük ve yönleri tutarsız: dayanıklılıkta
yaklaşık −0,008, korunan bağlantıda +0,001.

## Yargı

- **H2 sağlam:** hiçbir etiket tanımı onu desteklemiyor.
- **H1 etikete duyarlı:** kullanım kaydı olmayan bitkiler dışarıda bırakılınca kontrollü fark
  %11'den %7'ye iniyor ve anlamlılık sınırında kalıyor. H1 için "zayıf destek" ifadesi korunmalı.
- **Fark ürünlerde daha büyük** (%15), yabani gıda bitkilerinde daha küçük (%7). İki güven aralığı
  örtüştüğü için bu ayrım bir bulgu değil, sınanacak bir fikir.

Yeniden üretmek için: `python -m beelianalyse.pipeline.label_sensitivity`
