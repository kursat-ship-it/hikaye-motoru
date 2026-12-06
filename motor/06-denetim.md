# 6 · Editoryal denetim

Denetim metni otomatik olarak güzelleştirmez. Önce kök sorunu teşhis eder, sonra yalnızca doğru katmana geri döner.

1. `python3 araclar/denetim.py hikayeler/<dosya>.md --yaz` çalıştır. Bu betik biçim, ölçülebilir dil işaretleri ve tahmini süreyi kontrol eder.
2. `python3 araclar/kalip_kontrol.py hikayeler/<dosya>.md` çalıştır. Bu kontrol hazır gerilim kalıplarını, aynı hikâye içindeki tekrarlanan cümleleri ve önceki hikâyelerle birebir aynı uzun cümleleri işaretler. Bu bir kalite puanı değil, inceleme uyarısıdır.
3. Kod uyarılarını mekanik biçimde düzeltme. Doğal Türkçe veya ritim adına cümleleri yapay biçimde kısaltma; bilinçli tercih gerekçesiyle korunabilir.
4. `kurallar/denetim.md` içindeki editoryal denetimi uygula. Her başlık için somut metin kanıtı göster. Özellikle Kural Kartı ile hikâyedeki mekanizmanın aynı kaldığını doğrula.
5. **Kök neden seç:** kural/mekanizma sorunuysa hikâye tasarımına; karakter/çatışma/sonuç sorunuysa dramatik iskelete; yalnızca ifade sorunuysa yazıma dön.
6. En fazla iki revizyon turu yap. Her turda önce en önemli 1–3 sorunu düzelt. Bir sorunu çözmek için başka bir sorun yaratma.
7. Son dinleme testi: yalnızca sesi duyan biri kuralı, isteği, engeli, seçimi ve sonucu anlayabiliyor mu?
8. Kalan uyarıları ve bilinçli tercihleri 7. aşamada açıkça göster.

**Yayın kapısı:** Kritik kural/nedensellik hatası varsa yayın onayı verme. Çatışma ve nedensellik 3/5 altındaysa veya karar görünür bir eylem değilse yeniden iskelete dön. Süre tek başına kalite göstergesi değildir.

**Kayıt:** `aktif-tur.json` → `asama: 7`. Commit.
