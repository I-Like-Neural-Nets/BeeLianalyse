# H1: Gıda bitkileri daha çok arı türüyle bağlantılı mı?

Karşılaştırma gıda ve diğer bitkiler arasında yapıldı; belirsizler dışarıda bırakıldı.

| Varyant | Bitki (gıda / diğer) | Medyan bağlantı | Medyan kayıt | Cliff's δ | Mann-Whitney p | Seyreltilmiş bağlantı (10 kayıt), ort. | p |
|---|---|---|---|---|---|---|---|
| Ana | 401 / 5.364 | 5 / 3 | 7 / 4 | 0,17 | 1·10⁻⁸ | 6,47 / 6,25 | 0,13 |
| Bal arısı hariç | 353 / 4.931 | 5 / 3 | 8 / 4 | 0,21 | 1·10⁻¹¹ | 6,85 / 6,44 | 0,008 |
| Geniş etkileşim | 449 / 6.747 | 5 / 3 | 8 / 5 | 0,13 | 6·10⁻⁶ | 6,69 / 6,05 | 2·10⁻⁶ |
| Geniş etkileşim, bal arısı hariç | 400 / 6.308 | 6 / 3 | 9 / 5 | 0,17 | 2·10⁻⁸ | 6,93 / 6,10 | 5·10⁻⁹ |
| En az 5 kayıt | 231 / 2.466 | 11 / 8 | 24 / 16 | 0,19 | 9·10⁻⁷ | 6,47 / 6,25 | 0,13 |
| Reji Chacko dahil | 427 / 5.894 | 6 / 3 | 10 / 5 | 0,14 | 6·10⁻⁷ | 7,34 / 7,20 | 0,66 |

*Seyreltme:* yalnızca en az 10 kaydı olan bitkilerden her birinden 10 kayıt çekilerek hesaplanan
beklenen arı türü sayısı. Bu yüzden "Ana" ve "En az 5 kayıt" satırlarında aynı bitkiler kullanılıyor.

**Yorum:**
- **Ham veride fark açık.** Gıda bitkilerinin medyan bağlantı sayısı 5, diğerlerinin 3.
  Tek bir arı türüyle bağlantılı bitki oranı gıdada %27, diğerlerinde %33 (ana ağ).
- **Fark büyük ölçüde gözlem yoğunluğundan geliyor.** Gıda bitkilerinin medyan kayıt sayısı
  yaklaşık iki kat (7'ye 4). Bağlantı sayısı kayıt sayısıyla birlikte güçlü biçimde artıyor
  ([`figures/baglanti_ana.png`](../../results/figures/baglanti_ana.png), sağ panel).
- **Eşit gözlem çabasında fark ana ağda anlamlı değil.** Her bitkiden 10 kayıt alındığında fark 0,2
  arı türüne iniyor (p = 0,13). Bal arısı çıkarıldığında ve geniş etkileşimde fark 0,4–0,8 arı
  türü ve anlamlı.

**Kontrollü testler** ([`h1_baglanti.csv`](../../results/tables/h1_baglanti.csv), gıda vs diğer, belirsizler hariç):

| Varyant | Permütasyon: düzeltilmiş fark (log bağlantı), p | NB oran oranı [%95 GA], p | NB + kaynak sayısı, p | Eşleştirilmiş çift: n, ort. fark, p |
|---|---|---|---|---|
| Ana | 0,065, p < 0,001 | 1,09 [1,01–1,18], p = 0,02 | 1,01, p = 0,77 | 352, +2,0, p = 0,050 |
| Bal arısı hariç | 0,084, p < 0,001 | 1,13 [1,04–1,22], p = 0,004 | 1,06, p = 0,17 | 310, +2,6, p = 0,02 |
| Geniş etkileşim | 0,109, p < 0,001 | 1,16 [1,08–1,23], p < 0,001 | 1,12, p < 0,001 | 398, +3,4, p < 0,001 |
| Geniş etkileşim, bal arısı hariç | 0,119, p < 0,001 | 1,20 [1,12–1,28], p < 0,001 | 1,17, p < 0,001 | 351, +4,1, p < 0,001 |
| En az 5 kayıt | 0,114, p < 0,001 | 1,13 [1,03–1,23], p = 0,007 | 1,03, p = 0,55 | 197, +3,4, p = 0,12 |
| Reji Chacko dahil | 0,050, p = 0,009 | 1,03 [0,96–1,11], p = 0,37 | 1,03, p = 0,45 | 380, +2,1, p = 0,051 |
| Kuzey Amerika (ek) | 0,029, p = 0,18 | 1,06 [0,96–1,19], p = 0,25 | 1,04, p = 0,49 | 215, +1,0, p = 0,46 |
| Avrupa (ek) | 0,034, p = 0,24 | 1,06 [0,97–1,16], p = 0,22 | 1,03, p = 0,52 | 118, +1,3, p = 0,56 |

- *Permütasyon:* gıda etiketleri aynı familya ve benzer kayıt sayısındaki bitkiler arasında
  karıştırıldı; ham fark (ana ağda 0,39) bu karıştırmada beklenen farktan arındırıldı. 0,065'lik log
  fark yaklaşık %7 daha fazla arı türü demek.
- *NB regresyon:* bağlantı ~ gıda + log(kayıt), familyaya göre kümelenmiş standart hata. Oran
  oranı 1,09 = aynı kayıt sayısında gıda bitkilerinin %9 daha fazla arı türü.
- *Eşleştirme:* her gıda bitkisi, aynı familyadan ve kayıt sayısı en fazla 2 kat farklı bir diğer
  bitkiyle eşleştirildi; fark ham arı türü sayısı.

- **Sonuç:** H1 ham veride destekleniyor (medyan 5'e 3), ancak farkın büyük kısmı gözlem
  yoğunluğundan geliyor: ana ağda log ölçeğindeki ham farkın (0,39) yalnızca yaklaşık altıda biri
  (0,065) kalıyor. Kalan fark permütasyonda ve regresyonda anlamlı (%9, p = 0,02), eşleştirmede
  sınırda (p = 0,050), seyreltmede anlamlı değil (p = 0,13). Çekinceler:
  - Veri kaynağı sayısı da kontrol edilince ana ağda fark kalmıyor (1,01, p = 0,77).
  - Kuzey Amerika ve Avrupa'da hiçbir kontrollü testte görülmüyor.
  - GRIN'de kullanım kaydı olmayan bitkiler çıkarılınca regresyondaki fark anlamlılığını yitiriyor
    (1,07, p = 0,12; [denetim](06-gida-tanimi.md)).

  H1 için en savunulabilir yargı: **gıda bitkileri biraz daha fazla arı türüyle bağlantılı görünüyor,
  ama ham farkın çoğu daha sık ve daha çok kaynakta gözlenmelerinden kaynaklanıyor.**

## Grafik

![Ana ağda bağlantı sayısı dağılımı ve kayıt sayısıyla ilişkisi](../../results/figures/baglanti_ana.png)
