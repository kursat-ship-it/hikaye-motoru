# Denetim

Denetim iki ayrı işi yapar: kod ölçülebilir biçim sorunlarını bulur; editoryal değerlendirme hikâyenin çalışıp çalışmadığını inceler. Bu iki katman birbirinin yerine geçmez.

## A. Kodla ölçülen kontroller

`python3 araclar/denetim.py hikayeler/<dosya>.md --yaz`

| Kontrol | Başlangıç eşiği | Kapsam |
|---|---|---|
| -DIr / -mAktAdIr ile biten cümle oranı | %15 üstü | Yalnız anlatıcı |
| Cümle uzunluğu değişkenlik katsayısı | 0,40 altı | Tüm metin |
| Art arda kesik cümle (≤ 5 kelime) | 3 üstü | Tüm metin |
| Duygu adı | 2 üstü | Yalnız anlatıcı |
| "X değil, Y" ve paralel kalıplar | 0 üstü | Tüm metin |
| Vaaz ve klişe sözlüğü | herhangi biri | Tüm metin |
| Rakam | herhangi biri | Tüm metin |
| Konuşmacı sayısı | 3 üstü | — |
| Boş SAHNE | herhangi biri | — |
| Frontmatter eksen değeri | tabloda yoksa | — |
| Tahmini süre | 60–90 sn dışı | — |

Bunlar uyarıdır, otomatik kalite puanı değildir. Cümle uzunluğu değişkenliği veya kesik cümle eşiği, doğal anlatımı bozacak biçimde mekanik olarak sağlanmaz. Bilinçli tercihler `denetim_yoksay` listesine gerekçesiyle yazılır.

## B. Editoryal denetim

Her başlığı 1–5 arasında puanla. Her puan için metinden somut kanıt göster. 3'ün altındaki alanlar revizyon gerektirir. Puan toplamı tek başına karar vermez; kritik bir nedensellik hatası yüksek toplamla telafi edilemez.

| Alan | Ağırlık | Denetim sorusu |
|---|---:|---|
| Özgünlük | 10 | Tanıdık bir fikrin yalnızca dekoru mu değişmiş, yoksa mekanizma/çatışma gerçekten farklı mı? |
| Spekülatif kural | 15 | Tek, gerçek anlamda spekülatif, anlaşılır ve sınırları belli mi? |
| Karakter ve motivasyon | 15 | Kişinin somut isteği ve kişisel nedeni var mı? |
| Çatışma ve nedensellik | 20 | Engel, baskı, seçim ve sonuç birbirini doğuruyor mu? |
| Bedel ve duygusal etki | 15 | Karar bir şeyi riske atıyor mu; duygu önceden kurulmuş mu? |
| Final | 10 | Final kurulmuş olaylardan doğuyor mu, yoksa yeni gizem mi açıyor? |
| Hook ve tempo | 5 | İlk saniyelerde merak ve yön duygusu birlikte var mı? |
| Türkçe ve sesli anlaşılma | 10 | Bir dinleyişte anlaşılıyor ve doğal duyuluyor mu? |

### Kritik hata bayrakları

Aşağıdakilerden biri varsa hikâye revizyona döner; puan ortalaması bunu geçersiz kılamaz:

- Kural gerçek bir olgudan ibaret veya spekülatif sapma belirsiz.
- Mekanizma kendi içinde çelişkili ya da sonucu açıklanamıyor.
- Karakterin kararı yok; olaylar onun yerine gerçekleşiyor.
- Karar ile sonuç arasında nedensel bağ yok.
- Final, daha önce kurulmamış bir bilgiye veya keyfî etkiye dayanıyor.
- Temel kural veya karakter ilişkisi tek dinleyişte anlaşılmıyor.

### Dinleme testi

Metni ekranda okumadan, yalnızca sesini duyan birinin anlayacağı varsayımıyla denetle:

1. İlk birkaç cümlede kim ve neyin ters gittiği belli mi?
2. Ana kural tek dinleyişte kavranıyor mu?
3. Karakterin ne istediği ve neden şimdi harekete geçtiği anlaşılıyor mu?
4. Seçim anında seçenekler ve bedeller görünür mü?
5. Finalin ne anlama geldiği açıklama gerektirmeden hissediliyor mu?

### Revizyon protokolü

1. En önemli 1–3 sorunu belirle; her birini metinden örnekle.
2. Kök nedeni sınıflandır:
   - Kural/mekanizma → hikâye tasarımına dön.
   - Karakter/çatışma/bedel/sonuç → dramatik iskelete dön.
   - Cümle/diyalog/ritim → yazımda düzelt.
3. Yalnızca cümleleri yamayarak yapısal sorunu gizleme.
4. En fazla iki revizyon turu. Her turdan sonra kritik hata bayraklarını ve dinleme testini yeniden uygula.
5. Süre 90 saniyeyi aşıyorsa dramatik beat çıkarma kararını Kürşat'a sor. 60 saniyenin altındaysa doldurma yazma.

## Benzerlik

Fikir aşamasında son 20 hikâyeyle konuya göre değil, spekülatif mekanizma ve ana anlatı hamlesine göre karşılaştır. Rotasyon kodu yalnızca kayıtlı eksen değerlerini kontrol eder; özgünlüğü ölçmez.
