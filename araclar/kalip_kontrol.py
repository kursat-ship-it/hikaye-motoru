#!/usr/bin/env python3
"""Hazır gerilim/tanıtım kalıpları ve arşivdeki birebir cümle tekrarlarını işaretler.

Kullanım: python3 araclar/kalip_kontrol.py hikayeler/<dosya>.md
Bu araç editoryal karar vermez; yalnızca incelenmesi gereken benzerlikleri bulur.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GENERIC = [
    "engel buyuktu",
    "parmaklari klavyede duraksadi",
    "derin bir nefes alip",
    "kalbi hizla carpmaya basladi",
    "gozlerini kapatti ve bekledi",
    "sessizligi bozan tek sey",
    "o an her seyi anladi",
    "yuzunde garip bir huzur vardi",
    "bu siradan bir",
    "yeni nesil",
]
MIN_WORDS = 9


def norm(text):
    text = text.translate(str.maketrans("çğıöşüâîûÇĞİÖŞÜÂÎÛ", "cgiosuaiuCGIOSUAIU"))
    return re.sub(r"[^a-zA-Z0-9 ]+", " ", text.lower()).strip()


def sentences(text):
    text = re.sub(r"^---.*?^---\s*", "", text, flags=re.S | re.M)
    text = re.sub(r"^\s*(?:REPLİK|REPLIK)\s*:\s*[^|]+\|", "", text, flags=re.M | re.I)
    return [norm(x) for x in re.split(r"(?<=[.!?])\s+", text) if len(x.split()) >= MIN_WORDS]


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    target = Path(sys.argv[1])
    if not target.is_absolute():
        target = ROOT / target
    if not target.exists():
        print(f"Dosya bulunamadı: {target}")
        return 2
    content = target.read_text(encoding="utf-8")
    body = re.sub(r"^---.*?^---\s*", "", content, flags=re.S | re.M)
    normalized = norm(body)
    warnings = []
    for phrase in GENERIC:
        if norm(phrase) in normalized:
            warnings.append(f"Hazır gerilim/tanıtım kalıbı: '{phrase}'")
    current = sentences(content)
    repeated = sorted({s for s in current if current.count(s) > 1})
    for sentence in repeated:
        warnings.append(f"Aynı hikâyede tekrarlanan cümle: {sentence}")
    archive = ROOT / "hikayeler"
    for other in archive.glob("*.md"):
        if other.resolve() == target.resolve():
            continue
        prior = set(sentences(other.read_text(encoding="utf-8")))
        for sentence in sorted(set(current) & prior):
            warnings.append(f"Arşiv tekrarı ({other.name}): {sentence}")
    if warnings:
        print("KALIP KONTROL UYARILARI")
        for warning in warnings:
            print(f"- {warning}")
        return 1
    print("Belirlenen hazır kalıp veya birebir uzun cümle tekrarı bulunmadı.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
