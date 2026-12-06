# Denetim

Denetim iki ayrı işi yapar: kod ölçülebilir biçim sorunlarını bulur; editoryal değerlendirme hikâyenin çalışıp çalışmadığını inceler. Bu iki katman birbirinin yerine geçmez.

## A. Kodla ölçülen kontroller
`python3 araclar/denetim.py hikayeler/<dosya>.md --yaz`
`python3 araclar/kalip_kontrol.py hikayeler/<dosya>.md`

| Kontrol | Başlangıç eşiği | Kapsam |
|---|---|---|
| -DIr / -mAktAdIr oranı | %15 üstü | Yalnız anlatıcı |
| Cümle uzunluğu değişkenliği | 0,40 altı | Tüm metin |
| Art arda kesik cümle | 3 üstü | Tüm metin |
| Duygu adı | 2 üstü | Yalnız anlatıcı |
| Paralel kalıplar | herhangi biri | Tüm metin |
| Klişe/vaaz sözlüğü | herhangi biri | Tüm metin |
| Rakam | herhangi biri | Tüm metin |
| Konuşmacı sayısı | 3 üstü | — |
| Boş sahne | herhangi biri | — |
| Frontmatter eksenleri | geçersiz/eksik | — |
| Süre tahmini | 60–90 sn dışı | — |
| Hazır gerilim kalıpları | herhangi biri | Tüm metin |
| Önceki hikâyelerle birebir uzun cümle | herhangi biri | Hikâye arşivi |

Bunlar uyarıdır, otomatik kalite puanı değildir. Süre hesabındaki hece hızı tahmindir, gerçek TTS ölçümü değildir. Uyarılar doğal anlatımı bozacak biçimde mekanik olarak düzeltilmez.

## B. Editoryal denetim
Her başlığı 1–5 arasında puanla ve her puan için metinden kanıt göster. 3'ün altındaki alanlar revizyon gerektirir. Kritik nedensellik hatası yüksek toplamla telafi edilemez.

| Alan | Ağırlık | Denetim sorusu |
|---|---:|---|
| Özgünlük | 10 | Mekanizma ve ana anlatı hamlesi gerçekten farklı mı? |
| Spekülatif kural | 15 | Tek, anlaşılır, sınırları belli ve kendi içinde tutarlı mı? |
| Karakter ve motivasyon | 15 | Somut istek ve kişisel neden var mı? |
| Çatışma ve nedensellik | 20 | Karşı güç, baskı, seçim ve sonuç birbirini doğuruyor mu? |
| Bedel ve duygusal etki | 15 | Karar gerçek bir şeyi riske atıyor mu? |
| Final | 10 | Kurulmuş olayların sonucu mu? |
| Hook ve tempo | 5 | Merakla birlikte yön duygusu veriyor mu? |
| Türkçe ve sesli anlaşılma | 10 | Bir dinleyişte doğal ve anlaşılır mı? |

### Kritik hata bayrakları
- Kural gerçek olgudan ibaret veya belirsiz.
- Mekanizma çelişkili ya da sonuç açıklanamıyor.
- Karakterin kararı yok; olaylar onun yerine gerçekleşiyor.
- Karşı güç/baskı yok veya yalnızca özet cümleyle geçiştiriliyor.
- Karar ile sonuç arasında nedensel bağ yok.
- Final kurulmamış bilgiye veya keyfî etkiye dayanıyor.
- Temel kural/ilişki tek dinleyişte anlaşılmıyor.

Bunlardan biri varsa hikâye revizyona döner; puan ortalaması bunu geçersiz kılamaz.

## C. Çeşitlilik denetimi
Dekor, şehir ve meslek değişikliği tek başına çeşitlilik değildir. Son hikâyelerle şu boyutları karşılaştır:
- Karakterin gündelik rolü ve ilişkisi.
- İsteğin türü ve kişisel nedeni.
- Karşı gücün kaynağı.
- Kararın biçimi ve bedeli.
- Kuralın gündelik hayata dokunduğu nokta.
- Finalin fiziksel/ilişkisel sonucu.

Aynı "yalnız uzman + teknik tesis + anomali + geçmiş kayıp + gece kararı" iskeletinin tekrarını işaretle. Ancak çeşitlilik adına zorunlu karşı-kalıp kurma. Laboratuvar/teknoloji hikâyesi yasak değildir; yalnızca varsayılan seçenek değildir.

## D. Dinleme ve revizyon
1. Yalnız ses üzerinden kuralı, isteği, engeli, seçimi ve sonucu anlama testi yap.
2. Kök nedeni sınıflandır: kural/mekanizma → tasarım; karakter/çatışma/sonuç → iskelet; ifade/ritim → yazım.
3. En fazla iki revizyon turu. Her turda en önemli 1–3 sorunu düzelt.
4. Kritik bayrak sürüyorsa yayın onayı verme.
5. Süre 90 saniyeyi aşıyorsa beat çıkarma kararını Kürşat'a sor; 60 saniyenin altını doldurmak için atmosfer ekleme.
