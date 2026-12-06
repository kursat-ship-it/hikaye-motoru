# 2 · Fikir keşfi

**Girdi:** seçilen tohum, zar, `kurallar/cekirdek.md`, `kurallar/trop-kaydirma.md`, `kurallar/varsayilan.md`, `kurallar/kural-nedensellik-karti.md`, `hafiza/klise-fikirler.jsonl`, son 20 hikâye özeti, `rotasyon.py --hamleler`.

Amaç çok fikir üretmek değil, gerçek bir insan çatışması taşıyan az sayıda fikir bulmaktır.

1. Tohumun gerçek bilgisini bir cümleyle doğrula; kaynak ve kurgu varsayımını birbirinden ayır.
2. İlk akla gelen en tanıdık yaklaşımı ve tipik üç fikri yazıp klişe hafızasına kaydet. Bunları ve yapısal benzerlerini ele.
3. En fazla 5 fikir üret. Her birinde tek spekülatif kural, mekanizma, sınır, kuraldan etkilenen insan, somut istek, karşı güç, seçim ve bedel bulunsun.
4. Her fikri şu sorularla test et: Bu olay neden tam bu kişinin başına geliyor? Kural olmasa hikâye yine yaşanır mıydı? Karakter karar vermese sonuç değişir miydi? Hayır/aynı cevabı alan fikri ele.
5. Fikirlerin hepsini teknik tesise yerleştirme. Gündelik hayatın içinden başlangıçları özellikle ara: ev içi bakım, kira/borç, aile grubu, komşuluk, pazar, ulaşım, okul, işyeri, sıra bekleme, ayrılık, ortak yaşam, küçük alışkanlıklar. Laboratuvar ve uzman karakter de mümkündür ama otomatik varsayılan değildir.
6. Mekân, meslek veya şehir değişikliğini tek başına özgünlük sayma. Karakterin rolü, isteği, karşı gücün kaynağı, kararın biçimi ve bedeli de farklı olmalı.
7. Son 20 hikâyeyle konu değil, mekanizma ve anlatı hamlesi üzerinden karşılaştır. Özellikle "yalnız uzman + teknik tesis + anomali + geçmiş kayıp + gece kararı" benzeri orta bölüm tekrarlarını ele.
8. Gerçeklik kontrolü yap. Gerçek olguyu spekülatif kural diye sunma; teknik bir olgu zaten olayı açıklıyorsa tek spekülatif değişikliği açıkça belirt.
9. En fazla 3 fikir sun. Tür, karakter, çatışma ve karar bakımından gerçekten ayrışsın.

**Verbalized Sampling kullanma.** Modelin kendi fikrinin olasılığını sayısallaştırması güvenilir özgünlük ölçüsü değildir.

**Kürşat'a sunum:** Her fikir en fazla 4 kısa satır: kural, karakterin isteği, karşı güç/seçim, bedel. Öneri varsa hikâyeye özgü gerekçesi tek cümle olsun.

**Kayıt:** `aktif-tur.json` → `fikir`, `eksenler.sapma_turu`, `asama: 3`. `secimler.jsonl` → `asama: "fikir"`. Commit.
