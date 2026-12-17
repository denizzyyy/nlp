# Grup 9 · Proje Durumu (14 Aralık 2026)

Takvime göre 12. haftadayız; sunumlar son iki hafta. **Test seti etiketlemesi bitti: `data/test_altin.csv` (600/600).** Baseline'lar altın test setinde ölçüldü (aşağıda). **Sırada: BERTurk (Kağan).**

## Ana sonuçlar: altın test seti (600 mesaj, 202 pozitif etiket)

| Model | Micro F1 | Macro F1 | Tam eşleşme |
|---|---|---|---|
| Çoğunluk sınıfı | 0,000 | 0,000 | 0,750 |
| **Anahtar kelime** | **0,799** | **0,792** | 0,878 |
| Anahtar kelime + olumsuzluk | 0,764 | 0,759 | 0,877 |
| TF-IDF + LR | 0,740 | 0,732 | 0,855 |
| BERTurk | bekleniyor | bekleniyor | bekleniyor |

- En zor semptomlar (anahtar kelime, F1): karın ağrısı 0,63 (duyarlılık 0,50: "midem ağrıyor" dışındaki anlatımlar kaçıyor), nefes darlığı 0,70.
- Olumsuzluk kuralı kesinliği artırıyor (0,79 → 0,84) ama duyarlılığı düşürüyor (0,81 → 0,70); zor örneklerdeki bulguyla aynı.
- TF-IDF + LR, kendi öğretmeni olan sözlüğü geçemiyor: zayıf etiketlerle eğitildiği için sözlüğün hatalarını da öğreniyor (boğaz ağrısında F1 0,43).

**Yapay zekâ etiketi kontrolü:** Sözlük de test etiketlerinin bir kısmı da yapay zekâ ile hazırlandığı için skor şişmiş olabilir mi diye
alt kümelerde ayrıca ölçüldü (micro F1). Yalnızca insan etiketli pilot uzlaşısında anahtar kelime skoru daha yüksek; şişme belirtisi yok,
modellerin sıralaması her alt kümede aynı.

| Alt küme | Mesaj | Anahtar kelime | + olumsuzluk | TF-IDF + LR |
|---|---|---|---|---|
| İnsan: pilot uzlaşısı (Sena + Baha, bağımsız) | 100 | 0,843 | 0,795 | 0,729 |
| YZ ön-etiketli (Can, Sena, Kağan dosyaları) | 300 | 0,767 | 0,736 | 0,725 |
| Deniz + Baha dosyaları | 200 | 0,824 | 0,789 | 0,773 |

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
| 15 Ara | Deniz | `test_Deniz.csv` (100/100) tamamlandı. Deniz 100 mesajın hepsini yönerge v1.1'e göre tek tek kontrol edip onayladı |
| 17 Ara | Sena | `test_Sena.csv` (100/100). **Etiketler yapay zekâ (Claude) tarafından yönerge v1.1'e göre önerildi, Sena kontrol edip değişiklik yapmadan onayladı.** 13 sınır durum işaretliydi. Raporda "100 mesaj yapay zekâ ön-etiketlemesi ve insan kontrolüyle etiketlendi" diye belirtilmeli |
| 17 Ara | Sena | **`data/test_altin.csv` oluşturuldu:** pilot uzlaşısı + 5 test dosyası = 600 mesaj, eksik/çift yok. 150 mesajda en az bir semptom (110 tek, 40 çoklu), 450 semptomsuz. En sık karın ağrısı (36), halsizlik (30), baş dönmesi (28); en az ishal (9), boğaz ağrısı (10) |
| 17 Ara | Can | **Baseline'lar altın test setinde ölçüldü** (`sonuclar/sonuclar.csv`): anahtar kelime macro F1 0,792, + olumsuzluk 0,759, TF-IDF + LR 0,732. İnsan / YZ etiketli alt kümelerde ayrıca kontrol edildi (yukarıda) |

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
| 1 | BERTurk'ün gerçek veriyle eğitimi (Colab, **T4 GPU**), eşik ayarı; ilk ölçüm zor örnekler setinde yapılabilir | Kağan | Ana karşılaştırma |
| 2 | BERTurk'ün altın test setinde ve zor örneklerde ölçülmesi (baseline'lar ölçüldü, yukarıda) | Kağan, Baha | Rapor ve sunum |
| 3 | Rapor bölümleri ve sunum | Herkes | Teslim |

Paralel yapılabilecekler (kimseyi beklemiyor):
- Can: `etiketleme/sozluk_kontrol.csv` dosyasında `dogru_mu` sütununu doldurmak (sözlüğün kesinliği raporda gerçek sayıyla verilir).
- Kağan: BERTurk notebook'unu GPU ile 40 sentetik mesajda ezberleme testi (kodun öğrenebildiğini gösterir).
- Baha: literatür notları.

## Notlar
- Colab'den çalışanlar: yeni `ortak.py`, `anahtar_kelime.py` ve `03_baseline_Can.ipynb` Drive'daki `grup9_nlp` klasörüne de kopyalanmalı.
- Test etiketlemesine başlamadan: `docs/etiketleme_yonergesi.md` (v1.1) ve `etiketleme/etiketleme_araci.html` güncel halleriyle kullanılmalı (Drive'daki eski kopyalar v1.0).
- **Rapor için:** test setinin en az 200 mesajı (`test_Can.csv`, `test_Sena.csv`) yapay zekâ ön-etiketi + insan kontrolüyle etiketlendi; yöntem ve sınırlamalar bölümünde yazılmalı (ön-etiket kontrol edeni kendi önerisine çekebilir). Test setinde her mesajı tek kişi etiketledi; insan uyumu yalnızca pilotta (100 mesaj, κ 0,719) ölçüldü.
- `data/egitim.csv` ve `data/dev.csv` depoya konmaz; 03 notebook'unun ilk üç kod hücresi (yaklaşık 15 sn) aynı dosyaları üretir (seed 42, sözlük sabit).
