# Kaynak kategorileri

Her turda tohumlar farklı kategorilerden aranır. Son 10 turda en az 6 farklı kategori kullanılmış olmalı (`rotasyon.py` ihlali işaretler).
Motor web aramasıyla gerçek bir kayıt bulur. Erişilemeyen sitelerde TinyFish Search/Fetch kullanılır.

| Anahtar | Kategori | Ne aranır |
|---|---|---|
| haber | Küçük ve tuhaf haberler | Manşet değil, sayfa altı: bir belediyenin, bir köyün, bir kurumun garip kararı |
| bilim | Bilim ve patent | Yeni bir buluşun yan etkisi, henüz tüketiciye inmemiş teknoloji |
| hukuk | Yönetmelik ve hukuk boşlukları | Resmi Gazete, yeni yönetmelik, "kanunen var ama pratikte yok" durumlar |
| meslek | Kaybolan meslekler | Ortadan kalkan bir iş ve yerine gelen şey |
| istatistik | Tuhaf istatistikler | Bir veri setinde beklenmedik bir sayı |
| folklor | Folklor ve inanç | Bir inanış ya da halk pratiği (dini pratikler için `kurallar/platform.md`) |
| tarih | Tarih notları | Unutulmuş küçük bir olay, eski bir uygulama |
| itiraf | İtiraf ve forum | Anonim anlatılan gündelik çatışmalar. Kişi, yer, olay kimliklendirilmez, yalnızca mekanizma alınır |
| zar-alan | Zarın çektiği alan | `rotasyon.py --zar` çıktısındaki `alan`: o alanda gerçek ve güncel bir kayıt aranır |

`zar-alan` her turda zorunlu kategorilerden biridir. Hangi alanların seçileceğine model karar vermez.

## Tohum dönüştürme

Gerçek kayıt → "Ya bu ... olsaydı?" → bu kimin gündeliğini, nasıl değiştirir?
Değişim kayıp olmak zorunda değildir: bir kazanç, bir rahatlama, bir alışkanlık ya da bir ilişki de değişebilir.
