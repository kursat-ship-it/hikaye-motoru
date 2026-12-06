# Kaynak kategorileri

Her turda tohumlar farklı kategorilerden aranır. Son 10 turda en az 6 farklı kategori kullanılmış olmalı (`araclar/rotasyon.py` sayar).
Motor web aramasıyla gerçek bir kayıt bulur. Erişilemeyen sitelerde TinyFish Search/Fetch kullanılır.

| Anahtar | Kategori | Ne aranır |
|---|---|---|
| haber | Küçük ve tuhaf haberler | Manşet değil, sayfa altı: bir belediyenin, bir köyün, bir kurumun garip kararı |
| bilim | Bilim ve patent | Yeni bir buluşun yan etkisi, henüz tüketiciye inmemiş teknoloji |
| hukuk | Yönetmelik ve hukuk boşlukları | Resmi Gazete, yeni yönetmelik, "kanunen var ama pratikte yok" durumlar |
| meslek | Kaybolan meslekler | Ortadan kalkan bir iş ve yerine gelen şey |
| istatistik | Tuhaf istatistikler | TÜİK ya da başka veri setinde beklenmedik bir sayı |
| folklor | Folklor ve inanç | Bir inanış, ritüel, halk pratiği |
| tarih | Tarih notları | Unutulmuş küçük bir olay, eski bir uygulama |
| itiraf | İtiraf ve forum | İnsanların anonim anlattığı gündelik çatışmalar |
| rastgele-alan | Rastgele bir alan | Tarım, lojistik, dişçilik, mezarlık, kargo, sigorta, otel, liman... her turda başka biri |

## Tohum dönüştürme

Gerçek kayıt → "Ya bu ... olsaydı?" → bundan en çok etkilenen sıradan kişi kim, ne kaybeder?
