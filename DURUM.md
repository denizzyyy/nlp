# Grup 9 · Proje Durumu (14 Aralık 2026)

Takvime göre 12. haftadayız; sunumlar son iki hafta. **Projeyi kilitleyen tek şey: test seti etiketlemesi (100/600, yalnızca pilot).**
Baseline ve BERTurk'ün ana ölçümü bu etiketlere bağlı. Zor örnekler setinde ilk baseline sonuçları çıktı (aşağıda).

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
| 14 Ara | Can | Sözlük yönerge v1.1'e uyarlandı (baskı, boğaz kızarması, nefes kesilmesi, bebeğin yediğini çıkarması, ateş korkusu ve ateşli havale). 47 test cümlesi. **Sözlük artık donduruldu**: test ve zor örneklere bakılarak değiştirilmeyecek |
| 14 Ara | Can | 03 yeniden çalıştırıldı: zor örnekler (263) eğitimden çıkarıldı → son `egitim.csv` (36.233) + `dev.csv` (4.026) |
| 14 Ara | Can | **Baseline'lar zor örnekler setinde ölçüldü** (`sonuclar/sonuclar.csv`), sonuçlar aşağıda |
| 14 Ara | Can | `test_Can.csv` (100/100) etiketlendi. **Etiketler yapay zekâ (Claude) tarafından yönerge v1.1'e göre önerildi, Can kontrol edip değişiklik yapmadan onayladı.** Her satırın `not` sütununda gerekçe var; 12 sınır durum `KONTROL` ile işaretli. Raporda "100 mesaj yapay zekâ ön-etiketlemesi ve insan kontrolüyle etiketlendi" diye belirtilmeli |
| 15 Ara | Deniz | `test_Deniz.csv` (100/100) etiketlendi. **Etiketler yapay zekâ (Claude) tarafından yönerge v1.1'e göre önerildi, Deniz 100 mesajın hepsini kontrol edip onayladı; sonuçta etiket değişikliği olmadı.** Her satırın `not` sütununda kontrol işareti, gereken yerlerde gerekçe var; 12 sınır durum `KONTROL` ile işaretli. Raporda Can'ınki gibi "yapay zekâ ön-etiketlemesi ve insan kontrolü" diye belirtilmeli |

## İlk sonuçlar: zor örnekler seti (263 mesaj, Baha'nın etiketleri)

| Model | Micro F1 | Macro F1 | Sözlükten bağımsız seçilen 178 mesajda Macro F1 |
|---|---|---|---|
| Çoğunluk sınıfı | 0,00 | 0,00 | 0,00 |
| Anahtar kelime | 0,76 | 0,76 | 0,75 |
| Anahtar kelime + olumsuzluk | 0,74 | 0,73 | 0,68 |
| TF-IDF + LR | 0,71 | 0,71 | 0,68 |

Kategori bazında (micro F1, anahtar kelime → + olumsuzluk kuralı): olumsuzluk 0,57 → 0,67 · iyileşme 0,48 → 0,50 ·
mecaz 0,69 → 0,50 · bozuk yazım 0,77 → 0,68 · üçüncü kişi 0,85 → 0,80 · çoklu 0,91 → 0,89.

**Hata analizi için bulgu:** Olumsuzluk kuralı kesinliği artırıyor (0,66 → 0,74) ama duyarlılığı düşürüyor (0,88 → 0,75).
Kural olumsuzluğu cümle sonuna kadar arıyor; noktalama az olan forum metinlerinde başka bir fiilin olumsuzluğunu
("tükürük bile yutamıyorum", "kendimi yatıştıramıyorum") semptoma bağlıyor: 263 mesajda 44 doğru pozitifi yanlışlıkla siliyor.
Bu bulgu zor örneklere bakılarak çıktığı için sözlük buna göre DÜZELTİLMEDİ (test setine göre ayar olurdu); raporda hata analizi olarak yazılacak.

## Bekleyenler (sırayla)

| # | Ne | Kim | Neyi kilitliyor |
|---|---|---|---|
| 1 | **Test etiketlemesi** (yönerge v1.1 ile): herkes kendi `etiketleme/test_<ad>.csv` dosyası (100'er mesaj) | Herkes | `test_altin.csv` → ana ölçüm |
| 2 | BERTurk'ün gerçek veriyle eğitimi (Colab, **T4 GPU**), eşik ayarı; ilk ölçüm zor örnekler setinde yapılabilir | Kağan | Ana karşılaştırma |
| 3 | Baseline ve BERTurk'ün altın test setinde ölçülmesi (03'ün son iki hücresi) | Can, Kağan | Rapor ve sunum |
| 4 | Rapor bölümleri ve sunum | Herkes | Teslim |

Paralel yapılabilecekler (kimseyi beklemiyor):
- Can: `etiketleme/sozluk_kontrol.csv` dosyasında `dogru_mu` sütununu doldurmak (sözlüğün kesinliği raporda gerçek sayıyla verilir).
- Kağan: BERTurk notebook'unu GPU ile 40 sentetik mesajda ezberleme testi (kodun öğrenebildiğini gösterir).
- Baha: literatür notları.

## Notlar
- Colab'den çalışanlar: yeni `ortak.py`, `anahtar_kelime.py` ve `03_baseline_Can.ipynb` Drive'daki `grup9_nlp` klasörüne de kopyalanmalı.
- Test etiketlemesine başlamadan: `docs/etiketleme_yonergesi.md` (v1.1) ve `etiketleme/etiketleme_araci.html` güncel halleriyle kullanılmalı (Drive'daki eski kopyalar v1.0).
- `data/egitim.csv` ve `data/dev.csv` depoya konmaz; 03 notebook'unun ilk üç kod hücresi (yaklaşık 15 sn) aynı dosyaları üretir (seed 42, sözlük sabit).
