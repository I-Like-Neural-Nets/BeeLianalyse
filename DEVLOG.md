# DEVLOG

Yapılan işler, en yenisi üstte. Yapılacaklar: [`PLAN.md`](PLAN.md).

## 25 Aralık 2026

### Lisans eklendi
- `LICENSE` dosyası eklendi (MIT, `pyproject.toml` ile aynı). Lisans kodu kapsar; veri CC BY 4.0 olarak kalır.

### README yeniden tasarlandı
- Rozetler, renkli sonuç tabloları, analiz akış şeması (Mermaid) ve GitHub not kutuları eklendi.
- H1 ve H2 raporlarının önemli kısımları ile ana ağın bağlantı ve simülasyon grafikleri README'ye
  girdi; diğer varyantların grafikleri açılır bölümde.

### Kopya kayıtlar ana analizden çıkarıldı
- Kesin kopyalar artık ağ kurulurken bütün varyantlardan çıkarılıyor; 8 varyant ve duyarlılık
  analizleri yeniden çalıştırıldı. Ana ağda 264.649 yerine 230.231 kayıt var, bağlantılar aynı.
- Varyantlar ayrı süreçlerde çalışıyor (`--workers`). Kopyalar bırakıldığında yeni kod eski sonuç
  tablolarını bayt bayt üretti.
- **Etkisi:** H1 oranı 1,11'den 1,09'a indi. Ana ağda seyreltme anlamlılığını yitirdi, eşleştirme sınırda
  kaldı; Avrupa'da kontrollü testlerin hiçbiri anlamlı değil. H2 yine desteklenmiyor.

### Tekrarlı kayıtlar incelendi
- Ana ağdaki kayıtların %13'ü (34.418) kesin kopya çıktı: yedi kaynak hem GitHub deposundan hem
  çatalından okunmuş, iNaturalist gözlemlerinin bir kısmı iki kez yazılmış, bazı araştırmalar iki
  derlemeye girmiş.
- `data/duplicates.py` ve `duplicate_sensitivity` eklendi. Duyarlılık analizlerinin ortak kodu
  `repeat_tests.py` dosyasına taşındı; gıda tanımı sonuçları bayt bayt aynı.
- **Etkisi:** H1 oranı 1,11'den 1,09'a iniyor, seyreltme anlamlılığını yitiriyor. H2 değişmiyor.

### Gıda sınıflandırması denetlendi
- 100 bitkilik rastgele örneklem ve bilinen yanlışlar `data/audit/` altına yazıldı; 401 gıda bitkisi
  "yetiştirilen ürün" ve "yabani ya da az kullanılan" diye ayrıldı. Tablolar onay bekliyor.
- `label_sensitivity` eklendi: ana ağdaki H1 ve H2 testlerini yedi gıda tanımıyla yineler.
- **Etkisi:** H2 hiçbir tanımda desteklenmiyor. H1'in kontrollü farkı, kullanım kaydı olmayan bitkiler
  çıkarılınca 1,11'den 1,07'ye iniyor (p = 0,095). Ana tanım değiştirilmedi.

### Modüler yapı ve belgeler
- Kod `data`, `network`, `analysis`, `reporting` ve `pipeline` alt paketlerine ayrıldı; testler aynı
  düzene geçti. Hesaplamalar değişmedi: 8 varyantın tam çalıştırması aynı tabloları
  ve grafikleri bayt bayt üretti.
- Komutlar değişti: `beelianalyse.data` → `beelianalyse.data.download`, `beelianalyse.load` →
  `beelianalyse.data.load`, `beelianalyse.foodplants` → `beelianalyse.data.foodplants`.
- `docs/` klasörü kuruldu. README'deki sonuçlar konu başına raporlara bölündü, `results/RAPOR.md`
  arşive taşındı.
- `PLAN.md` ve `DEVLOG.md` eklendi; `AGENTS.md` Türkçe proje özeti oldu.

### Ana ağ değişti
- Reji Chacko ve ark. 2024 (trophiCH) ana ağdan çıkarıldı. Eski ağdaki bağlantıların %53'ü yalnızca
  bu kaynaktan geliyordu ve kaynak, cins düzeyindeki kayıtlardan tür bağlantıları türetiyor.
- Eski ana ağ `reji_chacko_dahil` varyantı olarak kaldı.
- Kaynak denetimi eklendi: `kaynak_cins_dolulugu.csv`.
- **Etkisi:** H1'de kontrollü küçük fark kaldı (oran 1,11). H2'deki küçük avantaj kayboldu
  (+0,025 → −0,004).

### Depo incelemesi
- Ham verinin md5'i doğrulandı, 8 varyant yeniden çalıştırıldı, sonuçlar aynı çıktı.

## 21 Aralık 2026

- 8 varyantın hepsi tam ayarlarla çalıştırıldı (1000 tekrar, 2000 permütasyon). `reji_chacko_haric`,
  `kuzey_amerika` ve `avrupa` varyantları ile kontrollü test tabloları eklendi.
- README'ye permütasyon, regresyon ve eşleştirme sonuçları girdi. H2'nin bağlantı sayısının ötesinde
  desteklenmediği görüldü.
- Pipeline sonuçları her varyanttan sonra yazmaya başladı; önceden yarıda kalan çalıştırma kontrollü
  test tablolarını kaybediyordu.
- `numpy>=2.0` zorunlu oldu (`np.trapezoid` için).

## 19 Aralık 2026

- Depo kuruldu; kod, gıda sınıflandırması ve ilk sonuçlar eklendi.
- İndirilen veriler ve arşivler `.gitignore`'a alındı.
- README'ye ilk H1 ve H2 bulguları yazıldı. Bunlar yarıda kalan bir çalıştırmaya dayanıyordu.
- Ajan kuralları için `AGENTS.md` eklendi.
