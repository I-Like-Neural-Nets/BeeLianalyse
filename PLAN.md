# PLAN

Yapılacak işler, önem sırasıyla. Biten iş buradan silinir ve [`DEVLOG.md`](DEVLOG.md)'ye yazılır.

## Öncelikli

- [ ] **Denetim tablolarını onayla.** `data/audit/gida_denetimi.csv` ve `gida_urun_turu.csv`
      taslaktır; bir proje üyesi `onay` sütununu doldurmalı.
- [ ] **Ana gıda tanımına karar ver.** Kullanım kaydı olmayan 2.800 bitki "diğer" grubunda mı kalsın,
      "belirsiz" mi sayılsın? Taşınırsa H1'in kontrollü farkı anlamlılığını yitiriyor
      ([rapor](docs/raporlar/06-gida-tanimi.md)).
- [ ] **Kesin kopyaları ana analizden çıkar.** 34.418 kayıt (%13). Önce UMMZ kaynağına bak, sonra 8
      varyantı yeniden çalıştır; tablolar, raporlar ve proje raporundaki sayılar değişir
      ([rapor](docs/raporlar/07-tekrarli-kayitlar.md)).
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
