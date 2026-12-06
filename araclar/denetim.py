#!/usr/bin/env python3
"""Hikaye dosyasının ölçülebilir slop kontrolleri.

Kullanım: python3 araclar/denetim.py hikayeler/<dosya>.md
Eşikler başlangıç ayarıdır (kurallar/denetim.md). WPM gerçek TTS ölçümüyle güncellenecek.
"""
import re
import statistics
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent

# --- Ayarlar (kalibre edilecek) ---
WPM = 125            # TTS kelime/dakika: TAHMİN, henüz ölçülmedi
SURE_MIN, SURE_MAX = 60, 90
DIR_ORAN_MAX = 0.30
COV_MIN = 0.35
DUYGU_MAX = 2
PARALEL_MAX = 1

DIR_RE = re.compile(r"(m[ae]kt[ae]d[ıiuü]r|[dt][ıiuü]r)$")
DUYGU_KOKLERI = [
    "korku", "korkt", "hüzün", "hüzünl", "mutlu", "mutluluk", "üzüntü", "üzgün",
    "öfke", "kızgın", "endişe", "kaygı", "pişman", "utan", "suçluluk", "yalnızlık",
    "sevin", "umut", "umutsuz", "çaresiz", "dehşet", "panik", "özlem", "nefret",
]
PARALEL_RE = [
    re.compile(r"\bsadece\b.+\bdeğil\b", re.I),
    re.compile(r"\bne\s+\w+.*\bne\s+de\b", re.I),
    re.compile(r"\bbir yandan\b", re.I),
    re.compile(r"\bhem\s+\w+.*\bhem\s+de\b", re.I),
]
VAAZ = ["anladı ki", "anladım ki", "asıl mesele", "sonuç olarak", "çünkü bazen", "unutmamak gerek"]


def kucuk(s: str) -> str:
    return s.replace("I", "ı").replace("İ", "i").lower()


def metin_al(icerik: str) -> str:
    satirlar = [m.group(1).strip() for m in re.finditer(r"^MET[İI]N:\s*(.+)$", icerik, re.M)]
    if satirlar:
        return " ".join(satirlar)
    govde = re.sub(r"^---.*?---", "", icerik, flags=re.S)
    return govde


def klise_listesi() -> list[str]:
    yol = KOK / "kurallar" / "klise-sozlugu.md"
    if not yol.exists():
        return []
    return [kucuk(l[2:].strip()) for l in yol.read_text(encoding="utf-8").splitlines() if l.startswith("- ")]


def cumleler(metin: str) -> list[str]:
    parcalar = re.split(r"(?<=[.!?…])\s+|\n+", metin)
    return [p.strip(" \"'—–-") for p in parcalar if re.search(r"\w", p)]


def kelimeler(s: str) -> list[str]:
    return re.findall(r"[\wçğıöşüÇĞİÖŞÜâîû'’]+", s)


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    icerik = Path(sys.argv[1]).read_text(encoding="utf-8")
    metin = metin_al(icerik)
    km = kucuk(metin)
    cs = cumleler(metin)
    uz = [len(kelimeler(c)) for c in cs]
    toplam = sum(uz)
    uyarilar = []

    # Süre
    sure = toplam / WPM * 60
    if not SURE_MIN <= sure <= SURE_MAX:
        uyarilar.append(f"Süre {sure:.0f} sn ({toplam} kelime, WPM={WPM}). Hedef {SURE_MIN}-{SURE_MAX} sn.")

    # -DIr oranı
    dir_c = [c for c in cs if kelimeler(c) and DIR_RE.search(kucuk(kelimeler(c)[-1]))]
    oran = len(dir_c) / len(cs) if cs else 0
    if oran > DIR_ORAN_MAX:
        uyarilar.append(f"-DIr ile biten cümle oranı %{oran*100:.0f}: " + " | ".join(dir_c[:3]))

    # Ritim
    cov = statistics.pstdev(uz) / statistics.mean(uz) if len(uz) > 1 and statistics.mean(uz) else 0
    if cov < COV_MIN:
        uyarilar.append(f"Cümle uzunluğu değişkenliği düşük (CoV {cov:.2f}, ort. {statistics.mean(uz) if uz else 0:.1f} kelime).")

    # Duygu adları
    bulunan = [w for w in kelimeler(km) if any(w.startswith(k) for k in DUYGU_KOKLERI)]
    if len(bulunan) > DUYGU_MAX:
        uyarilar.append(f"Duygu adı {len(bulunan)} kez: {', '.join(bulunan)}")

    # Paralel kalıp
    paralel = [c for c in cs if any(r.search(kucuk(c)) for r in PARALEL_RE)]
    if len(paralel) > PARALEL_MAX:
        uyarilar.append("Paralel kalıp: " + " | ".join(paralel))

    # Vaaz finali (son 3 cümle)
    son = kucuk(" ".join(cs[-3:]))
    vaaz = [v for v in VAAZ if v in son]
    if vaaz:
        uyarilar.append("Vaaz finali: " + ", ".join(vaaz))

    # Klişe sözlüğü
    klise = [k for k in klise_listesi() if k and k in km]
    if klise:
        uyarilar.append("Klişe: " + ", ".join(klise))

    print(f"Cümle: {len(cs)} · Kelime: {toplam} · Tahmini süre: {sure:.0f} sn (WPM {WPM}, ölçülmedi)")
    print(f"-DIr oranı: %{oran*100:.0f} · Uzunluk CoV: {cov:.2f} · Duygu adı: {len(bulunan)}")
    if uyarilar:
        print("\nUYARILAR")
        for u in uyarilar:
            print(f"- {u}")
        return 1
    print("\nTemiz.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
