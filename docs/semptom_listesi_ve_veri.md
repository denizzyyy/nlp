# Semptom Listesi ve Test Verisi (6.–8. hafta, Sena)

## 1. Veri kaynağı

| | |
|---|---|
| Veri seti | *Türkçe Tıbbi Soru-Cevap Veri Seti*, Zenodo kayıt 12770916 (DOI: 10.5281/zenodo.12770916) |
| Kaynak site | DoktorSitesi.com (hastaların doktorlara yazdığı sorular) |
| Lisans | **CC-BY-4.0**: kullanım serbest, raporda kaynak gösterilmeli |
| Ham boyut | 187.632 soru-cevap (açıklamada 167.732 yazıyor; dosyada 187.632 satır var), 116 uzmanlık |
| Kullanılan alan | Sadece `question_content` (hastanın yazdığı metin). Doktor cevabı kullanılmadı |

Forumdan kendimiz veri toplamak yerine bu hazır ve lisanslı veri setini kullanıyoruz. Böylece robots.txt
ve kullanım koşulları sorunu ortadan kalkıyor. Not: 01 notebook'undaki toplama adımının yerini bu alıyor.

## 2. Uzmanlık filtresi (neden?)

Tüm veride rastgele seçilen mesajların sadece **%12,5'inde** 10 semptomdan biri geçiyor (kaba regex tahmini).
Verinin büyük kısmı jinekoloji (%19), beyin cerrahisi, üroloji, ortopedi ve estetik sorularından oluşuyor;
bir kısmı da MR raporu metni ya da randevu talebi. Böyle bir test setinde nadir semptomların (boğaz ağrısı, nefes darlığı)
pozitif örneği 2 ila 3'te kalırdı ve F1 anlamsız olurdu.

Bu yüzden sadece **semptom sorularının yoğun olduğu klinik uzmanlıklar** alındı: dahiliye (tüm yan dallar),
çocuk sağlığı (tüm yan dallar), göğüs hastalıkları, nöroloji, KBB, enfeksiyon, kardiyoloji, aile hekimliği ve acil tıp.
Bu uzmanlıklarda semptom geçme oranı **%25 ile %36** arasında.

> **Neden anahtar kelimeyle değil de uzmanlıkla filtreledik?** Test setini anahtar kelimeyle seçseydik,
> sözlüğün yakalayamadığı ifadeler ("başım çatlıyor", "basim agriyor") test setine hiç girmezdi.
> Bu da anahtar kelime yöntemini kayırır ve araştırma sorumuzu bozardı. Uzmanlık filtresi metne bakmadığı için bu yanlılığı taşımaz.

## 3. Temizleme ve bölme

01 notebook'undaki kurallar aynen uygulandı (`etiketleme_araclari.py → temizle`). Bunlara iki ekleme yapıldı:
- `html.unescape`: Zenodo metinlerinde `&#061;`, `&quot;` gibi HTML kodları vardı.
- `[DOKTOR]` maskesi: "Dr. Savcı" gibi doktor isimleri maskelendi.

| Adım | Mesaj |
|---|---|
| İlgili uzmanlıklar (ham) | 48.294 |
| Temizlik sonrası (4–300 kelime, tekrarlar atıldı) | 41.122 |
| **Test seti** (`data/test_etiketsiz.csv`, seed 42) | **600** (100 pilot + 500) |
| **Eğitim havuzu** (`data/egitim_havuzu.csv`) | **40.522** |

Kontrol: Test ve havuz arasında ortak id da ortak metin de **yok** (veri sızıntısı yok).
Test mesajlarının ortanca uzunluğu 58 kelime.

## 4. Semptom listesinin veriyle kontrolü (6. hafta)

Kaba regex ile tahmini semptom sıklığı. Bu bir **etiket değil**, sadece listenin veriye uyup uymadığını görmek içindir.
Gerçek sıklıklar elle etiketleme bitince `test_altin.csv`'den çıkacak.

| Semptom | Listede | Tüm veri % | Eğitim havuzu % | Test (600) beklenen mesaj |
|---|---|---|---|---|
| Bulantı / kusma | ✅ | 4,16 | 7,01 | 29 |
| Ateş | ✅ | 1,86 | 4,71 | 25 |
| Öksürük | ✅ | 1,64 | 4,36 | 24 |
| Halsizlik | ✅ | 1,93 | 3,74 | 29 |
| Baş ağrısı | ✅ | 2,07 | 3,05 | 18 |
| Baş dönmesi | ✅ | 1,62 | 2,89 | 22 |
| Karın ağrısı | ✅ | 1,26 | 2,34 | 13 |
| İshal | ✅ | 0,92 | 2,10 | 13 |
| Nefes darlığı | ✅ | 0,87 | 2,00 | 8 |
| Boğaz ağrısı | ✅ | 0,36 | 0,98 | 9 |
| *Uyuşma / karıncalanma* | ❌ | 2,88 | 2,40 | 19 |
| *Kaşıntı* | ❌ | 2,19 | 2,26 | 12 |
| *Bel / sırt ağrısı* | ❌ | 1,67 | 0,63 | 6 |
| *Kabızlık* | ❌ | 0,99 | 1,73 | 9 |
| *Çarpıntı* | ❌ | 0,69 | 1,70 | 13 |
| *Burun akıntısı / tıkanıklığı* | ❌ | 0,62 | 1,82 | 9 |
| *Göğüs ağrısı* | ❌ | 0,35 | 0,56 | 1 |

**Karar: 10 semptomluk liste korunuyor.**
- 10 semptomun hepsi eğitim havuzunda yüzlerce örnekle temsil ediliyor (en azı boğaz ağrısı, yaklaşık 400 mesaj).
- Uyuşma ve kaşıntı tüm veride daha sık, ama bunlar nöroloji/ortopedi ve dermatoloji soruları. Bu alanlar
  "günlük dilde şikâyet" araştırma sorumuza daha az uyuyor ve listeye eklenmeleri Can'ın sözlüğünü,
  Kağan'ın modelini ve Baha'nın kategorilerini değiştirmeyi gerektirir.
- **Risk:** Boğaz ağrısı ve nefes darlığı test setinde yaklaşık 8 ila 9 pozitifle en nadir semptomlar. Bu
  semptomlarda F1 oynak olacak; raporda sınırlılık olarak yazılmalı. Gerekirse test seti büyütülebilir.
- Raporda gelecek çalışma önerisi olarak: uyuşma, kaşıntı, çarpıntı.

## 5. Etiketleme planı

| Dosya | Mesaj | Kim |
|---|---|---|
| `etiketleme/pilot_Sena.csv`, `pilot_Baha.csv` | Aynı 100 mesaj | Sena + Baha, **bağımsız** |
| `etiketleme/test_<ad>.csv` | 100'er mesaj | Deniz, Sena, Can, Kağan, Baha |

Akış: pilot → kappa (`02_etiketleme_Sena_v2`) → anlaşmazlık toplantısı → yönerge 1.1 →
`pilot_UZLASI.csv` → 500 mesaj → `data/test_altin.csv`.

**Kappa'yı okurken dikkat:** 100 mesajlık pilotta nadir semptomların 1 ila 3 pozitifi olacak. Bu semptomlarda tek bir
anlaşmazlık kappa'yı 0,3 düşürebilir. Bu yüzden rapor semptom başına kappa'nın yanında **uyum yüzdesi**,
**havuzlanmış (micro) kappa** ve "az pozitif" uyarısı da veriyor. İki kişinin de hiç pozitif vermediği semptomun
kappa'sı **tanımsız** sayılıp ortalamaya katılmıyor. Eski kod bu durumda 1,0 yazıyordu ve bu ortalamayı şişiriyordu.
