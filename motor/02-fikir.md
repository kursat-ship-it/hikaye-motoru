# 2 · Fikir keşfi

**Girdi:** seçilen tohum, zar, `kurallar/cekirdek.md`, `kurallar/trop-kaydirma.md`, `kurallar/varsayilan.md`, `hafiza/klise-fikirler.jsonl`, son 20 hikaye özeti, `rotasyon.py --hamleler`.

Bu aşamanın amacı çok fikir üretmek değil, dramatik potansiyeli olan az sayıda fikir bulmaktır.

1. Varsayılanı adlandır. Bu tohumdan akla ilk gelecek en tanıdık yaklaşımı belirt.
2. O tohumdan çıkabilecek en tipik 3 fikri yaz ve `klise-fikirler.jsonl` dosyasına kaydet. Bunları, yapısal benzerlerini ve önceki klişe fikirlerine benzeyenleri ele.
3. En fazla 5 farklı fikir üret. Her fikirde şunlar bulunsun:
   - Tek spekülatif sapma
   - Sapmanın nasıl işlediği
   - Bu kural yüzünden zor durumda kalan kişi
   - Kişinin somut isteği
   - Yapmak zorunda kalabileceği seçim
   - Seçimin muhtemel bedeli
4. Her fikir için "Bu olay neden tam da bu kişinin başına gelmeli?" ve "Bu kural olmasaydı aynı hikâye yine yaşanır mıydı?" sorularını cevapla. İkinci sorunun cevabı evetse sapma dekor olarak kalmıştır.
5. Gerçeklik kontrolü yap. Gerçek bir olguyu spekülatif kural diye sunma. Araştırma bilgisi ile kurgu varsayımını açıkça ayır.
6. Son 20 hikâyeyle karşılaştır. Aynı konu değil, aynı mekanizma veya ana anlatı hamlesi tekrar ediyorsa ele.
7. En fazla 3 fikir sun. Her biri tür, karakter ve çatışma bakımından gerçekten farklı olsun. Seçenekleri yapay olarak çoğaltma.

**Verbalized Sampling kullanma.** Modelin kendi fikrinin olasılığını sayısallaştırması güvenilir bir özgünlük ölçüsü değildir. Düşük olasılık puanı, iyi veya özgün fikir anlamına gelmez.

**Kürşat'a sunum:** her fikir en fazla 4 kısa satır: sapma, karakterin isteği, çatışma/seçim, bedel. Sonunda bir cümlelik öneri verilebilir. Seçenek sırası `rotasyon.py --karistir` ile belirlenebilir; rastgele sıra kalite sıralaması değildir.

**Kayıt:** `aktif-tur.json` → `fikir`, `eksenler.sapma_turu`, `asama: 3`. `secimler.jsonl` → `asama: "fikir"`. Commit.