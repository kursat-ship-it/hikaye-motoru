# Denetim

Denetim metni güzelleştirmez, yalnızca işaretlenen yerleri düzeltir. "Daha iyi yap" komutu metni ortalamaya çeker.
Eşikler başlangıç ayarıdır, ilk 10 hikayede kalibre edilecek.

## Kodla ölçülen kontroller

`python3 araclar/denetim.py hikayeler/<dosya>.md --yaz`

| Kontrol | Başlangıç eşiği | Kapsam |
|---|---|---|
| -DIr / -mAktAdIr ile biten cümle oranı | %15 üstü | Yalnız anlatıcı |
| Cümle uzunluğu değişkenlik katsayısı | 0,40 altı | Tüm metin |
| Art arda kesik cümle (≤ 5 kelime) | 3 üstü | Tüm metin |
| Duygu adı | 2 üstü | Yalnız anlatıcı |
| "X değil, Y" ve paralel kalıplar | 0 üstü | Tüm metin |
| Vaaz ve klişe sözlüğü (`klise-sozlugu.md`) | herhangi biri | Tüm metin |
| Rakam | herhangi biri | Tüm metin |
| "ki", "tarafından", "bir" yoğunluğu | bilgi amaçlı | Tüm metin |
| Konuşmacı sayısı | 3 üstü | — |
| Boş SAHNE | herhangi biri | — |
| Frontmatter eksen değeri tabloda yok | herhangi biri | — |
| Tahmini süre (hece tabanlı) | 60–90 sn dışı | — |

`denetim_yoksay` listesindeki ifadeler uyarı vermez.

## Uyarılara göre işlem

- **Cümle düzeyi** (klişe, rakam, -DIr cümlesi, paralel kalıp, duygu adı): yalnızca o cümle düzeltilir.
- **Metin düzeyi** (ritim, kesik seri): yalnızca işaretlenen beat'in cümle uzunlukları değiştirilir.
- **Süre:** cümle sıkıştırılmaz. Bir beat çıkarılacaksa Kürşat'a sorulur, onayladığı beat listesi sessizce değişmez.
- En çok 3 denetim turu. Kalan uyarılar son onayda Kürşat'a gösterilir.

## Modelin yaptığı kontroller

- **Benzerlik.** Fikir aşamasında (2) yapılır, metin yazıldıktan sonra değil: `rotasyon.py --aday` + son 20 hikaye özetinden "en çok hangisine benziyor, neden?" sorusu.
- **Çekirdek.** `cekirdek.md` maddelerinin dördü de karşılanıyor mu?
- **Güvenlik.** `platform.md`.

## Kaynak

Cümle mimarisi ve klişe kontrolleri https://github.com/yucezerey/turkish-anti-ai-skill (MIT) ile genişletilecek. O aracın profilleri blog, teknik ve kurumsal metne göre; kurgu ve kulak için ek kural gerekir.
