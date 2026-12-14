# Etiketleme Yönergesi — Grup 9

**Sorumlu:** Sena Çırak · **Sürüm:** 1.1 (pilot sonrası) · **Veri:** Zenodo 12770916, DoktorSitesi hasta soruları

Bu yönerge, test setindeki her mesaj için 10 semptomun her birine **1 (var)** ya da **0 (yok)**
yazarken herkesin aynı kararı vermesi için yazıldı. Pilot etiketlemede anlaşmazlık çıkan
örnekler en alttaki **"Pilot kararları"** bölümünde. v1.1'de eklenen kurallar **(v1.1)** ile işaretli.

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

**G12 istisnası (v1.1):** Tanı, yaşanan semptomu açıkça gerektiriyorsa ve mesaj bunun şu an
yaşandığını gösteriyorsa 1. Örnek: "solunum yetmezliği, oksijen saturasyonu düşük, oksijen
konsantratörü kullanıyor" → nefes_darligi = 1 (pilot 37513). Sadece "astım hastasıyım" → 0 (G12 geçerli).

**G6 ayrıntısı:** Yan etki *soruluyorsa* (yaşanmıyorsa) 0, *yaşanıyorsa* 1. Doktorun söylediği olası
belirtiler ("doktor ateş yapabilir dedi") 0.

---

## 3. Semptom tanımları

### 3.1 `bas_agrisi` — Baş ağrısı
- **1:** Baş, kafa, alın, şakak ya da başın arkasında ağrı, zonklama, basınç, "çatlama"; migren (G12 istisnası).
- **0:** Boyun / ense ağrısı (başın kendisi söylenmiyorsa), yüz, diş, göz, kulak ağrısı. Baş dönmesi ayrı bir semptomdur.
- Örnek: "Kafam zonkluyor" → 1 · "Ensem tutuldu" → 0 · "Sinüslerim yüzünden alnım ağrıyor" → 1
- **(v1.1)** Ağrı ya da baskının **başta** olduğu açık değilse 0. Kelime yığını içinde geçen tek "kafa"
  (ör. "boğazda acı kafa boğazda baskı") → 0 (pilot 12419). "Kafamda baskı var" → 1.

### 3.2 `bulanti_kusma` — Bulantı / kusma
- **1:** Mide bulantısı, kusma, öğürme, "midem kalkıyor", "çıkaracak gibi oluyorum", bebeğin kusması.
- **0:** Reflü, ekşime, ağza acı su gelmesi, geğirme, iştahsızlık (bulantı söylenmiyorsa), bebeğin normal gaz çıkarması.
- Örnek: "Yemekten sonra midem bulanıyor" → 1 · "Ağzıma acı su geliyor" → 0 · "Midem altüst, kusacak gibiyim" → 1
- **(v1.1)** Bebeğin "yediğini çıkarması" kusmadır → 1 (pilot 17771). Öksürüğün ya da başka bir semptomun
  yol açtığı kusma da 1: "balgam kusma yaptırıyor", "baş ağrısı bulantıya sebep oluyor" (pilot 26469, 36748).
- **(v1.1)** Balgam, kan ya da tükürük **tükürmek** kusma değildir → 0 (pilot 40522).
- **(v1.1)** Mide ağrısı, gastrit, gaz **tek başına** bulantı sayılmaz; "bulantı" ya da kusma açıkça söylenmeli.

### 3.3 `ates` — Ateş
- **1:** Ateş, yüksek ateş, ölçülen 37,5 °C ve üstü, "ateşi çıktı", "ateşi düşmüyor", "ateşler içinde yanıyor".
- **0:** Sıcak basması (menopoz), tek başına terleme / gece terlemesi, "vücudum ısınıyor" gibi belirsiz his (nota yaz).
- Örnek: "38,5 derece ateşi var" → 1 · "Ateş basmaları oluyor" → 0 · "Ateşi düştü, şimdi yok" → 0 (G5)
- **(v1.1)** Ateşten **korkmak**, "çok sık hasta oluyor" ya da geçmişteki ateşli havale → 0 (G5, G6; pilot 11528).
- **(v1.1)** Mesajın konusu olan **yakın dönemdeki atakta** ateş yaşandıysa (ör. "en son ... ateş ... ilerledi,
  acilde iğne vurdular, sonuçları bekliyorum") → 1 (G1; pilot 12419).
- **(v1.1)** Uzun mesajlarda tahlil değerlerinin arasında geçen "ateş devam ediyor" gibi cümleleri atlama (pilot 41066).

### 3.4 `oksuruk` — Öksürük
- **1:** Öksürük (kuru / balgamlı), öksürük nöbeti, "balgam çıkarıyorum" (öksürerek çıkarma).
- **0:** Sadece boğaz temizleme, gıcık hissi (öksürük söylenmiyorsa), "boğazıma akıntı / balgam geliyor" (geniz akıntısı).
- Örnek: "Gece öksürükten uyuyamıyor" → 1 · "Boğazımı temizlemeye çalışınca balgam geliyor" → 0
- **(v1.1)** "Düzenli olarak balgam tükürüyorum" (öksürük söylenmiyor) → 0 (pilot 40522).

### 3.5 `karin_agrisi` — Karın ağrısı
- **1:** Karın, mide, göbek çevresi, alt karın ağrısı; sancı, kramp, kazınma, mide yanması; gaz sancısı; adet sancısı.
- **0:** Kasık ağrısı, böğür / bel ağrısı (böbrek), sadece şişkinlik ya da gaz (ağrı yoksa), göğüste yanma (reflü).
- Örnek: "Midem kazınıyor" → 1 · "Karnım şişiyor" → 0 · "Bebeğin gaz sancısı var" → 1
- **(v1.1)** "Mide kramplarım oluyor" → 1 (pilot 40522). "Nefes alırken karnının sağında ve solunda ağrı" → 1 (pilot 41066).
- **(v1.1)** Ağrı olmayan garip hisler ("karnımın içinde bir şey sürünüyor gibi") → 0 (pilot 32159).
- **(v1.1)** Sağ/sol bel, böbrek bölgesi, sırta vuran ağrı → 0 (pilot 14446).

### 3.6 `ishal` — İshal
- **1:** İshal, sulu / cıvık dışkı, günde çok kez dışkılama, diyare.
- **0:** Kabızlık, tek başına "dışkı rengi değişti", kanlı dışkı (ishal söylenmiyorsa, nota yaz).
- Örnek: "Günde 5 kez sulu dışkılıyor" → 1 · "Kabızlık ve ishal arasında gidip geliyorum" → 1 (G2)

### 3.7 `bogaz_agrisi` — Boğaz ağrısı
- **1:** Boğaz ağrısı, yanması, yutkunurken acı / batma, "boğazım şişti ve acıyor".
- **0:** Sadece yumru / takılma hissi, sadece gıcık, ağrı söylenmeden bademcik şişliği, ses kısıklığı.
- Örnek: "Boğazımda ağrı ve yanma var" → 1 · "Boğazımda bir şey takılı gibi" → 0
- **(v1.1)** Reflü/mide mesajlarında da "boğazımda yanma" → 1 (pilot 26203). Göğüste yanma hâlâ 0.
- **(v1.1)** Tekrarlayan **boğaz kızarması** ("sürekli boğazı kızarıyor") → 1 (pilot 11528). Ağrı söylenmeden
  sadece bademcik **şişliği** hâlâ 0.

### 3.8 `halsizlik` — Halsizlik / yorgunluk
- **1:** Halsizlik, yorgunluk, bitkinlik, genel güçsüzlük, enerjisizlik, "çabuk yoruluyorum", "hiç halim yok".
- **0:** Tek bir bölgede güç kaybı ("kolumda güç kaybı"), sadece uykusuzluk ya da uyku hali, isteksizlik / mutsuzluk (psikolojik).
- Örnek: "Sürekli yorgun ve bitkinim" → 1 · "Sol bacağımda güçsüzlük var" → 0
- **(v1.1)** Belirli bir **efor ya da işe bağlı**, olağan sayılabilecek yorgunluk ("işim ayakta, yoruluyorum") → 0 (pilot 20571).
  Kendiliğinden ya da yeni başlamış "çabuk yorulma", "güçsüzlük oluyor" → 1 (pilot 26209).

### 3.9 `bas_donmesi` — Baş dönmesi
- **1:** Baş dönmesi, sersemlik, dengesizlik hissi, vertigo, "etraf dönüyor", göz kararması, bayılacak gibi olma.
- **0:** Sadece bayılma olayı (öncesindeki his anlatılmıyorsa nota yaz), sadece taşıt tutması.
- Örnek: "Ayağa kalkınca gözlerim kararıyor" → 1 · "Başım dönüyor, düşecek gibi oluyorum" → 1

### 3.10 `nefes_darligi` — Nefes darlığı
- **1:** Nefes darlığı, nefes alamama / alma güçlüğü, soluk soluğa kalma, "nefesim yetmiyor", "göğsüm sıkışıyor, nefes alamıyorum", dispne.
- **0:** Sadece burun tıkanıklığı ("burnumdan nefes alamıyorum"), hırıltı (nefes darlığı söylenmiyorsa), horlama, apne (uykuda solunum durması).
- Örnek: "Merdiven çıkınca nefesim daralıyor" → 1 · "Burnum tıkalı, nefes alamıyorum" → 0
- **(v1.1)** "Birden nefesim kesiliyor" → 1 (pilot 40863).
- **(v1.1)** "Nefes alışverişinde hızlanma" (nefes alamama söylenmiyor) → 0 (pilot 26209).
- **(v1.1)** Solunum yetmezliği + oksijen desteği → 1 (G12 istisnası; pilot 37513).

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

Pilot: 100 mesaj, Sena ve Baha birbirine danışmadan etiketledi (14 Aralık 2026).

**Uyum:** ortalama (macro) κ = 0,719 · havuzlanmış (micro) κ = 0,711 · 100 mesajın 86'sında tam uyum.
En zayıf semptomlar: bulanti_kusma κ = 0,22 · nefes_darligi κ = 0,56 · ates κ = 0,56.
Ayrıntı: `sonuclar/kappa_pilot.csv`. 23 anlaşmazlık (14 mesaj) toplantıda karara bağlandı:
`etiketleme/pilot_anlasmazliklar.csv` → `etiketleme/pilot_UZLASI.csv`.

| id | semptom | Sena | Baha | karar | gerekçe |
|---|---|---|---|---|---|
| 26209 | bulantı/kusma | 1 | 0 | **0** | Mesajda bulantı/kusma geçmiyor. |
| 26209 | halsizlik | 0 | 1 | **1** | "Çabuk yorulma" yaşanıyor (3.8, G8: annenin şikâyeti). |
| 26209 | nefes darlığı | 1 | 0 | **0** | "Nefes alışverişinde hızlanma" nefes darlığı olarak söylenmemiş; hızlı nefes ≠ nefes alamama. |
| 40522 | bulantı/kusma | 1 | 0 | **0** | Mesajda bulantı/kusma geçmiyor; kan/balgam tükürmek kusma değil. |
| 40522 | öksürük | 1 | 0 | **0** | Sadece balgam tükürme var, öksürük söylenmiyor (3.4). |
| 40522 | karın ağrısı | 0 | 1 | **1** | "Mide ağrıları ve kramplar" tekrarlıyor (3.5, G2). |
| 12419 | baş ağrısı | 1 | 0 | **0** | Ağrı ya da baskının başta olduğu açık değil ("boğazda acı kafa boğazda baskı"); belirsiz tek "kafa" → 0 (3.1, v1.1). |
| 12419 | ateş | 0 | 1 | **1** | Son alerji atağında ateş yaşanmış ve yakın dönemde (G1). |
| 36748 | bulantı/kusma | 0 | 1 | **1** | Baş ağrısı "bulantı ve kusmaya sebep oluyor", tekrarlayan (G2). |
| 32159 | karın ağrısı | 1 | 0 | **0** | "Bir şey sürünüyor gibi" his; ağrı söylenmiyor. Bulantı/kusma da olumsuzlanmış (G4). |
| 26203 | bulantı/kusma | 0 | 1 | **1** | "Bulantı hissi" mide ağrısıyla birlikte yaşanıyor (3.2). |
| 26203 | boğaz ağrısı | 1 | 0 | **1** | "Boğazımda yanma" var; yanma boğaz ağrısı sayılır (3.7). |
| 41066 | ateş | 0 | 1 | **1** | Ateş devam ediyor, en fazla 38,5 (3.3, G8). |
| 41066 | karın ağrısı | 0 | 1 | **1** | Karnın sağ ve sol kısmında nefes alırken ağrı anlatılıyor (3.5). |
| 37513 | boğaz ağrısı | 1 | 0 | **0** | Mesajda boğaz ağrısı geçmiyor. |
| 37513 | nefes darlığı | 1 | 0 | **1** | Solunum yetmezliği + düşük oksijen + oksijen cihazı kullanımı yaşanan nefes darlığını gösteriyor (G12 istisnası, v1.1). |
| 40863 | nefes darlığı | 0 | 1 | **1** | "Birden nefesim kesiliyor" diyor (3.10, G8: kardeşin şikâyeti). |
| 20571 | halsizlik | 0 | 1 | **0** | Yorgunluk ayakta çalışmaya bağlı, olağan efor yorgunluğu; genel halsizlik değil (3.8, v1.1). |
| 26469 | bulantı/kusma | 0 | 1 | **1** | Balgam "öksürük ve kusma yaptırıyor", 2-3 aydır sürüyor (G2, G8). |
| 11528 | ateş | 0 | 1 | **0** | Şu an ateş yok; ateşten korkma (G6) ve geçmiş ateşli havale (G5). |
| 11528 | boğaz ağrısı | 1 | 0 | **1** | Sürekli tekrarlayan boğaz kızarması 1 sayıldı (3.7, v1.1; G2). |
| 14446 | karın ağrısı | 1 | 0 | **0** | Ağrı sağ bel/böbrek bölgesinde; bel/böğür ağrısı karın ağrısı sayılmaz (3.5). |
| 17771 | bulantı/kusma | 0 | 1 | **1** | Bebek "yediğini çıkarıyor": bebeğin kusması (3.2), ilaçla yaşanan yan etki (G7). |

**v1.1'e geçen genel kurallar** (yukarıdaki semptom tanımlarında **(v1.1)** ile işaretli):
- Mide ağrısı/gaz tek başına bulantı değildir; bebeğin "yediğini çıkarması" kusmadır; tükürmek kusma değildir.
- Ateş korkusu ve geçmiş ateşli havale 0; yakın dönemdeki atakta yaşanan ateş 1.
- Bel/böbrek bölgesi ağrısı ve ağrısız garip hisler karın ağrısı değildir.
- Tekrarlayan boğaz kızarması boğaz ağrısı sayılır; reflüde boğazda yanma da 1.
- İşe/efora bağlı olağan yorgunluk halsizlik değildir; kendiliğinden "çabuk yorulma" halsizliktir.
- Nefes alışverişinde hızlanma tek başına nefes darlığı değildir; G12'ye solunum yetmezliği + oksijen desteği istisnası eklendi.

---

## 6. Sürüm geçmişi
- **1.0:** İlk sürüm, Zenodo DoktorSitesi verisine göre yazıldı (pilot öncesi).
- **1.1:** Pilot sonrası (14 Aralık 2026). 23 pilot kararı, G12 istisnası ve 3.1, 3.2, 3.3, 3.4, 3.5, 3.7, 3.8, 3.10'a ek kurallar. Test etiketlemesi bu sürüme göre yapılır.
