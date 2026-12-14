# Grup 9 · Proje Durumu (14 Aralık 2026)

Takvime göre 12. haftadayız; sunumlar son iki hafta. **Projeyi kilitleyen tek şey: test seti etiketlemesi (0/600).**
Baseline sonuçları, BERTurk ölçümü ve zor örnekler analizi bu etiketlere bağlı.

## Gelişmeler

| Tarih | Kim | Ne yapıldı |
|---|---|---|
| 1 Ara | Deniz | Depo açıldı, 5 Colab notebook'u yüklendi |
| 14 Ara | Sena | Veri: Zenodo 12770916 (DoktorSitesi, CC-BY-4.0), semptom ağırlıklı uzmanlıklar. 600 test mesajı + 40.522 eğitim havuzu, sızıntı yok |
| 14 Ara | Sena | Etiketleme yönergesi v1.0, tarayıcıda etiketleme aracı, kappa / uzlaşı / birleştirme kodu, pilot ve test dosyaları |
| 14 Ara | Can | Anahtar kelime sözlüğü gerçek veriye göre yeniden yazıldı (`anahtar_kelime.py`, 39 test cümlesi), `ortak.py` depoya eklendi |
| 14 Ara | Can | 03 notebook'u gerçek veriyle uçtan uca çalışıyor: zayıf etiketleme 36.415 eğitim + 4.047 dev mesajı, TF-IDF + LR eğitimi |
| 14 Ara | Baha | Pilot etiketleme bitti (`pilot_Baha.csv`, 100/100), tereddütlü 26 satıra not eklendi |
| 14 Ara | Baha | Zor örnekler seti hazır (`data/zor_ornekler.csv`): 263 mesaj, 6 kategori. Olumsuzluk ve çoklu kategorilerine 85 ek aday Can'ın sözlüğüyle seçildi (sözlük lehine seçim yanlılığı olabilir). 05 notebook'undaki iki regex düzeltildi |
| 14 Ara | Sena | Pilot etiketleme bitti (`pilot_Sena.csv`, 100/100) |
| 14 Ara | Sena, Baha | Pilot kappa: ortalama κ = 0,719 (iyi), en zayıf bulantı/kusma 0,22 (`sonuclar/kappa_pilot.csv`). 23 anlaşmazlık toplantıda karara bağlandı → `pilot_UZLASI.csv` |
| 14 Ara | Sena | Yönerge v1.1: pilot kararları ve yeni kurallar; etiketleme aracındaki özet de v1.1 |

## Bekleyenler (sırayla)

| # | Ne | Kim | Neyi kilitliyor |
|---|---|---|---|
| 1 | **Test etiketlemesi** (yönerge v1.1 ile): herkes kendi `etiketleme/test_<ad>.csv` dosyası (100'er mesaj) | Herkes | `test_altin.csv` → tüm ölçümler |
| 2 | 03'ün yeniden çalıştırılması: son `egitim.csv` / `dev.csv` (zor örnekler çıkarılmış) | Can | Kağan'ın BERTurk eğitimi |
| 3 | BERTurk'ün gerçek veriyle eğitimi (Colab, **T4 GPU**), eşik ayarı | Kağan | Ana karşılaştırma |
| 4 | Baseline ve BERTurk sonuçlarının test ve zor örnekler setinde ölçülmesi | Can, Kağan | Rapor ve sunum |
| 5 | Rapor bölümleri ve sunum | Herkes | Teslim |

Paralel yapılabilecekler (kimseyi beklemiyor):
- Can: `etiketleme/sozluk_kontrol.csv` dosyasında `dogru_mu` sütununu doldurmak (sözlüğün kesinliği raporda gerçek sayıyla verilir).
- Kağan: BERTurk notebook'unu GPU ile 40 sentetik mesajda ezberleme testi (kodun öğrenebildiğini gösterir).
- Baha: literatür notları.

## Notlar
- Colab'den çalışanlar: yeni `ortak.py`, `anahtar_kelime.py` ve `03_baseline_Can.ipynb` Drive'daki `grup9_nlp` klasörüne de kopyalanmalı.
- Test etiketlemesine başlamadan: `docs/etiketleme_yonergesi.md` (v1.1) ve `etiketleme/etiketleme_araci.html` güncel halleriyle kullanılmalı (Drive'daki eski kopyalar v1.0).
- `data/egitim.csv` ve `data/dev.csv` depoya konmaz; 03 notebook'u üretir.
