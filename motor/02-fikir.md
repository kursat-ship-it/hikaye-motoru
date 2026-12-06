# 2 · Fikir keşfi

**Girdi:** seçilen tohum, zar, `kurallar/cekirdek.md`, `kurallar/trop-kaydirma.md`, `kurallar/varsayilan.md`, `kurallar/mekanizma-katalogu.md`, `kurallar/kural-nedensellik-karti.md`, `hafiza/klise-fikirler.jsonl`, son 20 hikâye özeti, `rotasyon.py --hamleler`.

Amaç çok fikir üretmek değil, gerçek bir insan çatışması taşıyan ve birbirinden yapısal olarak ayrışan az sayıda fikir bulmaktır.

1. Tohumun gerçek bilgisini bir cümleyle doğrula; kaynak ve kurgu varsayımını birbirinden ayır.
2. İlk akla gelen en tanıdık yaklaşımı ve tipik üç fikri yazıp klişe hafızasına kaydet. Bunları ve yapısal benzerlerini ele.
3. `kurallar/mekanizma-katalogu.md` içindeki aileleri kullanarak önce en az üç ayrı mekanizma yönünde iç aday üret. İlk refleks teknoloji/cihaz ise en az iki cihaz dışı alternatif ara. Tohum desteklemiyorsa kategori kotası doldurma.
4. En fazla 5 fikir üret. Her birinde tek spekülatif kural, mekanizma, sınır, kuraldan etkilenen insan, somut istek, karşı güç, seçim ve bedel bulunsun.
5. Adayları yalnızca nesne veya mekân üzerinden ayırma. En az iki aday aynı dramatik iskeletin cihaz/nesne değişmiş sürümüyse bunlardan birini yeniden kur.
6. Her fikri şu sorularla test et: Bu olay neden tam bu kişinin başına geliyor? Kural olmasa hikâye yine yaşanır mıydı? Karakter karar vermese sonuç değişir miydi? Hayır/aynı cevabı alan fikri ele.
7. Fikirlerin hepsini teknik tesise yerleştirme. Gündelik hayatın içinden başlangıçları özellikle ara: ev içi bakım, kira/borç, aile grubu, komşuluk, pazar, ulaşım, okul, işyeri, sıra bekleme, ayrılık, ortak yaşam, küçük alışkanlıklar. Laboratuvar ve uzman karakter de mümkündür ama otomatik varsayılan değildir.
8. Mekân, meslek veya şehir değişikliğini tek başına özgünlük sayma. Karakterin rolü, isteği, karşı gücün kaynağı, kararın biçimi ve bedeli de farklı olmalı.
9. Son 20 hikâyeyle konu değil, mekanizma ailesi, tetikleyici, sınır, insanî temas ve ana anlatı hamlesi üzerinden karşılaştır. Üç hikâye art arda duygu ölçen/cezalandıran akıllı nesne veya biyometrik cihaz etrafında kurulamaz.
10. Gerçeklik kontrolü yap. Gerçek olguyu spekülatif kural diye sunma; teknik bir olgu zaten olayı açıklıyorsa tek spekülatif değişikliği açıkça belirt.
11. En fazla 3 fikir sun. Tür, karakter, çatışma, mekanizma ailesi ve karar bakımından gerçekten ayrışsın. Adayların ailelerini Kürşat'a kısa bir etiket olarak göster; etiketler hikâye metnine girmez.

**Verbalized Sampling kullanma.** Modelin kendi fikrinin olasılığını sayısallaştırması güvenilir özgünlük ölçüsü değildir.

**Kürşat'a sunum:** Her fikir en fazla 4 kısa satır: mekanizma ailesi/kural, karakterin isteği, karşı güç/seçim, bedel. Öneri varsa hikâyeye özgü gerekçesi tek cümle olsun.

**Kayıt:** `aktif-tur.json` → `fikir`, `eksenler.sapma_turu`, `asama: 3`. `secimler.jsonl` → `asama: "fikir"`. Commit.
