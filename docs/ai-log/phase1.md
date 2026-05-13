# Faz 1 — AI Etkileşim Kaydı

> **Bu dosya, Faz 1 sırasında Google Gemini ile yapılan üç ayrı AI etkileşimini ve sonuçlarını kaydeder.**
>
> Amaç sadece "AI ne dedi" değil; **AI'ın önerdiği ile uygulanan arasındaki fark, AI'ın doğru olduğu yerler ve eksik kaldığı noktalardır.**

**Kullanılan AI:** Google Gemini
**Etkileşim sayısı:** 3 ayrı oturum
**Toplam süre:** ~45 dakika AI konuşması + ~4 saat uygulama

---

## Oturum 1 — Hangi Creational Örüntü?

### Prompt
> "Bir e-ticaret sepetinde indirim mantığı if-else zinciriyle yapılıyor: percentage, fixed, coupon, bogo. Faz 1'de Creational örüntü uygulayacağım. Factory Method mı, Builder mı, Abstract Factory mı kullanmalıyım? Hangisi en uygun ve neden? Diğerlerini neden reddetmeliyim?"

### Gemini'nin Cevabı (Özet)
Gemini doğrudan **Factory Method**'u önerdi ve diğer iki seçeneği gerekçeleriyle eledi:

- **Builder reddedildi**: Adım adım kurulan karmaşık nesneler için kullanılır (çok parametreli `User`, `Order` gibi). İndirim nesneleri 1-2 parametreli basit yapılar; Builder bu durumda *aşırı mühendislik* (overengineering) olur.
- **Abstract Factory reddedildi**: Birbiriyle ilişkili nesne aileleri (örn. Windows UI vs Mac UI) için kullanılır. Burada tek bir aile (indirimler) var, varyant yok.
- **Factory Method seçildi**: Tipi belirleyip anında üretilecek alternatif nesneler için ideal. `DiscountFactory.create_discount(type)` ile sepet sadece ürettiği nesneyi alır.

Ek olarak Gemini şunu söyledi: *"Factory Method nesne üretimini temizler ama `calculate_total` içindeki hesaplama if-else'ini bitirmez. Tam temizlik için Faz 2'de Strategy örüntüsü gerekir."*

### Benim Uyguladığım
Gemini'nin Factory Method tavsiyesini benimsedim. Daha da ileri gittim ve **Simple Factory** varyantını seçtim (Gemini bu nüansı belirtmedi — "Factory Method" diye konuştu). Gerekçem PATTERNS.md'de detaylı:
- İndirim ailesi kapalı (4 tip), birden fazla fabrika hiyerarşisi gerekmiyor
- Tek `DiscountFactory` + `_registry` dict ile çözüm yeterli
- `register()` classmethod ile çalışma zamanı kaydı (plugin desteği) mümkün

### Gemini'nin Eksik Kaldığı Nokta
Gemini'nin tavsiyesinin **pratikte bir tutarsızlığı** vardı: "Factory Method `calculate_total`'daki if-else'i bitirmez, onu Strategy çözer" dedi. Ama ben polimorfizm sayesinde **Factory Method tek başına** hesaplama if-else'ini bitirdim. Çünkü `Discount` soyut sınıfının `apply()` metodu zaten polimorfik; sepet `self.discount.apply(...)` çağırınca doğru alt sınıfın metodu otomatik çalışır — Strategy'ye gerek kalmadan.

Aslında *teknik olarak* Factory'nin ürettiği nesnelerin polimorfik kullanılması zaten Strategy'nin işleyişine çok yakın. Bu ikisi sıkça birlikte anılır — ama Gemini bunu "Faz 2 işi" olarak ayırdı. Faz 3'te (Behavioral) gerçek Strategy uygularken bu konuya geri döneceğim; o zaman `Discount` zaten Strategy gibi davranan bir yapı olmuş olacak. Yani Faz 3 Strategy uygulaması, Faz 1'in doğal bir formalizasyonu olacak.

**Sonuç:** Gemini doğru örüntüyü seçti ama uygulamanın detayını fazla "saf akademik" şekilde sundu. Pragmatik refactor'da Factory ve Strategy arasındaki çizgi bu kadar net değil.

---

## Oturum 2 — Kupon Kodlarını Nereye Koymalı?

### Prompt
> "Kupon kodları (WELCOME10, BLACKFRIDAY, FREESHIP) eskiden sepetin içine hard-coded yazılmıştı. Factory Method örüntüsünü uyguladığımda bu kupon kodlarını nereye koymalıyım? Birkaç seçenek söyle ve hangisini önerirsen gerekçesiyle açıkla."

### Gemini'nin Cevabı (Özet)
Gemini 3 seçenek sundu ve **kesin olarak Seçenek 3'ü önerdi**:

| Seçenek | Yer | Artı | Eksi |
|---------|-----|------|------|
| 1 | `CouponDiscount` sınıfı içinde `COUPONS = {...}` dict | Her şey tek yerde | Yeni kupon = kod değişikliği |
| 2 | `DiscountFactory` içinde dict | Ayrı kupon sınıfı gerekmez | Factory "kupon yönetim merkezi"ne dönüşür, SRP ihlali |
| 3 | **Harici kaynak** (DB, JSON, config) + `CouponRepository` enjeksiyonu | True OCP, deploy yapmadan kupon ekleme | Daha karmaşık altyapı |

Gemini Seçenek 3 için somut bir kod örneği bile verdi: `DiscountFactory.__init__(self, coupon_service)` şeklinde dependency injection ile çalışan bir factory.

### Benim Uyguladığım
**Seçenek 1**'i uyguladım — `CouponDiscount.COUPONS` sınıf düzeyinde sözlük. Gemini'nin tavsiyesine **kasıtlı olarak uymadım**.

### Neden Gemini'nin Önerisini Reddettim

Gemini teknik olarak haklı: Seçenek 3 üretim sistemleri için kesinlikle daha doğru. Ama bu öneriyi *bu ödev kapsamında* reddetmemin üç gerekçesi var:

1. **Ödevin scope'u nesne yaratma örüntüsünü göstermek.** Faz 1'in amacı Factory Method'u net şekilde uygulamak. `CouponRepository` + Dependency Injection eklersem, AI log'u okuyan değerlendirici "burada hangi örüntüyü gösteriyor — Factory mi, Repository mi, DI mi?" diye karışacak. Tek seferde bir kavram göstermek pedagojik olarak daha güçlü.

2. **Repository pattern bu ödevin kapsamı dışı.** Gemini, ödevin sınıflandırmasını bilmediği için "en doğru üretim çözümünü" önerdi. Ama ödevimde 5 yatkın örüntü grubu var (Faz 1: Creational, Faz 2: Structural, Faz 3: Behavioral). Repository hiçbirine girmiyor — yani uygularsam dokümante etmek için ekstra bir yer bulamayacağım.

3. **Aslında ben de Seçenek 3'ün gerçek dünya cevabı olduğunu biliyorum** — bunu `PATTERNS.md`'deki "Trade-off ve Notlar" bölümünde açıkça yazdım: *"Kupon kodları hâlâ kodda: gerçek bir uygulamada veritabanı/konfig dosyası olurdu. Refactor kapsamı dışı tutuldu."*

### Bu Etkileşimin Bana Öğrettiği

AI'ın "doğru" cevabı her zaman uygulamam gereken cevap değil. AI **bağlamı tam bilemediği için** bazen üretim seviyesinde önerilerde bulunabilir; benim işim öğrenci olarak ödevin pedagojik scope'unu korumak. Bu, AI'ı eleştirel kullanmanın temel becerisi: tavsiyeyi kendi bağlamımda değerlendirip *bilinçli olarak reddetmek*.

---

## Oturum 3 — Code Review

### Prompt
Gemini'ye `base.py`, `factory.py` ve `cart.py` içeriklerini yapıştırıp şunu sordum:
> "Aşağıdaki Python kodu Factory Method örüntüsü uygulayan bir refactor. SOLID prensipleri açısından kaçırdığım bir şey var mı? İyileştirme önerilerin neler?"

### Gemini'nin Cevabı (Özet)

Gemini cevabı dört kısımda verdi:

**1. Olumlu Geri Bildirim**
- `DiscountFactory`'nin `register()` ile dinamik kayıt mekanizmasını OCP açısından övdü
- `Discount` soyutlamasının DIP uyumunu doğru bulduğunu belirtti

**2. ShoppingCart'ta Tespit Ettiği SRP/OCP İhlalleri**
- Vergi hesaplama (`%18 sabit`) sepetin içinde → SRP ihlali, kural değişince sepet açılır
- Kargo hesaplama (500 TL / 49.90 TL sabitleri) sepetin içinde → aynı sorun
- Bildirim gönderimi (`_send_email_notification`, `_send_sms_notification`) sepete bağlı
- Stok yönetimi (`_update_inventory`) sepete bağlı
- Sonuç: "ShoppingCart bir Tanrı Nesne (God Object) olma yolunda"

**3. LSP Endişesi**
- `Discount.apply()`'in `items: list = None` imzasında, `items` ham dict listesi. BogoDiscount gibi sınıflar ürün detayına (ID, kategori) ihtiyaç duyarsa bu dict yapısına sıkı bağlanırlar.
- Öneri: `CartItem` dataclass kullan → tip güvenliği + LSP koruması.

**4. Önerilen Mimari**
Gemini somut kod örnekleriyle şunu önerdi:
- `domain.py` → `CartItem` dataclass + `TaxStrategy`, `ShippingStrategy` arayüzleri
- `strategies.py` → `StandardTax`, `FixedThresholdShipping` somut implementasyonları
- `cart.py` → vergi/kargo stratejilerini constructor'dan alan ince sepet
- `checkout_service.py` → `CheckoutService`, `NotificationService`, `InventoryService` ile orkestrasyon

### Benim Değerlendirmem

Bu, Gemini'nin **bu projedeki en iyi performans gösteren cevabı** oldu. Tespitlerinin hepsi geçerli ve bizzat **PROBLEMS.md**'de Faz 0 sırasında ben de işaretlediklerimle örtüşüyor. Önemli nokta şu: Gemini'nin tespit ettiği sorunların **hiçbiri Faz 1 kapsamında değil** — hepsi Faz 2 ve Faz 3'e ait.

**Tespit bazında kontrol:**

| Gemini'nin tespiti | Benim çözüm planım |
|--------------------|---------------------|
| Sepet vergi/kargo'yu biliyor (SRP/OCP) | **Faz 2 — Decorator / Facade** |
| Bildirim sepete sıkı bağlı | **Faz 3 — Observer** |
| Stok sepete bağlı | **Faz 3 — Observer** |
| `items` ham dict, tip güvenliği zayıf | Geçerli ama Faz 1'in scope'u dışı — Faz 2 refactor'unda `CartItem` dataclass'a geçebilirim |

Yani Gemini, biz **bilerek bıraktığımız** sorunları doğru tespit etti. Bu, refactor planımın sağlamlığını kanıtlar nitelikte — *eğer planım hatalı olsaydı, Gemini farklı veya beklenmedik bir sorun tespit ederdi*.

### Gemini'nin "Aşırı Yardımsever" Olduğu Nokta

Gemini, sorduğumdan **fazlasını** yaptı: tam bir mimari refactor planı sundu (`domain.py`, `strategies.py`, `checkout_service.py`). Bu güzel ama dikkat edilmesi gereken bir tuzak: eğer şu an bu önerileri uygulasam, **bütün fazların özünü tek seferde tüketmiş olurum**. Faz 2 ve Faz 3'te göstereceğim örüntülerin (Decorator, Facade, Strategy, Observer) hepsinin yerini önceden doldururdum.

Bu nedenle Gemini'nin kod örneklerinin **hiçbirini Faz 1'e dahil etmedim**. Sadece bir tek şeyi not aldım: `CartItem` dataclass önerisi — bu, *örüntüden bağımsız* genel bir kod kalitesi iyileştirmesi. Faz 2'ye geçerken sepet refactor'unun bir parçası olarak ekleyebilirim.

### Gemini'nin Sorgulanabilir Bir İfadesi

Gemini şunu söyledi: *"`DiscountFactory` tasarımın zaten çok iyiydi, ona dokunmadık."* Bu cümle yanıltıcı — DiscountFactory üretim için ideal değil, çünkü:
- `_registry` class-level mutable state (test sırasında izolasyon zor)
- `**kwargs` ile parametre doğrulama yok (yanlış parametre = `TypeError`)

Gemini bu noktaları atladı. Aslında bunlar küçük ve şu an çözmem **gerekmeyen** sorunlar, ama "tasarım çok iyi" demek aşırı pozitif bir değerlendirme. Bu, AI'ın "olumlu geri bildirim verme eğiliminin" tipik bir örneği — eleştirmen her zaman daha derin kazmaya çalışmaz.

---

## Genel Değerlendirme

### Gemini'nin Doğru Yaptıkları
- Örüntü seçimi konusunda net ve gerekçeli (Oturum 1)
- Üretim seviyesinde çözüm bilgisi (kupon DB önerisi, Oturum 2)
- Kod review'da yapısal sorunları doğru teşhis etti (Oturum 3)
- Somut kod örnekleri ve karşı-örnekler sunabildi

### Gemini'nin Eksik veya Yanıltıcı Olduğu Yerler
- **Oturum 1**: Factory Method vs Simple Factory varyantı ayrımını yapmadı; pragmatik nüansı atladı
- **Oturum 2**: Üretim seviyesinde "doğru" çözümü önerdi ama ödev bağlamını bilmediği için ne yapmam gerektiği konusunda yanıltıcı olabilirdi (kararı ben verdim)
- **Oturum 3**: Faz 1'in **kasıtlı** sınırlamalarını "eksik" olarak işaretledi; tek seferde her şeyi çözmemi önerdi (overengineering riski)
- **Oturum 3**: `DiscountFactory`'yi "çok iyi" diye överken küçük tasarım kokularını atladı (class-level mutable state, kwargs validation eksikliği)

### Bana Özgü Aldığım Kararlar
- **Simple Factory varyantı seçimi** (Gemini sadece "Factory Method" dedi)
- **Kupon verisini Seçenek 1'de tutmak** (Gemini Seçenek 3 önerdi; ben pedagojik scope için reddettim)
- **Vergi/kargo/bildirim sorunlarını bilinçli olarak Faz 2 ve 3'e bırakmak** (Gemini hepsini hemen düzeltmemi önerdi)
- **`isinstance(self.discount, CouponDiscount)` kontrolünü FREESHIP için geçici tutmak** (Gemini bunu görmedi; ben PATTERNS.md'de borç olarak işaretledim)

### Bana Öğrettikleri
AI'ı eleştirel kullanmak, "AI ne dedi → onu yapayım" değil. Üç temel beceri:
1. **AI'ın bağlam eksikliğini fark etmek** (ödevin scope'u, kademeli refactor mantığı vb.)
2. **AI'ın overengineering eğilimini frenlemek** (her sorun bir örüntüyle çözülmez)
3. **AI'ın aşırı pozitif geri bildirimini şüpheyle karşılamak** ("çok iyi" cümleleri detaylı incelemeyi gerektirir)

### Süre Değerlendirmesi
- AI olsaydı/olmasaydı? **Daha hızlı bittiği kesin**, çünkü örüntü seçimi (Oturum 1) ve mimari öneriler (Oturum 3) doğrulama olarak çok değerliydi. Tek başıma yapsam Simple Factory varyantı yerine doğrudan "Factory Method" derdim — Gemini'nin önerileri farkındalığımı artırdı.
- **Gerçek katma değer:** Oturum 3'teki kod review. Faz 1'in **doğru noktada durduğunu** ve Faz 2/3 planımın tutarlı olduğunu Gemini'nin tespitleri kanıtladı.
