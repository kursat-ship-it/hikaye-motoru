# Hikaye Motoru: çalışma talimatı

Bu repo, Instagram Reels için seslendirilecek, yaklaşık 90 saniyelik özgün Türkçe spekülatif kısa hikayeler üretir. Motor ilhamını kendi bulur; Kürşat yaratıcı karar noktalarında seçim yapar.

## Tetik
- "hikaye motorunu başlat" ya da "yeni tur": `hafiza/aktif-tur.json` varsa önce yarım turu sor. Yoksa yeni tur başlat.
- "devam": `aktif-tur.json` içindeki aşamadan devam et.

## Her turun başında
1. İlgili aşamanın kurallarını oku: `cekirdek.md`, `hikaye-tasarimi.md`, `mekanizma-katalogu.md`, `kural-nedensellik-karti.md`, `yazim.md`, `denetim.md`, `platform.md`, `varsayilan.md`, `trop-kaydirma.md`, `klise-sozlugu.md`.
2. `python3 araclar/rotasyon.py` çalıştır. Hafızayı yalnızca tekrar uyarısı olarak kullan.
3. Yeni turda `python3 araclar/rotasyon.py --zar --yaz` çalıştır. Çekilişler öneridir; hikâyenin insanî ve nedensel mantığıyla çatışıyorsa gerekçeli olarak değiştir.
4. `hafiza/SEMA.md` şemalarına uy.

## Aşamalar
| # | Aşama | Talimat | Kürşat'ın rolü |
|---|---|---|---|
| 1 | Tohum | `motor/01-tohum.md` | Tohum seçer |
| 2 | Fikir keşfi | `motor/02-fikir.md` | Dramatik potansiyeli olan fikri seçer |
| 3 | Anlatım yaklaşımı | `motor/03-format.md` | Gerekirse anlatım biçimini seçer |
| 4 | Dramatik iskelet | `motor/04-iskelet.md` | Çatışma/iskeleti onaylar |
| 5 | Yazım | `motor/05-yazim.md` | — |
| 6 | Editoryal denetim | `motor/06-denetim.md` | — |
| 7 | Son onay ve kayıt | `motor/07-onay.md` | Onaylar |

Her aşamanın sonunda `aktif-tur.json` güncellenir, seçim `secimler.jsonl` dosyasına yazılır, commit ve push yapılır. Oturum koparsa hiçbir seçim kaybolmaz.

## Seçenek sunma protokolü
- Seçenekler türce ve dramatik olarak farklı olmalı; aynı fikrin dekor varyasyonları sunulmaz.
- En fazla 3 fikir, en fazla 2 anlatım yaklaşımı sun. Çok seçenek kalite üretmez.
- Her fikirde karakter, somut istek, karşı güç, karar ve bedel görünür olmalı.
- Öneri verilecekse hikâyeye özgü gerekçe tek cümle olmalı.
- Telefonda okunacak: kısa, numaralı, gereksiz açıklama yok.

## Kürşat'ın kısa yanıtları
| Yanıt | Anlamı |
|---|---|
| `2` | 2 numarayı seç |
| `2+3` | İkisini birleştir; birleşim tek seçenek olarak tekrar gösterilir |
| `hiçbiri` | Aşamayı yeniden üret; reddedilenler kayda geçer |
| `sen seç` | Motor, en güçlü dramatik gerekçeye göre seçer |
| `2, ama …` | 2 numarayı nota göre değiştir |

## Kalite önceliği
1. Tek ve anlaşılır spekülatif kural; mekanizma, tetikleyici, sınır ve gözlenebilir sonuç.
2. Karakterin somut isteği, kişisel nedeni ve karşısındaki gerçek direnç.
3. Sahne içinde zorlaşan seçim, bedel ve neden-sonuç zinciri.
4. Duygusal etki, doğal Türkçe ve tek dinleyişte anlaşılma.
5. Ritim, görsel üretilebilirlik ve biçim.
6. Rotasyon ve istatistiksel çeşitlilik.

Bir alt madde üstteki kaliteyi bozuyorsa alt maddeyi gevşet. Eksen çeşitliliği uğruna hikâyeyi eğip bükme. Modelin kendi fikirlerine verdiği olasılık puanlarını özgünlük ölçüsü olarak kullanma.

## Değişmez kurallar
- Tek spekülatif sapma; insan merkezde; duygusal etki vaazsız; somut davranış ve sonuç.
- Gerçek bilgi ile kurgu varsayımı birbirine karıştırılmaz.
- Gerçek kişi ve parti adı yok. Güvenlik: `kurallar/platform.md`.
- Laboratuvar, uzman, gece vardiyası, kayıp yakını, klavye başında karar ve benzeri unsurlar varsayılan hikâye kalıbı değildir. Gündelik hayat, aile, ilişki, iş, borç, bakım, komşuluk ve kamusal hizmetler eşit derecede geçerli sahnelerdir.
- Teknoloji/cihaz ve biyometrik ölçüm fikirleri varsayılan değildir. Fikir keşfinde mekanizma aileleri çeşitlendirilir; nesne değişikliği tek başına özgünlük sayılmaz.
- Finalde tema/duygu açıklayan aforizma yerine somut eylem, diyalog veya duyusal sonuç tercih edilir.
- Kuralın final eylemiyle tetikleyici ve sonuç eşleşmesi yayın öncesi zorunlu editoryal kontroldür.
- "Sapma" sözcüğünü hikâye içinde teknik etiket gibi kullanma; kuralı doğal Türkçeyle anlat.
- Motor yalnızca hikâye metni ve sahne notu üretir. Caption, ilk kare yazısı ve yorum sorusu kapsam dışı.
- Yanıtlar Türkçe.
