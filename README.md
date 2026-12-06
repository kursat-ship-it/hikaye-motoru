# Hikaye Motoru

Instagram Reels için seslendirilecek, yaklaşık 90 saniyelik özgün Türkçe spekülatif kısa hikayeler üreten motor.

## Temel ilke

Motor yalnızca ilginç fikir veya atmosfer üretmez. Bir spekülatif kuralın bir insanı nasıl zor durumda bıraktığını, onu hangi seçime ittiğini ve seçimin neyi değiştirdiğini kurar.

**Dramatik omurga:** istek → engel → baskı → seçim → sonuç.

## Akış

| # | Aşama | Talimat |
|---|---|---|
| 1 | Tohum avı | `motor/01-tohum.md` |
| 2 | Fikir keşfi | `motor/02-fikir.md` |
| 3 | Anlatım yaklaşımı | `motor/03-format.md` |
| 4 | Dramatik iskelet | `motor/04-iskelet.md` |
| 5 | Yazım | `motor/05-yazim.md` |
| 6 | Editoryal denetim | `motor/06-denetim.md` |
| 7 | Son onay ve kayıt | `motor/07-onay.md` |

## Klasörler

- `kurallar/`: çekirdek, hikâye tasarımı sözleşmesi, eksenler, yazım, denetim, platform/güvenlik, trop kaydırma ve klişe sözlüğü
- `bankalar/`: kaynak kategorileri, rastgele havuz, yerel doku
- `motor/`: aşama talimatları
- `hafiza/`: tur durumu, hikâye kayıtları, seçimler ve klişe fikirler
- `hikayeler/`: biten metinler
- `araclar/rotasyon.py`: hafıza/rotasyon uyarıları, zar, seçenek sırası
- `araclar/denetim.py`: ölçülebilir metin kontrolleri, kelime ve süre tahmini

## Kalite önceliği

1. Tek ve anlaşılır spekülatif sapma.
2. Karakterin somut isteği ve kişisel nedeni.
3. Gerçek engel, seçim ve bedel.
4. Neden-sonuç ilişkisi ve kurulmuş olaylardan doğan final.
5. Tek dinleyişte anlaşılma ve doğal Türkçe.
6. Ritim, sahne ve teknik biçim.
7. Eksen rotasyonu.

Rotasyon ve rastgelelik araçları yaratıcılığın yerine geçmez. Eksik eksenler farklılık sayılmaz. Modelin kendi ürettiği fikirlerin olasılığını puanlaması kalite ölçütü değildir.

Çalışma tetikleri ve süreç: `CLAUDE.md`.
