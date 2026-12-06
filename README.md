# Hikaye Motoru

Instagram Reels için seslendirilecek, 60–90 saniyelik özgün Türkçe spekülatif kısa hikayeler yazan motor.
Motor ilhamını kendi bulur. Kürşat fikir ya da seed vermez, beş noktada seçim yapar.

Tasarım dokümanı: https://claude.ai/artifact/5iymsLKu3y4N2DnMHR1goC

## Akış

| # | Aşama | Kim | Talimat |
|---|---|---|---|
| 1 | Tohum avı | Motor → Kürşat seçer | `motor/01-tohum.md` |
| 2 | Fikir | Motor → Kürşat seçer | `motor/02-fikir.md` |
| 3 | Format ve ton | Motor → Kürşat seçer | `motor/03-format.md` |
| 4 | İskelet | Motor → Kürşat seçer | `motor/04-iskelet.md` |
| 5 | Yazım | Motor | `motor/05-yazim.md` |
| 6 | Denetim | Motor (geçemezse 5'e döner) | `motor/06-denetim.md` |
| 7 | Son onay ve kayıt | Kürşat onaylar | `motor/07-onay.md` |

Her turun başında motor `kurallar/` klasörünün tamamını ve `hafiza/` kayıtlarını okur.

## Klasörler

- `kurallar/`: çekirdek, eksenler, yazım, denetim, trop kaydırma, klişe sözlüğü
- `bankalar/`: kaynak kategorileri, yerel doku (yalnızca başlangıç havuzu)
- `motor/`: aşama talimatları
- `hafiza/hikayeler.jsonl`: her hikayenin kaydı (eksenler, tohum, özet)
- `hafiza/secimler.jsonl`: her seçim noktasında sunulanlar ve seçilen
- `hikayeler/`: biten metinler (`YYYY-AA-GG-baslik.md`)
- `araclar/`: `denetim.py` (ölçülebilir kontroller), `rotasyon.py` (son turların eksen sayımı)

## Değişmez kurallar

- Örnek hikaye ya da örnek fikir hiçbir talimat dosyasına konmaz. Motor onları taklit eder.
- Gerçek kişi ve parti adı yok. Gerçek kurum adları (e-Devlet, muhtarlık, noter, SGK) kullanılabilir.
- Kurgu hiçbir zaman gerçek haber, son dakika ya da resmi duyuru biçiminde sunulmaz.
- Hassas konular (siyaset, din, etnik) yalnızca alegoriyle işlenir.
- Motor yalnızca hikaye metni ve sahne notu üretir. Caption, ilk kare yazısı, yorum sorusu kapsam dışı.
