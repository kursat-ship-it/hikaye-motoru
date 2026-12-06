# 1 · Tohum avı

**Girdi:** `hafiza/hikayeler.jsonl`, `bankalar/kaynak-kategorileri.md`, `python3 araclar/rotasyon.py` çıktısı.

1. Rotasyon çıktısına bak. Son turlarda az kullanılan kaynak kategorilerini seç (en az 4 farklı kategori).
2. Her kategoride web araması yap ve gerçek bir kayıt bul. Uydurma yok: her tohumun kaynağı bir bağlantıdır.
3. 10–15 ham tohum çıkar. Her tohum: kategori, tek satırlık gerçek, kaynak bağlantısı, "Ya ... olsaydı?" sorusu.
4. Tohumlarda aşınmış trop varsa (`kurallar/trop-kaydirma.md`) işaretle.
5. Son 20 hikayenin tohumuna fazla benzeyenleri ele.

**Kürşat'a sunum:** numaralı liste, her tohum en fazla iki satır. Kürşat bir (ya da iki) tohum seçer.

**Kayıt:** sunulanlar ve seçilen `hafiza/secimler.jsonl` dosyasına `asama: "tohum"` ile yazılır.
