# Arı kaybı simülasyonu

Arı türleri belirli bir sırayla ağdan çıkarılır ve her %5'lik adımda bitkilerin kalan bağlantıları
hesaplanır (`analysis/simulate.py`).

## Senaryolar

| Senaryo | Sıra | Tekrar |
|---|---|---|
| Rastgele | Arılar rastgele çıkarılır | 1000 |
| Önce genelciler | En çok bitkiyle bağlantılı arılar önce | 100 |
| Önce uzmanlar | En az bitkiyle bağlantılı arılar önce | 100 |

Son iki senaryoda tekrarlar yalnızca eşit bağlantılı arıların sırasını değiştirir.

## Grup ölçütleri

- **`connected`:** en az bir arı bağlantısı kalan bitkilerin oranı
- **`retained`:** başlangıç bağlantılarından korunan oranın ortalaması
- **`lost_half`:** bağlantılarının yarısından fazlasını kaybeden bitkilerin oranı

## Bitki ölçütleri

- **`robust` (dayanıklılık):** bitki son bağlantısını kaybettiğinde çıkarılmış arı oranı (0–1)
- **`retained_auc`:** korunan bağlantı eğrisinin altındaki alan (0–1)

## Yorumlarken

- Rastgele kayıpta dayanıklılık yaklaşık k/(k+1)'dir (k: arı ortağı sayısı). Bu senaryo H1'in
  tekrarıdır.
- "Önce uzmanlar"daki `retained_auc`, "önce genelciler"dekinin tümleyenidir. Ayrı kanıt sayılmaz.
