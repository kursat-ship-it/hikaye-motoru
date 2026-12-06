# Hikaye Motoru

Instagram Reels için seslendirilecek, yaklaşık 90 saniyelik özgün Türkçe spekülatif kısa hikayeler üreten motor.

## Temel ilke

Motor yalnızca ilginç fikir veya atmosfer üretmez. Bir spekülatif kuralın bir insanın gündelik hayatında yarattığı direnci, onu hangi bedelli seçime ittiğini ve seçimin doğrudan sonucunu kurar.

**Dramatik omurga:** istek → karşı güç → baskı → seçenekler → seçim → sonuç.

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

- `kurallar/`: çekirdek, hikâye tasarımı, Kural ve Nedensellik Kartı, eksenler, yazım, denetim, platform/güvenlik, trop kaydırma ve klişe sözlüğü
- `bankalar/`: kaynak kategorileri, rastgele havuz, yerel doku
- `motor/`: aşama talimatları
- `hafiza/`: tur durumu, hikâye kayıtları, seçimler ve klişe fikirler
- `hikayeler/`: biten metinler
- `araclar/rotasyon.py`: hafıza/rotasyon uyarıları, zar ve seçenek sırası
- `araclar/denetim.py`: ölçülebilir metin kontrolleri ve tahmini süre
- `araclar/kalip_kontrol.py`: hazır gerilim kalıpları ve arşivdeki uzun cümle tekrarları

## Kalite önceliği

1. Tek ve anlaşılır spekülatif kural: mekanizma, sınır, bedel, gözlenebilir sonuç.
2. Karakterin somut isteği ve gerçek karşı güç.
3. Sahne içinde zorlaşan seçim, bedel ve nedensel sonuç.
4. Tek dinleyişte anlaşılma, doğal Türkçe ve duygusal etki.
5. Ritim, görsel üretilebilirlik ve biçim.
6. Eksen rotasyonu.

Rotasyon ve rastgelelik araçları yaratıcılığın yerine geçmez. Dekor veya şehir değişikliği tek başına çeşitlilik değildir. Gündelik hayat mekânları laboratuvar/teknik tesislerle eşit derecede geçerlidir. Modelin kendi ürettiği fikirlerin olasılığını puanlaması kalite ölçütü değildir.

## Denetim

Yazım sonrası hem `python3 araclar/denetim.py hikayeler/<dosya>.md --yaz` hem de `python3 araclar/kalip_kontrol.py hikayeler/<dosya>.md` çalıştırılır. Otomatik kontroller editoryal değerlendirmenin yerine geçmez.
