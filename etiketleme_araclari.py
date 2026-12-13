"""
Grup 9 · Etiketleme araçları (Sena)

02_etiketleme_Sena_v2.ipynb bu modülü kullanır. Drive'da `ortak.py`'nin yanına koyun.
Yerelde de çalışır: `python etiketleme_araclari.py --yardim`.

Veri kaynağı: Zenodo 12770916 — "Türkçe Tıbbi Soru-Cevap Veri Seti" (DoktorSitesi.com, CC-BY-4.0).
Sadece hastanın yazdığı `question_content` alanı kullanılır; doktor cevabı (`question_answer`) kullanılmaz.
"""
import html
import os
import re
import warnings

import numpy as np
import pandas as pd

# --- Semptom şeması: ortak.py varsa oradan alınır, böylece tüm notebook'lar aynı listeyi kullanır.
try:
    import ortak
    SEMPTOMLAR = list(ortak.SEMPTOMLAR)
    TEMEL_SUTUNLAR = list(getattr(ortak, "TEMEL_SUTUNLAR", ["id", "kaynak", "metin"]))
except ImportError:
    ortak = None
    SEMPTOMLAR = ["bas_agrisi", "bulanti_kusma", "ates", "oksuruk", "karin_agrisi",
                  "ishal", "bogaz_agrisi", "halsizlik", "bas_donmesi", "nefes_darligi"]
    TEMEL_SUTUNLAR = ["id", "kaynak", "metin"]

SEMPTOM_ADLARI = {
    "bas_agrisi": "Baş ağrısı", "bulanti_kusma": "Bulantı / kusma", "ates": "Ateş",
    "oksuruk": "Öksürük", "karin_agrisi": "Karın ağrısı", "ishal": "İshal",
    "bogaz_agrisi": "Boğaz ağrısı", "halsizlik": "Halsizlik / yorgunluk",
    "bas_donmesi": "Baş dönmesi", "nefes_darligi": "Nefes darlığı",
}
NOT_SUTUNU = "not"  # etiketleyicinin emin olmadığı durumlar için serbest not (test_altin'e girmez)

ZENODO_URL = "https://zenodo.org/api/records/12770916/files/train-00000-of-00001.parquet/content"

# Semptom içeren soruların yoğun olduğu klinik uzmanlıklar (önek eşleşmesi).
# Filtre anahtar kelimeye değil uzmanlığa dayanır; böylece test seti anahtar kelime yöntemini kayırmaz.
# Veteriner, jinekoloji, estetik, ortopedi, diş vb. çıkarılır (10 semptom bu alanlarda çok seyrek).
ILGILI_UZMANLIK_ONEKLERI = (
    "dahiliye-ve-ic-hastaliklari", "romatoloji-dahiliye", "tibbi-onkoloji-dahiliye",
    "cocuk-sagligi-ve-hastaliklari", "gogus-hastaliklari", "noroloji",
    "kulak-burun-bogaz", "enfeksiyon-hastaliklari", "kardiyoloji",
    "aile-hekimligi", "acil-tip",
)


# ---------------------------------------------------------------------------
# 1) Veri hazırlığı (Deniz'in 01 notebook'undaki temizleme kuralları + Zenodo okuma)
# ---------------------------------------------------------------------------
MASKELER = [  # 01_veri_toplama_Deniz ile aynı + doktor ismi
    (r"\S+@\S+\.\S+", "[EPOSTA]"),
    (r"https?://\S+|www\.\S+", "[LINK]"),
    (r"(?<!\d)\d{11}(?!\d)", "[TCKN]"),
    (r"(\+90|0)?\s*\(?5\d{2}\)?[\s-]*\d{3}[\s-]*\d{2}[\s-]*\d{2}", "[TELEFON]"),
    (r"@\w+", "[KULLANICI]"),
    # "Dr. Savcı", "Dr.Ayşe Yılmaz", "Prof. Dr. Ali" → [DOKTOR]
    (r"\b(?:Prof|Doç|Op|Uzm|Dr)\.?\s*(?:Dr\.?\s*)?[A-ZÇĞİÖŞÜ][a-zçğıöşü]+(?:\s+[A-ZÇĞİÖŞÜ][a-zçğıöşü]+)?",
     "[DOKTOR]"),
    # küçük harfli, noktalı unvan: "doç.dr.ayşe" → [DOKTOR] ("dr. bey", "dr. hocam" hariç).
    # Sadece ilk kelime maskelenir; soyadını tahmin etmeye çalışmak semptom kelimesini yutabilir.
    # Kalan isimleri etiketleyiciler elle [ISIM] yapar (yönerge 1.5).
    (r"\b(?i:prof|doç|op|uzm|dr)\.\s*(?:(?i:dr)\.\s*)?(?!(?i:bey|hanım|hocam)\b)[a-zçğıöşü]{2,}", "[DOKTOR]"),
]


def anonimlestir(metin):
    for desen, maske in MASKELER:
        metin = re.sub(desen, maske, metin)
    return metin


def temizle(df, min_kelime=4, max_kelime=300):
    df = df.copy()
    # html.unescape: Zenodo metinlerinde "&#061;", "&quot;" gibi HTML kodları var.
    df["metin"] = (df["metin"].astype(str).map(html.unescape).map(anonimlestir)
                   .str.replace(r"\s+", " ", regex=True).str.strip())
    kelime = df["metin"].str.split().str.len()
    df = df[(kelime >= min_kelime) & (kelime <= max_kelime)]
    df = df.drop_duplicates(subset="metin")
    return df.reset_index(drop=True)


def zenodo_oku(parquet_yolu, sadece_ilgili=True):
    """Zenodo parquet → ham tablo (kaynak, metin). `kaynak` = doktorsitesi/<uzmanlık>."""
    z = pd.read_parquet(parquet_yolu, columns=["doctor_speciality", "question_content"])
    if sadece_ilgili:
        z = z[z["doctor_speciality"].str.startswith(ILGILI_UZMANLIK_ONEKLERI)]
    return pd.DataFrame({"kaynak": "doktorsitesi/" + z["doctor_speciality"].astype(str),
                         "metin": z["question_content"].astype(str)}).reset_index(drop=True)


def test_ve_havuz_ayir(ham, test_boyutu=600, seed=42):
    """01 notebook'undaki bölme: temizle → id ver → 600 test / kalan eğitim havuzu."""
    temiz = temizle(ham)
    temiz.insert(0, "id", range(1, len(temiz) + 1))
    for c in TEMEL_SUTUNLAR:  # ortak.TEMEL_SUTUNLAR'da Zenodo'da olmayan sütun (ör. url) varsa boş aç
        if c not in temiz.columns:
            temiz[c] = ""
    for s in SEMPTOMLAR:
        temiz[s] = pd.NA
    test = temiz.sample(n=min(test_boyutu, len(temiz)), random_state=seed)
    havuz = temiz.drop(test.index)
    sutunlar = TEMEL_SUTUNLAR + SEMPTOMLAR
    assert not set(test["id"]) & set(havuz["id"]), "Test ve havuz kesişiyor!"
    return test[sutunlar].reset_index(drop=True), havuz[sutunlar].reset_index(drop=True)


# ---------------------------------------------------------------------------
# 2) 6. hafta: semptom sıklığı (listenin veriye uygunluğunu kontrol için, KABA tahmin)
# ---------------------------------------------------------------------------
KABA_DESENLER = {  # Türkçe karaktersiz yazımı da yakalar; sadece sıklık tahmini içindir, etiket değildir
    "bas_agrisi": r"(baş|bas|kafa)\w*\s+(ağr|agr|zonk|çatl|catl)|migren",
    "bulanti_kusma": r"bulan|\bkus[mtau]|öğür|ogur",
    "ates": r"\bateş|\bates\b|\bates[ii]|humma",
    "oksuruk": r"öksür|oksur|balgam",
    "karin_agrisi": r"(karın|karn|karin|mide)\w*\s+(ağr|agr|kramp|kazın|sanc)|karın\s+sanc",
    "ishal": r"ishal",
    "bogaz_agrisi": r"(boğaz|bogaz)\w*\s+(ağr|agr|yan|acı|aci|şiş|kaşın)",
    "halsizlik": r"halsiz|yorgun|bitkin|\bdermansız",
    "bas_donmesi": r"(baş|bas)\w*\s+(dön|don)|sersem|vertigo",
    "nefes_darligi": r"nefes\w*\s+(dar|alam|almakta\s+zorl)|solunum\s+sıkıntı",
}
ADAY_DESENLER = {  # listede olmayan ama sık geçebilecek semptomlar (karşılaştırma için)
    "gogus_agrisi": r"göğs\w*\s+(ağr|agr|sıkış)|gögüs\w*\s+ağr|göğüs\w*\s+ağr",
    "carpinti": r"çarpıntı|carpinti",
    "uyusma": r"uyuş|uyus|karıncalan",
    "kabizlik": r"kabız|kabiz",
    "burun_akintisi": r"burun\w*\s+(akı|tıkan|aki)|nezle",
    "kasinti": r"kaşın|kasin",
    "bel_sirt_agrisi": r"(bel|sırt)\w*\s+(ağr|agr)",
}


def semptom_sikliklari(metinler, desenler=None):
    desenler = desenler or {**KABA_DESENLER, **ADAY_DESENLER}
    n = pd.Series(metinler).astype(str).str.lower()
    satir = []
    for ad, desen in desenler.items():
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", UserWarning)  # "match groups" uyarısı
            var = n.str.contains(desen, regex=True)
        satir.append({"semptom": ad, "listede": ad in SEMPTOMLAR,
                      "mesaj_sayisi": int(var.sum()), "oran_%": round(100 * var.mean(), 2)})
    return pd.DataFrame(satir).sort_values("mesaj_sayisi", ascending=False).reset_index(drop=True)


# ---------------------------------------------------------------------------
# 3) 7. ve 8. hafta: etiketleme dosyaları
# ---------------------------------------------------------------------------
def _bos_etiket_tablosu(df):
    t = df[TEMEL_SUTUNLAR].copy()
    for s in SEMPTOMLAR:
        t[s] = ""
    t[NOT_SUTUNU] = ""
    return t


def etiketleme_dosyalari_olustur(test, klasor, pilot_n=100,
                                 pilot_etiketleyiciler=("Sena", "Baha"),
                                 etiketleyiciler=("Deniz", "Sena", "Can", "Kagan", "Baha")):
    """pilot_<kisi>.csv (ilk 100, iki kişi aynı mesajlar) ve test_<kisi>.csv (kalan 500, 100'er)."""
    os.makedirs(klasor, exist_ok=True)
    olusan = []

    def yaz(df, yol):
        if os.path.exists(yol):
            print("Zaten var, üzerine yazılmadı:", yol)
        else:
            _bos_etiket_tablosu(df).to_csv(yol, index=False)
            olusan.append(yol)
            print(f"Oluşturuldu ({len(df)} mesaj):", yol)

    pilot = test.iloc[:pilot_n]
    for kisi in pilot_etiketleyiciler:
        yaz(pilot, f"{klasor}/pilot_{kisi}.csv")

    kalan = test.iloc[pilot_n:].reset_index(drop=True)
    for kisi, parca in zip(etiketleyiciler, np.array_split(kalan.index, len(etiketleyiciler))):
        yaz(kalan.loc[parca], f"{klasor}/test_{kisi}.csv")
    return olusan


def etiket_oku(yol):
    """Etiketlenmiş dosyayı okur, eksik/hatalı hücreleri satır numarasıyla bildirir."""
    df = pd.read_csv(yol, encoding="utf-8-sig")
    eksik = [s for s in ["id"] + SEMPTOMLAR if s not in df.columns]
    if eksik:
        raise ValueError(f"{yol}: sütun eksik → {eksik}")
    sorunlar = []
    for s in SEMPTOMLAR:
        sayi = pd.to_numeric(df[s], errors="coerce")
        hatali = ~sayi.isin([0, 1])
        for i in df.index[hatali]:
            deger = "boş" if pd.isna(df.at[i, s]) else repr(str(df.at[i, s]))
            sorunlar.append(f"id={df.at[i, 'id']} {s}={deger}")
        df[s] = sayi
    if sorunlar:
        ozet = "\n  ".join(sorunlar[:20]) + ("\n  ..." if len(sorunlar) > 20 else "")
        raise ValueError(f"{yol}: {len(sorunlar)} hücre boş ya da 0/1 değil:\n  {ozet}")
    df[SEMPTOMLAR] = df[SEMPTOMLAR].astype(int)
    if not df["id"].is_unique:
        raise ValueError(f"{yol}: aynı id birden fazla kez var")
    return df


# ---------------------------------------------------------------------------
# 4) Uyum ölçümü (Cohen's kappa)
# ---------------------------------------------------------------------------
def _kappa(x, y):
    x, y = np.asarray(x), np.asarray(y)
    po = (x == y).mean()
    pe = x.mean() * y.mean() + (1 - x.mean()) * (1 - y.mean())
    if pe == 1:  # iki kişi de hep aynı sınıfı vermiş → kappa tanımsız
        return np.nan
    return (po - pe) / (1 - pe)


def kappa_raporu(a, b, az_pozitif=5):
    """İki etiketleyicinin tablosunu id üzerinden eşler; semptom başına kappa ve uyum.

    - İki kişi de hiç pozitif vermediyse kappa tanımsızdır (NaN) ve ortalamaya katılmaz.
      (Eski sürüm bu durumda 1.0 yazıyordu; bu, ortalamayı yapay olarak şişirir.)
    - Pozitif sayısı azsa kappa çok oynaktır; `uyari` sütunu bunu işaretler.
    """
    a = a.set_index("id")
    b = b.set_index("id")
    ortak_id = a.index.intersection(b.index)
    if len(ortak_id) < len(a) or len(ortak_id) < len(b):
        print(f"Uyarı: {len(a)} / {len(b)} mesajın sadece {len(ortak_id)} tanesi iki dosyada da var.")
    a, b = a.loc[ortak_id], b.loc[ortak_id]

    satirlar = []
    for s in SEMPTOMLAR:
        k = _kappa(a[s], b[s])
        poz = max(int(a[s].sum()), int(b[s].sum()))
        uyari = "pozitif yok, tanımsız" if np.isnan(k) else ("az pozitif, oynak" if poz < az_pozitif else "")
        satirlar.append({"semptom": s, "kappa": None if np.isnan(k) else round(float(k), 3),
                         "uyum_%": round(100 * float((a[s] == b[s]).mean()), 1),
                         "A_pozitif": int(a[s].sum()), "B_pozitif": int(b[s].sum()),
                         "anlasmazlik": int((a[s] != b[s]).sum()), "uyari": uyari})
    rapor = pd.DataFrame(satirlar)

    tum_a, tum_b = a[SEMPTOMLAR].to_numpy().ravel(), b[SEMPTOMLAR].to_numpy().ravel()
    ozet = {
        "mesaj": len(ortak_id),
        "ortalama_kappa (macro)": round(float(rapor["kappa"].dropna().mean()), 3),
        "havuzlanmis_kappa (micro)": round(float(_kappa(tum_a, tum_b)), 3),
        "tam_uyumlu_mesaj_%": round(100 * float((a[SEMPTOMLAR] == b[SEMPTOMLAR]).all(axis=1).mean()), 1),
    }
    return rapor, ozet, a.reset_index(), b.reset_index()


def kappa_yorumu(k):
    if k is None or (isinstance(k, float) and np.isnan(k)):
        return "tanımsız"
    if k > 0.8:
        return "çok iyi"
    if k >= 0.6:
        return "iyi"
    if k >= 0.4:
        return "orta: tanımı netleştirin"
    return "zayıf: yönerge belirsiz"


def anlasmazlik_tablosu(a, b, ad_a="A", ad_b="B"):
    """Toplantıda konuşmak için uzun biçimli tablo: her (mesaj, semptom) anlaşmazlığı bir satır.
    `karar` sütununa uzlaşılan değeri (0/1), `gerekce`ye kısa açıklamayı yazın."""
    a = a.set_index("id")
    b = b.set_index("id").loc[a.index]
    satir = []
    for i in a.index:
        for s in SEMPTOMLAR:
            if a.at[i, s] != b.at[i, s]:
                satir.append({"id": i, "semptom": s, ad_a: int(a.at[i, s]), ad_b: int(b.at[i, s]),
                              "karar": "", "gerekce": "", "metin": a.at[i, "metin"]})
    return pd.DataFrame(satir, columns=["id", "semptom", ad_a, ad_b, "karar", "gerekce", "metin"])


def uzlasi_olustur(a, anlasmazliklar):
    """A'nın tablosundan başlar, anlaşmazlık satırlarındaki `karar`ı uygular.
    Karar sütunu boş satır kalırsa hata verir."""
    uz = a.set_index("id").copy()
    karar = pd.to_numeric(anlasmazliklar["karar"], errors="coerce")
    bos = anlasmazliklar[~karar.isin([0, 1])]
    if len(bos):
        raise ValueError(f"{len(bos)} anlaşmazlıkta karar boş/hatalı: "
                         + ", ".join(f"{r.id}/{r.semptom}" for r in bos.head(10).itertuples()))
    for r, k in zip(anlasmazliklar.itertuples(), karar):
        uz.at[r.id, r.semptom] = int(k)
    return uz.reset_index()


# ---------------------------------------------------------------------------
# 5) Birleştirme → test_altin.csv
# ---------------------------------------------------------------------------
def altin_birlestir(klasor, etiketleyiciler=("Deniz", "Sena", "Can", "Kagan", "Baha"),
                    test_etiketsiz=None):
    parcalar = [etiket_oku(f"{klasor}/pilot_UZLASI.csv")]
    parcalar += [etiket_oku(f"{klasor}/test_{k}.csv") for k in etiketleyiciler]
    altin = pd.concat(parcalar, ignore_index=True)
    altin = altin[TEMEL_SUTUNLAR + SEMPTOMLAR]
    assert altin["id"].is_unique, "Aynı mesaj iki kez etiketlenmiş!"
    assert altin[SEMPTOMLAR].isin([0, 1]).all().all(), "Etiketler sadece 0/1 olmalı"
    if test_etiketsiz is not None:
        eksik = set(test_etiketsiz["id"]) - set(altin["id"])
        fazla = set(altin["id"]) - set(test_etiketsiz["id"])
        assert not eksik, f"{len(eksik)} test mesajı etiketlenmemiş: {sorted(eksik)[:10]}"
        assert not fazla, f"Test setinde olmayan {len(fazla)} id var: {sorted(fazla)[:10]}"
    return altin


def altin_ozeti(altin):
    poz = altin[SEMPTOMLAR].sum()
    return pd.DataFrame({
        "semptom": [SEMPTOM_ADLARI[s] for s in SEMPTOMLAR],
        "pozitif": poz.values.astype(int),
        "oran_%": (100 * poz / len(altin)).round(1).values,
    }).sort_values("pozitif", ascending=False).reset_index(drop=True)


# ---------------------------------------------------------------------------
# Komut satırı (yerel kullanım)
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    import argparse

    p = argparse.ArgumentParser(description="Grup 9 etiketleme araçları",
                                add_help=False)
    p.add_argument("-h", "--yardim", action="help", help="Bu yardımı göster")
    alt = p.add_subparsers(dest="komut", required=True)

    h = alt.add_parser("hazirla", help="Zenodo parquet → data/ + etiketleme/ dosyaları")
    h.add_argument("parquet")
    h.add_argument("--proje", default=".")

    k = alt.add_parser("kappa", help="İki pilot dosyası için kappa + anlaşmazlık tablosu")
    k.add_argument("dosya_a")
    k.add_argument("dosya_b")
    k.add_argument("--anlasmazlik", default=None, help="anlaşmazlık CSV'sinin yazılacağı yol")

    u = alt.add_parser("uzlasi", help="Anlaşmazlık kararları → pilot_UZLASI.csv")
    u.add_argument("dosya_a")
    u.add_argument("anlasmazlik")
    u.add_argument("cikti")

    b = alt.add_parser("birlestir", help="pilot_UZLASI + test_* → data/test_altin.csv")
    b.add_argument("--proje", default=".")

    arg = p.parse_args()

    if arg.komut == "hazirla":
        os.makedirs(f"{arg.proje}/data", exist_ok=True)
        ham = zenodo_oku(arg.parquet)
        test, havuz = test_ve_havuz_ayir(ham)
        test.to_csv(f"{arg.proje}/data/test_etiketsiz.csv", index=False)
        havuz.to_csv(f"{arg.proje}/data/egitim_havuzu.csv", index=False)
        print(f"ilgili uzmanlık: {len(ham)}  test: {len(test)}  eğitim havuzu: {len(havuz)}")
        etiketleme_dosyalari_olustur(test, f"{arg.proje}/etiketleme")
    elif arg.komut == "kappa":
        rapor, ozet, a, b = kappa_raporu(etiket_oku(arg.dosya_a), etiket_oku(arg.dosya_b))
        rapor["yorum"] = rapor["kappa"].map(kappa_yorumu)
        print(rapor.to_string(index=False))
        print(ozet)
        if arg.anlasmazlik:
            def ad(yol):  # etiketleme/pilot_Sena.csv → Sena
                return os.path.splitext(os.path.basename(yol))[0].split("_")[-1]
            anlasmazlik_tablosu(a, b, ad(arg.dosya_a), ad(arg.dosya_b)).to_csv(arg.anlasmazlik, index=False)
            print("Anlaşmazlıklar:", arg.anlasmazlik)
    elif arg.komut == "uzlasi":
        uz = uzlasi_olustur(etiket_oku(arg.dosya_a), pd.read_csv(arg.anlasmazlik, encoding="utf-8-sig"))
        uz.to_csv(arg.cikti, index=False)
        print("Kaydedildi:", arg.cikti)
    elif arg.komut == "birlestir":
        test = pd.read_csv(f"{arg.proje}/data/test_etiketsiz.csv")
        altin = altin_birlestir(f"{arg.proje}/etiketleme", test_etiketsiz=test)
        altin.to_csv(f"{arg.proje}/data/test_altin.csv", index=False)
        print(len(altin), "mesaj kaydedildi.")
        print(altin_ozeti(altin).to_string(index=False))
