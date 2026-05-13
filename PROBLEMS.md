# PROBLEMS.md — Başlangıç Kodunun Tasarım Analizi

> **Konu:** D — E-Ticaret Sepeti
> **Faz:** 0 (Hazırlık)
> **Amaç:** Refactor'a başlamadan önce mevcut kodun tasarım sorunlarını tespit etmek.

---

## 1. Benim Gözlemlerim

Aşağıdaki sorunlar `src/cart.py` dosyasını okurken tespit ettiklerimdir. Her sorun için **ne**, **neden sorun**, ve **hangi prensibi ihlal ettiği** belirtilmiştir.

### Sorun #1 — God Class (Tanrı Sınıfı)
`ShoppingCart` sınıfı ürün yönetimi, indirim hesaplama, vergi, kargo, e-mail bildirimi, SMS bildirimi ve stok güncelleme dahil yedi farklı sorumluluğu taşıyor. **Tek Sorumluluk Prensibi (SRP)** ihlal ediliyor: sınıfın değişme sebebi tek olmalı; burada en az yedi neden var. Kargo politikası değişse bile sepet sınıfı açılmak zorunda kalıyor.

### Sorun #2 — if-else Zinciri ile İndirim Dallanması
`calculate_total` metodunda `discount_type` string'i üzerinden `if/elif` zinciri var. Yeni bir indirim tipi (`loyalty_points`, `seasonal` vb.) eklemek için bu metodu değiştirmek gerekiyor. **Açık/Kapalı Prensibi (OCP)** ihlal ediliyor: kod yeni davranışlara kapalı, sürekli değişime mahkûm.

### Sorun #3 — Kupon Kodlarının Kodda Sabit Tutulması
Kupon kodları (`WELCOME10`, `BLACKFRIDAY`, `FREESHIP`) ve indirim oranları doğrudan kodun içine gömülmüş. Yeni kampanya başlatmak için **veri değişikliği değil, kod değişikliği** gerekiyor. Bu durum **veri ile mantığın karışması** anti-pattern'ı; aynı zamanda **deploy gerektiren bir iş kuralı değişikliği** anlamına geliyor.

### Sorun #4 — String Tabanlı API (Tip Güvenliği Eksikliği)
`set_discount(discount_type="percentage")` çağrısında `discount_type` parametresi serbest string. Yazım hatası (`"percentag"`) sessizce kabul edilir; çalışma zamanında indirim uygulanmaz ama hata da fırlatmaz. Polimorfizm yerine string karşılaştırması kullanılıyor; bu **type-safety** açısından zayıf bir tasarım.

### Sorun #5 — Sıkı Bağlılık ile Bildirim Mantığı
`checkout` metodu içinde `_send_email_notification`, `_send_sms_notification` ve `_update_inventory` doğrudan çağrılıyor. Sepet sınıfı, bildirim mekanizmasının *somut varlığını* biliyor. **Bağımlılık Tersine Çevirme Prensibi (DIP)** ihlal ediliyor: yüksek seviyeli sınıf, düşük seviyeli detaylara bağımlı. Slack bildirimi eklemek istesek yine sepeti açmamız gerekir; bu hem **OCP** ihlali hem test edilebilirliği zorlaştıran bir tasarım.

### Sorun #6 — Vergi ve Kargo Kurallarının Sabit Kodlanması
KDV oranı `0.18` ve 500 TL altı kargo bedeli `49.90` değerleri metodun içinde sabit. Vergi oranı yasal düzenlemeyle değişebilir, kargo kuralları kampanyaya göre farklılaşabilir, VIP müşteriler ücretsiz kargo alabilir. Bu kuralların **değişebilir politikalar** olarak değil **kod sabitleri** olarak modellenmesi, her değişiklikte sepet sınıfının açılmasını gerektiriyor.

---

## 2. AI'a Sorulan Prompt

Aşağıdaki prompt'u **Google Gemini**'ye sordum:

> "Aşağıdaki Python kodunda hangi tasarım sorunlarını görüyorsun? Hangi tasarım örüntüleri bu sorunları çözebilir? Her sorun için kısa bir açıklama yaz."
>
> *(Ardından `src/cart.py` içeriği yapıştırıldı.)*

---

## 3. Gemini'nin Yanıtının Özeti

Gemini, kodu OOP ve SOLID prensipleri açısından inceleyerek **4 ana sorun** ve her birine bir örüntü önerisi sundu:

### 3.1 — God Class & SRP İhlali
`ShoppingCart` sınıfının "İsviçre çakısı" gibi her işi yaptığını belirtti. Sorumlulukların ayrılması gerektiğini; `NotificationService`, `InventoryService` gibi ayrı servisler kurulup bunların **Facade örüntüsü** ile bir araya getirilebileceğini önerdi (`CheckoutFacade`).

### 3.2 — Esnek Olmayan İndirim Mantığı & OCP İhlali
`calculate_total` metodundaki `if-else` zincirini "tasarım kabusu" olarak nitelendirdi. **Strategy örüntüsü** önerdi: her indirim türü `DiscountStrategy` arayüzünden türeyen ayrı bir sınıf olur, sepet sadece `strategy.calculate(subtotal)` çağırır.

### 3.3 — Sıkı Bağlılık (Bildirim & Stok)
`checkout` içinde e-mail, SMS ve stok metodlarının doğrudan çağrıldığını, sınıfın dış dünyaya "göbekten bağlı" olduğunu söyledi. **DIP ihlali** olarak işaretledi. **Observer örüntüsü** önerdi: sepet "Sipariş Tamamlandı" olayı fırlatır, bildirim/stok servisleri bu olayı dinleyen subscriber'lar olur.

### 3.4 — Hard-coded Vergi ve Kargo Kuralları
%18 KDV ve 49.90 TL kargo değerlerinin koda gömülü olduğunu belirtti. **Decorator örüntüsü** önerdi: `TaxDecorator(ShippingDecorator(Cart))` gibi katmanlar.

### Gemini'nin Özet Tablosu
| Sorun | İhlal | Önerilen Örüntü |
|-------|-------|-----------------|
| Tanrı sınıfı | SRP | Facade + Servis ayrımı |
| if-else zinciri | OCP | Strategy |
| checkout sıkı bağlılığı | DIP | Observer |
| Sabit vergi/kargo | Esneklik | Decorator |

---

## 4. Karşılaştırma: Ben vs. Gemini

| # | Sorun | Ben Gördüm mü? | Gemini Gördü mü? | Notlar |
|---|-------|----------------|--------------|--------|
| 1 | God Class (SRP) | ✅ | ✅ | İkimiz de en kritik sorun olarak işaretledik. Gemini örüntü olarak Facade önerdi; ben Faz 2 için Facade planlıyordum, örtüştü. |
| 2 | if-else zinciri (OCP) | ✅ | ✅ | İkimiz de OCP ihlali olarak gördük. **Önemli fark:** Gemini doğrudan Strategy önerdi; ben önce Factory ile nesne yaratma sorununu çözmeyi planlıyordum (Faz 1), Strategy'yi Faz 3'e bıraktım. İkisi de geçerli yaklaşımlar — aslında **Factory + Strategy** birlikte kullanılır. |
| 3 | Hard-coded kupon kodları | ✅ | ⚠️ Kısmen | Gemini bunu ayrı bir sorun olarak vurgulamadı, "if-else" sorununun içine erittiği görünüyor. Veri/mantık karışımı ve "deploy gerektiren iş kuralı" boyutunu kaçırdı. |
| 4 | String tabanlı API (tip güvenliği) | ✅ | ❌ | Gemini bu sorunu hiç görmedi. Polimorfizm yerine string karşılaştırması kullanılmasının ne IDE otomatik tamamlama ne de runtime hatası vermediğini ben tespit ettim. |
| 5 | Sıkı bağlılık (DIP) | ✅ | ✅ | İkimiz de Observer önerdik. Gemini'nin "göbekten bağlı" metaforu çok yerinde. |
| 6 | Hard-coded vergi/kargo | ✅ | ✅ | İkimiz de gördük ama **örüntü önerisinde ayrıldık** (aşağıda yorumda detay var). |

---

## 5. Yorum

**Hemfikir olduğumuz noktalar:** En kritik dört sorunda (God Class, if-else, sıkı bağlılık, hard-coded değerler) Gemini ile aynı tespiti yaptık. Bu, kodun açık tasarım hatalarının evrensel olarak okunabildiğini gösteriyor.

**Gemini'nin kaçırdığı şeyler:**
- **String tabanlı API (Sorun #4)**: Gemini, `discount_type="percentage"` gibi string parametrelerle indirim seçilmesinin tip güvenliği sorununu hiç ele almadı. Bu, küçük ama gerçek bir tasarım kokusu (code smell) ve refactor sonrası enum/sınıf hiyerarşisiyle çözülür.
- **Hard-coded kuponları ayrı bir sorun olarak işaretlemedi**. Bu sorun aslında "if-else"in alt başlığı değil; çünkü çözümü farklı (veri tabanı veya konfig dosyası, yeni bir örüntü değil).

**Gemini'nin tartışmalı önerisi — eleştirel bakış:**
Gemini, **hard-coded vergi/kargo sorununa Decorator önerdi**. Bu öneri kısmen doğru ama tartışmalı. Decorator dinamik davranış ekleme/çıkarma için kullanılır — örneğin "VIP müşteriye ücretsiz kargo decorator'ı ekle" mantıklıdır. Ama **%18 oranını 0.18 yerine konfigürasyondan okumak** için Decorator gereksiz büyük bir çözüm; basit bir **konfigürasyon nesnesi** veya **Strategy** yeterli olur. Yani Gemini burada doğru sorunu işaret etti ama **overengineering** riski olan bir örüntü önerdi. Faz 2'de Decorator'ı kullanacağız ama vergi/kargo için değil — **birden fazla indirimin zincirlenmesi** için kullanacağız (örn. `LoyaltyDiscount(SeasonalDiscount(base))`); bu Decorator'ın klasik kullanım senaryosu.

**Bana özgü açı:**
Ben Faz 1'de **Factory Method** uygulamayı planlıyorum; Gemini doğrudan Strategy'ye geçti. Aslında bu ikisi çelişmez: Factory **nesneyi nasıl yaratacağını** çözer, Strategy **bu nesnenin nasıl davranacağını** çözer. Profesyonel projelerde sıkça birlikte kullanılırlar. Faz 1'de yaratma sorununu çözüp, Faz 3'te davranış seçimini Strategy ile soyutlayacağız.

---

## 6. Sonraki Fazlar İçin Plan

| Sorun | Çözüm Fazı | Uygulanacak Örüntü |
|-------|------------|---------------------|
| if-else indirim dallanması, hard-coded kuponlar | Faz 1 (Creational) | **Factory Method** ile indirim nesnesi üretimi |
| Birden fazla indirimin zincirlenmesi | Faz 2 (Structural) | **Decorator** |
| Sepete sade dış arayüz, alt servis karmaşası | Faz 2 (Structural) | **Facade** |
| Çalışma zamanında indirim algoritması değişimi | Faz 3 (Behavioral) | **Strategy** |
| Sıkı bağlı bildirim mantığı (e-mail, SMS, stok) | Faz 3 (Behavioral) | **Observer** |
