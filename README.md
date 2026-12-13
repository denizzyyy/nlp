# nlp-grup9
## Etiketleme (Sena)

Veri: *Türkçe Tıbbi Soru-Cevap Veri Seti*, Zenodo 12770916 (DoktorSitesi hasta soruları, CC-BY-4.0). Ayrıntı: [docs/semptom_listesi_ve_veri.md](docs/semptom_listesi_ve_veri.md).

| Dosya | Ne? |
|---|---|
| `docs/etiketleme_yonergesi.md` | Etiketleme yönergesi v1.0 (10 semptom tanımı, genel kurallar, zor durumlar) |
| `docs/semptom_listesi_ve_veri.md` | Semptom listesi, veri kaynağı, filtre, bölme istatistikleri |
| `data/test_etiketsiz.csv` | 600 test mesajı (100 pilot + 500), seed 42 |
| `data/egitim_havuzu.csv` | 40.522 mesaj; zayıf etiketleme / eğitim için (test mesajlarını içermez) |
| `etiketleme/pilot_Sena.csv`, `pilot_Baha.csv` | Pilot: aynı 100 mesaj, **birbirine danışmadan** etiketlenecek |
| `etiketleme/test_<ad>.csv` | Kalan 500 mesaj, kişi başı 100 |
| `etiketleme/etiketleme_araci.html` | Tarayıcıda etiketleme aracı (aşağıda) |
| `etiketleme_araclari.py` | Hazırlama, kappa, uzlaşı, birleştirme kodu |
| `02_etiketleme_Sena_v2.ipynb` | Colab notebook'u (v2) |

### Etiketleme aracı nasıl kullanılır?
1. Depoyu indir, `etiketleme/etiketleme_araci.html` dosyasına çift tıkla (Chrome önerilir: kaydedince doğrudan aynı dosyaya yazar).
2. **Dosya aç** → kendi `etiketleme/<pilot|test>_<ad>.csv` dosyanı seç.
3. Mesajı oku, mesajda olan semptomların tuşuna bas (`1`…`9`, `0`), `Enter` ile sonrakine geç (işaretlenmeyenler 0 olur).
   Semptomun üzerine gelince yönergedeki tanımı görünür. Kişi adını seçip `I` → `[ISIM]`; not için `N`.
4. Bitince **CSV olarak kaydet**, sonra dosyanı depoya gönder.

### Akış
pilot (Sena + Baha) → kappa → anlaşmazlık toplantısı → yönerge v1.1 → `pilot_UZLASI.csv` → herkes `test_<ad>.csv` → `data/test_altin.csv`.

```bash
python etiketleme_araclari.py kappa etiketleme/pilot_Sena.csv etiketleme/pilot_Baha.csv --anlasmazlik etiketleme/pilot_anlasmazliklar.csv
python etiketleme_araclari.py uzlasi etiketleme/pilot_Sena.csv etiketleme/pilot_anlasmazliklar.csv etiketleme/pilot_UZLASI.csv
python etiketleme_araclari.py birlestir --proje .
```
