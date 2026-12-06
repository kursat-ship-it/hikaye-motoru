# 6 · Editoryal denetim

Denetim metni otomatik olarak güzelleştirmez. Önce kök sorunu teşhis eder, sonra yalnızca doğru katmana geri döner.

1. `python3 araclar/denetim.py hikayeler/<dosya>.md --yaz` çalıştır. Bu betik biçim, ölçülebilir dil işaretleri ve tahmini süreyi kontrol eder.
2. Kod uyarılarını mekanik biçimde düzeltme. Doğal Türkçe veya ritim adına cümleleri yapay biçimde kısaltma; uyarı bir tercihse `denetim_yoksay` gerekçesiyle korunabilir.
3. Ardından `kurallar/denetim.md` içindeki editoryal denetimi uygula. Her başlık için somut metin kanıtı göster.
4. **Kök neden seç:** kural/mekanizma sorunuysa hikâye tasarımına; karakter/çatışma/sonuç sorunuysa dramatik iskelete; yalnızca ifade sorunuysa yazıma dön.
5. En fazla iki revizyon turu yap. Her turda önce en önemli 1–3 sorunu düzelt. Bir sorunu çözmek için başka bir sorunu yaratma.
6. Süre 90 saniyeyi aşıyorsa hangi dramatik beat'in çıkarılabileceğini belirle ve Kürşat'a sor. 60 saniyenin altındaysa sırf hedefi doldurmak için atmosfer veya açıklama ekleme.
7. Son dinleme testini yap: hikâyeyi yalnızca ses olarak takip eden biri kuralı, karakterin isteğini, seçimini ve sonucu anlayabiliyor mu?
8. Kalan uyarıları ve bilinçli tercihleri 7. aşamada açıkça göster.

**Kayıt:** `aktif-tur.json` → `asama: 7`. Commit.