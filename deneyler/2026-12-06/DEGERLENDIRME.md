# Beş Otomatik Hikâye Denemesi · 2026-12-06

## Deney notu

Beş taslak üretildi ve beş ayrı eleştiri perspektifinden değerlendirildi. Mevcut aktif tur `2026-12-06-c` ve `Son Çıkan` dosyası değiştirilmedi.

**Uygulama sadakati:** Bu bir kontrollü prototip turudur, motorun kodunu birebir çalıştıran tam bir yürütme değildir. Rastgele zar değerleri ayrı ayrı üretildi; ancak `araclar/rotasyon.py` GitHub üzerinde çalıştırılmadı. Motorun her aşamadaki tam aday havuzu (6 tohum, 8 fikir + Verbalized Sampling, format seçenekleri, hook/final alternatifleri) eksiksiz kurulmadı. Seçimler ve hikâyeler model tarafından otomatik tamamlandı. Süreler `denetim.py` çalıştırılarak değil, aynı hece/saniye varsayımıyla yaklaşık hesaplandı. Bu nedenle sonuçlar motorun nihai performans testi değil, ilk yaratıcı kalite denemesidir.

## Beş deneme

| # | Hikâye | Ana mekanizma | Tahmini süre | Ortalama puan |
|---|---|---|---:|---:|
| 1 | Ağırlık Haritası | Hayvanın haritadaki ağırlığı parsele tohum vergisi olur | 63 sn | 5,0/10 |
| 2 | İade Isısı | Kayıtta iade edilmemiş görünen kitap yıllar içinde ısınır | 59 sn | 7,1/10 |
| 3 | Kiralık Çukur | Kiralanan yol çukuru yalnızca kiracı için düzleşir | 56 sn | 5,8/10 |
| 4 | Balın Tadı | Bağışlanan çiçeğin tadı, oksijen düşünce balda belirir | 61 sn | 5,3/10 |
| 5 | Miras Işığı | LED panoda adı yanan kişi tohumu miras alabilir | 55 sn | 6,0/10 |

Süreler ölçüm değil tahmindir. Motorun hedefi 60–90 saniye; 2, 3 ve 5 bu alt sınırın altında kalıyor. Kurala göre kısa metinler sırf süre dolsun diye şişirilmemeli.

## Ayrı değerlendirme turları

Bu beş rol, birbirlerinin yorumlarını görmeden aynı metinleri ayrı ölçütlerle inceledi. Gerçek bağımsız LLM ajanları değildir; aynı modelin rol-temelli değerlendirme geçişleridir.

### 1. Edebiyat eleştirmeni

- **Ağırlık Haritası — 5,5/10:** Görsel fikri akılda kalıcı; fakat köpeğin ağırlığının vergiye dönüşmesi şiirsel bir çağrışım olarak kalıyor. Kadının kaybı ve seçimi dramatik olarak açılmıyor.
- **İade Isısı — 7,5/10:** Nesne üzerinden yas ve gecikmiş dönüş iyi kurulmuş. Kitabın ısısının düşmesi güçlü bir imge; ancak adamın annesiyle ilişkisi bir cümle daha somutlaştırılabilir.
- **Kiralık Çukur — 6/10:** Kamusal hizmetin kişisel ayrıcalığa dönüşmesi iyi bir toplumsal fikir. Finalin cam titreşimine bağlanması, ahlaki çatışmanın duygusal karşılığını zayıflatıyor.
- **Balın Tadı — 5,5/10:** Duyusal dünya zarif, ama olay örgüsü çok az değişiyor. Çiçeğin bağışı ile balın tadı arasındaki bağ yeterince dramatize edilmemiş.
- **Miras Işığı — 6,5/10:** Tohum, mülkiyet ve kuşak aktarımı iyi bir tema. Son görüntü şiirsel, fakat tüpün sallanması anlamı netleştirmiyor.

### 2. Senaryo doktoru

- **Ağırlık Haritası — 4,5/10:** Temel kuralın işlem mantığı eksik. Köpeğin ağırlığı sabitken kavanozdaki rakamın neden büyüdüğü açıklanmıyor. Kahramanın karar anı yok.
- **İade Isısı — 7/10:** Hook ve nesne çatışması net. Ancak kitabın gerçek sahibi kim? İlk ödünç alan mı, aile mi, annesi mi? Kural bu soruyu çözmeden final geliyor.
- **Kiralık Çukur — 5,5/10:** Kiralamanın kimin adına yapıldığı ve annenin neden bu hizmetten yararlanacağı belirsiz. Ece'nin çözüm önerisi ile babanın kararı arasında net bir dramatik dönüş yok.
- **Balın Tadı — 5/10:** Oksijen düşüşü, çiçek bağışı ve bal tadı arasında üç halkalı bir mekanizma var. Bir halka çıkarılmalı. Komşunun çiçeği kovana nasıl ve neden bağışladığı daha anlaşılır olmalı.
- **Miras Işığı — 6/10:** LED panonun mirasçıyı nasıl seçtiği açıklanmıyor. Dedenin Nisan'a zaten devretmiş olması, dokunma eyleminin dramatik önemini azaltıyor.

### 3. İzleyici vekili

- **Ağırlık Haritası — 5/10:** Görseli hatırlıyorum ama verginin ne anlama geldiğini ve kadının ne kaybettiğini tam kavrayamıyorum.
- **İade Isısı — 7,5/10:** En kolay takip edilen hikâye. Eski kitabın ısısı merak uyandırıyor; anneden kalan not duygusal bağlantıyı kuruyor.
- **Kiralık Çukur — 6/10:** Fikir hemen anlaşılıyor ve günlük hayata yakın. Ancak sonundaki bardak titreşimi yerine annenin gerçekten çukurdan geçip geçmediğini merak ediyorum.
- **Balın Tadı — 6/10:** Tat ve koku fikri hoş. Fakat hikâyenin sonunda neden bu kavanozu hatırlamam gerektiği belirsiz.
- **Miras Işığı — 6,5/10:** Dede-torun ilişkisi anlaşılır. Tohumların neden miras kaldığı ve panonun kararı nasıl verdiği konusunda bir soru işareti kalıyor.

### 4. Acımasız editör

- **Ağırlık Haritası — 4/10:** Üçüncü beat aynı fikri tekrar ediyor. Vergi, ağırlık ve kavanoz ilişkisini tek net cümleye indir; kadına bir karar verdir.
- **İade Isısı — 7/10:** En az müdahale isteyen metin. “Yüz otuz iki yıl” kaynakla uyumlu olacak şekilde düzeltildi. “Gerçek sahibi” kuralı netleştirilmeli.
- **Kiralık Çukur — 5/10:** İlk iki replikten sonra açıklama yığını başlıyor. Annenin yolculuğunu göster; hizmetin adaletsizliğini anlatıcıya söyletme.
- **Balın Tadı — 5/10:** İki kez “çiçek” ve “saksı” üzerinden aynı jest tekrarlanıyor. Birini çıkarıp bağışın bedelini veya sonucunu görünür kıl.
- **Miras Işığı — 6/10:** Dede ile Nisan'ın diyalogları iyi ama “zaten benim değildi” finali önceki cümlelerin anlamını fazla açık ediyor. Tüpün sallanması ya çıkarılmalı ya da önceden hazırlanmalı.

### 5. Reels yönetmeni

- **Ağırlık Haritası — 6/10:** Pafta, kavanoz, köpek ve su kabı iyi görsel malzeme. Haritadaki ağırlık değişimini tek bir net görsel efektle anlatmak gerekir.
- **İade Isısı — 7/10:** Sıcak kitap ve eski ekran tekinsiz ama üretilebilir. Bilet yakın planı final için güçlü bir görsel.
- **Kiralık Çukur — 6/10:** Mutfak ile yol arasında karşı kurgu kurulabilir. Dijital sayaç iyi bir ritim aracı; ama kiralanan çukurun görsel kuralı ilk kullanımda gösterilmeli.
- **Balın Tadı — 6/10:** Balın akışı, çiçek ve kovan iyi makro görüntüler sunuyor. Hikâyede görsel çeşitlilik var, dramatik yükseliş az.
- **Miras Işığı — 6/10:** LED yazı ve cam tüpler dikey videoya uygun. Nisan'ın parmağının ışığa değmeden beklemesi iyi bir son kare; sallanan tüp gereksiz bir ikinci gizem yaratıyor.

## Sentez

**Kazanan: İade Isısı.** Beş taslak arasında en net hook, en anlaşılır duygusal eksen ve en az açıklama ihtiyacı bunda. Bir kitabın fiziksel ısısı, gecikmiş iade kaydını aile hafızasına bağlayan sade bir taşıyıcı. Geliştirme için tek kritik soru: Kitabın “gerçek sahibi” kim ve neden adamın dokunuşu onu soğutuyor?

**İkinci: Miras Işığı.** Tematik potansiyeli yüksek; ancak miras mekanizması ve seçim anı netleştirilmeli.

**En zayıf: Ağırlık Haritası.** Özgün imge var, fakat metaforun işleyişi ve insan hikâyesi birbirine bağlanmamış.

## Motor için çıkarımlar

1. **Kuralın şiirselliği yetmez; işlem mantığı görünür olmalı.** Her spekülatif kural için “kim, neye dokunur/yapar, ne değişir, bunun sınırı nedir?” testi eklenmeli.
2. **Karakter seçimi zorunlu kalite kapısı olmalı.** Her hikâyede karakterin başka türlü davranabileceği tek bir an bulunmalı.
3. **Finalde yeni gizem açılmamalı.** Son görüntü önceki bir nesneyi veya davranışı anlam değiştirerek kapatmalı.
4. **Kaynak ile kurgu arasındaki mesafe denetlenmeli.** Gerçek araştırma yalnızca başlangıç tohumu; hikâyedeki fiziksel kuralın kanıtı değil.
5. **Süre kontrolü üretimden sonra gerçek betikle çalıştırılmalı.** Bu denemede 2, 3 ve 5 yaklaşık 60 saniyenin altında kaldı.

## Dosyalar

- `01-agirlik-haritasi.md`
- `02-iade-isisi.md`
- `03-kiralik-cukur.md`
- `04-bal-tadi.md`
- `05-miras-isigi.md`
