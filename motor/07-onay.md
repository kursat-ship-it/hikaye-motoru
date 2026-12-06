# 7 · Son onay ve kayıt

1. Kürşat'a göster: önce yalnızca okunacak metin (REPLİK satırları, konuşmacı adıyla), sonra kısa sahne notları, sonra kalan uyarılar ve `denetim_yoksay` listesi.
2. Kürşat onaylar ya da belirli cümleler için not verir. Not gelirse yalnızca o cümleler değişir ve yalnızca cümle düzeyindeki kontroller tekrar çalışır.
3. Onaydan sonra `hafiza/hikayeler.jsonl` dosyasına `hafiza/SEMA.md` şemasıyla bir satır ekle. `ana_hamle` alanı konu değil hamledir.
4. `secimler.jsonl` → `asama: "onay"`.
5. `aktif-tur.json` dosyasını sil. Commit ve push: `hikaye: <baslik>`.
