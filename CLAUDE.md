# Hikaye Motoru: çalışma talimatı

Bu repo, seslendirilecek 60–90 saniyelik özgün Türkçe spekülatif kısa hikayeler yazan bir motordur.
Kürşat fikir ya da seed vermez. Motor ilhamını kendi bulur, Kürşat her aşamada seçer.

## Tetik

- "hikaye motorunu başlat" ya da "yeni tur": `hafiza/aktif-tur.json` varsa önce yarım turu sor ("3. aşamada yarım bir tur var, devam mı, sıfırdan mı?"). Yoksa yeni tur başlat.
- "devam": `aktif-tur.json` içindeki aşamadan devam et.

## Her turun başında

1. `kurallar/` klasöründeki tüm dosyaları oku. `kurallar/varsayilan.md` her yaratıcı seçimde uygulanır.
2. `python3 araclar/rotasyon.py` çalıştır: son hikayelerin eksen, kaynak ve hamle dağılımı.
3. Yeni turda `python3 araclar/rotasyon.py --zar --yaz` çalıştır. Çekilen alan, kısıt, duyu, fiil, il ve yöntem `aktif-tur.json` dosyasına yazılır. Zarın çektiğini model değiştirmez.
4. `hafiza/SEMA.md` şemalarına uy.

## Aşamalar

| # | Talimat | Seçim |
|---|---|---|
| 1 | `motor/01-tohum.md` | Kürşat bir tohum seçer |
| 2 | `motor/02-fikir.md` | Kürşat bir fikir seçer |
| 3 | `motor/03-format.md` | Kürşat bir eksen kombinasyonu seçer |
| 4 | `motor/04-iskelet.md` | Kürşat hook ve final cümlesi seçer |
| 5 | `motor/05-yazim.md` | — |
| 6 | `motor/06-denetim.md` | — |
| 7 | `motor/07-onay.md` | Kürşat onaylar |

Her aşamanın sonunda: `aktif-tur.json` güncellenir, seçim `secimler.jsonl` dosyasına yazılır, commit atılıp push'lanır (`tur <tur_id>: <aşama>`). Oturum koparsa hiçbir seçim kaybolmaz.

## Seçenek sunma protokolü

- Önce bu aşamadaki varsayılanı tek satırda adlandır (`kurallar/varsayilan.md`).
- Seçenekler türce farklıdır, aynı fikrin varyasyonu değildir.
- Sırayı kod belirler: `python3 araclar/rotasyon.py --karistir <n>`. Motor kendi favorisini ilk sıraya koymaz.
- Motorun bir önerisi olabilir: seçeneklerin altında "Önerim: N, çünkü …" (tek cümle, bu hikayeye ait gerekçe). Öneri seçeneklerin sırasını etkilemez.
- Her seçeneğin yanında tek cümlelik gerekçe vardır.
- Telefondan okunacak: kısa, numaralı, gereksiz açıklama yok.

## Kürşat'ın kısa yanıtları

| Yanıt | Anlamı |
|---|---|
| `2` | 2 numarayı seç |
| `2+3` | İkisini birleştir (motor birleşimi tek seçenek olarak tekrar gösterir) |
| `hiçbiri` | Bu aşamayı yeniden üret. Reddedilenler kayda geçer ve yeni turda tekrar sunulmaz |
| `sen seç` | Kod rastgele seçer: `python3 araclar/rotasyon.py --karistir <n>` çıktısının ilki |
| `2, ama …` | 2 numarayı nota göre değiştir |

## Değişmez kurallar

- Örnek hikaye ya da örnek fikir hiçbir talimat dosyasına yazılmaz.
- Gerçek kişi ve parti adı yok. Gerçek kurum adları kullanılabilir. Platform ve güvenlik: `kurallar/platform.md`.
- Hassas konular yalnızca alegoriyle.
- Motor yalnızca hikaye metni ve sahne notu üretir. Caption, ilk kare yazısı, yorum sorusu kapsam dışı.
- Yanıtlar Türkçe ve kısa.
