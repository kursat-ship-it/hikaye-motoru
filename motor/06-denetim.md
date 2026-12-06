# 6 · Editoryal denetim

Denetim metni otomatik olarak güzelleştirmez. Önce kök sorunu teşhis eder, sonra yalnızca doğru katmana geri döner.

1. `python3 araclar/denetim.py hikayeler/<dosya>.md --yaz` çalıştır. Bu betik biçim, ölçülebilir dil işaretleri ve tahmini süreyi kontrol eder.
2. `python3 araclar/kalip_kontrol.py hikayeler/<dosya>.md` çalıştır. Bu kontrol hazır gerilim kalıplarını, aynı hikâye içindeki tekrarlanan cümleleri ve önceki hikâyelerle birebir aynı uzun cümleleri işaretler. Bu bir kalite puanı değil, inceleme uyarısıdır.
3. Kod uyarılarını mekanik biçimde düzeltme. Doğal Türkçe veya ritim adına cümleleri yapay biçimde kısaltma; bilinçli tercih gerekçesiyle korunabilir.
4. `kurallar/denetim.md` içindeki editoryal denetimi uygula. Her başlık için somut metin kanıtı göster.
5. **Zorunlu kural-eylem karşılaştırması:** Kural Kartı'ndaki tetikleyici koşulları finaldeki gözlenebilir eylemle tek tek eşleştir. Kuralın izin verdiği sonuç ile metinde gerçekleşen sonucu karşılaştır. "Hayır" veya "Belirsiz" yanıtı kritik kusurdur; yayın kapısı kapanır.
6. **Açıklama yoğunluğu kontrolü:** İlk yirmi saniyede kural, karakterin eylemi ve gözlenebilir tepki sahneleniyor mu? Arka arkaya cihaz/kurum çalışma prensibini anlatan pasif paragraf varsa sahneye dönüştür.
7. **Final kontrolü:** Son cümle olayın sonucunu mu gösteriyor, yoksa temayı/duyguyu izleyici adına mı açıklıyor? Öncelik somut eylem, diyalog veya duyusal boşluk.
8. **Çeşitlilik kontrolü:** Son hikâyelerle mekanizma ailesi, tetikleyici, gündelik temas, karakter rolü ve anlatı hamlesini karşılaştır. Yalnızca nesne, şehir veya meslek değişmişse tekrar uyarısı ver.
9. **Kök neden seç:** kural/mekanizma sorunuysa hikâye tasarımına; karakter/çatışma/sonuç sorunuysa dramatik iskelete; yalnızca ifade sorunuysa yazıma dön.
10. En fazla iki revizyon turu yap. Her turda önce en önemli 1–3 sorunu düzelt. Bir sorunu çözmek için başka bir sorun yaratma.
11. Son dinleme testi: yalnızca sesi duyan biri kuralı, isteği, engeli, seçimi ve sonucu anlayabiliyor mu?
12. Kalan uyarıları ve bilinçli tercihleri 7. aşamada açıkça göster.

**Yayın kapısı:** Kural-eylem eşleşmesi "Hayır" veya "Belirsiz" ise, kritik kural/nedensellik hatası varsa, açıklama bloğu sahnenin yerini alıyorsa veya karar görünür bir eylem değilse yayın onayı verme. Çatışma ve nedensellik 3/5 altındaysa yeniden iskelete dön. Süre tek başına kalite göstergesi değildir.

**Kayıt:** `aktif-tur.json` → `asama: 7`. Commit.
