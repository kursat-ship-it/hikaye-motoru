# Hafıza şemaları

Her dosya JSON Lines: her satır tek bir JSON nesnesi. Eksen değerleri `kurallar/eksenler.md` tablosundaki ASCII anahtarlarla yazılır.

## aktif-tur.json

Yarım kalan turun durumu. Her aşama sonunda güncellenir ve commit'lenir. Tur bitince silinir.
Son onayı bekleyen bir tur varken yeni tur başlatılırsa, bekleyen tur `hafiza/bekleyen/<tur_id>.json` olarak saklanır.

```json
{
  "tur_id": "2026-12-06-a",
  "asama": 3,
  "baslangic": "2026-12-06T14:00:00+03:00",
  "kural_surumu": "<git rev-parse --short HEAD>",
  "zar": {"alan": "", "kisit": "", "duyu": "", "fiil": "", "il": "", "yontem": ""},
  "tohum": {"kategori": "", "gercek": "", "kaynak": "", "soru": ""},
  "fikir": {"sapma": "", "mekanizma": "", "sinir": "", "kimin_hikayesi": "", "istek": "", "engel": "", "secim": "", "bedel": "", "sonuc": "", "ne_degisir": "", "ana_hamle": ""},
  "eksenler": {"sapma_turu": "", "ton": "", "yapi": "", "zaman": "", "olcek": "", "final": "", "duygu": "", "yerel_doku": "", "hook": ""},
  "iskelet": {"hook": "", "final": "", "beatler": []},
  "dosya": ""
}
```

## hikayeler.jsonl

Onaylanan her hikaye için bir satır (7. aşamada yazılır).

| Alan | Açıklama |
|---|---|
| tur_id, tarih, dosya, baslik | Kimlik |
| kural_surumu | Turun başındaki commit hash |
| model | Hikayeyi yazan model |
| tohum_kategori, tohum, kaynak | Tohum ve bağlantısı |
| zar | Kodun çektiği alan, kısıt, duyu, fiil, il, yöntem |
| sapma | Tek spekülatif kural, tek cümle |
| mekanizma_ailesi | `kurallar/mekanizma-katalogu.md` içindeki aile veya "diger" |
| mekanizma | Sapmanın hikayede nasıl işlediği, serbest metin |
| sinir | Kuralın çalışmadığı veya kapsamadığı durum, serbest metin |
| tetikleyici | Kuralı çalıştıran gözlenebilir koşullar |
| istek | Karakterin somut isteği |
| engel | İsteğin önündeki somut engel |
| secim | Karakterin yaptığı karar veya eylem |
| bedel | Kararın kaybettirdiği veya riske attığı şey |
| sonuc | Kararın doğurduğu gözlenebilir sonuç |
| insan_secimi | Karakterin hikayeyi yürüten seçimi ya da eğilimi, serbest metin |
| ne_degisir | Karakterin gündeliğinde değişen şey |
| ana_hamle | Hikayenin ana anlatı hamlesi, birkaç sade kelime, konu değil |
| ozet | 2–3 cümle |
| eksenler | 9 eksenin değerleri |
| yerel_doku_ogeleri | Kullanılan öğeler, küçük harf |
| kelime, tahmini_sure | `denetim.py --yaz` çıktısı |
| denetim_tur, kalan_uyarilar | Denetim sayısı ve kalan uyarılar |
| gercek_sure | TTS sonrası, sonradan doldurulur |
| performans | Yayın sonrası, sonradan doldurulur: {"izlenme_suresi": , "begeni_erisim": , "gonderim_erisim": , "kaydetme": } |

Eski kayıtlarda `mekanizma_ailesi` ve `tetikleyici` alanları bulunmayabilir. Eksik geçmiş verisini tahmin ederek doldurma; çeşitlilik karşılaştırmasında bu sınırlılığı belirt.

## secimler.jsonl

Her seçim noktası için bir satır. Kayıt motoru yönlendirmez, yalnızca bakmak içindir.

```json
{"tur_id": "", "asama": "tohum|fikir|format|iskelet|onay", "varsayilan": "<bu aşamada adlandırılan varsayılan>", "sunulanlar": ["<gösterim sırasıyla>"], "oneri": 2, "secilen": 3, "hicbiri": false, "not": ""}
```

## klise-fikirler.jsonl

2. aşamada her turda yazılıp atılan en tipik 3 fikir. Motorun kendi klişe haritasıdır. Sonraki turlarda 2. aşama bu listeyi okur ve bunlara benzeyen fikirleri de eler.

```json
{"tur_id": "", "tohum": "", "fikirler": ["", "", ""]}
```

## hamleler

Ana hamleler `hikayeler.jsonl` içindeki `ana_hamle` alanından okunur: `python3 araclar/rotasyon.py --hamleler`.
