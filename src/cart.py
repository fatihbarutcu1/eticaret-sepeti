"""
E-Ticaret Sepeti - Başlangıç Kodu (Faz 0)
==========================================
DİKKAT: Bu kod kasıtlı olarak kötü tasarlanmıştır.
Tasarım örüntülerinin çözeceği sorunları içerir.
Sonraki fazlarda refactor edilecektir.
"""


class ShoppingCart:
    """
    Tanrı sınıfı (God Class):
    Sepet işlemleri, indirim hesaplama, vergi, kargo, bildirim — hepsi burada.
    """

    def __init__(self, customer_email):
        self.items = []           # her item: {"name": str, "price": float, "quantity": int}
        self.customer_email = customer_email
        self.discount_type = None
        self.discount_value = 0
        self.coupon_code = None

    # ---------- Ürün İşlemleri ----------
    def add_item(self, name, price, quantity=1):
        self.items.append({"name": name, "price": price, "quantity": quantity})
        print(f"[LOG] {name} sepete eklendi.")

    def remove_item(self, name):
        self.items = [item for item in self.items if item["name"] != name]
        print(f"[LOG] {name} sepetten çıkarıldı.")

    # ---------- İndirim İşlemleri (KÖTÜ: if-else zinciri) ----------
    def set_discount(self, discount_type, value=0, coupon_code=None):
        """
        İndirim tipi string olarak tutuluyor.
        Yeni indirim eklemek için aşağıdaki if-else'i ve calculate_total'ı değiştirmek gerekiyor.
        """
        self.discount_type = discount_type
        self.discount_value = value
        self.coupon_code = coupon_code

    def calculate_total(self):
        # Ara toplam
        subtotal = sum(item["price"] * item["quantity"] for item in self.items)

        # ---- İNDİRİM HESAPLAMA (KÖTÜ: if-else zinciri) ----
        discount_amount = 0
        if self.discount_type == "percentage":
            discount_amount = subtotal * (self.discount_value / 100)
        elif self.discount_type == "fixed":
            discount_amount = self.discount_value
        elif self.discount_type == "coupon":
            # Kupon kodları da kodun içine gömülmüş
            if self.coupon_code == "WELCOME10":
                discount_amount = subtotal * 0.10
            elif self.coupon_code == "BLACKFRIDAY":
                discount_amount = subtotal * 0.25
            elif self.coupon_code == "FREESHIP":
                discount_amount = 0  # kargo indirimi aşağıda
            else:
                discount_amount = 0
        elif self.discount_type == "bogo":  # Buy One Get One
            # En ucuz ürün bedava
            if self.items:
                cheapest = min(item["price"] for item in self.items)
                discount_amount = cheapest
        # Yeni indirim tipi ekleyince buraya yine elif eklemek lazım (OCP ihlali)

        after_discount = subtotal - discount_amount

        # ---- VERGİ (hard-coded) ----
        tax = after_discount * 0.18  # KDV %18 koda gömülü

        # ---- KARGO (hard-coded mantık) ----
        shipping = 0
        if after_discount < 500:
            shipping = 49.90
        if self.coupon_code == "FREESHIP":
            shipping = 0

        total = after_discount + tax + shipping
        return round(total, 2)

    # ---------- Bildirim (KÖTÜ: sıkı bağlılık) ----------
    def checkout(self):
        total = self.calculate_total()
        print(f"[ÖDEME] Toplam tutar: {total} TL")

        # E-mail gönderici doğrudan burada çağrılıyor
        # Cart sınıfı, e-mail servisinin var olduğunu bilmek zorunda kalıyor
        self._send_email_notification(total)
        self._send_sms_notification(total)
        self._update_inventory()
        return total

    def _send_email_notification(self, total):
        # Gerçek bir SMTP yerine yazdırma
        print(f"[E-MAIL → {self.customer_email}] Siparişiniz alındı. Tutar: {total} TL")

    def _send_sms_notification(self, total):
        print(f"[SMS] Sipariş onayı SMS'i gönderildi. Tutar: {total} TL")

    def _update_inventory(self):
        # Stok güncelleme mantığı da burada
        for item in self.items:
            print(f"[STOK] {item['name']} stoğu {item['quantity']} azaltıldı.")


# ---------- Kullanım Örneği ----------
if __name__ == "__main__":
    cart = ShoppingCart(customer_email="ahmet@example.com")
    cart.add_item("Kitap", 120.0, quantity=2)
    cart.add_item("Kalem", 15.0, quantity=5)

    # İndirim uygulamak için string tabanlı bir API — esnek değil
    cart.set_discount(discount_type="coupon", coupon_code="WELCOME10")

    cart.checkout()
