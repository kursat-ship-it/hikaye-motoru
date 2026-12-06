# 7 · Son onay ve kayıt

1. Kürşat'a önce yalnızca okunacak metni göster (REPLİK satırları, konuşmacı adıyla), sonra kısa sahne notlarını, sonra kalan teknik ve editoryal uyarıları.
2. Onay öncesi bir cümlelik editoryal özeti ver: hikâyenin spekülatif kuralı, mekanizma ailesi, karakterin seçimi ve finalin sonucu. Bu özet hikâye metnine eklenmez.
3. Kürşat belirli cümleler için not verirse ilgili kısmı düzelt. Not, kök nedeni işaret ediyorsa yalnızca cümleyi yamamak yerine tasarım/iskelet aşamasına dön.
4. Onaydan sonra `hafiza/hikayeler.jsonl` dosyasına `hafiza/SEMA.md` şemasıyla bir satır ekle. `mekanizma_ailesi` ve `tetikleyici` alanlarını doldur; `ana_hamle` alanı konu değil, anlatı hamlesidir. Eski kayıtlardaki eksik alanları geriye dönük tahmin etme.
5. `secimler.jsonl` → `asama: "onay"`.
6. `aktif-tur.json` dosyasını sil. Commit ve push: `hikaye: <baslik>`.