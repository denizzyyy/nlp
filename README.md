# nlp-grup9
## Etiketleme (Sena)

Veri: *Türkçe Tıbbi Soru-Cevap Veri Seti*, Zenodo 12770916 (DoktorSitesi hasta soruları, CC-BY-4.0). Ayrıntı: [docs/semptom_listesi_ve_veri.md](docs/semptom_listesi_ve_veri.md).

| Dosya | Ne? |
|---|---|
| `docs/etiketleme_yonergesi.md` | Etiketleme yönergesi v1.1 (10 semptom tanımı, genel kurallar, zor durumlar, pilot kararları) |
| `docs/semptom_listesi_ve_veri.md` | Semptom listesi, veri kaynağı, filtre, bölme istatistikleri |
| `data/test_etiketsiz.csv` | 600 test mesajı (100 pilot + 500), seed 42 |
| `data/egitim_havuzu.csv` | 40.522 mesaj; zayıf etiketleme / eğitim için (test mesajlarını içermez) |
| `etiketleme/pilot_Sena.csv`, `pilot_Baha.csv` | Pilot: aynı 100 mesaj, **birbirine danışmadan** etiketlenecek |
| `etiketleme/test_<ad>.csv` | Kalan 500 mesaj, kişi başı 100. `test_Can.csv` ve `test_Sena.csv`: yapay zekâ ön-etiketi + insan kontrolü |
| `data/test_altin.csv` | Altın test seti: 600 mesaj (pilot uzlaşısı + 5 test dosyası) |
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

## Anahtar kelime sözlüğü ve baseline'lar (Can)

| Dosya | Ne? |
|---|---|
| `ortak.py` | Semptom listesi ve ortak değerlendirme (micro/macro F1). 03, 04, 05 notebook'ları bunu içe aktarır |
| `anahtar_kelime.py` | Sözlük ve olumsuzluk kuralı, yönerge v1.0'a göre. Türkçe karaktersiz yazımı da yakalar |
| `test_anahtar_kelime.py` | Sözlük için örnek cümle testleri (yönerge örnekleri ve gerçek veride bulunan hatalar) |
| `etiketleme/sozluk_kontrol.csv` | Sözlüğün her semptomda "var" dediği 20 rastgele örnek; `dogru_mu` sütunu elle doldurulup kesinlik tahmin edilir |
| `03_baseline_Can.ipynb` | Zayıf etiketleme → `data/egitim.csv` + `data/dev.csv`; TF-IDF + LR; test ve zor örnekler setinde ölçüm |

```bash
python test_anahtar_kelime.py                                  # sözlüğü değiştirdikten sonra
python anahtar_kelime.py ozet data/egitim_havuzu.csv           # semptom başına kaç mesaj işaretleniyor
python anahtar_kelime.py kontrol data/egitim_havuzu.csv etiketleme/sozluk_kontrol.csv --n 20
```

`data/egitim.csv` ve `data/dev.csv` depoya konmaz: 03 notebook'u `egitim_havuzu.csv`'den yeniden üretir.
Baha'nın `zor_ornekler.csv` dosyası hazır olunca 03 tekrar çalıştırılmalı, çünkü o mesajlar eğitimden çıkarılır.
