"""Grup 9 ortak modülü: etiket listesi, veri okuma ve değerlendirme.

Tüm notebook'lar bu dosyayı kullanır. Etiket listesini veya değerlendirme
kodunu değiştirmek gerekirse SADECE burada değiştirin ve gruba haber verin;
böylece bütün modellerin sonuçları birbiriyle karşılaştırılabilir kalır.
"""

import re

import numpy as np
import pandas as pd
from sklearn.metrics import classification_report, f1_score

# Taslak semptom listesi (6. hafta: Sena + grup toplantısında kesinleşecek).
SEMPTOMLAR = [
    "bas_agrisi",
    "bulanti_kusma",
    "ates",
    "oksuruk",
    "karin_agrisi",
    "ishal",
    "bogaz_agrisi",
    "halsizlik",
    "bas_donmesi",
    "nefes_darligi",
]

# Veri dosyası biçimi: her satır bir mesaj.
#   id, kaynak, metin, <her semptom için 0/1 sütunu>
TEMEL_SUTUNLAR = ["id", "kaynak", "metin"]


def tr_lower(metin):
    """Türkçe'ye uygun küçük harfe çevirme (str.lower 'I' -> 'i' yapar, yanlış)."""
    return metin.replace("I", "ı").replace("İ", "i").lower()


def normalize(metin):
    metin = tr_lower(str(metin))
    metin = re.sub(r"https?://\S+", " ", metin)
    metin = re.sub(r"\s+", " ", metin)
    return metin.strip()


def veri_oku(yol, etiketli=True):
    """etiketli=True ise boş etiket hücresi olan satırlarda hata verir."""
    df = pd.read_csv(yol)
    eksik = [s for s in TEMEL_SUTUNLAR + SEMPTOMLAR if s not in df.columns]
    if eksik:
        raise ValueError(f"{yol} içinde eksik sütunlar: {eksik}")
    if etiketli:
        bos = df[SEMPTOMLAR].isna().any(axis=1)
        if bos.any():
            raise ValueError(
                f"{yol}: {int(bos.sum())} satırda boş etiket var "
                f"(ilk id'ler: {df.loc[bos, 'id'].head().tolist()})")
        df[SEMPTOMLAR] = df[SEMPTOMLAR].astype(int)
    return df


def etiket_matrisi(df):
    return df[SEMPTOMLAR].to_numpy()


def esik_ayarla(y_dev, olasilik_dev, adaylar=np.arange(0.05, 0.95, 0.05)):
    """Her semptom için dev setinde F1'i en yüksek yapan eşiği bulur."""
    esikler = []
    for j in range(y_dev.shape[1]):
        skorlar = [
            f1_score(y_dev[:, j], olasilik_dev[:, j] >= e, zero_division=0)
            for e in adaylar
        ]
        esikler.append(float(adaylar[int(np.argmax(skorlar))]))
    return np.array(esikler)


def degerlendir(y_true, y_pred, model_adi="model", ayrintili=True):
    """Tüm modeller için ORTAK değerlendirme. y_* : (n_mesaj, n_semptom) 0/1."""
    y_true = np.asarray(y_true).astype(int)
    y_pred = np.asarray(y_pred).astype(int)
    sonuc = {
        "model": model_adi,
        "micro_f1": f1_score(y_true, y_pred, average="micro", zero_division=0),
        "macro_f1": f1_score(y_true, y_pred, average="macro", zero_division=0),
        "tam_eslesme": float((y_true == y_pred).all(axis=1).mean()),
    }
    if ayrintili:
        print(f"=== {model_adi} ===")
        print(classification_report(
            y_true, y_pred, target_names=SEMPTOMLAR, zero_division=0))
    return sonuc


def sonuc_kaydet(sonuc, yol, test_seti="test_altin"):
    """Sonucu herkesin ortak sonuç tablosuna ekler (rapordaki tablo buradan çıkar)."""
    satir = pd.DataFrame([{**sonuc, "test_seti": test_seti,
                           "tarih": pd.Timestamp.now().strftime("%Y-%m-%d %H:%M")}])
    try:
        eski = pd.read_csv(yol)
        satir = pd.concat([eski, satir], ignore_index=True)
    except FileNotFoundError:
        pass
    satir.to_csv(yol, index=False)
    return satir
