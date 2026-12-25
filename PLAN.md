# PLAN

Yapılacak işler, önem sırasıyla. Biten iş buradan silinir ve [`DEVLOG.md`](DEVLOG.md)'ye yazılır.

## Öncelikli

- [ ] **Gıda sınıflandırmasını elle denetle.** Gıda listesinden rastgele 50–100 bitki ve sınır
      vakalar. Bilinen örnekler: böğürtlen (*Rubus fruticosus*) "diğer", peygamber çiçeği
      (*Centaurea cyanus*) "gıda" sayılıyor.
- [ ] **GRIN'de kullanım kaydı olmayan bitkileri değerlendir.** Ana ağda "diğer" grubundaki
      5.364 bitkinin 2.800'ünün hiçbir kullanım kaydı yok; "belirsiz" sayılmaları sonucu değiştiriyor mu?
- [ ] **Tekrarlı satırları incele.** Ana etkileşim tiplerinde, `id` dışında birebir aynı yaklaşık
      30 bin satır var. Kayıt sayısını şişiriyorlarsa çıkar ve etkisini raporla.
- [ ] **Redhead ve ark. 2018 kaynağına karar ver.** Bağlantıları cinsten türlere genişletilmiş
      görünüyor. Yöntemini oku; gerekirse ana ağdan çıkar.

## Analiz

- [ ] Tozlayıcıya bağımlı gıda bitkilerini ayrı incele (Klein ve ark. 2007 bağımlılık sınıfları).
- [ ] Familya yerine filogenetik ağaçla akrabalık kontrolü yap (ör. V.PhyloMaker).
- [ ] Bölgesel farkları incele: Kuzey Amerika'da H1 farkı neden görünmüyor?
- [ ] Çoklu test düzeltmesi ekle ya da ana testi önceden tek bir test olarak belirle.

## Kod

- [ ] `--variants` ya da düşük tekrar sayısı `--out` olmadan verildiğinde `results/` üzerine
      yazılmasını engelle.
- [ ] Okuma (`data/load.py`), sınıflandırma (`classify`) ve eşleştirme (`matched_pairs`) için test yaz.
- [ ] `run_meta.json`'a paket sürümlerini, veri md5'ini ve rastgelelik tohumunu ekle.
- [ ] GRIN sürümünü sabitle ya da indirilen dosyanın tarihini ve özetini kaydet.
- [ ] `beelianalyse` komutu yalnızca sürüm yazdırıyor; pipeline'ı çalıştırsın ya da kaldırılsın.

## Depo

- [ ] `LICENSE` dosyası ekle (`pyproject.toml` MIT diyor).
- [ ] GitHub Actions ile `pytest` ve `ruff` çalıştır.
