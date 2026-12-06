#!/usr/bin/env python3
"""Son hikayelerin eksen ve kaynak dağılımını sayar.

Kullanım: python3 araclar/rotasyon.py [son_n=10]
"""
import json
import sys
from collections import Counter
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
EKSENLER = ["ton", "yapi", "zaman", "olcek", "sapma_turu", "hook", "final", "duygu", "yerel_doku"]


def main() -> None:
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    yol = KOK / "hafiza" / "hikayeler.jsonl"
    kayitlar = [json.loads(l) for l in yol.read_text(encoding="utf-8").splitlines() if l.strip()] if yol.exists() else []
    son = kayitlar[-n:]
    if not son:
        print("Henüz hikaye yok. Tam keşif modu: tüm eksenler ve kaynak kategorileri serbest.")
        return

    print(f"Son {len(son)} hikaye\n")
    kaynak = Counter(k.get("tohum_kategori", "?") for k in son)
    print(f"Kaynak kategorileri ({len(kaynak)} farklı): {dict(kaynak)}")

    for e in EKSENLER:
        sayim = Counter(k.get("eksenler", {}).get(e, "?") for k in son)
        print(f"{e:12} {dict(sayim)}")

    print("\nSon 3 hikayede üst üste kullanılan değerler (4. kez kullanılmaz):")
    son3 = kayitlar[-3:]
    if len(son3) == 3:
        for e in EKSENLER:
            degerler = {k.get("eksenler", {}).get(e) for k in son3}
            if len(degerler) == 1:
                print(f"- {e}: {degerler.pop()}")

    doku = Counter(o for k in kayitlar[-5:] for o in k.get("yerel_doku_ogeleri", []))
    if doku:
        print(f"\nSon 5 hikayede kullanılan yerel doku öğeleri (tekrar etmez): {sorted(doku)}")


if __name__ == "__main__":
    main()
