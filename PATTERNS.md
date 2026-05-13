# PATTERNS.md — Uygulanan Tasarım Örüntüleri

Bu belge, projedeki her fazda uygulanan örüntülerin **nerede**, **neden**, ve **ne kazandığını** belgeler.

---

## Faz 1 — Factory Method (Creational)

### Nerede Uygulandı?
- `src/discounts/base.py` — `Discount` soyut sınıfı
- `src/discounts/{percentage,fixed,coupon,bogo}.py` — Somut alt sınıflar
- `src/discounts/factory.py` — `DiscountFactory` (Simple Factory varyantı)
- `src/cart.py` — `ShoppingCart.set_discount()` artık `Discount` nesnesi alıyor

### Neden Bu Örüntü Seçildi?

Faz 0'daki `ShoppingCart.calculate_total` metodu, `discount_type` string'i üzerinden `if/elif` zinciri içeriyordu. Bu yapı **üç temel sorunu** birden barındırıyordu:

1. **OCP ihlali:** Yeni indirim tipi eklemek için sepet sınıfı açılmak zorundaydı.
2. **SRP ihlali:** Sepet hem indirim *nesnesini yaratmaktan* hem onu *uygulamaktan* sorumluydu.
3. **Tip güvensizliği:** `discount_type="percentag"` (typo) sessizce yok sayılıyordu.

**Factory Method** bu üç sorunu birden çözer: nesne yaratma sorumluluğu özel bir sınıfa (`DiscountFactory`) taşınır, polimorfizm `if/elif`'i ortadan kaldırır ve fabrika geçersiz tip için açıkça hata fırlatır.

### Hangi Varyant?

Klasik GoF kitabındaki "Factory Method" soyut bir fabrikanın alt sınıflarının farklı tipler üretmesini öngörür. Bu projede pragmatik bir tercih olarak **Simple Factory** (a.k.a. "Static Factory") varyantı kullanıldı:
- Tek bir `DiscountFactory` sınıfı tüm indirim ailesini üretir
- `create(type, **kwargs)` arayüzü ile çağrılır
- Yeni tip eklemek için `_registry` sözlüğüne bir satır eklenir

Bu varyant, indirim ailesinin **kapalı** (bilinen sayıda alt tip) ve **birbiriyle ilişkili** olduğu durumlarda Factory Method'a tercih edilir; bu projedeki durum da budur. Saf Factory Method, çoklu fabrika hiyerarşisi gerektirseydi (örn. `TurkeyDiscountFactory`, `EuropeDiscountFactory`) daha uygun olurdu.

### Önce / Sonra Karşılaştırma

**Önce (Faz 0):**
```python
# Sepet, indirim mantığını bizzat dallandırıyor
if self.discount_type == "percentage":
    discount_amount = subtotal * (self.discount_value / 100)
elif self.discount_type == "fixed":
    discount_amount = self.discount_value
elif self.discount_type == "coupon":
    if self.coupon_code == "WELCOME10":
        discount_amount = subtotal * 0.10
    # ...
```

**Sonra (Faz 1):**
```python
# Sepet, polimorfik olarak Discount.apply çağırıyor
if self.discount is not None:
    discount_amount = self.discount.apply(subtotal, self.items)
```

### Kazanımlar

| Kriter | Değişim |
|--------|---------|
| `ShoppingCart` satır sayısı (indirim mantığı) | 24 → 2 |
| Yeni indirim eklemek için değişen dosya sayısı | 1 (`cart.py`) → 1 (yeni `Discount` alt sınıfı + factory satırı) |
| `cart.py`'da if-else dal sayısı | 5+ → 0 |
| Tip kontrolü | Runtime, sessiz başarısızlık | Runtime, açık `ValueError` |

### Trade-off ve Notlar
- **Maliyet:** 4 küçük sınıf + 1 fabrika = 6 dosya, eskiden tek dosyada olan kod artık paket hâlinde. Küçük projeler için "fazla" görünebilir; ancak ödevin amacı genişleyen sisteme hazırlık.
- **Kupon kodları hâlâ kodda:** `CouponDiscount.COUPONS` sözlüğü Python kodu içinde. Gerçek bir uygulamada veritabanı/konfig dosyası olurdu. Refactor kapsamı dışı tutuldu; ama artık sadece **bu sınıfı** etkiliyor, sepet umursamıyor.
- **FREESHIP istisnası:** Faz 1'de hâlâ `ShoppingCart.calculate_total` içinde küçük bir `isinstance` kontrolü var (kargo etkisi için). Faz 2'de Decorator/Facade ile tamamen kalkacak; bu, "kademeli refactor"un gerçek görüntüsü.

### Bu Örüntüyü Anlamak İçin Anahtar Cümle
> *"Sepet artık 'hangi indirim?' sorusunu sormaz; sadece 'indirimi uygula' der."*
