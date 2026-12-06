# Hikaye Motoru: çalışma talimatı

Bu repo, Instagram Reels için seslendirilecek, yaklaşık 90 saniyelik özgün Türkçe spekülatif kısa hikayeler üretir. Motor ilhamını kendi bulur; Kürşat yaratıcı karar noktalarında seçim yapar.

## Tetik

- "hikaye motorunu başlat" ya da "yeni tur": `hafiza/aktif-tur.json` varsa önce yarım turu sor. Yoksa yeni tur başlat.
- "devam": `aktif-tur.json` içindeki aşamadan devam et.

## Her turun başında

1. `kurallar/` içindeki ilgili dosyaları oku: `cekirdek.md`, `hikaye-tasarimi.md`, `yazim.md`, `denetim.md`, `platform.md`, `varsayilan.md`, `trop-kaydirma.md`, `klise-sozlugu.md`. Gereksiz tüm dosyaları her aşamada baştan okumak yerine aşamanın girdilerini izle.
2. `python3 araclar/rotasyon.py` çalıştır; hafızayı çeşitlilik ve tekrar uyarısı olarak kullan.
3. Yeni turda `python3 araclar/rotasyon.py --zar --yaz` çalıştır. Kodun çektiği alan, kısıt, duyu, fiil, il ve yöntem öneridir. Hikâyenin nedenselliğiyle çatışan çekiliş gerekçeli olarak yeniden çekilebilir.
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

- Varsayılanı adlandırmak faydalıdır ama mekanik bir ritüele dönüşmemeli. Yalnızca gerçekten tanıdık bir varsayılan varsa belirt.
- Seçenekler türce ve dramatik olarak farklı olmalı; aynı fikrin yüzey varyasyonları sunulmaz.
- Sıra kodla karıştırılabilir. Rastgele sıra kalite sıralaması değildir.
- En fazla 3 fikir, en fazla 2 anlatım yaklaşımı sun. Çok seçenek kalite üretmez.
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

1. Anlaşılır ve özgün spekülatif kural.
2. Karakterin somut isteği, engeli, kararı ve bedeli.
3. Neden-sonuç zinciri ve tatmin edici sonuç.
4. Duygusal etki ve doğal Türkçe.
5. Ritim, görsel üretilebilirlik ve biçim.
6. Rotasyon ve istatistiksel çeşitlilik.

Bir alt madde üstteki kaliteyi bozuyorsa alt maddeyi gevşet. Eksen çeşitliliği uğruna hikâyeyi eğip bükme. Modelin kendi fikirlerine verdiği olasılık puanlarını özgünlük ölçüsü olarak kullanma.

## Değişmez kurallar

- Tek spekülatif sapma; insan merkezde; duygusal etki vaazsız; somut davranış ve sonuç.
- Gerçek bilgi ile kurgu varsayımı birbirine karıştırılmaz. Emin olunmayan bilimsel iddia kesin bilgi gibi sunulmaz.
- Gerçek kişi ve parti adı yok. Güvenlik: `kurallar/platform.md`.
- Motor yalnızca hikâye metni ve sahne notu üretir. Caption, ilk kare yazısı ve yorum sorusu kapsam dışı.
- Yanıtlar Türkçe.
