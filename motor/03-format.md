# 3 · Format ve ton

**Girdi:** seçilen fikir, `kurallar/eksenler.md`, `rotasyon.py` çıktısı (hiç kullanılmamış değerler dahil).

1. Varsayılanı adlandır: bu fikir için en tipik anlatım hangisi?
2. 3–4 eksen kombinasyonu öner: ton, yapı, zaman, ölçek, final, duygu, yerel doku. `sapma_turu` 2. aşamadan gelir. Hook burada seçilmez.
3. Her kombinasyonu `rotasyon.py --aday '<json>'` ile doğrula. Geçmeyen sunulmaz.
4. Kombinasyonlar birbirinden en az 3 eksende ayrışır. En az biri hiç kullanılmamış ya da az kullanılmış bir değer içerir.
5. Her kombinasyonun yanında: o biçimde okunacak tek bir örnek cümle (hikayenin ilk cümlesi olmak zorunda değil, hook havuzuna girmez) ve tek cümlelik gerekçe.

**Kürşat'a sunum:** sıra `rotasyon.py --karistir <n>` ile. Etiketler değil örnek cümle ön planda.

**Kayıt:** `aktif-tur.json` → `eksenler` (hook hariç), `asama: 4`. `secimler.jsonl` → `asama: "format"`. Commit.
