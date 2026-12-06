# 7 · Son onay ve kayıt

1. Temizlenmiş metni Kürşat'a göster: önce yalnızca okunacak metin (METİN alanları), sonra sahne notları.
2. Kürşat onaylar ya da belirli cümleler için not verir. Not gelirse yalnızca o cümleler değişir, denetim tekrar çalışır.
3. Onaydan sonra `hafiza/hikayeler.jsonl` dosyasına bir satır ekle:

```json
{"tarih": "YYYY-AA-GG", "dosya": "hikayeler/....md", "baslik": "", "tohum_kategori": "", "tohum": "", "kaynak": "", "sapma": "", "ozet": "", "eksenler": {"ton": "", "yapi": "", "zaman": "", "olcek": "", "sapma_turu": "", "hook": "", "final": "", "duygu": "", "yerel_doku": ""}, "yerel_doku_ogeleri": [], "kelime": 0, "tahmini_sure": 0}
```

4. Değişiklikleri commit'le ve push'la.
