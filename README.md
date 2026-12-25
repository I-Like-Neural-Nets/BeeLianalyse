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
python -m beelianalyse.pipeline    # tüm analiz -> results/  (hızlı deneme: --n-rand 10 --n-perm 20 --variants ana --out /tmp/deneme)
```

`--out` verilmezse çıktılar `results/` altındaki tabloların üzerine yazılır; denemelerde ayrı bir klasör verin.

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
| `tables/kaynak_cins_dolulugu.csv` | Kaynak başına, arıların bir cinsin bütün türlerine bağlanma oranı; cinsten türlere genişletilmiş kaynakları gösterir |
| `tables/bitkiler_<varyant>.csv` | Bitki başına tüm ölçütler: bağlantı ve kayıt sayısı, bal arısı payı, gıda sınıfı, seyreltilmiş bağlantı, her senaryoda dayanıklılık ve korunan bağlantı oranı |
| `figures/baglanti_<varyant>.png` | Sol: bağlantı sayısının birikimli dağılımı; sağ: kayıt sayısı – bağlantı sayısı ilişkisi (7.2) |
| `figures/simulasyon_<varyant>.png` | 3×3 panel: sütunlar kayıp senaryoları, satırlar ölçütler; bantlar %95 aralık (7.3–7.5) |
| `tables/h1_baglanti.csv` | H1: her varyant ve gıda tanımı için ham, seyreltilmiş, permütasyon, NB regresyon ve eşleştirilmiş çift sonuçları (7.2) |
| `tables/h2_kirilganlik.csv` | H2: her varyant, senaryo ve ölçüt için ham testler, permütasyon ve bağlantı + kayıt kontrollü model (`ayni_baglanti_coef`) (7.3–7.6) |
| `tables/h2_egriler.csv` | Simülasyon eğrileri: her çıkarma oranında grup ortalaması ve %95 aralık |

Varyantlar: `ana`, `apis_haric` (bal arısı çıkarılmış), `genis_etkilesim` (`interactswith` ve
`hashost` dahil), `genis_etkilesim_apis_haric`, `en_az_5_kayit` (en az 5 kaydı olan bitkiler),
`reji_chacko_dahil` (aşağıda açıklanan derleme eklenmiş), `kuzey_amerika` ve `avrupa`
(bölgesel, `ek_analiz=True`, 6.9). `reji_chacko_dahil` dışındaki hiçbir varyant bu derlemeyi
içermez.

## Sonuçlar

> **Durum notu.** `results/` 25 Aralık 2026'da tam bir çalıştırmayla üretildi: 8 varyantın hepsi,
> 1000 rastgele tekrar, 2000 permütasyon (`run_meta.json`). Bu çalıştırmada **ana ağ değişti:**
> Reji Chacko ve ark. 2024 derlemesi ana analizden çıkarıldı. Önceki ana ağ `reji_chacko_dahil`
> varyantı olarak duruyor. `results/RAPOR.md` daha eski bir çalıştırmaya ait; güncel sayılar bu
> README'de ve `results/tables/` altında.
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
| Reji Chacko ve ark. 2024 çıkarıldıktan sonra | 264.649 |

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
  cinsin bütün türlerine bağlı. iNaturalist'te bu oran %0,1 (`tables/kaynak_cins_dolulugu.csv`).
- **Örnek:** *Osmia mustelina* bu kaynakta 957 bitkiye, diğer kaynaklarda toplam 3 bitkiye bağlı.

GloBI kayıtlarında türetilmiş ve belgeli bağlantılar ayırt edilemediği için kaynak bütünüyle
çıkarıldı; bu, gerçekten gözlenmiş bir kısım bağlantının da kaybı demek.

### H1: Gıda bitkileri daha çok arı türüyle bağlantılı mı?

Karşılaştırma gıda ve diğer bitkiler arasında yapıldı; belirsizler dışarıda bırakıldı.

| Varyant | Bitki (gıda / diğer) | Medyan bağlantı | Medyan kayıt | Cliff's δ | Mann-Whitney p | Seyreltilmiş bağlantı (10 kayıt), ort. | p |
|---|---|---|---|---|---|---|---|
| Ana | 401 / 5.364 | 5 / 3 | 8 / 4 | 0,17 | 1·10⁻⁸ | 6,35 / 6,04 | 0,03 |
| Bal arısı hariç | 353 / 4.931 | 5 / 3 | 8 / 4 | 0,21 | 1·10⁻¹¹ | 6,71 / 6,20 | <0,001 |
| Geniş etkileşim | 449 / 6.747 | 5 / 3 | 8 / 6 | 0,13 | 6·10⁻⁶ | 6,50 / 5,86 | 2·10⁻⁶ |
| Geniş etkileşim, bal arısı hariç | 400 / 6.308 | 6 / 3 | 10 / 6 | 0,17 | 2·10⁻⁸ | 6,69 / 5,92 | 2·10⁻⁸ |
| En az 5 kayıt | 238 / 2.587 | 10 / 7 | 26 / 18 | 0,20 | 3·10⁻⁷ | 6,35 / 6,04 | 0,03 |
| Reji Chacko dahil | 427 / 5.894 | 6 / 3 | 11 / 6 | 0,14 | 6·10⁻⁷ | 7,27 / 7,04 | 0,28 |

*Seyreltme:* yalnızca en az 10 kaydı olan bitkilerden her birinden 10 kayıt çekilerek hesaplanan
beklenen arı türü sayısı. Bu yüzden "Ana" ve "En az 5 kayıt" satırlarında aynı bitkiler kullanılıyor.

**Yorum:**
- **Ham veride fark açık.** Gıda bitkilerinin medyan bağlantı sayısı 5, diğerlerinin 3.
  Tek bir arı türüyle bağlantılı bitki oranı gıdada %27, diğerlerinde %33 (ana ağ).
- **Fark büyük ölçüde gözlem yoğunluğundan geliyor.** Gıda bitkilerinin medyan kayıt sayısı iki
  kat (8'e 4). Bağlantı sayısı kayıt sayısıyla birlikte güçlü biçimde artıyor
  (`figures/baglanti_ana.png`, sağ panel). Her bitkiden eşit sayıda kayıt alındığında (seyreltme)
  fark 0,3–0,8 arı türüne iniyor.
- **Eşit gözlem çabasında küçük bir fark kalıyor.** Fark ana ağda da geniş etkileşimde de aynı yönde;
  Reji Chacko derlemesi eklendiğinde ise anlamlılığını yitiriyor (p = 0,28).

**Kontrollü testler** (`h1_baglanti.csv`, gıda vs diğer, belirsizler hariç):

| Varyant | Permütasyon: düzeltilmiş fark (log bağlantı), p | NB oran oranı [%95 GA], p | NB + kaynak sayısı, p | Eşleştirilmiş çift: n, ort. fark, p |
|---|---|---|---|---|
| Ana | 0,072, p < 0,001 | 1,11 [1,03–1,19], p = 0,007 | 1,04, p = 0,35 | 352, +2,6, p < 0,001 |
| Bal arısı hariç | 0,092, p < 0,001 | 1,14 [1,06–1,23], p < 0,001 | 1,08, p = 0,04 | 310, +3,2, p < 0,001 |
| Geniş etkileşim | 0,103, p < 0,001 | 1,15 [1,08–1,23], p < 0,001 | 1,11, p = 0,001 | 396, +3,1, p < 0,001 |
| Geniş etkileşim, bal arısı hariç | 0,120, p < 0,001 | 1,20 [1,12–1,28], p < 0,001 | 1,16, p < 0,001 | 351, +4,2, p < 0,001 |
| En az 5 kayıt | 0,125, p < 0,001 | 1,14 [1,05–1,23], p = 0,002 | 1,05, p = 0,23 | 204, +4,5, p < 0,001 |
| Reji Chacko dahil | 0,050, p = 0,007 | 1,04 [0,97–1,11], p = 0,32 | 1,05, p = 0,24 | 379, +2,2, p = 0,001 |
| Kuzey Amerika (ek) | 0,026, p = 0,21 | 1,05 [0,96–1,15], p = 0,26 | 1,03, p = 0,56 | 216, +0,8, p = 0,41 |
| Avrupa (ek) | 0,056, p = 0,04 | 1,12 [1,03–1,22], p = 0,006 | 1,09, p = 0,06 | 116, +2,2, p = 0,12 |

- *Permütasyon:* gıda etiketleri aynı familya ve benzer kayıt sayısındaki bitkiler arasında
  karıştırıldı; ham fark (ana ağda 0,39) bu karıştırmada beklenen farktan arındırıldı. 0,07'lik log
  fark yaklaşık %7 daha fazla arı türü demek.
- *NB regresyon:* bağlantı ~ gıda + log(kayıt), familyaya göre kümelenmiş standart hata. Oran
  oranı 1,11 = aynı kayıt sayısında gıda bitkilerinin %11 daha fazla arı türü.
- *Eşleştirme:* her gıda bitkisi, aynı familyadan ve kayıt sayısı en fazla 2 kat farklı bir diğer
  bitkiyle eşleştirildi; fark ham arı türü sayısı.

- **Sonuç:** H1 ham veride destekleniyor (medyan 5'e 3), ancak farkın büyük kısmı gözlem
  yoğunluğundan geliyor: ana ağda log ölçeğindeki ham farkın (0,39) yalnızca yaklaşık beşte biri
  (0,07) kalıyor. Kayıt sayısı ve familya kontrol edildiğinde bölgesel olmayan varyantlarda, Reji
  Chacko'suz ağlarda, gıda bitkilerinin yaklaşık %7–20 daha fazla arı türü var. Bu fazlalık üç
  testte de anlamlı. Yine de iki çekince var: veri kaynağı sayısı da kontrol edilince ana ağda
  kayboluyor (1,04, p = 0,35) ve Kuzey Amerika'da hiçbir kontrollü testte görülmüyor. H1 için en
  savunulabilir yargı: **gıda bitkileri biraz daha fazla arı türüyle bağlantılı görünüyor, ama ham
  farkın çoğu daha sık ve daha çok kaynakta gözlenmelerinden kaynaklanıyor.**

### H2: Gıda bitkileri arı kaybına karşı daha mı dayanıklı?

Üç kayıp senaryosu simüle edildi: rastgele (1000 tekrar), en fazla bağlantılı (genelci) arılar
önce ve en az bağlantılı (uzman) arılar önce (100'er tekrar).

**Dayanıklılık**, bir bitkinin tüm arı bağlantılarını kaybettiği anda çıkarılmış arı türlerinin
oranıdır (0–1; yüksek = daha dayanıklı). Ana ağ için ortalamalar:

| Senaryo | Gıda | Diğer | Belirsiz | Gıda – diğer Mann-Whitney p |
|---|---|---|---|---|
| Rastgele | 0,76 | 0,72 | 0,65 | 2·10⁻⁹ |
| Önce genelci arılar | 0,28 | 0,23 | 0,26 | 0,047 |
| Önce uzman arılar | 0,97 | 0,95 | 0,89 | 8·10⁻¹⁵ |

**Korunan bağlantı oranı** (ana ağ, gıda / diğer):

| Senaryo | %25 arı kaybı | %50 arı kaybı |
|---|---|---|
| Rastgele | %76 / %76 | %50 / %50 |
| Önce genelci arılar | %13 / %15 | %6 / %6 |
| Önce uzman arılar | %97 / %98 | %94 / %94 |

**Yorum:**
- **Gıda bitkileri ortalamada bağlantısız kalmaya daha geç ulaşıyor.** Ortalamalar sekiz varyantın ve üç
  senaryonun hepsinde bu yönde (`figures/simulasyon_*.png`, üst satır); yalnızca Avrupa'da "önce
  genelciler" senaryosundaki fark yok denecek kadar küçük (0,229'a 0,225, p = 0,73).
- **Bu avantaj büyük ölçüde bağlantı sayısının sonucu.** Rastgele kayıpta k arı ortağı olan bir
  bitkinin dayanıklılığı yaklaşık k/(k+1)'dir; korunan bağlantı oranı ise her bitki için 1 − (çıkarılan
  oran)'dır. Dolayısıyla rastgele senaryo esasen H1'in tekrarı.
- **"Önce genelciler" senaryosunda** gıda bitkileri ham ortalamada bağlantılarının biraz daha
  büyük kısmını erken kaybediyor (%25 kayıpta %13'e karşı %15). Ancak bağlantı ve kayıt sayısı
  kontrol edildiğinde fark anlamsız (aşağıdaki tablo, korunan bağlantı katsayısı −0,005,
  p = 0,56). Yani gıda bitkilerinin genelci arılara özellikle daha bağımlı olduğu söylenemez.
- **Belirsiz grup** (çoğu az gözlenmiş, GRIN'de olmayan türler) rastgele ve uzman-önce senaryolarında
  en kırılgan grup. Genelci-önce senaryosunda ise bağlantılarını en iyi koruyan grup.

**Bağlantı ve kayıt sayısı kontrollü model** (`h2_kirilganlik.csv`, `ayni_baglanti_coef`):
ölçüt ~ gıda + log(bağlantı) + log(kayıt), familyaya göre kümelenmiş standart hata. Katsayı,
aynı sayıda arı ortağı ve kaydı olan bir gıda bitkisinin diğer bitkiden farkıdır (0–1 ölçeğinde).
"Önce genelciler" senaryosu:

| Varyant | Dayanıklılık: katsayı, p | Korunan bağlantı (eğri altı alan): katsayı, p |
|---|---|---|
| Ana | −0,004, p = 0,80 | −0,005, p = 0,56 |
| Bal arısı hariç | +0,005, p = 0,78 | +0,003, p = 0,80 |
| Geniş etkileşim | +0,002, p = 0,92 | −0,004, p = 0,64 |
| Geniş etkileşim, bal arısı hariç | +0,014, p = 0,50 | +0,005, p = 0,63 |
| En az 5 kayıt | +0,011, p = 0,69 | +0,002, p = 0,85 |
| Reji Chacko dahil | +0,025, p = 0,07 | 0,000, p = 1,0 |
| Kuzey Amerika (ek) | −0,019, p = 0,20 | −0,005, p = 0,42 |
| Avrupa (ek) | −0,032, p = 0,16 | −0,020, p = 0,04 |

Rastgele ve "önce uzmanlar" senaryolarında, bölgesel olmayan altı varyantta kontrollü katsayıların
hepsi ±0,015'in içinde ve "önce uzmanlar"da hiçbiri anlamlı değil. Rastgele senaryoda dayanıklılık
zaten neredeyse tamamen bağlantı sayısıyla belirlendiği (≈ k/(k+1)) için bu senaryodaki kontrollü
katsayı bilgi taşımıyor. "Önce uzmanlar"daki korunan bağlantı alanı da "önce genelciler"dekinin
tümleyeni (iki sıralama birbirinin tersi, toplamları ≈ 1); bu yüzden ayrı bir kanıt sayılmamalı.

- **Sonuç:** H2 bağlantı sayısının ötesinde **desteklenmiyor.** Gıda bitkileri arı kaybında
  bağlantısız kalmaya daha geç ulaşıyor, ama bunun nedeni daha fazla arı ortağına sahip olmaları
  (ve daha sık gözlenmeleri). Aynı sayıda ortağı olan bitkiler karşılaştırıldığında "önce
  genelciler" senaryosunda Reji Chacko'suz varyantların hiçbirinde anlamlı bir dayanıklılık farkı
  yok. Önceki ana ağda görülen küçük avantaj (+0,025) bu derlemeden kaynaklanıyordu: derleme dahilken
  en genelci 60 arının 47'sinin bağlantılarının çoğu yalnızca ondan geliyordu.

### Bal arısının (*Apis mellifera*) etkisi

- **Gıda bitkilerinde bal arısının payı daha yüksek.** Kayıtların ortalama %25'i bal arısına ait;
  diğer bitkilerde bu oran %17.
- **Yalnızca bal arısıyla bağlantılı bitki oranı** gıdada %12,0, diğerlerinde %8,1.
- **Bal arısı çıkarıldığında** gıda ile diğer bitkiler arasındaki fark *büyüyor*: Cliff's δ 0,17'den
  0,21'e çıkıyor; genelci-önce senaryosunda dayanıklılık 0,31'e karşı 0,25. Yani gıda bitkilerinin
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
- **Başka genişletilmiş kaynaklar olabilir.** Redhead ve ark. 2018 de benzer bir örüntü gösteriyor
  (cinslerin %72'sinde bütün türlere bağlı), ama ana ağdaki bağlantıların yalnızca %4'ü (2.114)
  sadece ondan geliyor. Ayrı bir denetimde (300 tekrar, 1000 permütasyon) bu kaynak da
  çıkarıldığında H1 ve H2 yargıları değişmedi (NB oran oranı 1,13; H2 katsayısı −0,007).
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
