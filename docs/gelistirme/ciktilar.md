# Çıktılar (`results/`)

| Dosya | İçerik |
|---|---|
| [`tables/veri_temizleme.csv`](../../results/tables/veri_temizleme.csv) | Her temizleme adımından sonra kalan kayıt sayısı (7.1) |
| [`tables/veri_ozeti.csv`](../../results/tables/veri_ozeti.csv) | Ana ağın büyüklüğü: kayıt, bağlantı, arı ve bitki sayıları (7.1) |
| [`tables/etkilesim_tipleri.csv`](../../results/tables/etkilesim_tipleri.csv) | Etkileşim tiplerine göre kayıt sayısı ve ana analizde olup olmadığı |
| [`tables/gecersiz_isimler.csv`](../../results/tables/gecersiz_isimler.csv) | Ad biçimine uymadığı için çıkarılan bitki adları |
| [`tables/kaynak_cins_dolulugu.csv`](../../results/tables/kaynak_cins_dolulugu.csv) | Kaynak başına, arıların bir cinsin bütün türlerine bağlanma oranı; cinsten türlere genişletilmiş kaynakları gösterir |
| `tables/bitkiler_<varyant>.csv` | Bitki başına tüm ölçütler: bağlantı ve kayıt sayısı, bal arısı payı, gıda sınıfı, seyreltilmiş bağlantı, her senaryoda dayanıklılık ve korunan bağlantı oranı |
| `figures/baglanti_<varyant>.png` | Sol: bağlantı sayısının birikimli dağılımı; sağ: kayıt sayısı – bağlantı sayısı ilişkisi (7.2) |
| `figures/simulasyon_<varyant>.png` | 3×3 panel: sütunlar kayıp senaryoları, satırlar ölçütler; bantlar %95 aralık (7.3–7.5) |
| [`tables/h1_baglanti.csv`](../../results/tables/h1_baglanti.csv) | H1: her varyant ve gıda tanımı için ham, seyreltilmiş, permütasyon, NB regresyon ve eşleştirilmiş çift sonuçları (7.2) |
| [`tables/h2_kirilganlik.csv`](../../results/tables/h2_kirilganlik.csv) | H2: her varyant, senaryo ve ölçüt için ham testler, permütasyon ve bağlantı + kayıt kontrollü model (`ayni_baglanti_coef`) (7.3–7.6) |
| [`tables/h2_egriler.csv`](../../results/tables/h2_egriler.csv) | Simülasyon eğrileri: her çıkarma oranında grup ortalaması ve %95 aralık |
| [`tables/duyarlilik_gida_h1.csv`](../../results/tables/duyarlilik_gida_h1.csv), [`duyarlilik_gida_h2.csv`](../../results/tables/duyarlilik_gida_h2.csv) | Ana ağda H1 ve H2 testleri, yedi farklı gıda tanımıyla. `python -m beelianalyse.pipeline.label_sensitivity` üretir; ana komuttan sonra ayrıca çalıştırılır |
| [`tables/duyarlilik_tekrar_kayit.csv`](../../results/tables/duyarlilik_tekrar_kayit.csv), [`duyarlilik_tekrar_h1.csv`](../../results/tables/duyarlilik_tekrar_h1.csv), [`duyarlilik_tekrar_h2.csv`](../../results/tables/duyarlilik_tekrar_h2.csv) | Kopya kayıtlar adım adım çıkarılınca kayıt sayıları ile H1 ve H2 testleri. `python -m beelianalyse.pipeline.duplicate_sensitivity` üretir |
