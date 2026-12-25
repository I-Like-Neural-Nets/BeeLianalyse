# İstatistiksel testler

Bir bitkinin gözlenen bağlantı sayısı, ne kadar gözlendiğine güçlü biçimde bağlıdır. Bu yüzden her
karşılaştırma hem ham hem kontrollü verilir (`analysis/stats.py`, `analysis/hypotheses.py`).

| Test | Ne yapar? |
|---|---|
| Mann-Whitney, KS, Cliff's δ | İki grubun ham dağılımını karşılaştırır |
| Seyreltme | Her bitkiden 10 kayıt çekerek bağlantı sayısını karşılaştırır |
| Tabakalı permütasyon | Gıda etiketlerini aynı familya ve benzer kayıt sayısı içinde karıştırır (2000 kez) |
| Negatif binom regresyon | Bağlantı ~ gıda + log(kayıt); ikinci modelde kaynak sayısı da eklenir |
| Eşleştirme | Her gıda bitkisini aynı familyadan, kayıt sayısı en fazla 2 kat farklı bir bitkiyle eşler |
| Kontrollü H2 modeli | Ölçüt ~ gıda + log(bağlantı) + log(kayıt) |

Regresyonlarda standart hatalar familyaya göre kümelenir.

## Çoklu test

Çok sayıda karşılaştırma yapıldığı ve p değerleri buna göre düzeltilmediği için tek bir p < 0,05
sonucuna değil, varyantlar arasında tutarlı örüntülere bakılır.
