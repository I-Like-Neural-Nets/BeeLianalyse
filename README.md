<div align="center">

# 🐝 BeeLianalyse

### Gıda bitkileri arı–bitki ağında ayrıcalıklı mı?

*Dünya genelindeki arı–bitki etkileşim kayıtlarında, insan gıdası olarak kullanılan bitkilerin
daha çok arı türüyle bağlantılı ve arı kaybına daha dayanıklı olup olmadığını sınayan analiz.*

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
[![Lisans](https://img.shields.io/badge/Lisans-MIT-yellow?style=for-the-badge)](LICENSE)
![Veri](https://img.shields.io/badge/Veri-CC_BY_4.0-lightgrey?style=for-the-badge)

![H1](https://img.shields.io/badge/H1_bağlantı-zayıf_destek-F2A900?style=flat-square)
![H2](https://img.shields.io/badge/H2_dayanıklılık-desteklenmiyor-C0392B?style=flat-square)
![Kayıt](https://img.shields.io/badge/ana_ağ-230.231_kayıt-2E86C1?style=flat-square)
![Ağ](https://img.shields.io/badge/ağ-3.538_arı_×_7.757_bitki-D95F02?style=flat-square)

[📊 Sonuçlar](#sonuclar) ·
[🌼 H1](#h1) ·
[🛡️ H2](#h2) ·
[🚀 Kurulum](#kurulum) ·
[📚 Belgeler](docs/README.md)

</div>

---

<a id="sonuclar"></a>

## 📊 Sonuçlar bir bakışta

| | Hipotez | Sonuç | Kısaca |
|:-:|---|:-:|---|
| 🌼 | **H1:** Gıda bitkileri daha çok arı türüyle bağlantılı | 🟡 **Zayıf destek** | Ham veride medyan **5'e 3**. Ama farkın büyük kısmı gıda bitkilerinin daha sık gözlenmesinden geliyor; aynı kayıt sayısında yalnızca **~%9** fazlalık kalıyor. |
| 🛡️ | **H2:** Gıda bitkileri arı kaybına daha dayanıklı | 🔴 **Desteklenmiyor** | Aynı sayıda arı ortağı olan bitkiler karşılaştırıldığında **anlamlı fark yok** (katsayı −0,003, p = 0,85). |

> [!IMPORTANT]
> **Ana bulgu:** Gıda bitkileri arı ağında ilk bakışta "daha bağlantılı" ve "daha dayanıklı"
> görünüyor. Ancak bu avantajın neredeyse tamamı **örnekleme yanlılığından** kaynaklanıyor:
> ekili bitkiler daha sık ve daha çok kaynakta gözlemleniyor, gözlem arttıkça da daha çok arı türü
> kaydediliyor.

### 🔢 Ana ağ

<table>
<tr>
<td align="center">📄<br><b>230.231</b><br><sub>kayıt</sub></td>
<td align="center">🔗<br><b>51.937</b><br><sub>arı–bitki bağlantısı</sub></td>
<td align="center">🐝<br><b>3.538</b><br><sub>arı türü</sub></td>
<td align="center">🌿<br><b>7.757</b><br><sub>bitki türü</sub></td>
</tr>
<tr>
<td align="center">🍎<br><b>401</b><br><sub>gıda bitkisi</sub></td>
<td align="center">🌾<br><b>5.364</b><br><sub>diğer bitki</sub></td>
<td align="center">❔<br><b>1.992</b><br><sub>belirsiz bitki</sub></td>
<td align="center">🧪<br><b>8</b><br><sub>analiz varyantı</sub></td>
</tr>
</table>

<details>
<summary><b>🧹 Veri temizleme adımları</b> (981.982 → 230.231 kayıt)</summary>

| Adım | Kalan kayıt |
|---|--:|
| Ham veri | 981.982 |
| Geçerli ad biçimi | 981.968 |
| Bitki tür düzeyinde tanımlı | 649.649 |
| Ana etkileşim tipleri (`visitsflowersof`, `pollinates`, `visits`) | 373.958 |
| Reji Chacko ve ark. 2024 derlemesi çıkarıldıktan sonra | 264.649 |
| Kesin kopya kayıtlar çıkarıldıktan sonra | **230.231** |

Ayrıntılar: [Veri ve ana ağ raporu](docs/raporlar/01-veri-ve-ana-ag.md)

</details>

---

## 🔬 Analiz akışı

```mermaid
flowchart LR
    A[("🐝 GloBI<br/>981.982 kayıt")]:::veri --> B["🧹 Temizleme<br/>tür düzeyi, etkileşim tipi,<br/>kaynak ve kopya filtresi"]:::adim
    G[("🌾 USDA GRIN<br/>gıda kullanımları")]:::veri --> C["🏷️ Sınıflandırma<br/>gıda / diğer / belirsiz"]:::adim
    B --> D["🕸️ İki parçalı ağ<br/>arı × bitki"]:::adim
    C --> D
    D --> H1["🌼 H1<br/>bağlantı sayısı"]:::hip
    D --> S["💥 Arı kaybı<br/>simülasyonu"]:::adim
    S --> H2["🛡️ H2<br/>dayanıklılık"]:::hip

    classDef veri fill:#FFF3C4,stroke:#F2A900,color:#000
    classDef adim fill:#E8F1FB,stroke:#2E86C1,color:#000
    classDef hip fill:#FCE4D6,stroke:#D95F02,color:#000
```

---

<a id="h1"></a>

## 🌼 H1: Gıda bitkileri daha çok arı türüyle bağlantılı mı?

![Ana ağda bağlantı sayısı dağılımı ve kayıt sayısıyla ilişkisi](results/figures/baglanti_ana.png)

<sub>**Sol:** Turuncu gıda eğrisi sağda, yani gıda bitkilerinin bağlantı sayısı daha yüksek.
**Sağ:** Bağlantı sayısı, kayıt sayısıyla (gözlem yoğunluğu) birlikte güçlü biçimde artıyor;
farkın asıl kaynağı bu.</sub>

| Ölçüt (ana ağ) | 🍎 Gıda | 🌾 Diğer | Sonuç |
|---|:-:|:-:|---|
| Medyan bağlantı (arı türü) | **5** | 3 | ✅ Ham fark açık (Mann-Whitney p = 1·10⁻⁸) |
| Medyan kayıt sayısı | **7** | 4 | ⚠️ Gıda bitkileri ~2 kat daha sık gözlenmiş |
| Tek arı türüyle bağlantılı bitki | %27 | %33 | |
| Seyreltilmiş bağlantı (her bitkiden 10 kayıt) | 6,47 | 6,25 | ❌ Anlamlı değil (p = 0,13) |

**Kontrollü testler** (aynı familya ve benzer kayıt sayısı):

| Test | Sonuç | |
|---|---|:-:|
| Permütasyon | Ham farkın (0,39 log) yalnızca **altıda biri** kalıyor: 0,065 | 🟢 p < 0,001 |
| NB regresyon | Aynı kayıt sayısında **%9** daha fazla arı türü: 1,09 [1,01–1,18] | 🟢 p = 0,02 |
| NB + veri kaynağı sayısı | Fark kayboluyor: 1,01 | 🔴 p = 0,77 |
| Eşleştirilmiş çiftler | +2,0 arı türü | 🟡 p = 0,050 |
| Kuzey Amerika ve Avrupa | Hiçbir kontrollü testte fark yok | 🔴 |

> [!NOTE]
> **Yargı:** Gıda bitkileri biraz daha fazla arı türüyle bağlantılı görünüyor, ama ham farkın
> çoğu daha sık ve daha çok kaynakta gözlenmelerinden geliyor. Sonuç gıda tanımına da duyarlı:
> GRIN'de kullanım kaydı olmayan bitkiler çıkarılınca regresyondaki fark anlamsızlaşıyor
> (1,07, p = 0,12).
> 📄 [Tam rapor](docs/raporlar/02-h1-baglanti.md)

---

<a id="h2"></a>

## 🛡️ H2: Gıda bitkileri arı kaybına daha mı dayanıklı?

Üç senaryo simüle edildi: 🎲 **rastgele** kayıp (1000 tekrar), 🌐 **önce genelci** arılar ve
🎯 **önce uzman** arılar (100'er tekrar).

![Ana ağda üç arı kaybı senaryosu ve üç ölçüt](results/figures/simulasyon_ana.png)

<sub>**Sütunlar:** kayıp senaryoları. **Satırlar:** en az bir bağlantısı kalan bitki, korunan
bağlantı oranı, bağlantılarının yarısından fazlasını kaybeden bitki. Bantlar %95 aralık.</sub>

**Dayanıklılık:** Bir bitkinin bütün arı bağlantılarını kaybettiği anda çıkarılmış arı türlerinin
oranı (0–1, yüksek = daha dayanıklı). Ana ağ ortalamaları:

| Senaryo | 🍎 Gıda | 🌾 Diğer | ❔ Belirsiz | Bağlantı sayısı kontrol edilince |
|---|:-:|:-:|:-:|---|
| 🎲 Rastgele | **0,76** | 0,72 | 0,65 | Bilgi taşımıyor (≈ k/(k+1), yalnızca bağlantı sayısına bağlı) |
| 🌐 Önce genelciler | **0,28** | 0,23 | 0,26 | 🔴 Fark yok: −0,003, p = 0,85 |
| 🎯 Önce uzmanlar | **0,97** | 0,95 | 0,89 | 🔴 Hiçbir varyantta anlamlı değil |

> [!NOTE]
> **Yargı:** Gıda bitkileri bağlantısız kalmaya daha geç ulaşıyor, ama yalnızca daha çok arı
> ortakları olduğu için. Aynı sayıda ortağı olan bitkiler arasında, Reji Chacko derlemesinin
> çıkarıldığı varyantların **hiçbirinde** anlamlı fark yok. Eski ana ağdaki küçük avantaj (+0,025)
> bu derlemeden kaynaklanıyordu.
> 📄 [Tam rapor](docs/raporlar/03-h2-kirilganlik.md)

---

## 🔍 Sağlamlık kontrolleri

| | Kontrol | Ne bulundu? | Rapor |
|:-:|---|---|:-:|
| 🍯 | **Bal arısı** çıkarıldı | Gıda bitkilerinde bal arısının payı daha yüksek (%25'e %17), ama çıkarılınca fark *büyüyor* (Cliff's δ 0,17 → 0,21). Avantaj bal arısından gelmiyor. | [📄](docs/raporlar/04-bal-arisi.md) |
| 📚 | **Reji Chacko ve ark. 2024** çıkarıldı | Bu derleme cins düzeyindeki kayıtlardan tür bağlantıları türetiyor; eski ağdaki bağlantıların **%53'ü** yalnızca ondan geliyordu. | [📄](docs/raporlar/01-veri-ve-ana-ag.md) |
| 👯 | **Kopya kayıtlar** çıkarıldı | Kayıtların **%13'ü** (34.418) kesin kopyaydı. Çıkarılınca H1 oranı 1,11'den 1,09'a indi. | [📄](docs/raporlar/07-tekrarli-kayitlar.md) |
| 🏷️ | **Gıda tanımı** 7 farklı biçimde denendi | H2 hiçbir tanımda desteklenmiyor. H1, yedi tanımın dördünde regresyonda anlamlılığını yitiriyor. | [📄](docs/raporlar/06-gida-tanimi.md) |

<details>
<summary><b>🖼️ Diğer varyantların grafikleri</b></summary>

| Varyant | Bağlantı | Simülasyon |
|---|:-:|:-:|
| Bal arısı hariç | [📈](results/figures/baglanti_apis_haric.png) | [📉](results/figures/simulasyon_apis_haric.png) |
| Geniş etkileşim | [📈](results/figures/baglanti_genis_etkilesim.png) | [📉](results/figures/simulasyon_genis_etkilesim.png) |
| Geniş etkileşim, bal arısı hariç | [📈](results/figures/baglanti_genis_etkilesim_apis_haric.png) | [📉](results/figures/simulasyon_genis_etkilesim_apis_haric.png) |
| En az 5 kayıt | [📈](results/figures/baglanti_en_az_5_kayit.png) | [📉](results/figures/simulasyon_en_az_5_kayit.png) |
| Reji Chacko dahil | [📈](results/figures/baglanti_reji_chacko_dahil.png) | [📉](results/figures/simulasyon_reji_chacko_dahil.png) |
| Kuzey Amerika (ek) | [📈](results/figures/baglanti_kuzey_amerika.png) | [📉](results/figures/simulasyon_kuzey_amerika.png) |
| Avrupa (ek) | [📈](results/figures/baglanti_avrupa.png) | [📉](results/figures/simulasyon_avrupa.png) |

</details>

> [!WARNING]
> **Sınırlılıklar:** Bir arının bitkiyi ziyaret etmesi onu tozlaştırdığı anlamına gelmez. Veride
> sinek, kelebek gibi diğer tozlayıcılar yok. Simülasyonlar öngörü değil, senaryodur. Gıda
> sınıflandırması GRIN'in kapsamına bağlı.
> 📄 [Tüm sınırlılıklar](docs/raporlar/05-sinirliliklar.md)

---

<a id="kurulum"></a>

## 🚀 Kurulum

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## ▶️ Kullanım

```bash
python -m beelianalyse.data.download  # ham veriyi indir ve doğrula
python -m beelianalyse.data.load      # CSV -> parquet
python -m beelianalyse.pipeline       # tüm analiz -> results/
```

> [!TIP]
> Son komut `results/` altındaki tabloların üzerine yazar. Denemeler için ayrı klasör ve hızlı
> ayarlar: [Yeniden üretme](docs/gelistirme/yeniden-uretme.md).

## 🧪 Testler

```bash
pytest
ruff check src tests
```

## 📁 Klasörler

| Yol | İçerik |
|---|---|
| 📦 `src/beelianalyse/` | Kod ([yapısı](docs/gelistirme/kod-yapisi.md)) |
| 🧪 `tests/` | Testler, kodla aynı klasör düzeninde |
| 🗃️ `data/` | Veri açıklaması ve işlenmiş gıda sınıflandırması |
| 📊 `results/` | Üretilen tablolar ve grafikler ([açıklaması](docs/gelistirme/ciktilar.md)) |
| 📚 `docs/` | Raporlar, yöntem ve geliştirme belgeleri |
| 🗺️ [`PLAN.md`](PLAN.md) · 📓 [`DEVLOG.md`](DEVLOG.md) | Yapılacaklar · yapılanlar |

---

<div align="center">

**📖 Veri kaynakları**

Noori, S., Seltmann, K., Orr, M. (2026). *A curated and integrated dataset for exploring global
bee-plant interactions.* Zenodo. [doi:10.5281/zenodo.18303036](https://doi.org/10.5281/zenodo.18303036) · CC BY 4.0
<br>
USDA, Agricultural Research Service, GRIN-Global Taxonomy · Ayrıntılar: [`data/README.md`](data/README.md)
<br>
Kod [MIT lisansıyla](LICENSE) dağıtılır; veri setleri kendi lisanslarına tabidir.

<sub>🐝 Arılar olmadan sofralarımız eksik kalır.</sub>

</div>
