# BeeLianalyse

Gıda bitkileri (insan gıdası olarak kullanılan bitkiler) arı–bitki etkileşim ağında diğer
bitkilerden farklı mı? Proje iki hipotezi sınar:

- **H1 – Bağlantı sayısı:** Gıda bitkileri daha çok sayıda farklı arı türüyle bağlantılı mı?
- **H2 – Kırılganlık:** Arı türleri kaybolduğunda gıda bitkileri arı bağlantılarını daha uzun
  süre koruyor mu?

Veri: GloBI tabanlı küratörlü arı–bitki etkileşim veri seti (Noori, Seltmann ve Orr 2026, Zenodo,
CC BY 4.0) ve gıda sınıflandırması için USDA GRIN-Global Taxonomy. Ayrıntılar: [`data/README.md`](data/README.md).

## Kurulum

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## Kullanım

```bash
beelianalyse
# veya
python -m beelianalyse
```

## Testler

```bash
pytest
```

## Analiz (gıda bitkileri ve arı ağı)

```bash
python -m beelianalyse.data        # Zenodo veri setini indir ve doğrula
python -m beelianalyse.load        # CSV -> data/processed/interactions.parquet
python -m beelianalyse.foodplants  # GRIN'i indir, bitkileri gıda/diğer/belirsiz olarak sınıflandır
python -m beelianalyse.pipeline    # tüm analiz -> results/  (hızlı deneme: --n-rand 10 --n-perm 20 --variants ana)
```

`.cab` arşivini açmak için sistemde `7z` veya `cabextract` olmalı.

| Modül | Görev | Proje metni |
|---|---|---|
| `data.py` | Zenodo dosyalarını indirir, md5 doğrular | 6.1 |
| `load.py` | CSV'yi temizler, koordinat denetimi, parquet | 6.2, 6.9 |
| `overview.py` | Temizleme dökümü, etkileşim tipleri, geçersiz adlar | 6.2, 7.1 |
| `foodplants.py` | USDA GRIN ile gıda sınıflandırması, eşanlamlı birleştirme | 6.3 |
| `network.py` | İki parçalı ağ, gıda/diğer/belirsiz etiketleri, varyantlar | 6.4, 6.5 |
| `simulate.py` | 3 arı kaybı senaryosu ve 3 ölçüt, %95 belirsizlik aralığı | 6.6, 6.7 |
| `stats.py` | Mann-Whitney, KS, NB regresyon, permütasyon, seyreltme, eşleştirme | 6.8 |
| `pipeline.py` | Tüm varyantları çalıştırır, tablo ve grafik üretir | 7.1–7.6 |

### Çıktılar (`results/`)

| Dosya | İçerik |
|---|---|
| `tables/veri_temizleme.csv` | Her temizleme adımından sonra kalan kayıt sayısı (7.1) |
| `tables/veri_ozeti.csv` | Ana ağın büyüklüğü: kayıt, bağlantı, arı ve bitki sayıları (7.1) |
| `tables/etkilesim_tipleri.csv` | Etkileşim tiplerine göre kayıt sayısı ve ana analizde olup olmadığı |
| `tables/gecersiz_isimler.csv` | Ad biçimine uymadığı için çıkarılan bitki adları |
| `tables/bitkiler_<varyant>.csv` | Bitki başına tüm ölçütler: bağlantı ve kayıt sayısı, bal arısı payı, gıda sınıfı, seyreltilmiş bağlantı, her senaryoda dayanıklılık ve korunan bağlantı oranı |
| `figures/baglanti_<varyant>.png` | Sol: bağlantı sayısının birikimli dağılımı; sağ: kayıt sayısı – bağlantı sayısı ilişkisi (7.2) |
| `figures/simulasyon_<varyant>.png` | 3×3 panel: sütunlar kayıp senaryoları, satırlar ölçütler; bantlar %95 aralık (7.3–7.5) |
| `tables/h1_baglanti.csv` | H1: her varyant ve gıda tanımı için ham, seyreltilmiş, permütasyon, NB regresyon ve eşleştirilmiş çift sonuçları (7.2) |
| `tables/h2_kirilganlik.csv` | H2: her varyant, senaryo ve ölçüt için ham testler, permütasyon ve bağlantı + kayıt kontrollü model (`ayni_baglanti_coef`) (7.3–7.6) |
| `tables/h2_egriler.csv` | Simülasyon eğrileri: her çıkarma oranında grup ortalaması ve %95 aralık |

Varyantlar: `ana`, `apis_haric` (bal arısı çıkarılmış), `genis_etkilesim` (`interactswith` ve
`hashost` dahil), `genis_etkilesim_apis_haric`, `en_az_5_kayit` (en az 5 kaydı olan bitkiler),
`reji_chacko_haric` (en büyük literatür derlemesi çıkarılmış), `kuzey_amerika` ve `avrupa`
(bölgesel, `ek_analiz=True`, 6.9).

## Sonuçlar

> **Durum notu.** `results/` 21 Aralık 2026'da tam bir çalıştırmayla üretildi: 8 varyantın hepsi,
> 1000 rastgele tekrar, 2000 permütasyon (`run_meta.json`). Ham veri `data-v1` GitHub sürümünden
> alındı; md5 değerleri Zenodo kaydıyla aynı. Önceki yarım çalıştırmanın beş varyantının bitki
> tabloları bu çalıştırmada bayt bayt aynı çıktı. `results/RAPOR.md` daha eski bir çalıştırmaya ait;
> güncel sayılar bu README'de ve `results/tables/` altında.
>
> Permütasyon p değerleri en küçük 1/2001 ≈ 0,0005 olabilir; tabloda "<0,001" olarak verildi.
> Çok sayıda test yapıldığından (8 varyant × 2 gıda tanımı × birden çok test) tek tek p < 0,05
> sonuçları değil, varyantlar arasında tutarlı olan örüntüler yorumlanmalı.

### Veri ve ana ağ

| Adım | Kalan kayıt |
|---|---|
| Ham veri | 981.982 |
| Geçerli ad biçimi | 981.968 |
| Bitki tür düzeyinde tanımlı | 649.649 |
| Ana analizdeki etkileşim tipleri (`visitsflowersof`, `pollinates`, `visits`) | 373.958 |

Bu kayıtlar **109.582 benzersiz arı–bitki bağlantısına** indirgenir. Ana ağda **3.554 arı türü** ve
**8.576 bitki türü** var (eşanlamlılar birleştirilmiş):

- **Gıda:** 427 bitki
- **Diğer:** 5.894 bitki
- **Belirsiz:** 2.255 bitki. Bunların 2.093'ü GRIN'de bulunamadı; 162'sinin yalnızca baharat, içecek
  ya da zamk kullanımı var.

En sık etkileşim tipi `interactswith` (453.388 kayıt). Bu tip çoğunlukla müze örneklerinden geldiği
ve tozlaşmayı göstermediği için yalnızca `genis_etkilesim` varyantlarında kullanıldı.

### H1: Gıda bitkileri daha çok arı türüyle bağlantılı mı?

Karşılaştırma gıda ve diğer bitkiler arasında yapıldı; belirsizler dışarıda bırakıldı.

| Varyant | Bitki (gıda / diğer) | Medyan bağlantı | Medyan kayıt | Cliff's δ | Mann-Whitney p | Seyreltilmiş bağlantı (10 kayıt), ort. | p |
|---|---|---|---|---|---|---|---|
| Ana | 427 / 5.894 | 6 / 3 | 11 / 6 | 0,14 | 6·10⁻⁷ | 7,27 / 7,04 | 0,28 |
| Bal arısı hariç | 383 / 5.481 | 7 / 3 | 12 / 6 | 0,18 | 1·10⁻⁹ | 7,56 / 7,21 | 0,05 |
| Geniş etkileşim | 472 / 7.205 | 6,5 / 4 | 12 / 7 | 0,12 | 2·10⁻⁵ | 7,22 / 6,60 | 2·10⁻⁵ |
| Geniş etkileşim, bal arısı hariç | 426 / 6.788 | 8 / 4 | 14 / 8 | 0,16 | 2·10⁻⁸ | 7,42 / 6,69 | 7·10⁻⁷ |
| En az 5 kayıt | 271 / 3.226 | 15 / 11 | 47 / 26 | 0,17 | 2·10⁻⁶ | 7,27 / 7,04 | 0,28 |

*Seyreltme:* yalnızca en az 10 kaydı olan bitkilerden her birinden 10 kayıt çekilerek hesaplanan
beklenen arı türü sayısı. Bu yüzden "Ana" ve "En az 5 kayıt" satırlarında aynı bitkiler kullanılıyor.

**Yorum:**
- **Ham veride fark açık.** Gıda bitkilerinin medyan bağlantı sayısı diğerlerinin yaklaşık iki katı.
  Tek bir arı türüyle bağlantılı bitki oranı gıdada %25, diğerlerinde %29 (ana ağ).
- **Fark büyük ölçüde gözlem yoğunluğundan geliyor.** Gıda bitkilerinin kayıt sayısı da yaklaşık
  iki kat. Bağlantı sayısı kayıt sayısıyla neredeyse doğrusal artıyor (`figures/baglanti_ana.png`,
  sağ panel). Her bitkiden eşit sayıda kayıt alındığında (seyreltme) fark 0,2–0,7 arı türüne iniyor.
- **Eşit gözlem çabasında kalan fark küçük ve tutarsız.** Ana ağda anlamlı değil (p = 0,28). Geniş
  etkileşim tipleri dahil edildiğinde anlamlı.

**Kontrollü testler** (`h1_baglanti.csv`, gıda vs diğer, belirsizler hariç):

| Varyant | Permütasyon: düzeltilmiş fark (log bağlantı), p | NB oran oranı [%95 GA], p | NB + kaynak sayısı, p | Eşleştirilmiş çift: n, ort. fark, p |
|---|---|---|---|---|
| Ana | 0,050, p = 0,007 | 1,04 [0,97–1,11], p = 0,32 | 1,05, p = 0,24 | 379, +2,2, p = 0,001 |
| Bal arısı hariç | 0,086, p < 0,001 | 1,06 [0,99–1,14], p = 0,10 | 1,08, p = 0,07 | 337, +4,1, p < 0,001 |
| Geniş etkileşim | 0,098, p < 0,001 | 1,10 [1,04–1,17], p < 0,001 | 1,14, p < 0,001 | 418, +4,3, p < 0,001 |
| Geniş etkileşim, bal arısı hariç | 0,126, p < 0,001 | 1,13 [1,07–1,20], p < 0,001 | 1,17, p < 0,001 | 377, +4,7, p < 0,001 |
| En az 5 kayıt | 0,097, p < 0,001 | 1,05 [0,96–1,14], p = 0,28 | 1,06, p = 0,20 | 236, +3,6, p = 0,002 |
| Reji Chacko hariç | 0,072, p < 0,001 | 1,11 [1,03–1,19], p = 0,007 | 1,04, p = 0,35 | 352, +2,6, p < 0,001 |
| Kuzey Amerika (ek) | 0,026, p = 0,21 | 1,05 [0,96–1,15], p = 0,26 | 1,03, p = 0,56 | 216, +0,8, p = 0,41 |
| Avrupa (ek) | 0,056, p = 0,04 | 1,12 [1,03–1,22], p = 0,006 | 1,09, p = 0,06 | 116, +2,2, p = 0,12 |

- *Permütasyon:* gıda etiketleri aynı familya ve benzer kayıt sayısındaki bitkiler arasında
  karıştırıldı; ham fark (ana ağda 0,40) bu karıştırmada beklenen farktan arındırıldı. 0,05'lik log
  fark yaklaşık %5 daha fazla arı türü demek.
- *NB regresyon:* bağlantı ~ gıda + log(kayıt), familyaya göre kümelenmiş standart hata. Oran
  oranı 1,04 = aynı kayıt sayısında gıda bitkilerinin %4 daha fazla arı türü.
- *Eşleştirme:* her gıda bitkisi, aynı familyadan ve kayıt sayısı en fazla 2 kat farklı bir diğer
  bitkiyle eşleştirildi; fark ham arı türü sayısı.

- **Sonuç:** H1 ham veride açıkça destekleniyor (medyan 6'ya 3), ancak farkın büyük kısmı gözlem
  yoğunluğundan geliyor. Kayıt sayısı ve familya kontrol edildiğinde gıda bitkilerinde kalan
  fazlalık küçük: yaklaşık %4–13. Bu fazlalık permütasyon ve eşleştirme testlerinde çoğu varyantta
  anlamlı, NB regresyonda ise ana ağda anlamlı değil, geniş etkileşim tiplerinde anlamlı. Kuzey
  Amerika'da hiçbir kontrollü testte anlamlı değil. Yani H1 için en savunulabilir yargı: **gıda
  bitkileri biraz daha fazla arı türüyle bağlantılı olabilir, ama farkın çoğu daha sık
  gözlenmelerinden kaynaklanıyor.**

### H2: Gıda bitkileri arı kaybına karşı daha mı dayanıklı?

Üç kayıp senaryosu simüle edildi: rastgele (1000 tekrar), en fazla bağlantılı (genelci) arılar
önce ve en az bağlantılı (uzman) arılar önce (100'er tekrar).

**Dayanıklılık**, bir bitkinin tüm arı bağlantılarını kaybettiği anda çıkarılmış arı türlerinin
oranıdır (0–1; yüksek = daha dayanıklı). Ana ağ için ortalamalar:

| Senaryo | Gıda | Diğer | Belirsiz | Gıda – diğer Mann-Whitney p |
|---|---|---|---|---|
| Rastgele | 0,79 | 0,75 | 0,68 | 3·10⁻⁷ |
| Önce genelci arılar | 0,28 | 0,24 | 0,26 | 0,01 |
| Önce uzman arılar | 0,96 | 0,94 | 0,89 | 5·10⁻¹⁵ |

**Korunan bağlantı oranı** (ana ağ, gıda / diğer):

| Senaryo | %25 arı kaybı | %50 arı kaybı |
|---|---|---|
| Rastgele | %75 / %75 | %50 / %50 |
| Önce genelci arılar | %13 / %14 | %6 / %6 |
| Önce uzman arılar | %98 / %98 | %94 / %95 |

**Yorum:**
- **Gıda bitkileri bağlantısız kalmaya daha geç ulaşıyor.** Bu, sekiz varyantın hepsinde ve üç
  senaryonun hepsinde geçerli (`figures/simulasyon_*.png`, üst satır).
- **Bu avantaj büyük ölçüde bağlantı sayısının sonucu.** Rastgele kayıpta k arı ortağı olan bir
  bitkinin dayanıklılığı yaklaşık k/(k+1)'dir; korunan bağlantı oranı ise her bitki için 1 − (çıkarılan
  oran)'dır. Dolayısıyla rastgele senaryo esasen H1'in tekrarı.
- **"Önce genelciler" senaryosunda** gıda bitkileri ham ortalamada bağlantılarının biraz daha
  büyük kısmını erken kaybediyor (%25 kayıpta %13'e karşı %14). Ancak bağlantı ve kayıt sayısı
  kontrol edildiğinde bu fark tamamen kayboluyor (aşağıdaki tablo, korunan bağlantı katsayısı 0,000,
  p = 1,0). Yani gıda bitkilerinin genelci arılara özellikle daha bağımlı olduğu söylenemez.
- **Belirsiz grup** (çoğu az gözlenmiş, GRIN'de olmayan türler) rastgele ve uzman-önce senaryolarında
  en kırılgan grup. Genelci-önce senaryosunda ise bağlantılarını en iyi koruyan grup.

**Bağlantı ve kayıt sayısı kontrollü model** (`h2_kirilganlik.csv`, `ayni_baglanti_coef`):
ölçüt ~ gıda + log(bağlantı) + log(kayıt), familyaya göre kümelenmiş standart hata. Katsayı,
aynı sayıda arı ortağı ve kaydı olan bir gıda bitkisinin diğer bitkiden farkıdır (0–1 ölçeğinde).
"Önce genelciler" senaryosu:

| Varyant | Dayanıklılık: katsayı, p | Korunan bağlantı (eğri altı alan): katsayı, p |
|---|---|---|
| Ana | +0,025, p = 0,07 | 0,000, p = 1,0 |
| Bal arısı hariç | +0,040, p = 0,009 | +0,009, p = 0,28 |
| Geniş etkileşim | +0,021, p = 0,16 | −0,001, p = 0,90 |
| Geniş etkileşim, bal arısı hariç | +0,036, p = 0,03 | +0,008, p = 0,36 |
| En az 5 kayıt | +0,066, p = 0,002 | +0,015, p = 0,08 |
| Reji Chacko hariç | −0,004, p = 0,80 | −0,005, p = 0,56 |
| Kuzey Amerika (ek) | −0,019, p = 0,20 | −0,005, p = 0,42 |
| Avrupa (ek) | −0,032, p = 0,16 | −0,020, p = 0,04 |

Rastgele ve "önce uzmanlar" senaryolarında, bölgesel olmayan altı varyantta kontrollü katsayıların
hepsi ±0,015'in içinde ve "önce uzmanlar"da hiçbiri anlamlı değil. Bölgesel analizlerde de en büyük
katsayı 0,02 (Avrupa, "önce uzmanlar", korunan bağlantı, p = 0,04). Rastgele senaryoda dayanıklılık zaten neredeyse tamamen bağlantı
sayısıyla belirlendiği (≈ k/(k+1)) için bu senaryodaki kontrollü katsayı bilgi taşımıyor.

- **Sonuç:** H2 bağlantı sayısının ötesinde **desteklenmiyor.** Gıda bitkileri arı kaybında
  bağlantısız kalmaya daha geç ulaşıyor, ama bunun nedeni daha fazla arı ortağına sahip olmaları
  (ve daha sık gözlenmeleri). Aynı sayıda ortağı olan bitkiler karşılaştırıldığında yalnızca "önce
  genelciler" senaryosunda, bazı varyantlarda küçük bir dayanıklılık avantajı (+0,02–0,07) görülüyor.
  Bu avantaj en büyük literatür derlemesi çıkarıldığında ve bölgesel analizlerde kayboluyor ya da
  tersine dönüyor; bu yüzden sağlam bir bulgu sayılmamalı.

### Bal arısının (*Apis mellifera*) etkisi

- **Gıda bitkilerinde bal arısının payı daha yüksek.** Kayıtların ortalama %21'i bal arısına ait;
  diğer bitkilerde bu oran %15.
- **Yalnızca bal arısıyla bağlantılı bitki oranı** gıdada %10,3, diğerlerinde %7,0.
- **Bal arısı çıkarıldığında** gıda ile diğer bitkiler arasındaki fark *büyüyor*: Cliff's δ 0,14'ten
  0,18'e çıkıyor; genelci-önce senaryosunda dayanıklılık 0,31'e karşı 0,26. Yani gıda bitkilerinin
  avantajı bal arısından kaynaklanmıyor.

### Sınırlılıklar

- **Etkileşim tozlaşma demek değil.** Bir arının bitkiyi ziyaret etmesi onu tozlaştırdığını
  göstermez; kayıtlarda tozlaştırma etkinliği bilgisi yok.
- **Diğer tozlayıcılar veride yok.** Sinek, kelebek, kuş gibi tozlayıcılar ile rüzgârla tozlaşma
  hesaba katılmıyor. Arı bağlantısını kaybeden bir bitkinin üremesi durmayabilir.
- **Örnekleme yanlılığı en güçlü etken.** Gıda bitkileri (çoğunlukla ekili) daha sık gözlemleniyor;
  bu yüzden ham karşılaştırmalar tek başına yanıltıcı.
- **Simülasyonlar öngörü değil.** Gerçekte hangi türlerin kaybolacağını değil, bu ağ üzerinde farklı
  kayıp senaryolarının sonuçlarını gösterir.
- **Sınıflandırma GRIN'e bağlı.** GRIN'de bulunmayan yerel gıda bitkileri "belirsiz" grubuna
  düşmüş olabilir.

- **Çoklu test.** Çok sayıda karşılaştırma yapıldı; tek bir p < 0,05 sonucu şans eseri çıkmış
  olabilir. Yorumlar varyantlar arasında tutarlı örüntülere dayandırıldı.

### Yeniden üretme

Ham veri Zenodo'ya erişilemiyorsa `data-v1` GitHub sürümünden indirilebilir (`.gz` dosyaları,
`SHA256SUMS` ile). `data/processed/plant_food_class.csv` depoda olduğu için GRIN indirmesi
gerekmez. Ardından:

```bash
python -m beelianalyse.data      # md5 doğrulaması
python -m beelianalyse.load
python -m beelianalyse.pipeline  # 2 çekirdekte ~3 dakika
```
