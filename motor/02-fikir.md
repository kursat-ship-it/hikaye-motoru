# 2 · Fikir

**Girdi:** seçilen tohum, zar, `kurallar/cekirdek.md`, `kurallar/trop-kaydirma.md`, `kurallar/varsayilan.md`, `hafiza/klise-fikirler.jsonl`, son 20 hikaye özeti, `rotasyon.py --hamleler`.

1. **Önce klişeyi yaz, sonra at.** Bu tohumdan akla gelen en tipik 3 fikri yaz. `klise-fikirler.jsonl` dosyasına kaydet. Bunlar, yapısal benzerleri ve önceki turların klişe fikirlerine benzeyenler elenir.
2. **Zorunlu çarpıştırma ve kısıt.** Zarın çektiği `alan`, `kisit` ve `duyu` her fikre uygulanır. Bunlardan biri tohumla gerçekten çatışıyorsa yalnız o madde için `rotasyon.py --zar --yeniden <baslik>` bir kez çalıştırılır.
3. **Verbalized Sampling.** 8 fikir üret ve tek bir olasılık dağılımı olarak yaz: her fikre, senin bu tohumdan o fikri üretme olasılığını ver, toplamı 1 olsun. JSON olarak `rotasyon.py --vs '<json>' --adet 5` ile ver. Kod düşük olasılıklıları ağırlıklı olarak seçer. Kalan 5 fikirle devam edilir.
4. Her fikir: sapma (tek cümle), mekanizma, insan seçimi, ne değişir, ana hamle. Çekirdeğe uymayan elenir. Aşınmış trop varsa en az bir kaydırma uygulanır (fiil kaydırmada zarın çektiği `fiil`).
5. **Benzerlik.** Her fikir için `rotasyon.py --aday '{"sapma_turu": "..."}'` çalıştır. Geçmeyen elenir. Sonra son 20 özete bak ve her fikir için "en çok hangisine benziyor, neden?" sorusunu tek cümleyle yanıtla. Aynı mekanizma ya da aynı ana hamle olan elenir.
6. Kalanlardan en fazla 4 fikir sun. Her biri farklı bir sapma türünden ya da farklı bir ölçekten.

**Kürşat'a sunum:** sıra `rotasyon.py --karistir <n>` ile. Her fikir 2–3 satır: sapma, kimin hikayesi, ne değişiyor + tek cümlelik gerekçe.

**Kayıt:** `aktif-tur.json` → `fikir`, `eksenler.sapma_turu`, `asama: 3`. `secimler.jsonl` → `asama: "fikir"`. Commit.
