#!/usr/bin/env python3
"""Rotasyon, zar ve seçim yardımcıları. Rastgeleliği ve rotasyon denetimini model değil bu betik yapar.

  python3 araclar/rotasyon.py                      son hikayelerin dağılımı
  python3 araclar/rotasyon.py --zar [--yaz]        alan, kısıt, duyu, fiil, il, yöntem çek
  python3 araclar/rotasyon.py --zar --yeniden kisit --yaz   tek başlığı yeniden çek
  python3 araclar/rotasyon.py --aday '{"ton": "sicak", ...}'  aday eksenleri denetle
  python3 araclar/rotasyon.py --hook               son 5'te kullanılmamış 3 hook türü
  python3 araclar/rotasyon.py --karistir 4         seçenek gösterim sırası
  python3 araclar/rotasyon.py --vs '[{"id": 1, "p": 0.3}, ...]' --adet 5
  python3 araclar/rotasyon.py --hamleler           son 10 ana hamle
"""
import argparse
import datetime as dt
import json
import re
import secrets
import subprocess
import sys
from collections import Counter
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
HAFIZA = KOK / "hafiza"
AKTIF = HAFIZA / "aktif-tur.json"
RNG = secrets.SystemRandom()

ARDISIK_MAX = 2          # bir değer en çok 2 hikaye üst üste
FARK_MIN, FARK_PENCERE = 4, 5
SIKLIK_PENCERE, SIKLIK_MAX = 10, 4   # son 10'da (aday dahil) en çok 4 = %40
TEKNOLOJI_MAX = 4        # son 10'da (aday dahil) en çok 4 teknoloji
KATEGORI_MIN = 6
ZAR_TEKRAR_YOK = 30
HOOK_PENCERE = 5


def norm(s):
    return re.sub(r"\s+", " ", str(s).replace("I", "ı").replace("İ", "i").lower()).strip()


def kayitlar():
    yol = HAFIZA / "hikayeler.jsonl"
    if not yol.exists():
        return []
    sonuc = []
    for no, satir in enumerate(yol.read_text(encoding="utf-8").splitlines(), 1):
        if not satir.strip():
            continue
        try:
            sonuc.append(json.loads(satir))
        except json.JSONDecodeError as h:
            sys.exit(f"hafiza/hikayeler.jsonl satır {no} bozuk: {h}")
    return sonuc


def eksen_tablosu():
    tablo, asama = {}, {}
    for satir in (KOK / "kurallar" / "eksenler.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\|\s*([a-z_]+)\s*\|\s*([^|]+)\|\s*(\d*)\s*\|?", satir)
        if m and m.group(1) != "eksen":
            tablo[m.group(1)] = [d.strip() for d in m.group(2).split(",") if d.strip()]
            asama[m.group(1)] = m.group(3)
    return tablo, asama


def havuz():
    sonuc, baslik = {}, None
    for satir in (KOK / "bankalar" / "rastgele.md").read_text(encoding="utf-8").splitlines():
        if satir.startswith("## "):
            baslik = satir[3:].strip()
            sonuc[baslik] = []
        elif baslik and satir.startswith("- "):
            sonuc[baslik].append(satir[2:].strip())
    return sonuc


def eksen(k, e):
    return (k.get("eksenler") or {}).get(e)


def aktif_oku():
    return json.loads(AKTIF.read_text(encoding="utf-8")) if AKTIF.exists() else None


def aktif_yaz(veri):
    AKTIF.write_text(json.dumps(veri, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def yeni_tur():
    bugun = dt.date.today().isoformat()
    onceki = {k.get("tur_id") for k in kayitlar()} | {p.stem for p in (HAFIZA / "bekleyen").glob("*.json")}
    harf = next(c for c in "abcdefghijklmnopqrstuvwxyz" if f"{bugun}-{c}" not in onceki)
    try:
        surum = subprocess.run(["git", "-C", str(KOK), "rev-parse", "--short", "HEAD"],
                               capture_output=True, text=True).stdout.strip()
    except OSError:
        surum = ""
    return {"tur_id": f"{bugun}-{harf}", "asama": 1,
            "baslangic": dt.datetime.now().astimezone().isoformat(timespec="seconds"),
            "kural_surumu": surum, "zar": {}, "tohum": {}, "fikir": {},
            "eksenler": {}, "iskelet": {}, "dosya": ""}


# ---------- komutlar ----------

def rapor(n):
    ks = kayitlar()
    son = ks[-n:]
    tablo, _ = eksen_tablosu()
    if not son:
        print("Henüz hikaye yok. Tam keşif modu: tüm eksen değerleri ve kategoriler serbest.")
        return
    print(f"Son {len(son)} hikaye\n")
    kat = Counter(k.get("tohum_kategori", "?") for k in ks[-10:])
    durum = "TAMAM" if len(kat) >= KATEGORI_MIN or len(ks) < 10 else f"İHLAL (en az {KATEGORI_MIN})"
    print(f"Kaynak kategorileri, son 10: {len(kat)} farklı [{durum}] {dict(kat)}\n")
    for e, degerler in tablo.items():
        sayim = Counter(eksen(k, e) for k in son)
        hic = [d for d in degerler if d not in {eksen(k, e) for k in ks}]
        print(f"{e:11} {dict(sayim)}")
        if hic:
            print(f"{'':11} hiç kullanılmamış: {', '.join(hic)}")
    yas = yasakli(ks, tablo)
    if yas:
        print("\nSonraki hikayede kullanılamaz (üst üste sınırı):")
        for e, d in yas.items():
            print(f"- {e}: {d}")
    doku = Counter(norm(o) for k in ks[-5:] for o in k.get("yerel_doku_ogeleri", []))
    if doku:
        print(f"\nSon 5'te kullanılan yerel doku öğeleri (tekrar etmez): {sorted(doku)}")


def yasakli(ks, tablo):
    son = ks[-ARDISIK_MAX:]
    sonuc = {}
    if len(son) == ARDISIK_MAX:
        for e in tablo:
            d = {eksen(k, e) for k in son}
            if len(d) == 1 and None not in d:
                sonuc[e] = d.pop()
    return sonuc


def aday(veri):
    ks = kayitlar()
    tablo, _ = eksen_tablosu()
    hatalar = []
    for e, d in veri.items():
        if e not in tablo:
            hatalar.append(f"bilinmeyen eksen: {e}")
        elif d not in tablo[e]:
            hatalar.append(f"{e}: '{d}' tabloda yok ({', '.join(tablo[e])})")
    for e, d in yasakli(ks, tablo).items():
        if veri.get(e) == d:
            hatalar.append(f"{e}: '{d}' son {ARDISIK_MAX} hikayede üst üste kullanıldı")
    secilmemis = [e for e in tablo if e not in veri]
    # Eksik aday eksenleri otomatik olarak "farklı" sayılmaz.
    # Çeşitlilik karşılaştırması ancak aday en az FARK_MIN eksen içerdiğinde anlamlıdır.
    cesitlilik_kontrolu = len(veri) >= FARK_MIN
    if cesitlilik_kontrolu:
        for k in ks[-FARK_PENCERE:]:
            fark = sum(1 for e in veri if eksen(k, e) != veri[e])
            if fark < FARK_MIN:
                hatalar.append(f"'{k.get('tur_id', '?')}' ile yalnızca {fark} eksende farklı (en az {FARK_MIN})")
    pencere = ks[-(SIKLIK_PENCERE - 1):]
    for e, d in veri.items():
        adet = sum(1 for k in pencere if eksen(k, e) == d) + 1
        if adet > SIKLIK_MAX:
            hatalar.append(f"{e}: '{d}' son {SIKLIK_PENCERE}'da {adet} kez olur (en çok {SIKLIK_MAX})")
    if veri.get("sapma_turu") == "teknoloji":
        adet = sum(1 for k in pencere if eksen(k, "sapma_turu") == "teknoloji") + 1
        if adet > TEKNOLOJI_MAX:
            hatalar.append(f"sapma_turu: son {SIKLIK_PENCERE}'da {adet} teknoloji olur (en çok {TEKNOLOJI_MAX})")
    print(json.dumps({"gecti": not hatalar, "hatalar": hatalar, "henuz_secilmemis": secilmemis,
                       "cesitlilik_kontrolu": "yapildi" if cesitlilik_kontrolu else "aday en az 4 eksen içermediği için atlandı"},
                     ensure_ascii=False, indent=2))
    return 0 if not hatalar else 1


def zar(yaz, yeniden):
    h = havuz()
    kullanilan = {norm(v) for k in kayitlar()[-ZAR_TEKRAR_YOK:] for v in (k.get("zar") or {}).values()}
    tur = aktif_oku()
    if yeniden:
        if not tur or not tur.get("zar"):
            sys.exit("--yeniden için önce bir zar atılmış aktif tur gerekir.")
        if yeniden not in h:
            sys.exit(f"bilinmeyen başlık: {yeniden} ({', '.join(h)})")
        basliklar = [yeniden]
        kullanilan.add(norm(tur["zar"].get(yeniden, "")))
    else:
        basliklar = list(h)
    secim = {}
    for b in basliklar:
        aday_l = [m for m in h[b] if norm(m) not in kullanilan] or h[b]
        secim[b] = secrets.choice(aday_l)
    if yaz:
        tur = tur if (tur and yeniden) else (tur or yeni_tur())
        tur.setdefault("zar", {}).update(secim)
        aktif_yaz(tur)
    print(json.dumps(secim, ensure_ascii=False, indent=2))


def hook():
    tablo, _ = eksen_tablosu()
    kullanilan = {eksen(k, "hook") for k in kayitlar()[-HOOK_PENCERE:]}
    kalan = [t for t in tablo["hook"] if t not in kullanilan]
    secim = RNG.sample(kalan, min(3, len(kalan)))
    if len(secim) < 3:
        secim += RNG.sample([t for t in tablo["hook"] if t not in secim], 3 - len(secim))
    print(json.dumps(secim, ensure_ascii=False))


def karistir(n):
    sira = list(range(1, n + 1))
    RNG.shuffle(sira)
    print(json.dumps(sira))


def vs(veri, adet):
    if not isinstance(veri, list) or not veri:
        sys.exit('--vs bir liste bekler: [{"id": 1, "p": 0.2}, ...]')
    toplam = sum(float(x["p"]) for x in veri) or 1.0
    havuz_l = [(x["id"], max(float(x["p"]) / toplam, 0.01)) for x in veri]
    secilen = []
    while havuz_l and len(secilen) < adet:
        agirlik = [1 / p for _, p in havuz_l]
        r = RNG.uniform(0, sum(agirlik))
        for i, a in enumerate(agirlik):
            r -= a
            if r <= 0:
                break
        secilen.append(havuz_l.pop(i)[0])
    print(json.dumps(secilen, ensure_ascii=False))


def hamleler():
    son = [k for k in kayitlar()[-10:] if k.get("ana_hamle")]
    if not son:
        print("Henüz kayıtlı ana hamle yok.")
    for k in son:
        print(f"- {k.get('tur_id', '?')}: {k['ana_hamle']}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("son", nargs="?", type=int, default=10)
    p.add_argument("--zar", action="store_true")
    p.add_argument("--yaz", action="store_true")
    p.add_argument("--yeniden")
    p.add_argument("--aday")
    p.add_argument("--hook", action="store_true")
    p.add_argument("--karistir", type=int)
    p.add_argument("--vs")
    p.add_argument("--adet", type=int, default=5)
    p.add_argument("--hamleler", action="store_true")
    a = p.parse_args()
    try:
        if a.zar:
            zar(a.yaz, a.yeniden)
        elif a.aday:
            sys.exit(aday(json.loads(a.aday)))
        elif a.hook:
            hook()
        elif a.karistir:
            karistir(a.karistir)
        elif a.vs:
            vs(json.loads(a.vs), a.adet)
        elif a.hamleler:
            hamleler()
        else:
            rapor(a.son)
    except json.JSONDecodeError as h:
        sys.exit(f"JSON okunamadı: {h}")


if __name__ == "__main__":
    main()
