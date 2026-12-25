# AGENTS.md

Projenin kısa özeti ve bu depoda çalışan yapay zekâ ajanlarının uyacağı kurallar.

## Amaç

Gıda bitkilerinin arı–bitki ağında daha bağlantılı (H1) ve arı kaybına daha dayanıklı (H2) olup
olmadığını sınamak.

## Güncel sonuç

- **H1:** zayıf destek; farkın çoğu gözlem yoğunluğundan geliyor ve kalan fark gıda tanımına duyarlı.
- **H2:** desteklenmiyor.

## Veri

- GloBI arı–bitki kayıtları (Zenodo) ve USDA GRIN gıda kullanımları: `data/README.md`
- Reji Chacko ve ark. 2024 ana ağa girmez; yalnızca `reji_chacko_dahil` varyantında kullanılır.

## Nerede ne var?

| Yol | İçerik |
|---|---|
| `src/beelianalyse/` | Kod: `data`, `network`, `analysis`, `reporting`, `pipeline` |
| `tests/` | Testler, kodla aynı klasör düzeninde |
| `results/` | Pipeline'ın ürettiği tablo ve grafikler; elle düzenlenmez |
| `docs/` | `raporlar`, `yontem`, `gelistirme` |
| `PLAN.md` | Yapılacaklar |
| `DEVLOG.md` | Yapılanlar |

## Komutlar

```bash
pytest
ruff check src tests
python -m beelianalyse.pipeline --n-rand 10 --n-perm 20 --variants ana --out /tmp/deneme
```

`--out` verilmezse `results/` üzerine yazılır.

## Yapı kuralları

- Kod ve belgeler **klasörlü ve modüler** tutulur: her dosyanın tek bir konusu olur, büyüyen dosya
  bölünür.
- Yeni kod ilgili alt pakete, testi `tests/` altındaki aynı klasöre girer.
- Dosya yolları yalnızca `paths.py` içinde tanımlanır.
- Raporlar `docs/raporlar/` altında, konu başına bir `.md` dosyasıdır; yeni belge `docs/README.md`
  dizinine eklenir.
- Bu dosya kısa kalır; ayrıntı `docs/` altına yazılır.

## Dil

- Bütün `.md` dosyaları ve raporlar Türkçe yazılır.
- Kod İngilizce olabilir.

## Plan ve günlük

- Yeni iş `PLAN.md`'ye eklenir. Biten iş oradan silinir ve tarihiyle `DEVLOG.md`'ye yazılır.
- Sonuçlar değişince ilgili rapor, `README.md` ve bu dosyadaki özet de güncellenir.

## Git

- Değişiklik bitince onay beklemeden commit edilir ve `origin main`'e gönderilir.
- Commit mesajı neyin neden değiştiğini açıkça anlatır; her commit tek bir mantıksal değişikliktir.
- Commit'ten önce `git status` ile yalnızca istenen dosyaların eklendiği denetlenir.
- Gizli bilgiler (`.env`, kimlik bilgileri, token) ve `.gitignore`'daki dosyalar commit edilmez.
- Ham veya indirilen veri (`data/raw/`, `data/external/`, `*.parquet`) ve 100 MB'ı aşan dosyalar
  commit edilmez; GitHub reddeder. Ham veri `data-v1` GitHub sürümündedir (`data/README.md`).
- Force-push yapılmaz, gönderilmiş geçmiş yeniden yazılmaz.
- Push başarısız olursa (ör. uzakta yeni commit varsa) zorlanmaz; durulur ve hata bildirilir.
