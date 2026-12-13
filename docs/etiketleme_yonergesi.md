# Etiketleme Yönergesi — Grup 9

**Sorumlu:** Sena Çırak · **Sürüm:** 1.0 (pilot öncesi) · **Veri:** Zenodo 12770916, DoktorSitesi hasta soruları

Bu yönerge, test setindeki her mesaj için 10 semptomun her birine **1 (var)** ya da **0 (yok)**
yazarken herkesin aynı kararı vermesi için yazıldı. Pilot etiketlemeden sonra anlaşmazlık çıkan
örnekler en alttaki **"Pilot kararları"** bölümüne eklenecek ve sürüm numarası artırılacak.

---

## 1. Nasıl etiketlenir?

1. Kendi dosyanı aç (`etiketleme/pilot_<ad>.csv` ya da `etiketleme/test_<ad>.csv`).
   Drive'da sağ tık → **Birlikte aç → Google E-Tablolar**.
2. Her satırda `metin` sütununu **baştan sona** oku.
3. 10 semptom sütununun **hepsine** 0 ya da 1 yaz. **Boş hücre bırakma**: birleştirme kodu boş hücre görürse hata verir.
4. Emin olmadığın durumlarda en makul etiketi yaz ve `not` sütununa kısa bir açıklama ekle
   (örn. "ateş hissi mi ölçülmüş ateş mi belli değil"). Bu notlar pilot toplantısında konuşulur.
5. Metinde bir **kişi adı** görürsen (hasta, yakını ya da doktor) `metin` hücresinde adı `[ISIM]` ile değiştir.
   Bunun dışında metne dokunma.
6. Bitince **Dosya → İndir → CSV**, sonra dosyayı `etiketleme/` klasörüne **aynı adla** yükle.
7. **Pilotta iki kişi birbirine danışmadan etiketler.** Danışılırsa kappa anlamsız olur.
8. `id`, `kaynak` sütunlarını ve satır sırasını değiştirme, satır silme.

Yaklaşık hız: mesaj başına 30 ila 60 saniye, yani 100 mesaj için 1 ila 1,5 saat.

---

## 2. Genel kurallar (bütün semptomlar için)

| # | Durum | Etiket | Örnek |
|---|---|---|---|
| G1 | Semptom **şu an var** ya da şikâyetin parçası olarak **yakın dönemde yaşanıyor** | **1** | "3 gündür başım ağrıyor" |
| G2 | **Tekrarlayan / ara ara** olan semptom | **1** | "Ara ara midem bulanıyor" |
| G3 | **Azalmış ama devam eden** semptom | **1** | "Öksürüğüm azaldı ama geçmedi" |
| G4 | **Olumsuzlanmış** semptom (kelimeyle ya da ekle) | **0** | "Ateşim yok", "başım ağrımıyor", "kusma olmadı" |
| G5 | **Geçmiş ve bitmiş** semptom | **0** | "Eskiden migrenim vardı", "ishalim geçti" |
| G6 | **Varsayım, soru, endişe**: semptom yaşanmıyor | **0** | "Ateş yaparsa ne yapmalıyım?", "Bu ilaç baş dönmesi yapar mı?" |
| G7 | **İlaç yan etkisi** olarak *yaşanan* semptom | **1** | "İlacı içince midem bulanıyor" |
| G8 | **Başkasının semptomu**: mesajın konusu olan hasta (çocuk, anne, eş...) | **1** | "Oğlumun 2 gündür ateşi var" |
| G9 | **Mecaz / günlük dil**: anlam açıkça semptomu anlatıyorsa | **1** | "Başım çatlıyor" → baş ağrısı |
| G10 | **Bozuk yazım / Türkçe karaktersiz** | normal oku | "basim agriyor" → baş ağrısı = 1 |
| G11 | **Tıbbi terim** | karşılığı | dispne → nefes darlığı, vertigo → baş dönmesi, diyare → ishal, emezis → kusma, sefalji → baş ağrısı |
| G12 | **Sadece hastalık adı** (tanı), semptom anlatılmıyor | **0** | "Gastritim var", "astım hastasıyım", "grip oldum" |
| G13 | **Tahlil / rapor değeri** semptom değildir | **0** | "CRP yüksek çıktı", MR raporu metni |
| G14 | Mesajda **birden fazla kişi** varsa | şikâyeti anlatılan **herkesin** semptomu 1 | "Ben de oğlum da öksürüyoruz" → öksürük = 1 |

**G5 ile G3'ün sınırı:** Mesaj yazıldığında semptom hâlâ sürüyorsa 1, tamamen bittiyse 0.
"Ameliyattan sonra 2 gün kustum, şimdi iyiyim" → kusma = 0. "Kusmalar seyreldi" → 1.

**G12 istisnası:** *Migren* tanımı gereği baş ağrısı nöbetidir. "Migrenim var / migren ağrılarım oluyor" → baş ağrısı = 1
(G5'e göre "eskiden vardı" ise 0).

**G6 ayrıntısı:** Yan etki *soruluyorsa* (yaşanmıyorsa) 0, *yaşanıyorsa* 1. Doktorun söylediği olası
belirtiler ("doktor ateş yapabilir dedi") 0.

---

## 3. Semptom tanımları

### 3.1 `bas_agrisi` — Baş ağrısı
- **1:** Baş, kafa, alın, şakak ya da başın arkasında ağrı, zonklama, basınç, "çatlama"; migren (G12 istisnası).
- **0:** Boyun / ense ağrısı (başın kendisi söylenmiyorsa), yüz, diş, göz, kulak ağrısı. Baş dönmesi ayrı bir semptomdur.
- Örnek: "Kafam zonkluyor" → 1 · "Ensem tutuldu" → 0 · "Sinüslerim yüzünden alnım ağrıyor" → 1

### 3.2 `bulanti_kusma` — Bulantı / kusma
- **1:** Mide bulantısı, kusma, öğürme, "midem kalkıyor", "çıkaracak gibi oluyorum", bebeğin kusması.
- **0:** Reflü, ekşime, ağza acı su gelmesi, geğirme, iştahsızlık (bulantı söylenmiyorsa), bebeğin normal gaz çıkarması.
- Örnek: "Yemekten sonra midem bulanıyor" → 1 · "Ağzıma acı su geliyor" → 0 · "Midem altüst, kusacak gibiyim" → 1

### 3.3 `ates` — Ateş
- **1:** Ateş, yüksek ateş, ölçülen 37,5 °C ve üstü, "ateşi çıktı", "ateşi düşmüyor", "ateşler içinde yanıyor".
- **0:** Sıcak basması (menopoz), tek başına terleme / gece terlemesi, "vücudum ısınıyor" gibi belirsiz his (nota yaz).
- Örnek: "38,5 derece ateşi var" → 1 · "Ateş basmaları oluyor" → 0 · "Ateşi düştü, şimdi yok" → 0 (G5)

### 3.4 `oksuruk` — Öksürük
- **1:** Öksürük (kuru / balgamlı), öksürük nöbeti, "balgam çıkarıyorum" (öksürerek çıkarma).
- **0:** Sadece boğaz temizleme, gıcık hissi (öksürük söylenmiyorsa), "boğazıma akıntı / balgam geliyor" (geniz akıntısı).
- Örnek: "Gece öksürükten uyuyamıyor" → 1 · "Boğazımı temizlemeye çalışınca balgam geliyor" → 0

### 3.5 `karin_agrisi` — Karın ağrısı
- **1:** Karın, mide, göbek çevresi, alt karın ağrısı; sancı, kramp, kazınma, mide yanması; gaz sancısı; adet sancısı.
- **0:** Kasık ağrısı, böğür / bel ağrısı (böbrek), sadece şişkinlik ya da gaz (ağrı yoksa), göğüste yanma (reflü).
- Örnek: "Midem kazınıyor" → 1 · "Karnım şişiyor" → 0 · "Bebeğin gaz sancısı var" → 1

### 3.6 `ishal` — İshal
- **1:** İshal, sulu / cıvık dışkı, günde çok kez dışkılama, diyare.
- **0:** Kabızlık, tek başına "dışkı rengi değişti", kanlı dışkı (ishal söylenmiyorsa, nota yaz).
- Örnek: "Günde 5 kez sulu dışkılıyor" → 1 · "Kabızlık ve ishal arasında gidip geliyorum" → 1 (G2)

### 3.7 `bogaz_agrisi` — Boğaz ağrısı
- **1:** Boğaz ağrısı, yanması, yutkunurken acı / batma, "boğazım şişti ve acıyor".
- **0:** Sadece yumru / takılma hissi, sadece gıcık, ağrı söylenmeden bademcik şişliği, ses kısıklığı.
- Örnek: "Boğazımda ağrı ve yanma var" → 1 · "Boğazımda bir şey takılı gibi" → 0

### 3.8 `halsizlik` — Halsizlik / yorgunluk
- **1:** Halsizlik, yorgunluk, bitkinlik, genel güçsüzlük, enerjisizlik, "çabuk yoruluyorum", "hiç halim yok".
- **0:** Tek bir bölgede güç kaybı ("kolumda güç kaybı"), sadece uykusuzluk ya da uyku hali, isteksizlik / mutsuzluk (psikolojik).
- Örnek: "Sürekli yorgun ve bitkinim" → 1 · "Sol bacağımda güçsüzlük var" → 0

### 3.9 `bas_donmesi` — Baş dönmesi
- **1:** Baş dönmesi, sersemlik, dengesizlik hissi, vertigo, "etraf dönüyor", göz kararması, bayılacak gibi olma.
- **0:** Sadece bayılma olayı (öncesindeki his anlatılmıyorsa nota yaz), sadece taşıt tutması.
- Örnek: "Ayağa kalkınca gözlerim kararıyor" → 1 · "Başım dönüyor, düşecek gibi oluyorum" → 1

### 3.10 `nefes_darligi` — Nefes darlığı
- **1:** Nefes darlığı, nefes alamama / alma güçlüğü, soluk soluğa kalma, "nefesim yetmiyor", "göğsüm sıkışıyor, nefes alamıyorum", dispne.
- **0:** Sadece burun tıkanıklığı ("burnumdan nefes alamıyorum"), hırıltı (nefes darlığı söylenmiyorsa), horlama, apne (uykuda solunum durması).
- Örnek: "Merdiven çıkınca nefesim daralıyor" → 1 · "Burnum tıkalı, nefes alamıyorum" → 0

---

## 4. Sık karşılaşılan zor durumlar

| Durum | Karar |
|---|---|
| Mesaj kesik ya da yarım bitiyor | Sadece okuduğun kısma göre etiketle |
| Mesaj semptom değil, tahlil sonucu ya da randevu soruyor | Tüm semptomlar 0 |
| "Ateşi 37,2" (normal sınırda) | 0. Hasta "ateş" diyorsa 1 |
| "Midem bulanıyor ama kusmadım" | bulanti_kusma = 1 (bulantı var) |
| "Başım ağrımıyor ama dönüyor" | bas_agrisi = 0, bas_donmesi = 1 |
| "Öksürük, ateş, halsizlik yok; sadece boğazım ağrıyor" | Sadece bogaz_agrisi = 1 |
| "Gribal enfeksiyon geçirdim" (semptom yazılmamış) | 0 (G12) |
| Hamilelik bulantısı | 1 (gerçek semptom) |
| Bebek "ağlıyor, huzursuz" | 0. Karın ağrısı ancak "gaz sancısı / karnını tutuyor" gibi açıkça söylenirse 1 |

---

## 5. Pilot kararları

*Pilot etiketlemeden (100 mesaj, Sena ve Baha) sonra anlaşmazlık çıkan durumlar buraya eklenecek.*
Her karar için: mesaj id'si, semptom, verilen karar ve kısa gerekçe.

| id | semptom | karar | gerekçe |
|---|---|---|---|
| | | | |

---

## 6. Sürüm geçmişi
- **1.0:** İlk sürüm, Zenodo DoktorSitesi verisine göre yazıldı (pilot öncesi).
