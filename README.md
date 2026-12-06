# Hikaye Motoru

Instagram Reels için seslendirilecek, 60–90 saniyelik özgün Türkçe spekülatif kısa hikayeler yazan motor.
Motor ilhamını kendi bulur. Kürşat fikir ya da seed vermez, beş noktada seçim yapar.

Çalışma talimatı ve tetik: `CLAUDE.md`. Tasarım dokümanı: https://claude.ai/artifact/5iymsLKu3y4N2DnMHR1goC

## Akış

| # | Aşama | Kim | Talimat |
|---|---|---|---|
| 1 | Tohum avı | Motor → Kürşat seçer | `motor/01-tohum.md` |
| 2 | Fikir | Motor → Kürşat seçer | `motor/02-fikir.md` |
| 3 | Format ve ton | Motor → Kürşat seçer | `motor/03-format.md` |
| 4 | İskelet | Motor → Kürşat seçer | `motor/04-iskelet.md` |
| 5 | Yazım | Motor | `motor/05-yazim.md` |
| 6 | Denetim | Motor | `motor/06-denetim.md` |
| 7 | Son onay ve kayıt | Kürşat onaylar | `motor/07-onay.md` |

## Klasörler

- `kurallar/`: çekirdek, eksenler (tek kaynak), varsayılanı fark etme, yazım, denetim, platform ve güvenlik, trop kaydırma, klişe sözlüğü
- `bankalar/`: kaynak kategorileri, rastgele havuz (kod çeker), yerel doku (başlangıç havuzu)
- `motor/`: aşama talimatları
- `hafiza/`: `SEMA.md`, `aktif-tur.json` (yarım tur), `hikayeler.jsonl`, `secimler.jsonl`, `klise-fikirler.jsonl`
- `hikayeler/`: biten metinler
- `araclar/rotasyon.py`: dağılım, zar, aday denetimi, hook çekme, sıra karıştırma, Verbalized Sampling seçimi, ana hamleler
- `araclar/denetim.py`: ölçülebilir metin kontrolleri, `--yaz` ile kelime ve süre

## İlkeler

- Rastgeleliği ve rotasyon denetimini model değil kod yapar.
- Her yaratıcı seçimde önce varsayılan adlandırılır, sonra ondan uzaklaşılır (`kurallar/varsayilan.md`).
- Örnek hikaye ya da örnek fikir hiçbir talimat dosyasına konmaz.
- Platform ve güvenlik kuralları: `kurallar/platform.md`.
