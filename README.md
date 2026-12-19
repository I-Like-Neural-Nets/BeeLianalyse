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
| `tables/h1_baglanti.csv`, `h2_kirilganlik.csv`, `h2_egriler.csv` | Kontrollü testler ve eğri değerleri (7.2–7.6). **Şu an depoda yok**, aşağıdaki nota bakın. |

Varyantlar: `ana`, `apis_haric` (bal arısı çıkarılmış), `genis_etkilesim` (`interactswith` ve
`hashost` dahil), `genis_etkilesim_apis_haric`, `en_az_5_kayit` (en az 5 kaydı olan bitkiler),
`reji_chacko_haric` (en büyük literatür derlemesi çıkarılmış), `kuzey_amerika` ve `avrupa`
(bölgesel, `ek_analiz=True`, 6.9).

## Sonuçlar

> **Durum notu.** `results/` içindeki tablolar ve grafikler, 18 Aralık 2026'da yarıda kalmış bir
> çalıştırmadan geliyor. 8 varyanttan yalnızca 5'i tamamlandı: `ana`, `apis_haric`,
> `genis_etkilesim`, `genis_etkilesim_apis_haric`, `en_az_5_kayit`. Çalıştırma sonunda yazılan
> kontrollü test tabloları (`h1_baglanti.csv`, `h2_kirilganlik.csv`, `h2_egriler.csv`) bu yüzden
> üretilmedi. Aşağıdaki sayılar doğrudan `tables/bitkiler_<varyant>.csv` ve `veri_*.csv`
> dosyalarından hesaplandı (Mann-Whitney testleri dahil). `results/RAPOR.md` ve `run_meta.json`
> daha önceki bir çalıştırmaya ait; sayıları bu tablolarla örtüşmüyor. Tam ve tutarlı sonuçlar için
> `python -m beelianalyse.pipeline` tüm varyantlarla yeniden çalıştırılmalı.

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
- **Sonuç:** H1 ham veride destekleniyor, ancak farkın çoğu örnekleme yoğunluğuyla açıklanıyor.
  Familya ve kayıt kontrollü NB regresyon ve permütasyon testleri `h1_baglanti.csv` üretildiğinde
  bu yargıyı kesinleştirecek.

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
- **Gıda bitkileri bağlantısız kalmaya daha geç ulaşıyor.** Bu, beş varyantın hepsinde ve üç
  senaryonun hepsinde geçerli (`figures/simulasyon_*.png`, üst satır).
- **Bu avantaj büyük ölçüde bağlantı sayısının sonucu.** Rastgele kayıpta k arı ortağı olan bir
  bitkinin dayanıklılığı yaklaşık k/(k+1)'dir; korunan bağlantı oranı ise her bitki için 1 − (çıkarılan
  oran)'dır. Dolayısıyla rastgele senaryo esasen H1'in tekrarı.
- **Asıl bilgi veren senaryo "önce genelciler".** Gıda bitkileri bu senaryoda bağlantılarının
  *biraz daha büyük kısmını* erken kaybediyor (%25 kayıpta %13'e karşı %14), yani genelci arılara
  daha fazla dayanıyorlar. Buna karşın daha çok ortakları olduğu için tamamen bağlantısız kalmaları
  daha geç oluyor.
- **Belirsiz grup** (çoğu az gözlenmiş, GRIN'de olmayan türler) rastgele ve uzman-önce senaryolarında
  en kırılgan grup. Genelci-önce senaryosunda ise bağlantılarını en iyi koruyan grup.
- **Sonuç:** Gıda bitkilerinin dayanıklılık avantajı, bağlantı sayısından beklenenin ötesine geçiyor
  mu sorusu açık kalıyor. Bunu bağlantı ve kayıt sayısı kontrollü model (`h2_kirilganlik.csv`,
  `ayni_baglanti_coef`) yanıtlayacak; bu tablo henüz üretilmedi.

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

### Sonraki adım

Pipeline'ı tüm varyantlarla yeniden çalıştırmak:

```bash
python -m beelianalyse.pipeline
```

Bu, eksik üç varyantı (`reji_chacko_haric`, `kuzey_amerika`, `avrupa`) ve kontrollü test
tablolarını üretir. Ardından `results/RAPOR.md` yeni tablolara göre güncellenmeli.
