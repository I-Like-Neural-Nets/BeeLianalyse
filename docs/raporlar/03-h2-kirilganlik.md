# H2: Gıda bitkileri arı kaybına karşı daha mı dayanıklı?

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

**Bağlantı ve kayıt sayısı kontrollü model** ([`h2_kirilganlik.csv`](../../results/tables/h2_kirilganlik.csv), `ayni_baglanti_coef`):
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

## Grafik

![Ana ağda üç arı kaybı senaryosu ve üç ölçüt](../../results/figures/simulasyon_ana.png)
