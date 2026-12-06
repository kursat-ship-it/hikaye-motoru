# Yazım ilkeleri

Metin kulak için yazılır. Öncelik doğal Türkçe, anlaşılır neden-sonuç ve dramatik etki. Kısa cümle üretmek kendi başına kalite değildir.

## Uzunluk ve ritim

- Hedef yaklaşık 90 saniye; hikâyenin ihtiyacı belirler. Teknik süre tahmini `araclar/denetim.py --yaz` ile yapılır.
- Gereksiz kelime atılır ama dramatik anlar süreye sığsın diye kesilmez.
- Cümle uzunluğu doğal konuşma ritmine göre değişir. Art arda kesik cümleleri alışkanlık hâline getirme; gerektiğinde uzun cümle de kullan.
- Noktalama TTS için nefes haritasıdır: virgül kısa nefes, nokta tam durak, üç nokta seyrek gerilimli bekleyiş.
- Türkçede yüklem sondadır. Cümleleri İngilizce düşünce sırasıyla kurma.

## Doğal Türkçe

- Çeviri kokusunu cümle mimarisinde ara: sağa dallanan yan cümleler, gereksiz "ki", ulaç yerine sürekli "ve", gereksiz "bir", "tarafından", her cümlede -DIr.
- Özne ve iyelik zamirlerini gerekmedikçe düşür.
- "Sahip olmak", "gerçekleştirmek", "görüşme yapmak" gibi hafif fiiller yerine düz fiil kullan.
- Kanıtsallık tutarlı olsun: tanık anlatıcı -DI, duyan veya belge aktaran anlatıcı -mIş. Gerekçesiz geçiş yapma.
- Sürekli geçmiş (-yordu) yığma.
- Duygu adını söylemek yerine davranış göster; ama her duyguyu sembolik nesneyle anlatmaya çalışma.
- Diyalog fazla temiz yazılmasın. Konuşma edatları, yarım kalan cümleler ve sen/siz seçimi ilişkiyi taşıyabilir. Aşırı argo veya fonetik yazım zorunlu değil.
- Diyaloglar tema aforizması üretmek için kullanılmaz. Karakter, kendi amacı ve ilişkisi doğrultusunda konuşur.
- Rakamlar yazıyla yazılır; şapkalı harfler korunur (hâlâ, kâr).

## Yapı ve dramatik mantık

- Kural ilk birkaç cümlede sezilir; açıklama paragrafına dönüşmez.
- İlk yirmi saniyede kural, karakterin eylemi ve kuralın gözlenebilir tepkisi üzerinden anlaşılır. Gereken açıklama tek kısa cümleyi aşmamalı; ardından yeniden sahneye dönülmeli.
- "Bu sıradan bir X değildi", "Yeni nesil X böyle çalışıyordu" türü cihaz/kurum tanıtım kalıplarıyla paragraf açma.
- Her beat bilgi vermeli, baskıyı artırmalı, karakteri açığa çıkarmalı, seçimi zorlaştırmalı veya sonucu göstermeli.
- Omurga: istek → engel → baskı → seçim → sonuç.
- Kuralın mekanizması, tetikleyicisi, sınırı ve gözlenebilir sonucu belli olmalı. Finaldeki eylem tetikleyiciyi karşılamalı ve sonuç kuralın izin verdiği sonuç olmalı.
- Gerçek dünyadaki olağan bir olgu spekülatif sapma gibi sunulmaz.
- Ahlaki ikilem seçilirse iki seçenek de anlaşılır bir değere dayanmalı ve gerçek bedel taşımalı.
- Final yeni bir gizem eklemek yerine kurulmuş olayın sonucunu göstermeli veya önceden verilmiş ayrıntıyı yeniden anlamlandırmalı.
- Varsayılan final biçimi somut eylem, diyalog veya duyusal boşluktur. Temayı/duyguyu açıklayan aforizmayla bitirme.
- Atmosfer, olayın yerini tutmaz. İşlevi olmayan mutfak, hava, eşya veya şehir ayrıntısı çıkarılır.
- Yerel doku yalnızca hikâyenin eylemini veya karakterin hayatını etkiliyorsa kullanılır; şehir adı dekor olarak eklenmez.

## Diyalog ve sesli anlaşılma

- Karakterler dünyanın kuralını zaten biliyormuş gibi konuşur; kimse diğerine ansiklopedi anlatmaz.
- Karakterlerin sözdizimi ve kelime seçimi ilişkilerine ve kişiliklerine uysun.
- Bir karakterin sözü ilk dinleyişte anlaşılmıyorsa daha doğal ve açık biçimde yeniden kur.
- İzleyici metni okuyamayacak. Kişi, nesne, zaman ve zamir referansları açık olmalı.
- Ana kural, karakterin isteği ve çatışma geciktirilmeden tanıtılmalı.

## Sahne notları

- Her 1–2 cümle somut bir görsel imgeye bağlanabilir; her cümleye yeni nesne eklemek zorunlu değil.
- Görsel metni tekrar etmek zorunda değildir, karşı ritim kurabilir.
- Video 9:16 ve kodla üretilir. Kodla yapılamayacak sinematik tarif yerine stilize edilebilir imgeler kullan.
- Gerçek logo, amblem ve arayüz taklit edilmez (`kurallar/platform.md`).

## Çıktı formatı

Dosya adı: `hikayeler/YYYY-AA-GG-ascii-baslik.md` (küçük harf, Türkçe karakter yok, boşluk yerine tire).
Bir beat dramatik birimdir; birden fazla replik ve sahne içerebilir. `kelime` ve `tahmini_sure` alanlarını betik doldurur.

```markdown
---
baslik: <başlık>
tarih: <YYYY-AA-GG>
tur_id: <aktif-tur.json'daki id>
tohum: <kaynak kategorisi> · <ham gerçek, tek satır>
sapma: <tek spekülatif kural>
mekanizma: <kuralın işleyişi ve sınırı>
insan_secimi: <karakterin kararı ve bedeli>
eksenler: {sapma_turu: , ton: , yapi: , zaman: , olcek: , final: , duygu: , yerel_doku: , hook: }
konusmacilar: [ANLATICI, <karakter>]
denetim_yoksay: []
kelime:
tahmini_sure:
---

## Beat 1
REPLİK: ANLATICI | <okunacak metin>
REPLİK: <karakter> | <okunacak metin>
SAHNE: <cümle aralığı> · <tek odak: nesne / arayüz / mekan / tipografi> · <hareket>
SES: <ortam sesi ya da efekt, varsa>
```

Tek anlatıcılı hikâyede de her satır `REPLİK: ANLATICI | ...` biçimindedir. Bir REPLİK birden fazla satıra devam edebilir.
`denetim_yoksay`: bilinçli bırakılan ifadeler ve gerekçeleri. Her madde Kürşat'a gösterilir.
