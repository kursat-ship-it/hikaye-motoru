# Varsayılanı fark et

Akla ilk gelen seçenek, daha önce yapılmış her şeyin ortalamasıdır. Tanıdık geldiği için doğru gibi görünür; sorun da budur.
Bu dosya her yaratıcı seçimde uygulanır: tohum, fikir, format, hook, final, sahne, karakter adı.

## Kural

1. **Varsayılanı adlandır.** Seçenek üretmeden önce tek satır yaz: "Burada varsayılan X." Bu satır seçeneklerle birlikte kayda geçer (`varsayilanlar` alanı).
2. **X'i kullanma**, bu hikaye gerçekten istemiyorsa.
3. **Zıt klişeye kaçma.** "Karanlık yerine aydınlık", "teknoloji yerine doğa", "kötü şirket yerine iyi şirket" ikinci en sık cevaptır.
4. **Tuhaflık amaç değil.** Gerekçesi olmayan tuhaf seçim, güvenli seçim kadar boştur.
5. **Gerekçe testi.** Her seçeneğin yanında tek cümlelik gerekçe olur ve gerekçe bu tohumdan, bu sapmadan ya da bu karakterden gelir, genel zevkten değil.
6. **Başlangıç noktası dışarıdan gelir.** "En ilginç ne olur?" diye düşünerek başlama; bu düşünce her seferinde aynı yere varır. Başlangıcı tohum ve `rotasyon.py --zar` verir.

## Yapıştırma testi

Bir cümle, bir sahne ya da bir final değiştirilmeden başka bir hikayeye yapıştırılabiliyorsa fazla geneldir. Bu hikayeye ait bir ayrıntıyla yeniden yazılır.

## Yerel doku

- Yer, orada yaşayan birinin sıradan bir haftada bildiği şeylerle kurulur: otobüs durağındaki tabela, komşunun selamlaşması, bozuk olup kimsenin tamir etmediği şey.
- Dışarıdan birinin ilk saydığı şeyler alınmaz: yöresel yemek, kostüm, ünlü manzara, abartılmış şive.
- Çekilen il hakkında yeterli gündelik ayrıntı bilinmiyorsa daha az kullanılır. Boşluk ünlü şeylerle doldurulmaz.

## Karakter adları

Adlar, o yerde o kuşaktan insanların gerçekten taşıdığı adlardan seçilir. Tek bir stoktan (hep eski, hep edebi, hep "anlamlı" adlar) gelmez. Ad bir mesaj taşımaz.

## Metindeki varsayılan izleri

`klise-sozlugu.md` dışında, şu alışkanlıklar da varsayılanın izidir:

- Üçlü sıralama: üç sıfat, üç örnek, üç eylem, alışkanlıkla.
- Ayna cümleler: iki eş yarıdan kurulan slogan cümleleri.
- Somut görünmek için konan saat, tarih ve sayılar. Sayı yalnızca dinleyicinin ona ihtiyacı varsa kullanılır.
- Toparlayan, yükselten ya da fiyonk bağlayan son cümle. Hikaye bittiği yerde biter.
- Baştan sona aynı ritimde ilerleyen uzun, eşit cümleler.
- Gerçekmiş gibi duran uydurma bilgi. Tohumun gerçek dayanağı dışında gerçek iddiası yok.

## Kaçış da varsayılana dönüşür

Bir kez işe yarayan kaçış, tekrar kullanılınca yeni güvenli seçim olur. Şunlara refleksle uzanılmaz:

- Küçük bir kasaba, adı konmuş bir zanaatkar, sessiz bir tuhaf kural ve son cümlede tuhaf bir nesne.
- Başka bir alandan ödünç alınan zekice çerçeve (form, tablo, harita, tutanak, takvim) her seferinde.
- Hep aynı mesafede, hep aynı sakinlikte anlatıcı.
- Kesin saatler ve tarihlerle açılış.
- "Eski, analog, basılı" görünüm, konu istemediği halde.

Her hikayenin **ana hamlesi** birkaç sade kelimeyle kaydedilir (`ana_hamle`, ör. "ikinci tekil talimat, sapmayı karakter seviyor, sessiz final"). Konu değil hamle yazılır.
Seçenek sunmadan önce `python3 araclar/rotasyon.py --hamleler` ile son 10 hamleye bakılır. Bir seçenek ana hamlesini son hamlelerden biriyle paylaşıyorsa ya başka türden bir hamle seçilir ya da bu hikayenin neden onu gerektirdiği tek cümleyle yazılır.

## Göstermeden önce üç soru

1. Bu, başka bir hikayenin cevabı olabilir mi? Evetse fazla genel.
2. Çoğu kişinin ilk yapacağı şey bu mu? Evetse kaydır.
3. Bu seçimin burada neden uyduğunu, bu hikayeden bir gerçekle tek cümlede söyleyebiliyor muyum? Hayırsa gerekçesi yok.
