"""Anahtar kelime sözlüğü ve olumsuzluk kuralı (Can, 9. hafta).

Hem baseline (03 notebook) hem de eğitim havuzunun zayıf etiketlenmesi bu dosyayı kullanır.
Desenler docs/etiketleme_yonergesi.md (v1.1) tanımlarına göre yazıldı; yönerge değişirse burası da güncellenmeli.
Sözlük test mesajlarına bakılarak DEĞİL, yalnızca yönerge kurallarına ve eğitim havuzuna bakılarak düzeltilir
(test setine göre ayar yapmak sonuçları şişirir).

Kullanım:
    python anahtar_kelime.py ozet data/egitim_havuzu.csv
    python anahtar_kelime.py kontrol data/egitim_havuzu.csv etiketleme/sozluk_kontrol.csv --n 20
"""

import argparse
import csv
import random
import re
import sys

try:
    import ortak
    SEMPTOMLAR = list(ortak.SEMPTOMLAR)
    normalize = ortak.normalize
except ImportError:
    SEMPTOMLAR = ["bas_agrisi", "bulanti_kusma", "ates", "oksuruk", "karin_agrisi",
                  "ishal", "bogaz_agrisi", "halsizlik", "bas_donmesi", "nefes_darligi"]

    def normalize(metin):
        metin = str(metin).replace("I", "ı").replace("İ", "i").lower()
        metin = re.sub(r"https?://\S+", " ", metin)
        return re.sub(r"\s+", " ", metin).strip()

# Forumlarda Türkçe karaktersiz ("basim agriyor") ya da ı/i karışık ("halsızlık") yazım yaygın.
# Desenler düzgün Türkçe yazılır; tr() her Türkçe harfi ASCII karşılığıyla birlikte kabul eder.
_HARF = {"ç": "[çc]", "ğ": "[ğg]", "ı": "[ıi]", "i": "[iı]", "ö": "[öo]", "ş": "[şs]", "ü": "[üu]"}


def tr(desen):
    cikti, sinif = [], 0
    for h in desen:
        if h == "[":
            sinif += 1
        elif h == "]":
            sinif -= 1
        cikti.append(h if sinif else _HARF.get(h, h))
    return "".join(cikti)


# "baş" ve "kafa" yalnızca iyelik/bulunma ekleriyle: "başladı ağrı", "basınca ağrı" eşleşmesin.
_BAS = r"\bbaş(ı|ım|ın|ımda|ında|ımın|ının|ımız)?"
_KAFA = r"\bkafa(m|n|sı|mda|nda|mın|nın)?"
_ARA = r"\s+([^\s.,;!?]+\s+)?"  # araya en fazla bir kelime girebilir: "başımda şiddetli ağrı"
_ARA_AGRISIZ = r"\s+((?!ağr)[^\s.,;!?]+\s+)?"  # "baş ağrısına dönüşüyor" baş dönmesi sayılmasın

SOZLUK = {
    "bas_agrisi": [
        _BAS + _ARA + r"(ağr|zonk|çatl|baskı)",   # v1.1: "kafamda baskı var" → 1
        _KAFA + _ARA + r"(ağr|zonk|çatl|baskı)",
        r"\bbaşağr", r"migren", r"sefalji",
        r"\b(aln|şakağ|şakak)\w*" + _ARA + r"(ağr|zonk)",
    ],
    "bulanti_kusma": [
        r"bulan(?![ıi]k)",          # bulantı, bulanıyor; "bulanık görme" değil
        r"\bkus(?!ur|ku)",          # kusma, kusuyor; "kusura bakmayın" değil
        r"\böğür",                  # öğürme; "böğür ağrısı" değil
        r"\bmidem kalk", r"emezis",
        r"\b(yediği|yedikleri|mama|süt|emdiği)\w*" + _ARA + r"(geri\s+)?çıkar",  # v1.1: bebeğin yediğini çıkarması
    ],
    "ates": [
        r"\bateş",
        r"\b(3[89]|4[01])([.,]\d)?\s*(derece|°)",
    ],
    "oksuruk": [
        r"öksür",
    ],
    "karin_agrisi": [
        r"\b(karın|karn|mide|göbek)\w*" + _ARA + r"(ağr|kramp|kazın|sancı|yanma|yanıyo)",
        r"\b(karın|karn|mide)ağr",  # bitişik yazım: "karnağrısı"
        r"\b(gaz|adet)\s+sancı",
    ],
    "ishal": [
        r"\bi(ş|s)h?al(?!e)",       # ishal, isal; "ihale" değil
        r"diyare", r"\bsulu\s+(dışk|kaka)", r"\bcıvık",
    ],
    "bogaz_agrisi": [
        r"\bboğaz\w*" + _ARA + r"(ağr|yan|acı|bat)",
        r"\byutkun\w*" + _ARA + r"(acı|ağr|bat)",
        r"\bboğaz\w*" + _ARA + r"kızar",           # v1.1: tekrarlayan boğaz kızarması → 1
    ],
    "halsizlik": [
        r"halsiz", r"\byor(gun|ul)", r"\bbitkin", r"\btakatsiz", r"\bmecalsiz", r"\bdermansız",
        r"\b(enerji\w*|halim|takatim|dermanım|gücüm)\s+(yok|kalmad)",
    ],
    "bas_donmesi": [
        _BAS + _ARA_AGRISIZ + r"dön",
        r"sersem", r"vertigo",
        r"\b(denge\w*\s+(kayb|bozuk|bozul)|dengesizlik hiss)",
        r"\bgöz\w*" + _ARA + r"karar",
        r"\bbayılacak\s+gibi", r"\betraf\w*" + _ARA + r"dön",
    ],
    "nefes_darligi": [
        r"\bnefes\w*" + _ARA + r"(dar|alam|alınam|zorlan|yetm|kesil)",  # v1.1: "birden nefesim kesiliyor" → 1
        r"\bsoluk\s+soluğa", r"dispne",
    ],
}

# Eşleşmeden ÖNCE metinden silinen ifadeler: semptom kelimesi geçen ama semptom olmayanlar.
HARIC = {
    "ates": [r"ateş\s+düşürücü\w*", r"romatizmal\s+ateş\w*", r"akdeniz\s+ateş\w*", r"ateş\s+bas(ma|ıyo)\w*",
             r"ateşli\s+havale\w*",                      # v1.1: geçmiş ateşli havale → 0
             r"\bateş\w*" + _ARA + r"(kork|endişe)\w*"],  # v1.1: ateşten korkmak → 0 (G6)
    "nefes_darligi": [r"\bburn\w*" + _ARA + r"nefes\w*" + _ARA + r"(alam|alınam)\w*"],
}

# Eşleşmeden sonra, aynı cümlecikte bunlar geçerse semptom "yok" sayılır (yönerge G4, G5).
# "azaldı" bilerek yok: yönerge G3'e göre azalmış ama süren semptom 1'dir.
OLUMSUZLUK = re.compile(tr(r"m[ıiuü]yo|m[ae]d[ıi]|\b(yok|değil|geçti|kalmadı|düştü|olmadı)\b"))
# Yönerge G6: "baş ağrısı yapar mı?", "ateş olabilir mi?" gibi soru/varsayım: semptom yaşanmıyor, 0 sayılır.
SORU = re.compile(tr(r"\b(yapar|olur|yapabilir|olabilir|yaşatır)\s*m[ıiuü]\b|\b(yaparm|olurm|yapabilirm|olabilirm)[ıiuü]\b"))
# "Geçmedi", "düşmüyor", "durmuyor" olumsuz fiil ama anlamı "semptom sürüyor"; olumsuzluk sayılmaz.
SUREKLILIK = re.compile(tr(r"\b(geç|düş|dur|bit|azal|din|kesil|hafifle|iyileş)m[ıiuüae]\w*"))
CUMLECIK_SONU = re.compile(r"[,.;!?]| ama | fakat | ancak ")

_DERLI = {s: [re.compile(tr(d)) for d in SOZLUK[s]] for s in SEMPTOMLAR}
_HARIC_DERLI = {s: [re.compile(tr(d)) for d in HARIC.get(s, [])] for s in SEMPTOMLAR}


def olumsuz_mu(metin, bitis):
    kalan = metin[bitis:]
    son = CUMLECIK_SONU.search(kalan)
    pencere = kalan[: son.start()] if son else kalan
    return bool(OLUMSUZLUK.search(SUREKLILIK.sub(" ", pencere)) or SORU.search(pencere))


def eslesmeler(metin, olumsuzluk_kontrolu=True):
    """{semptom: [(başlangıç, bitiş, olumsuz_mu), ...]} — normalize edilmiş metin üzerinde."""
    sonuc = {}
    for s in SEMPTOMLAR:
        m = metin
        for h in _HARIC_DERLI[s]:
            m = h.sub(lambda x: " " * len(x.group()), m)  # konumlar kaymasın diye boşlukla doldur
        bulunan = []
        for rx in _DERLI[s]:
            for x in rx.finditer(m):
                bulunan.append((x.start(), x.end(), olumsuzluk_kontrolu and olumsuz_mu(m, x.end())))
        sonuc[s] = bulunan
    return sonuc


def anahtar_kelime_etiketle(metin, olumsuzluk_kontrolu=True):
    """10 semptom için 0/1 listesi (SEMPTOMLAR sırasıyla)."""
    e = eslesmeler(normalize(metin), olumsuzluk_kontrolu)
    return [int(any(not olumsuz for _, _, olumsuz in e[s])) for s in SEMPTOMLAR]


def tahmin_et(metinler, **kw):
    return [anahtar_kelime_etiketle(m, **kw) for m in metinler]


def _oku(yol):
    with open(yol, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def ozet(yol):
    satirlar = _oku(yol)
    n = len(satirlar)
    ham = [0] * len(SEMPTOMLAR)
    olum = [0] * len(SEMPTOMLAR)
    hic = 0
    for r in satirlar:
        a = anahtar_kelime_etiketle(r["metin"], olumsuzluk_kontrolu=False)
        b = anahtar_kelime_etiketle(r["metin"], olumsuzluk_kontrolu=True)
        ham = [x + y for x, y in zip(ham, a)]
        olum = [x + y for x, y in zip(olum, b)]
        hic += not any(b)
    print(f"{n} mesaj; hiç semptom bulunmayan: {hic} (%{100 * hic / n:.1f})")
    print(f"{'semptom':15s} {'olumsuzluksuz':>14s} {'olumsuzluklu':>13s} {'%':>6s}")
    for s, a, b in zip(SEMPTOMLAR, ham, olum):
        print(f"{s:15s} {a:14d} {b:13d} {100 * b / n:6.2f}")


def kontrol_tablosu(yol, cikti, n=20, seed=42):
    """Her semptomdan n rastgele 'var' örneği: elle 'dogru_mu' sütunu doldurularak sözlüğün kesinliği tahmin edilir."""
    random.seed(seed)
    satirlar = _oku(yol)
    havuz = {s: [] for s in SEMPTOMLAR}
    for r in satirlar:
        metin = normalize(r["metin"])
        for s, bulunan in eslesmeler(metin).items():
            iyi = [b for b in bulunan if not b[2]]
            if iyi:
                bas, son, _ = iyi[0]
                parca = metin[max(0, bas - 60):bas] + "[[" + metin[bas:son] + "]]" + metin[son:son + 60]
                havuz[s].append({"id": r["id"], "semptom": s, "baglam": parca, "dogru_mu": "", "not": ""})
    with open(cikti, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["id", "semptom", "baglam", "dogru_mu", "not"])
        w.writeheader()
        for s in SEMPTOMLAR:
            for satir in random.sample(havuz[s], min(n, len(havuz[s]))):
                w.writerow(satir)
    print("Yazıldı:", cikti)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    alt = p.add_subparsers(dest="komut", required=True)
    a = alt.add_parser("ozet")
    a.add_argument("csv")
    b = alt.add_parser("kontrol")
    b.add_argument("csv")
    b.add_argument("cikti")
    b.add_argument("--n", type=int, default=20)
    arg = p.parse_args()
    if arg.komut == "ozet":
        ozet(arg.csv)
    else:
        kontrol_tablosu(arg.csv, arg.cikti, arg.n)
