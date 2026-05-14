# Faz 1 — UML Sınıf Diyagramı (Factory Method)

## Önce (Faz 0)

`ShoppingCart` her şeyi yapıyor; indirim mantığı `if-else` zinciri olarak metodun içine gömülü.

```mermaid
classDiagram
    class ShoppingCart {
        +items: list
        +customer_email: str
        +discount_type: str
        +discount_value: float
        +coupon_code: str
        +add_item(name, price, qty)
        +remove_item(name)
        +set_discount(type, value, code)
        +calculate_total() float
        +checkout() float
        -_send_email_notification(total)
        -_send_sms_notification(total)
        -_update_inventory()
    }

    note for ShoppingCart "calculate_total içinde if/elif zinciri:\nif type=='percentage'...\nelif type=='fixed'...\nelif type=='coupon'...\nelif type=='bogo'...\n(OCP ihlali)"
```

---

## Sonra (Faz 1)

İndirim mantığı `Discount` hiyerarşisine ve `DiscountFactory`'ye taşındı. Sepet artık soyut `Discount` tipine bağımlı (DIP); somut tipleri bilmiyor.

```mermaid
classDiagram
    class ShoppingCart {
        +items: list
        +customer_email: str
        +discount: Discount
        +add_item(name, price, qty)
        +remove_item(name)
        +set_discount(discount: Discount)
        +calculate_total() float
        +checkout() float
    }

    class Discount {
        <<abstract>>
        +apply(subtotal, items) float
        +describe() str
    }

    class PercentageDiscount {
        +percent: float
        +apply(subtotal, items) float
    }

    class FixedDiscount {
        +amount: float
        +apply(subtotal, items) float
    }

    class CouponDiscount {
        +COUPONS: dict
        +code: str
        +percent: float
        +apply(subtotal, items) float
    }

    class BogoDiscount {
        +apply(subtotal, items) float
    }

    class DiscountFactory {
        -_registry: dict
        +create(type, **kwargs) Discount
        +register(type, class)
    }

    Discount <|-- PercentageDiscount
    Discount <|-- FixedDiscount
    Discount <|-- CouponDiscount
    Discount <|-- BogoDiscount

    ShoppingCart o--> Discount : uses (polymorphic)
    DiscountFactory ..> Discount : creates
    DiscountFactory ..> PercentageDiscount : instantiates
    DiscountFactory ..> FixedDiscount : instantiates
    DiscountFactory ..> CouponDiscount : instantiates
    DiscountFactory ..> BogoDiscount : instantiates
```

### Ne Kazandık?

| Boyut | Önce | Sonra |
|-------|------|-------|
| Sepet sınıfının indirim sorumluluğu | Tam (yaratma + hesap) | Yok (sadece koordinasyon) |
| Yeni indirim eklemek için | `ShoppingCart` değiştirilir | Yeni `Discount` alt sınıfı + factory kaydı |
| Tip güvenliği | String karşılaştırması, sessiz hata | Sınıf hiyerarşisi, `ValueError` |
| Test edilebilirlik | Sepetin tüm dallarını test etmek gerek | Her indirim ayrı test edilebilir |
