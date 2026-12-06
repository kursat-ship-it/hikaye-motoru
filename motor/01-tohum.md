# 1 · Tohum avı

**Girdi:** `aktif-tur.json` (zar), `rotasyon.py` çıktısı, `bankalar/kaynak-kategorileri.md`, `kurallar/varsayilan.md`.

1. Varsayılanı adlandır: bu turda akla ilk gelecek tohum türü ne?
2. Kategori seç: `zar-alan` zorunlu, kalanlar `rotasyon.py` çıktısında az kullanılmış kategorilerden. En az 4 farklı kategori.
3. Her kategoride web araması yap. Bulunan sayfayı aç ve oku. Arama özetine ya da hafızaya dayanan tohum sunulmaz. Açılamayan sayfa tohum olmaz.
4. 6 tohum çıkar. Her tohum: kategori, tek satırlık gerçek, kaynak bağlantısı, "Ya ... olsaydı?" sorusu.
5. Son 20 hikayenin tohumuna fazla benzeyenleri ele.

**Kürşat'a sunum:** sıra `rotasyon.py --karistir 6` ile. Her tohum en fazla iki satır. Kürşat bir tohum seçer.

**Kayıt:** `aktif-tur.json` → `tohum`, `asama: 2`. `secimler.jsonl` → `asama: "tohum"`. Commit.
