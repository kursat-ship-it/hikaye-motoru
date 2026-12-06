# Yazım ilkeleri

Metin kulak için yazılır. Önce hikaye yazılır, sonra süre ölçülür. Buradakiler ilkedir, sayısal şablon değildir.

## Uzunluk ve ritim

- Hedef süre 60–90 sn, hikayeye göre. Süreyi model hesaplamaz, `araclar/denetim.py --yaz` hesaplar ve frontmatter'a yazar.
- Gereksiz kelime atılır. Dramatik anlar süreye sığsın diye kesilmez.
- Cümle uzunluğu değişkendir. Kısa cümle bir araçtır, tik değildir: art arda üçten fazla kesik cümle olmaz.
- Noktalama TTS için nefes haritasıdır: virgül kısa nefes, nokta tam durak, üç nokta gerilimli bekleyiş (seyrek).
- Türkçede yüklem sondadır, dinleyici yüklemi bekler. Cümle başına en çok bir uzun sıfat-fiil öbeği.

## Doğal Türkçe

- Çeviri kokusu cümle mimarisinde aranır: sağa dallanan yan cümleler, "ki" bağlacı, ulaç yerine "ve", gereksiz "bir", "tarafından", her cümlede -DIr.
- Özne zamiri ve iyelik zamiri gerekmedikçe düşer ("O kapıyı açtı. O içeri girdi." değil).
- Hafif fiil yapıları ("sahip olmak", "gerçekleştirmek", "görüşme yapmak") yerine düz fiil.
- Kanıtsallık tutarlıdır: tanık anlatıcı -DI, duyan ya da belge aktaran anlatıcı -mIş. Bir hikaye içinde gerekçesiz değişmez.
- Sürekli geçmiş (-yordu) gerekmedikçe yığılmaz.
- Duygu adı yerine davranış.
- Diyalog fazla temiz yazılmaz: konuşma edatları (ya, işte, hani, şey, bari), yarım kalan cümleler, sen/siz seçimi ilişkiyi taşır.
- Yazım standarttır. Ses düşmeleri ("napıyon") yazıya dökülmez.
- Rakam yazıyla yazılır ("iki bin otuz bir"). Şapkalı harfler korunur (hâlâ, kâr).

## Yapı

- Kural açıklanmaz, sonuçlarından anlaşılır.
- Omurga merak boşluklarıdır: açılan sorular sırayla kapanırken yenileri açılır. Bu bir ilke, beat başına şart değil.
- Ahlaki ikilem seçilirse iki taraf da meşru bir değere dayanır. Test: izleyici aynı seçimi yapabilir mi?
- Hook türü 4. aşamada kodla çekilir. Hook her zaman çarpıcı bir cümle olmak zorunda değildir.

## Diyalog

- Karakterler dünyanın kuralını zaten biliyormuş gibi konuşur. Kimse kimseye kuralı anlatmaz.
- Her karakterin sözdizimsel bir imzası vardır: cümle uzunluğu, kip, kelime dağarcığı.
- Hibrit yapıda anlatıcı yalnızca çerçeve kurar, diyaloğun söylediğini tekrar etmez.
- Sesli dinlemede kural geç açılırsa hikaye anlaşılmayabilir. Kural en geç ortada sezilir hale gelir.

## Sahne notları

- Her 1–2 cümle somut bir görsel imgeye bağlanır: tek bir odak nesnesi, mekan ya da arayüz.
- Görsel metni tekrar etmek zorunda değildir, karşı ritim kurabilir.
- Video 9:16 ve kodla üretilir. Kodla yapılamayacak sinematik tarif (yağmurlu pencere, yavaş zoom, yüz ifadesi) yerine stilize edilebilir imgeler.
- Gerçek logo, amblem ve arayüz taklit edilmez (`kurallar/platform.md`).

## Çıktı formatı

Dosya adı: `hikayeler/YYYY-AA-GG-ascii-baslik.md` (küçük harf, Türkçe karakter yok, boşluk yerine tire).
Bir beat dramatik birimdir, içinde birden fazla replik ve sahne olabilir. `kelime` ve `tahmini_sure` alanlarını betik doldurur.

```markdown
---
baslik: <başlık>
tarih: <YYYY-AA-GG>
tur_id: <aktif-tur.json'daki id>
tohum: <kaynak kategorisi> · <ham gerçek, tek satır>
sapma: <tek spekülatif kural>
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

Tek anlatıcılı hikayede de her satır `REPLİK: ANLATICI | ...` biçimindedir. Bir REPLİK birden fazla satıra devam edebilir.
`denetim_yoksay`: bağlamında bilinçli bırakılan ifadeler (ör. memur karakterin -DIr'ı). Her madde Kürşat'a gösterilir.
