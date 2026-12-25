# Gıda bitkilerinin arı etkileşim ağındaki bağlantı yedekliliği ve kırılganlığı: ilk analiz sonuçları

> **Eski sürüm.** Bu rapor, gıda tanımı farklı olan (GRIN'de bulunmayan türler "diğer" sayılıyordu)
> daha eski bir çalıştırmaya aittir ve ana ağı Reji Chacko derlemesini içerir; sayıları `results/tables/` altındaki güncel tablolarla
> örtüşmez, andığı `survival_main.png` ve `degree_main.png` grafikleri de artık yok. Güncel sonuçlar
> için [`docs/raporlar/`](../) klasöründeki numaralı raporlara bakın.

Çalıştırma: `python -m beelianalyse.pipeline` (1000 rastgele kayıp senaryosu, 2000 permütasyon).
Tüm sayılar `results/tables/` altındaki CSV dosyalarından gelir; grafikler `results/figures/` altında.

## 1. Veri ve sınıflandırma

**Etkileşim verisi.** GloBI_Curated (Noori ve ark. 2026). Ana analizde yalnızca tür düzeyinde belirlenmiş bitkiler ve tozlaşmaya en yakın üç etkileşim tipi kullanıldı: `visitsflowersof`, `pollinates`, `visits`. Çoğunlukla müze örneklerinden gelen `interactswith` ve `hashost` kayıtları yalnızca duyarlılık analizine dahil edildi.

**Gıda sınıflandırması.** USDA GRIN-Global Taxonomy kullanıldı (Kasım 2026 sürümü, `taxonomy_use` tablosu):
- **Gıda:** `FOOD` kodlu tüm kullanımlar ile `ADDITIVE` altındaki `flavoring` ve `sweetener` (baharat ve tatlandırıcı).
- **Çekirdek gıda (dar tanım):** yalnızca meyve, sebze, tahıl, yalancı tahıl, baklagil, kuruyemiş, yağ, tohum, nişasta ve şeker. Yalnızca içecek ya da baharat kullanımı olan bitkiler bu tanımın dışında kalır.
- Eşanlamlı adlar GRIN'in kabul edilmiş adında birleştirildi (81 ad birleşti).
- Veri setindeki 11.163 bitki türünden 8.296'sı GRIN'de bulundu ve 692'si gıda olarak sınıflandı.
- GRIN'de bulunmayan 2.867 tür "diğer" grubuna girdi. Bunlar çoğunlukla yabani türler; ama ekonomik değeri GRIN'e girmemiş bazı yerel gıda bitkileri de bu grupta olabilir.

**Ana ağ.** 8.578 bitki (589'u gıda) ve 3.554 arı türü.

## 2. H1: Bağlantı sayısı (bitki başına farklı arı türü)

| Varyant | Gıda / diğer (medyan) | Ham fark (log) | Kayıt ve familya kontrollü fark (log) | NB oran oranı [%95 GA] |
|---|---|---|---|---|
| Ana | 7 / 3 | 0,65 | 0,07 (p<0,001) | 1,01 [0,96–1,06] |
| Apis hariç | 8 / 3 | 0,72 | 0,10 (p<0,001) | 1,04 [0,99–1,09] |
| Geniş etkileşim tipleri | 7 / 3 | 0,64 | 0,11 (p<0,001) | 1,10 [1,05–1,15] |
| Reji Chacko hariç | 5 / 2 | 0,57 | 0,09 (p<0,001) | 1,10 [1,05–1,16] |
| Kuzey Amerika | 4 / 2 | 0,45 | 0,03 (p=0,09) | 1,07 [1,00–1,13] |
| Avrupa | 5 / 3 | 0,33 | 0,07 (p=0,001) | 1,15 [1,07–1,22] |

**Ham karşılaştırma.** Gıda bitkileri belirgin biçimde daha çok arı türüyle bağlantılı: medyan 7'ye karşı 3, Cliff's δ = 0,23, Mann-Whitney p < 10⁻²¹.

**Kontrollü karşılaştırma.** Gıda bitkilerinin kayıt sayısı da üç kat fazla (medyan 13'e karşı 4). Aynı familyada ve benzer kayıt yoğunluğundaki bitkiler karşılaştırıldığında, ham farkın yaklaşık **%80–90'ı ortadan kalkıyor**. Kalan fark log ölçeğinde 0,03–0,15, yani yaklaşık %3–16 daha fazla arı ortağına karşılık geliyor.

**Diğer testler.**
- *Seyreltme* (her bitkiden 10 kayıt çekilerek): fark küçük (7,5'e karşı 7,1 arı türü) ve varyantlara göre anlamlı ya da anlamsız çıkıyor.
- *Eşleştirilmiş çiftler* (aynı familya, kayıt sayısı en fazla 2 kat farklı): gıda bitkilerinde ortalama 1–5 arı türü fazla. Fark Kuzey Amerika dışındaki varyantlarda anlamlı.
- *Çekirdek gıda tanımı:* sonuçlar aynı yönde ama daha zayıf; seyreltme ve ana NB modelinde anlamlı değil.

**H1 yorumu.** Gıda bitkileri arı ağında *daha az* bağlantılı değil. Ham farkın neredeyse tamamı, bu bitkilerin daha sık gözlemlenmesinden kaynaklanıyor. Eşit gözlem çabasında küçük ve tutarlı yönde bir fazlalık kalıyor, ama bu fark her yöntemde ve her tanımda anlamlı değil. **H1 ham veride güçlü, örnekleme kontrolünden sonra zayıf biçimde destekleniyor.**

## 3. H2: Arı kaybına karşı bağlantı koruma

Grafik: `figures/survival_main.png`. Değerler, belirtilen oranda arı türü çıkarıldıktan sonra en az bir arı bağlantısı kalan bitkilerin yüzdesidir (ana ağ).

| Senaryo | %25 kayıp: gıda / diğer | %50 kayıp: gıda / diğer | Kontrollü fark (dayanıklılık) |
|---|---|---|---|
| Rastgele | %94 / %91 | %85 / %78 | +0,005 (p=0,03) |
| Önce genelci arılar | %39 / %35 | %22 / %17 | +0,010 (p=0,26) |
| Önce uzman arılar | %99 / %99 | %98 / %96 | +0,013 (p=0,003) |

Dayanıklılık, bir bitkinin tüm bağlantılarını yitirdiği ana kadar çıkarılmış arı türlerinin oranıdır (0 ile 1 arası).

- **Ham eğriler.** Gıda bitkileri her senaryoda biraz daha uzun süre bağlantılı kalıyor.
- **Rastgele kayıp.** Bu senaryoda dayanıklılık matematiksel olarak yalnızca bağlantı sayısına bağlı: k ortaklı bir bitki için yaklaşık k/(k+1). Bu yüzden rastgele senaryo H1'in tekrarı; kontrollü fark yaklaşık 0,5 yüzde puan.
- **Önce genelciler senaryosu (asıl bilgi veren senaryo).** Kayıt ve familya kontrol edildiğinde fark anlamsız (ana ağda +0,010, p=0,26). Yönü de varyanta göre değişiyor: Kuzey Amerika'da gıda bitkileri *daha kırılgan* (−0,032, p=0,001), en az 5 kaydı olan bitkilerde *daha dayanıklı* (+0,024, p=0,03).

**H2 yorumu.** Gıda bitkilerinin arı kaybına karşı bağlantı koruma oranı, bağlantı sayılarından beklenenin ötesinde diğer bitkilerden **farklı değil**. Hedefli kayıpta tutarlı bir fark görülmüyor. **H2 desteklenmiyor.** Ham eğrilerdeki avantaj, H1'deki kayıt yoğunluğu farkının bir yansıması.

## 4. Kontrol edilen etkenler

- **Apis mellifera.**
  - Gıda bitkilerinde bal arısının kayıtlardaki payı daha yüksek: ortalama %20'ye karşı %14.
  - Bağlantılı olduğu tek arı bal arısı olan bitkilerin oranı gıdada %9,2, diğerlerinde %7,6.
  - Bal arısı çıkarılınca yalnızca ona bağlı 660 bitki ağdan düşüyor (54'ü gıda). Gıda ile diğer bitkiler arasındaki fark ise biraz *büyüyor*. Yani gıda bitkilerinin avantajı bal arısından kaynaklanmıyor.
- **Örnekleme yanlılığı.** En güçlü etken bu. Bağlantı sayısı kayıt sayısıyla neredeyse doğrusal artıyor (`figures/degree_main.png`, sağ panel). Tüm sonuçlar bu nedenle kayıt sayısı kontrollü olarak raporlandı.
- **Ağ büyüklüğü ve coğrafya.** Kuzey Amerika ve Avrupa alt ağlarında yön aynı ama etkiler daha küçük. Bölgesel ağlar yalnızca koordinatlı kayıtları kullandığı için literatür kayıtlarını dışarıda bırakıyor.
- **Akrabalık.** Familya, permütasyon tabakalarında ve kümelenmiş standart hatalarda hesaba katıldı. Familya içinde daha ayrıntılı bir filogenetik kontrol yapılmadı.
- **Tek kaynağın etkisi.** "Reji Chacko et al. 2024" adlı literatür derlemesi 109 bin `pollinates` kaydı içeriyor. Bazı *Hylaeus* ve *Lasioglossum* türlerini 750'den fazla bitkiyle eşleştiriyor ve en genelci 60 arının 47'sini bu kaynak oluşturuyor. Bu yüzden "önce genelciler" senaryosu büyük ölçüde bu kaynağa bağlı. Kaynak çıkarıldığında H1 sonuçları korunuyor (RR 1,10). H2'deki genelci senaryo farkı ise sıfıra iniyor (−0,004, p=0,67).

## 5. Sınırlılıklar

- **Etkileşim ≠ tozlaşma.** Bir arının bitkiyi ziyaret etmesi, onu tozlaştırdığı anlamına gelmez; kayıtlarda tozlaştırma etkinliği bilgisi yok.
- **Diğer tozlayıcılar ve tozlaşma biçimleri veride yok.** Sinek, kelebek, kuş gibi tozlayıcılar ile rüzgârla ya da kendi kendine tozlaşma bilgisi bulunmuyor. Bağlantısını kaybeden bir bitkinin üremesinin durması gerekmez.
- **Simülasyonlar öngörü değil.** Gerçek dünyada hangi türlerin yok olacağını göstermez; yalnızca bu ağ üzerinde farklı kayıp senaryolarının sonuçlarını gösterir.
- **Ekili bitkilerin gözlenme biçimi farklı.** Gıda bitkileri çoğunlukla ekili; bahçe ve tarla ortamında, sıklıkla doğal yayılış alanları dışında gözlemleniyor. Bu, karşılaştırmayı yabani bitkilerle tam simetrik olmaktan çıkarıyor.
- **Sınıflandırma kapsamı GRIN'e bağlı.** GRIN'de bulunmayan yerel gıda bitkileri "diğer" grubuna düşmüş olabilir.
- **Kıta ataması kaba.** Koordinatlara göre basit enlem-boylam kutularıyla yapıldı.

## 6. Önerilen sonraki adımlar

1. Gıda listesinden rastgele 50–100 bitkiyi elle kontrol etmek (veri sorumlusu). Özellikle yalnızca baharat ya da içecek kullanımı olan sınır vakalara bakılmalı.
2. Klein ve ark. (2007) ekin–tozlayıcı bağımlılık sınıflarını ekleyerek, tozlayıcıya *bağımlı* gıda bitkilerini ayrı bir alt grup olarak incelemek.
3. Kuzey Amerika'daki ters yönlü genelci sonucu incelemek: bu bölgede hangi arılar ve hangi gıda bitkileri bu sonucu sürüklüyor?
4. Familya yerine filogenetik ağaç (ör. V.PhyloMaker) ile akrabalık kontrolünü güçlendirmek.
