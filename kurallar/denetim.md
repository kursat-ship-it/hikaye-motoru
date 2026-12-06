# Denetim

Denetim metni güzelleştirmez, yalnızca temizler. "Daha iyi yap" komutu metni ortalamaya çeker.
Kontroller dar ve somuttur. Eşikler başlangıç ayarıdır, ilk 10 hikayede kalibre edilecek.

## Kodla ölçülen kontroller (`python3 araclar/denetim.py hikayeler/<dosya>.md`)

| Kontrol | Başlangıç eşiği | Eylem |
|---|---|---|
| -DIr / -mAktAdIr ile biten cümle oranı | %30 üstü | Yeniden yaz |
| Cümle uzunluğu değişkenlik katsayısı | 0,35 altı (kalibre edilecek) | Ritmi çeşitlendir |
| Duygu adı sayısı | 2 üstü | Davranışla değiştir |
| Paralel kalıp | 1 üstü | Sil |
| Vaaz finali | herhangi biri | Sil |
| Klişe sözlüğü eşleşmesi | herhangi biri | Değiştir |
| Tahmini okuma süresi | 60–90 sn dışı | Sahne azalt, cümle sıkıştırma |

## Modelin yaptığı kontroller

- **Benzerlik.** Yeni fikrin özeti, `hafiza/hikayeler.jsonl` içindeki son 20 özetle karşılaştırılır. Aynı sapma ya da aynı mekanizma + aynı doku = elenir.
- **Çekirdek.** `cekirdek.md` maddelerinin dördü de karşılanıyor mu?
- **Güvenlik.** Gerçek kişi ya da parti adı yok. Haber, son dakika ya da resmi duyuru biçimi yok. Hassas konu varsa alegori: mekanizma korunur, aktör ve dönem değiştirilir. Kolektif travma sömürülmez.

## Platform

- Instagram 2 Aralık 2026'dan beri etiketsiz gerçekçi AI içeriğini önerilerden çıkarıyor. Stilize kod görselleri muaf.
- Gerçekçi duyulan TTS sesi için AI etiketi baştan eklenir. Etiket erişimi düşürmüyor.

## Kaynak

Klişe ve cümle mimarisi kontrolleri https://github.com/yucezerey/turkish-anti-ai-skill (MIT) temel alınarak genişletilecek. Diyalog dışı metindeki tire yasağı diyaloglara uygulanmaz.
