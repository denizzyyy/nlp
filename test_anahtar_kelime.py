"""anahtar_kelime.py için örnek cümle testleri. Çalıştırma: python test_anahtar_kelime.py

Sözlüğü değiştirdikten sonra çalıştırın. Bir örnek bilerek değişiyorsa (yönerge güncellendi gibi) beklenen değeri burada da düzeltin.
"""

import sys

import anahtar_kelime as ak

ORNEKLER = [
    # Yönerge örnekleri
    ("3 gündür başım ağrıyor", {"bas_agrisi"}),
    ("Kafam zonkluyor", {"bas_agrisi"}),
    ("Midem kazınıyor", {"karin_agrisi"}),
    ("Bebeğin gaz sancısı var", {"karin_agrisi"}),
    ("Boğazımda ağrı ve yanma var", {"bogaz_agrisi"}),
    ("yutkunurken acıyor", {"bogaz_agrisi"}),
    ("Sürekli yorgun ve bitkinim", {"halsizlik"}),
    ("Ayağa kalkınca gözlerim kararıyor", {"bas_donmesi"}),
    ("Merdiven çıkınca nefesim daralıyor", {"nefes_darligi"}),
    ("38,5 derece oldu dün gece", {"ates"}),
    # Olumsuzluk (G4, G5) ve süreklilik (G3)
    ("Ateşim yok ama öksürüğüm geçmedi.", {"oksuruk"}),
    ("Öksürüğüm azaldı ama geçmedi", {"oksuruk"}),
    ("başım ağrımıyor", set()),
    ("kusmadı", set()),
    ("çocuk kusmadı ama ishal oldu", {"ishal"}),
    ("ishali geçti", set()),
    ("ateşi düştü şimdi iyi", set()),
    ("ateşi bir türlü düşmüyor", {"ates"}),
    ("kusmaları durmuyor", {"bulanti_kusma"}),
    ("baş ağrım hala iyileşmedi", {"bas_agrisi"}),
    # Soru / varsayım (G6)
    ("baş agrısı filan yaparmı", set()),
    ("Bu ilaç baş dönmesi yapar mı?", set()),
    ("ateş olabilir mi", set()),
    ("ateşi 38 normal mi", {"ates"}),
    ("ishali geçer mi", {"ishal"}),
    # Türkçe karaktersiz / bozuk yazım (G10)
    ("basim agriyor ve midem bulaniyor", {"bas_agrisi", "bulanti_kusma"}),
    ("halsızlık var oksuruyor isal oldu", {"halsizlik", "oksuruk", "ishal"}),
    ("karnağrısı olur", {"karin_agrisi"}),
    # Gerçek veride görülen yanlış eşleşmeler
    ("kusura bakmayin saygilar", set()),
    ("gözüm bulanık görüyor", set()),
    ("sağ böğürde ağrı var", set()),
    ("kışın olmaya başladı ağrıdan duramıyorum", set()),
    ("basınca ağrı oluyor", set()),
    ("bu ihale ile ilgili", set()),
    ("ateş düşürücü verdik", set()),
    ("romatizmal ateş teşhisi kondu", set()),
    ("ailevi akdeniz ateşi hastasıyım", set()),
    ("Burnum tıkalı, burnumdan nefes alamıyorum", set()),
    ("boyun ve baş agrısına dönüşüyor", {"bas_agrisi"}),
    # Yönerge v1.1 kuralları
    ("kafamda baskı var", {"bas_agrisi"}),
    ("bebeğim yediğini hemen çıkarıyor", {"bulanti_kusma"}),
    ("oğlumun sürekli boğazı kızarıyor", {"bogaz_agrisi"}),
    ("gece birden nefesim kesiliyor", {"nefes_darligi"}),
    ("ateşten çok korkuyorum", set()),
    ("iki yaşındayken ateşli havale geçirdi", set()),
    ("düzenli olarak balgam tükürüyorum", set()),
    ("mide kramplarım oluyor", {"karin_agrisi"}),
]

# Bilinen sınır: "başım" ile "dönüyor" arasında iki kelime olunca baş dönmesi yakalanmıyor.
# Kural tabanlı yöntemin zayıflığı olarak raporda örnek verilebilir; bu yüzden test dışında.
BILINEN_SINIRLAR = [
    ("Başım ağrımıyor ama dönüyor", {"bas_donmesi"}),
]

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    hata = 0
    for metin, beklenen in ORNEKLER:
        sonuc = {s for s, v in zip(ak.SEMPTOMLAR, ak.anahtar_kelime_etiketle(metin)) if v}
        if sonuc != beklenen:
            hata += 1
            print(f"HATA: {metin!r} → {sorted(sonuc)}, beklenen {sorted(beklenen)}")
    print(f"{len(ORNEKLER) - hata}/{len(ORNEKLER)} örnek doğru")
    sys.exit(1 if hata else 0)
