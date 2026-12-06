# Yazım ilkeleri

Metin kulak için yazılır. Önce hikaye yazılır, sonra okuma süresi ölçülür. Hiçbiri sayısal şablon değildir.

## Uzunluk ve ritim

- Hedef süre 60–90 sn, hikayeye göre. Başlangıç tahmini 110–200 kelime. Gerçek kelime/dakika, kullanılacak TTS sesiyle ölçülüp `araclar/denetim.py` içindeki `WPM` değerine yazılacak.
- Gereksiz kelime atılır. Dramatik anlar süreye sığsın diye kesilmez. Süre aşılırsa sahne sayısı azaltılır, cümle sıkıştırılmaz.
- Cümleler ortalamada kısa ama değişken. 3–6 kelimelik kesik cümleler uzun cümlelerle karışır. Tekdüze uzunluk bir AI işaretidir.
- Noktalama TTS için nefes haritasıdır: virgül kısa nefes, nokta tam durak, üç nokta gerilimli bekleyiş.
- Fiilin sonda olması doğal gerilim yaratır. Devrik cümle az ve bilinçli.

## Doğal Türkçe

- Çeviri kokusu cümle mimarisinde aranır: sağa dallanan yan cümleler, "ki" bağlacı, ulaç yerine "ve", gereksiz "bir" ve "tarafından", her cümlede -DIr.
- Duygu adı yerine davranış.
- Yazım standart, tonlama gündelik. Ses düşmeleri ("napıyon") yazıya dökülmez.

## Yapı

- Hook her zaman imkansız bir cümle değildir. Bazen normal görünen ama hafif yanlış bir cümle daha güçlüdür.
- Omurga merak boşlukları zinciridir: her cevap yeni bir soru açar. Ortada yeni bilgi şart değil, var olan bilginin anlamını değiştirmek yeter.
- Ahlaki ikilem seçilirse iki taraf da meşru bir değere dayanır. Test: izleyici karakteri yargılarken kendisi de aynı seçimi yapabilir mi?

## Diyalog

- Karakterler dünyanın kuralını zaten biliyormuş gibi konuşur. Kural yan etki olarak çıkar: yanlış anlama, rutinin bozulması ya da bürokratik işlem dili.
- İlk 10 saniyede kuralı açıklayan cümle olmaz.
- Her karakterin sözdizimsel imzası vardır: cümle uzunluğu, kip, kelime dağarcığı.
- Hibrit yapıda anlatıcı yalnızca çerçeve kurar, diyaloğun söylediğini tekrar etmez.
- Konuşmacı etiketi metadata olarak tutulur, okunmaz. Ses efekti ve ortam sesi SES alanına yazılır, METİN alanına girmez.

## Sahne notları

- Her 1–2 cümle somut bir görsel imgeye bağlanır: tek bir odak nesnesi, mekan ya da arayüz.
- Sahne süresi esnek, 3–10 sn. Geçiş cümle sonunda.
- Görsel metni tekrar etmek zorunda değildir, karşı ritim kurabilir.
- Video 9:16 dikey ve kodla üretilir. Fotogerçekçi tarif yerine stilize edilebilir imgeler tercih edilir.

## Çıktı formatı

```markdown
---
baslik: <başlık>
tarih: <YYYY-AA-GG>
tohum: <kaynak kategorisi> · <ham gerçek, tek satır>
sapma: <tek spekülatif kural>
eksenler: {ton: , yapi: , zaman: , olcek: , sapma_turu: , hook: , final: , duygu: , yerel_doku: }
konusmacilar: [ANLATICI | <karakter: ses tarifi>]
kelime: <sayı>
tahmini_sure: <sn>
---

## Beat 1
KONUŞMACI: <ad>
METİN: <okunacak cümleler>
SAHNE: <tek odak nesnesi / mekan / arayüz, ışık, hareket>
SES: <ortam sesi ya da efekt, varsa>
```
