# Değişken eksenler

Çeşitlilik eksen rotasyonundan gelir. Rotasyonu model değil kod denetler: `python3 araclar/rotasyon.py --aday '<json>'`.
Bu tablo eksen değerlerinin tek kaynağıdır. Betik değerleri buradan okur. Değerler ASCII yazılır.

## Rotasyon kuralları (başlangıç ayarı, kalibre edilecek)

- Bir eksen değeri en çok 2 hikaye üst üste kullanılır.
- Yeni hikaye, son 5 hikayenin her biriyle en az 4 eksende farklıdır.
- Bir eksen değeri son 10 hikayenin %40'ından fazlasında olamaz (aday dahil).
- `sapma_turu` için: son 10 hikayenin en az 6'sı `teknoloji` dışı.
- Hiç kullanılmamış değerler `rotasyon.py` çıktısında ayrıca listelenir. Keşif için önce onlara bakılır.

## Eksenler ve seçildikleri aşama

| eksen | degerler | asama |
|---|---|---|
| sapma_turu | teknoloji, yasa-burokrasi, biyolojik, toplumsal-sozlesme, fizik | 2 |
| ton | tekinsiz, huzunlu, ironik, sicak, korkutucu, dusundurucu, soguk-gerilim | 3 |
| yapi | itiraf, diyalog, hibrit, belge-kayit, ikinci-tekil, liste, gozlemci | 3 |
| zaman | yakin-gelecek-tr, uzak-gelecek, paralel-simdi, alternatif-gecmis, farkli-fizik | 3 |
| olcek | iki-kisi, aile-apartman, kurumsal, toplumsal | 3 |
| final | twist, anlam-kaymasi, duygusal-ters-kose, ahlaki-ikilem, acik-uc, sessiz, dongusel, kacinilmaz, paradoks | 3 |
| duygu | urperti, vicdan-azabi, aci-tebessum, ozlem, ofke-caresizlik, huzursuzluk, rahatlama | 3 |
| yerel_doku | yok, arka-plan, tasiyici | 3 |
| hook | itiraf, imkansiz-is, dunya-kurali, zaman-damgasi, diyalog-ortasi, normal-ama-yanlis, kisisel-kayip, paradoks, soru | 4 |

Final türü yalnızca 3. aşamada seçilir. 4. aşama seçilen türün içinde farklı final cümleleri yazar.
Hook türlerini 4. aşamada kod çeker (`rotasyon.py --hook`), son 5 hikayede kullanılan türler havuzdan çıkar.

## Notlar

- Anlatıcı fikrin parçasıdır. Aynı fikir başka bir anlatıcıyla yazıldığında başka bir hikaye olmalıdır.
- Diyalogda varsayılan 2 konuşmacı, en çok 3.
