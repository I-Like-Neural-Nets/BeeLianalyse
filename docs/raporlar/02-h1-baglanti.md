# H1: Gıda bitkileri daha çok arı türüyle bağlantılı mı?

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
  ([`figures/baglanti_ana.png`](../../results/figures/baglanti_ana.png), sağ panel). Her bitkiden eşit sayıda kayıt alındığında (seyreltme)
  fark 0,3–0,8 arı türüne iniyor.
- **Eşit gözlem çabasında küçük bir fark kalıyor.** Fark ana ağda da geniş etkileşimde de aynı yönde;
  Reji Chacko derlemesi eklendiğinde ise anlamlılığını yitiriyor (p = 0,28).

**Kontrollü testler** ([`h1_baglanti.csv`](../../results/tables/h1_baglanti.csv), gıda vs diğer, belirsizler hariç):

| Varyant | Permütasyon: düzeltilmiş fark (log bağlantı), p | NB oran oranı [%95 GA], p | NB + kaynak sayısı, p | Eşleştirilmiş çift: n, ort. fark, p |
|---|---|---|---|---|
| Ana | 0,072, p < 0,001 | 1,11 [1,03–1,19], p = 0,007 | 1,04, p = 0,35 | 352, +2,6, p < 0,001 |
| Bal arısı hariç | 0,091, p < 0,001 | 1,14 [1,06–1,23], p < 0,001 | 1,08, p = 0,04 | 310, +3,2, p < 0,001 |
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
  testte de anlamlı. Yine de üç çekince var: veri kaynağı sayısı da kontrol edilince ana ağda
  kayboluyor (1,04, p = 0,35), Kuzey Amerika'da hiçbir kontrollü testte görülmüyor ve GRIN'de
  kullanım kaydı olmayan bitkiler çıkarılınca anlamlılığını yitiriyor (1,07, p = 0,095;
  [denetim](06-gida-tanimi.md)). H1 için en
  savunulabilir yargı: **gıda bitkileri biraz daha fazla arı türüyle bağlantılı görünüyor, ama ham
  farkın çoğu daha sık ve daha çok kaynakta gözlenmelerinden kaynaklanıyor.**

## Grafik

![Ana ağda bağlantı sayısı dağılımı ve kayıt sayısıyla ilişkisi](../../results/figures/baglanti_ana.png)
