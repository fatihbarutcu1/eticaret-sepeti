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

Aşağıdaki prompt'u Claude/ChatGPT'ye sordum:

> "Bu kodda hangi tasarım sorunlarını görüyorsun? Hangi tasarım örüntüleri bu sorunları çözebilir? Her sorun için kısa bir açıklama yaz."
>
> *(Ardından `src/cart.py` içeriği yapıştırıldı.)*

## 3. AI'ın Yanıtının Özeti

> ⚠️ **NOT:** Bu bölümü gerçek bir AI oturumunda doldurman gerekiyor.
> AI'ın yanıtını **buraya yapıştır**, sonra aşağıdaki karşılaştırma tablosunu doldur.
> Sahte içerik puan kaybettirir.

**AI'ın tespit ettiği sorunlar:**
- [AI'ın listesi buraya gelecek]

**AI'ın önerdiği örüntüler:**
- [AI'ın önerileri buraya gelecek]

---

## 4. Karşılaştırma: Ben vs. AI

| # | Sorun | Ben Gördüm mü? | AI Gördü mü? | Notlar |
|---|-------|----------------|--------------|--------|
| 1 | God Class | ✅ | ? | ? |
| 2 | if-else zinciri | ✅ | ? | ? |
| 3 | Hard-coded kuponlar | ✅ | ? | ? |
| 4 | String tabanlı API | ✅ | ? | ? |
| 5 | Sıkı bağlılık (bildirimler) | ✅ | ? | ? |
| 6 | Hard-coded vergi/kargo | ✅ | ? | ? |
| 7 | [AI'ın bulduğu ekstra sorun] | ? | ✅ | ? |

### Yorum
- AI'ın benden farklı veya ekstra olarak gördüğü şeyler: *(doldurulacak)*
- Benim AI'dan daha derin yakaladığım şeyler: *(doldurulacak)*
- Aynı sorunu farklı isimlendirdik mi? *(doldurulacak)*

---

## 5. Sonraki Fazlar İçin Plan

| Sorun | Çözüm Fazı | Uygulanacak Örüntü |
|-------|------------|---------------------|
| if-else indirim dallanması, hard-coded kuponlar | Faz 1 (Creational) | **Factory Method** ile indirim nesnesi üretimi |
| Birden fazla indirimin zincirlenmesi | Faz 2 (Structural) | **Decorator** |
| Sepete sade dış arayüz | Faz 2 (Structural) | **Facade** |
| Çalışma zamanında indirim algoritması değişimi | Faz 3 (Behavioral) | **Strategy** |
| Sıkı bağlı bildirim mantığı | Faz 3 (Behavioral) | **Observer** |
