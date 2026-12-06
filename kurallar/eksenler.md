# Değişken eksenler

Çeşitlilik eksen rotasyonundan gelir.

## Rotasyon kuralları (başlangıç ayarı, kalibre edilecek)

- Yeni hikaye, son 5 hikayeden her biriyle en az 4 eksende farklı olur.
- Aynı eksen değeri üst üste 3 hikayede kullanılmaz.
- Sapma türünde teknoloji dışı değerler bilinçli olarak sık seçilir.
- Kontrol: `python3 araclar/rotasyon.py`

## Eksenler

| Eksen (anahtar) | Değerler |
|---|---|
| ton | tekinsiz, hüzünlü, ironik, sıcak, korkutucu, düşündürücü, soğuk-gerilim |
| yapi | itiraf, diyalog, hibrit, belge-kayit, ikinci-tekil, liste, gozlemci |
| zaman | yakin-gelecek-tr, uzak-gelecek, paralel-simdi, alternatif-gecmis, farkli-fizik |
| olcek | iki-kisi, aile-apartman, kurumsal, toplumsal |
| sapma_turu | teknoloji, yasa-burokrasi, biyolojik, toplumsal-sozlesme, fizik |
| hook | itiraf, imkansiz-is, dunya-kurali, zaman-damgasi, diyalog-ortasi, normal-ama-yanlis, kisisel-kayip, paradoks, soru |
| final | twist, anlam-kaymasi, duygusal-ters-kose, ahlaki-ikilem, acik-uc, sessiz, dongusel, kacinilmaz, paradoks |
| duygu | urperti, vicdan-azabi, aci-tebessum, ozlem, ofke-caresizlik, huzursuzluk, rahatlama |
| yerel_doku | yok, arka-plan, tasiyici |

## Notlar

- Anlatıcı fikrin parçasıdır. Aynı fikir başka bir anlatıcıyla yazıldığında başka bir hikaye olmalıdır.
- Diyalogda varsayılan 2 konuşmacı, en çok 3.
- `hikayeler.jsonl` kayıtlarında eksen değerleri bu tablodaki anahtarlarla yazılır.
