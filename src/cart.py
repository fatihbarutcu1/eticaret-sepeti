"""
E-Ticaret Sepeti — Faz 1 (Factory Method uygulanmış hâli)
==========================================================
Değişen: İndirim hesaplama mantığı sepetten çıkarıldı.
Sepet artık `Discount` soyut tipiyle çalışıyor, somut tipleri bilmiyor.
İf-else zinciri silindi; yerini polimorfizm aldı.

Hâlâ sorunlu olan (sonraki fazlarda çözülecek):
- Bildirim ve stok mantığı hâlâ sepete gömülü (Faz 3 → Observer)
- Vergi ve kargo kuralları hâlâ sabit (Faz 2 → Decorator/Facade)
- Birden fazla indirim aynı anda uygulanamıyor (Faz 2 → Decorator)
"""

from discounts import Discount, DiscountFactory


class ShoppingCart:
    """
    İnce sepet: sadece ürün yönetimi + total hesabı koordinasyonu.
    İndirim mantığını bilmez, soyut Discount'a güvenir (DIP).
    """

    def __init__(self, customer_email: str):
        self.items = []
        self.customer_email = customer_email
        self.discount: Discount | None = None  # Eskiden 3 ayrı string/değer alanı vardı

    # ---------- Ürün İşlemleri ----------
    def add_item(self, name: str, price: float, quantity: int = 1) -> None:
        self.items.append({"name": name, "price": price, "quantity": quantity})
        print(f"[LOG] {name} sepete eklendi.")

    def remove_item(self, name: str) -> None:
        self.items = [item for item in self.items if item["name"] != name]
        print(f"[LOG] {name} sepetten çıkarıldı.")

    # ---------- İndirim ----------
    def set_discount(self, discount: Discount) -> None:
        """
        Sepete bir indirim ata.
        Sepet, indirim tipini değil, Discount sözleşmesini bilir.
        """
        self.discount = discount
        print(f"[İNDİRİM] Uygulandı: {discount.describe()}")

    # ---------- Total Hesabı ----------
    def calculate_total(self) -> float:
        subtotal = sum(item["price"] * item["quantity"] for item in self.items)

        # İF-ELSE ZİNCİRİ SİLİNDİ. Polimorfizm devrede:
        discount_amount = 0.0
        if self.discount is not None:
            discount_amount = self.discount.apply(subtotal, self.items)

        after_discount = subtotal - discount_amount

        # Vergi ve kargo hâlâ sabit — Faz 2'de Decorator/Facade ile çözülecek.
        tax = after_discount * 0.18
        shipping = 0.0 if after_discount >= 500 else 49.90
        # FREESHIP özel durumu için geçici kontrol — Faz 2'de tamamen kalkacak
        from discounts.coupon import CouponDiscount
        if isinstance(self.discount, CouponDiscount) and self.discount.code == "FREESHIP":
            shipping = 0.0

        total = after_discount + tax + shipping
        return round(total, 2)

    # ---------- Checkout ----------
    # Bildirim ve stok hâlâ buraya bağlı — Faz 3'te Observer ile ayrılacak.
    def checkout(self) -> float:
        total = self.calculate_total()
        print(f"[ÖDEME] Toplam tutar: {total} TL")
        self._send_email_notification(total)
        self._send_sms_notification(total)
        self._update_inventory()
        return total

    def _send_email_notification(self, total: float) -> None:
        print(f"[E-MAIL → {self.customer_email}] Siparişiniz alındı. Tutar: {total} TL")

    def _send_sms_notification(self, total: float) -> None:
        print(f"[SMS] Sipariş onayı SMS'i gönderildi. Tutar: {total} TL")

    def _update_inventory(self) -> None:
        for item in self.items:
            print(f"[STOK] {item['name']} stoğu {item['quantity']} azaltıldı.")


# ---------- Kullanım Örneği ----------
if __name__ == "__main__":
    cart = ShoppingCart(customer_email="ahmet@example.com")
    cart.add_item("Kitap", 120.0, quantity=2)
    cart.add_item("Kalem", 15.0, quantity=5)

    # ESKİ: cart.set_discount(discount_type="coupon", coupon_code="WELCOME10")
    # YENİ: indirim, fabrika tarafından üretilen bir nesne
    discount = DiscountFactory.create("coupon", code="WELCOME10")
    cart.set_discount(discount)

    cart.checkout()
