# Tekrarlı kayıtlar

Kayıt sayısı, gözlem yoğunluğunun ölçüsü olarak H1 ve H2'nin kontrollü testlerine girer. Aynı
gözlemin birden çok kez sayılması bu testleri etkileyebilir. Burada ana ağdaki kopyalar bulundu ve
çıkarıldığında sonucun değişip değişmediğine bakıldı.

> **Kesin kopyalar ana analizden ve bütün varyantlardan çıkarıldı.** Öteki raporlardaki sayılar kopyasız
> veriyle hesaplanmıştır.

## Bulunan tekrarlar

| Tür | Kayıt | Kopya olduğu kesin mi? |
|---|---|---|
| **Arşiv kopyası:** kaynağın GitHub deposu ve o deponun çatalı ayrı ayrı okunmuş | 23.709 | Evet |
| **Gözlem kopyası:** aynı gözlem numarası iki kez; hemen hepsi iNaturalist'te aynı gözlemin hem `visits` hem `visitsflowersof` yazılması | 7.335 | Evet |
| **Çalışma kopyası:** aynı araştırma iki ayrı derlemede | 3.374 | Evet |
| **Özdeş satır:** gözlem numarası yok, bütün bilgiler aynı | 18.464 | Hayır |

- Kesin kopyalar 34.418 kayıt, yani ana ağın %13'ü.
- Arşiv kopyalarının çoğu EuPPollNet'ten (Lanuza ve ark. 2025) geliyor. Yedi kaynak iki kez girmiş:
  Lanuza 2025, Allen Perkins 2022, CaraDonna 2020, Seltmann 2020, Muschett ve Fontúrbel 2022,
  Aubouin 2025, World Fair.
- Özdeş satırlar büyük olasılıkla ayrı günlerde yapılmış aynı ziyaretler: veri setinde tarih yok, bu
  yüzden ayırt edilemiyorlar. Çıkarılmaları yalnızca bir üst sınır olarak hesaplandı.
- Hiçbir adım bağlantıları değiştirmiyor (51.937 bağlantı). Ağ ve simülasyonlar aynı kalıyor,
  yalnızca kayıt sayıları azalıyor.

## Etkisi

Adımlar üst üste uygulandı ([`duyarlilik_tekrar_h1.csv`](../../results/tables/duyarlilik_tekrar_h1.csv),
[`duyarlilik_tekrar_h2.csv`](../../results/tables/duyarlilik_tekrar_h2.csv)).

| H1 testi | Bütün kayıtlar | Kesin kopyalar çıkınca (ana analiz) | Özdeş satırlar da çıkınca |
|---|---|---|---|
| Kayıt sayısı | 264.649 | 230.231 | 211.767 |
| Permütasyon farkı, p | 0,072, p < 0,001 | 0,065, p < 0,001 | 0,047, p = 0,020 |
| NB oranı [%95 GA], p | 1,11 [1,03–1,19], p = 0,007 | 1,09 [1,01–1,18], p = 0,021 | 1,07 [0,99–1,14], p = 0,081 |
| NB + kaynak sayısı, p | 1,04, p = 0,35 | 1,01, p = 0,77 | 0,98, p = 0,62 |
| Seyreltme (gıda / diğer), p | 6,35 / 6,04, p = 0,03 | 6,47 / 6,25, p = 0,13 | 6,53 / 6,47, p = 0,71 |
| Eşleştirilmiş çift farkı, p | +2,6, p < 0,001 | +2,0, p = 0,050 | +1,9, p = 0,13 |

**H2:** hiçbir adımda değişmiyor. "Önce genelci arılar" senaryosunda katsayı −0,004 ile −0,002
arasında, p en az 0,80.

## Yargı

- **H1 zayıflıyor ama yön değişmiyor.** Kesin kopyalar çıkınca kayıt sayısı eşitken kalan fark
  %11'den %9'a iniyor. Seyreltme anlamlılığını yitiriyor, eşleştirme sınırda kalıyor.
- **"Zayıf destek" yargısı korunabilir,** ancak "üç kontrollü testte de anlamlı" ifadesi kopyasız
  veride geçerli değil; ilgili raporlar düzeltildi.
- **H2 desteklenmiyor;** bu sonuç kopyalardan bağımsız.
- **Avrupa'da kontrollü H1 farkı kayboldu** (oran 1,12'den 1,06'ya, p = 0,22). 75.057 Avrupa
  kaydının 39.381'i iki kez okunan EuPPollNet'tendi; kopyalar çıkınca 19.704'ü kaldı.

## Yöntem

Kurallar `data/duplicates.py` içindedir. Bir çift birden çok kopyada geçiyorsa en çok kaydı olan
kopyanınki kalır. Çalışma kopyaları, kaynakların arı–bitki çiftlerindeki örtüşmeyle bulundu ve kaynak
adlarıyla doğrulandı; listede olmayan başka kopyalar kalmış olabilir.

Geniş etkileşim ağlarında ayrıca DBCN müze kayıtlarının 28.298'i ve UMMZ kayıtlarının 1.224'ü iki ya
da üç kez yazılmış. Gözlem numaraları aynı olduğu için bunları da gözlem kopyası kuralı çıkarıyor.

Yeniden üretmek için (ham veri gerekir): `python -m beelianalyse.pipeline.duplicate_sensitivity`
