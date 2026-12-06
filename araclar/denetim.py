#!/usr/bin/env python3
"""Hikaye dosyasının ölçülebilir kontrolleri.

Kullanım: python3 araclar/denetim.py hikayeler/<dosya>.md [--yaz]
--yaz: kelime ve tahmini_sure alanlarını frontmatter'a yazar.
Eşikler başlangıç ayarıdır (kurallar/denetim.md). HECE_SN gerçek TTS ölçümüyle güncellenecek.
"""
import re
import statistics
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent

# --- Ayarlar (kalibre edilecek) ---
HECE_SN = 4.8        # TTS hece/saniye: TAHMİN, ölçülmedi
DURAK_CUMLE = 0.3    # cümle sonu duraklaması (sn)
DURAK_KONUSMACI = 0.4
SURE_MIN, SURE_MAX = 60, 90
DIR_ORAN_MAX = 0.15
COV_MIN = 0.40
KESIK_KELIME, KESIK_SERI_MAX = 5, 3
DUYGU_MAX = 2
PARALEL_MAX = 0
KONUSMACI_MAX = 3

DIR_RE = re.compile(r"(?:m[ae]kt[ae]d[ıiuü]r|[dt][ıiuü]r)(?:l[ae]r)?$")
DIR_DEGIL = {"dur", "otur", "getir", "götür", "kaldır", "yatır", "öldür", "bildir", "döndür", "durdur",
             "tür", "satır", "katır", "hatır", "kadir", "tandır", "çadır", "yıllardır", "aylardır",
             "günlerdir", "haftalardır", "saatlerdir", "zamandır", "sabahtır", "akşamdır", "kapıdır"}
DUYGU = re.compile(
    r"^(korku(?!nç|luk)|korkt|korkuyor|kork(ar|u)|hüzün|hüzn|mutlu|üzüntü|üzgün|üzül|öfke|kızgınlık|"
    r"endişe|kaygı|pişman|utan|suçluluk|yalnızlık|sevin|umut|çaresiz|dehşet|panik|özle|özlem|nefret)")
PARALEL_RE = [
    re.compile(r"\bdeğil(di|dir|miş)?\s*[,;:—–]\s*\w+"),
    re.compile(r"\bsadece\s+\w+\s+değil\s*,"),
    re.compile(r"\bne\s+\w+.*\bne\s+de\b"),
    re.compile(r"\bbir\s+yandan\b.*\bdiğer\s+yandan\b"),
    re.compile(r"\bhem\s+\w+.*\bhem\s+de\b"),
]
KISALTMA = ["Dr", "Prof", "Doç", "Av", "Op", "Sn", "No", "vb", "vs", "bkz", "T.C", "Apt", "Mah", "Cad", "Sok"]
ALAN_RE = re.compile(r"^\s*\**\s*(REPLİK|REPLIK|KONUŞMACI|KONUSMACI|METİN|METIN|SAHNE|SES)\s*\**\s*:\s*(.*)$", re.I)
BEAT_RE = re.compile(r"^\s*#{2,}\s")
UNLU = set("aeıioöuüâîû")


def kucuk(s):
    return s.replace("I", "ı").replace("İ", "i").lower()


def frontmatter(icerik):
    m = re.match(r"^---\n(.*?)\n---\n?", icerik, re.S)
    if not m:
        return {}, icerik, None
    fm = {}
    for satir in m.group(1).splitlines():
        if ":" in satir:
            k, v = satir.split(":", 1)
            fm[k.strip()] = v.strip()
    return fm, icerik[m.end():], m


def liste_al(deger):
    deger = (deger or "").strip().strip("[]")
    return [x.strip().strip("'\"") for x in deger.split(",") if x.strip()]


def sozluk_al(deger):
    deger = (deger or "").strip().strip("{}")
    sonuc = {}
    for parca in deger.split(","):
        if ":" in parca:
            k, v = parca.split(":", 1)
            sonuc[k.strip()] = v.strip().strip("'\"")
    return sonuc


def beatler(govde):
    sonuc, beat, alan = [], None, None
    for satir in govde.splitlines():
        if BEAT_RE.match(satir):
            if beat:
                sonuc.append(beat)
            beat, alan = {"replikler": [], "sahne": "", "ses": "", "_konusmaci": ""}, None
            continue
        m = ALAN_RE.match(satir)
        if m:
            if beat is None:
                beat = {"replikler": [], "sahne": "", "ses": "", "_konusmaci": ""}
            ad = kucuk(m.group(1)).replace("ş", "s").replace("i̇", "i").replace("ı", "i")
            deger = m.group(2).strip()
            if ad == "replik":
                kim, _, metin = deger.partition("|")
                beat["replikler"].append([kim.strip().upper(), metin.strip()])
                alan = "replik"
            elif ad == "konusmaci":
                beat["_konusmaci"] = deger.upper()
                alan = None
            elif ad == "metin":
                beat["replikler"].append([beat["_konusmaci"] or "ANLATICI", deger])
                alan = "replik"
            else:
                beat[ad] = deger
                alan = ad
        elif alan and satir.strip() and beat is not None:
            if alan == "replik":
                beat["replikler"][-1][1] += " " + satir.strip()
            else:
                beat[alan] += " " + satir.strip()
    if beat:
        sonuc.append(beat)
    return [b for b in sonuc if b["replikler"]]


def cumleler(metin):
    s = metin
    for k in KISALTMA:
        s = re.sub(rf"\b{re.escape(k)}\.", k.replace(".", "<N>") + "<N>", s)
    s = re.sub(r"(\d)\.(\d)", r"\1<N>\2", s)
    s = re.sub(r"(\d)\.(\s+[a-zçğıöşü])", r"\1<N>\2", s)   # 3. kata
    parca = re.split(r"(?<=[.!?…])([\"”’»)]*)\s+(?=[A-ZÇĞİÖŞÜ\"“«—–\-\d])", s)
    birlesik = [parca[i] + (parca[i + 1] if i + 1 < len(parca) and parca[i + 1] else "")
                for i in range(0, len(parca), 2)]
    return [p.replace("<N>", ".").strip(" \"'“”—–-") for p in birlesik if re.search(r"\w", p)]


def kelimeler(s):
    return re.findall(r"[\wçğıöşüÇĞİÖŞÜâîû'’]+", s)


def ifade_ara(ifade, metin):
    son = ifade.split()[-1]
    kuyruk = r"(?!\w)" if len(son) <= 3 else ""
    return re.search(rf"(?<!\w){re.escape(ifade)}{kuyruk}", metin) is not None


def klise_listesi():
    yol = KOK / "kurallar" / "klise-sozlugu.md"
    sonuc, baslik_icinde = [], False
    for satir in yol.read_text(encoding="utf-8").splitlines():
        if satir.startswith("## "):
            baslik_icinde = True
        elif baslik_icinde and satir.startswith("- "):
            sonuc.append(kucuk(satir[2:].strip()))
    return sonuc


def eksen_tablosu():
    tablo = {}
    for satir in (KOK / "kurallar" / "eksenler.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\|\s*([a-z_]+)\s*\|\s*([^|]+)\|", satir)
        if m and m.group(1) != "eksen":
            tablo[m.group(1)] = [d.strip() for d in m.group(2).split(",") if d.strip()]
    return tablo


def hece(s):
    return sum(1 for ch in kucuk(s) if ch in UNLU)


def main():
    argv = [a for a in sys.argv[1:] if not a.startswith("--")]
    yaz = "--yaz" in sys.argv
    if len(argv) != 1:
        print(__doc__)
        return 2
    yol = Path(argv[0])
    icerik = yol.read_text(encoding="utf-8")
    fm, govde, fm_eslesme = frontmatter(icerik)
    yoksay = [kucuk(x) for x in liste_al(fm.get("denetim_yoksay"))]
    bs = beatler(govde)
    uyarilar, bilgi = [], []
    if not bs:
        print("UYARI: hiç REPLİK bulunamadı. Biçim: 'REPLİK: KONUŞMACI | metin'")
        return 1

    replikler = [r for b in bs for r in b["replikler"]]
    tum = " ".join(m for _, m in replikler)
    anlatici = " ".join(m for k, m in replikler if k in ("ANLATICI", "ANLATICİ", ""))
    km = kucuk(tum)
    cs = cumleler(tum)
    cs_anl = cumleler(anlatici) if anlatici else []
    uz = [len(kelimeler(c)) for c in cs]
    kelime = sum(uz)

    def yoksayildi(metin):
        return any(y and y in kucuk(metin) for y in yoksay)

    # Süre (hece tabanlı)
    degisim = sum(1 for a, b in zip(replikler, replikler[1:]) if a[0] != b[0])
    sure = hece(tum) / HECE_SN + len(cs) * DURAK_CUMLE + degisim * DURAK_KONUSMACI
    if not SURE_MIN <= sure <= SURE_MAX:
        uyarilar.append(f"Süre ~{sure:.0f} sn. Hedef {SURE_MIN}-{SURE_MAX} sn. (HECE_SN={HECE_SN}, ölçülmedi)")

    # -DIr (yalnız anlatıcı)
    def dir_mi(c):
        k = kelimeler(kucuk(c))
        return bool(k) and k[-1] not in DIR_DEGIL and DIR_RE.search(k[-1]) and not yoksayildi(c)
    dir_c = [c for c in cs_anl if dir_mi(c)]
    oran = len(dir_c) / len(cs_anl) if cs_anl else 0
    if oran > DIR_ORAN_MAX:
        uyarilar.append(f"Anlatıcıda -DIr oranı %{oran*100:.0f}: " + " | ".join(dir_c[:4]))

    # Ritim
    cov = statistics.pstdev(uz) / statistics.mean(uz) if len(uz) > 1 and statistics.mean(uz) else 0
    if cov < COV_MIN:
        uyarilar.append(f"Cümle uzunluğu değişkenliği düşük (CoV {cov:.2f}, hedef ≥ {COV_MIN}).")
    seri, en_uzun = 0, 0
    for n in uz:
        seri = seri + 1 if n <= KESIK_KELIME else 0
        en_uzun = max(en_uzun, seri)
    if en_uzun > KESIK_SERI_MAX:
        uyarilar.append(f"Art arda {en_uzun} kesik cümle (en çok {KESIK_SERI_MAX}).")

    # Duygu adları (yalnız anlatıcı)
    duygu = [w for w in kelimeler(kucuk(anlatici)) if DUYGU.match(w) and not yoksayildi(w)]
    if len(duygu) > DUYGU_MAX:
        uyarilar.append(f"Anlatıcıda duygu adı {len(duygu)} kez: {', '.join(duygu)}")

    # Paralel kalıplar
    paralel = [c for c in cs if any(r.search(kucuk(c)) for r in PARALEL_RE) and not yoksayildi(c)]
    if len(paralel) > PARALEL_MAX:
        uyarilar.append("Paralel / 'X değil, Y' kalıbı: " + " | ".join(paralel))

    # Klişe ve vaaz sözlüğü
    klise = [k for k in klise_listesi() if k not in yoksay and ifade_ara(k, km)]
    if klise:
        uyarilar.append("Klişe: " + ", ".join(klise))

    # Rakam
    rakam = [c for c in cs if re.search(r"\d", c) and not yoksayildi(c)]
    if rakam:
        uyarilar.append("Rakam (yazıyla yaz): " + " | ".join(rakam))

    # Konuşmacı ve sahne
    konusmacilar = {k for k, _ in replikler}
    if len(konusmacilar - {"ANLATICI"}) > KONUSMACI_MAX:
        uyarilar.append(f"{len(konusmacilar - {'ANLATICI'})} konuşmacı (en çok {KONUSMACI_MAX}): {sorted(konusmacilar)}")
    bos_sahne = [i + 1 for i, b in enumerate(bs) if not b["sahne"].strip()]
    if bos_sahne:
        uyarilar.append(f"Boş SAHNE: beat {bos_sahne}")

    # Eksen değerleri
    tablo = eksen_tablosu()
    eks = sozluk_al(fm.get("eksenler"))
    for e, d in eks.items():
        if d and e in tablo and d not in tablo[e]:
            uyarilar.append(f"Eksen '{e}: {d}' tabloda yok")
    eksik = [e for e in tablo if not eks.get(e)]
    if eksik:
        uyarilar.append(f"Frontmatter'da boş eksen: {', '.join(eksik)}")

    # Bilgi amaçlı yoğunluklar
    kel_kucuk = kelimeler(km)
    for w in ("ki", "tarafından", "bir"):
        adet = kel_kucuk.count(w)
        bilgi.append(f"'{w}': {adet} ({adet / max(kelime, 1) * 100:.1f} / 100 kelime)")

    print(f"Beat: {len(bs)} · Cümle: {len(cs)} · Kelime: {kelime} · Tahmini süre: ~{sure:.0f} sn (ölçülmedi)")
    print(f"Anlatıcı -DIr: %{oran*100:.0f} · CoV: {cov:.2f} · En uzun kesik seri: {en_uzun} · Duygu adı: {len(duygu)}")
    print("Yoğunluk: " + " · ".join(bilgi))

    if yaz and fm_eslesme:
        blok = fm_eslesme.group(1)
        for alan, deger in (("kelime", str(kelime)), ("tahmini_sure", f"{sure:.0f}")):
            if re.search(rf"^{alan}:.*$", blok, re.M):
                blok = re.sub(rf"^{alan}:.*$", f"{alan}: {deger}", blok, flags=re.M)
            else:
                blok += f"\n{alan}: {deger}"
        yol.write_text(f"---\n{blok}\n---\n" + icerik[fm_eslesme.end():], encoding="utf-8")
        print("Frontmatter güncellendi: kelime, tahmini_sure")

    if uyarilar:
        print("\nUYARILAR")
        for u in uyarilar:
            print(f"- {u}")
        return 1
    print("\nTemiz.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
