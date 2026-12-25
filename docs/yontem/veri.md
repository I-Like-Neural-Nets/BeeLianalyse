# Veri ve temizleme

Kaynak ve dosya ayrıntıları: [`data/README.md`](../../data/README.md).

## Adımlar

1. **İndirme:** Dosyalar Zenodo'dan indirilir ve md5 ile doğrulanır (`data/download.py`).
2. **Okuma:** Gerekli sütunlar okunur, metin boşlukları temizlenir, bozuk UTF-8 baytları hoş
   görülür (`data/load.py`).
3. **Koordinat denetimi:** Eksik, aralık dışı ve (0, 0) koordinatlar geçersiz sayılır. Bu denetim
   koordinatın gerçekten doğru yerde olduğunu kanıtlamaz.
4. **Bölge ataması:** Geçerli koordinatlar kaba enlem-boylam kutularıyla kıtalara atanır.
5. **Ağa giriş süzgeci:** Yalnızca "Cins tür" biçimindeki adlar, tür düzeyinde tanımlı bitkiler ve
   seçilen etkileşim tipleri kalır (`network/build.py`).

## Etkileşim tipleri

- **Ana analiz:** `visitsflowersof`, `pollinates`, `visits`
- **Geniş etkileşim:** bunlara ek olarak `interactswith` ve `hashost`

## Tekrarlı kayıtlar

Aynı arı–bitki çiftinin kayıtları tek bağlantı sayılır. Ham kayıt sayısı, gözlem yoğunluğunun
ölçüsü olarak ayrıca tutulur. Bu sayının yaklaşık %13'ü gerçek kopyalardan geliyor; ana analiz henüz
onları çıkarmıyor ([tekrarlı kayıtlar](../raporlar/07-tekrarli-kayitlar.md)).
