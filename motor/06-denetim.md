# 6 · Denetim

**Girdi:** hikaye dosyası, `kurallar/denetim.md`.

1. `python3 araclar/denetim.py hikayeler/<dosya>.md --yaz` çalıştır.
2. Uyarıları `kurallar/denetim.md` içindeki "Uyarılara göre işlem" bölümüne göre düzelt: yalnızca işaretlenen cümle ya da beat değişir. Metin baştan yazılmaz, güzelleştirilmez.
3. Süre 90 sn'yi aşıyorsa beat çıkarmadan önce Kürşat'a sor. 60 sn'nin altındaysa doldurma.
4. Bilinçli bırakılan ifadeler `denetim_yoksay` listesine eklenir.
5. Modelin kontrolleri: çekirdek, `kurallar/varsayilan.md` içindeki yapıştırma testi ve üç soru, `kurallar/platform.md`.
6. En çok 3 tur. Kalan uyarılar 7. aşamada gösterilir.

**Kayıt:** `aktif-tur.json` → `asama: 7`. Commit.
