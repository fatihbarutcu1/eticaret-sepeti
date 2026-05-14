"""
Kupon kodu tabanlı indirim.

Kupon tablosu sınıf düzeyinde bir veri yapısı olarak tutuluyor — eskiden
ShoppingCart içinde if-else ile kontrol ediliyordu (PROBLEMS.md, Sorun #3).
Bu hâliyle hâlâ kodda; gerçek dünyada veritabanı veya konfig dosyasından
gelmesi gerekirdi, ama bu ödevin kapsamı dışı. Önemli olan: kupon ekleme
ARTIK sepet sınıfına dokunmadan yapılabiliyor.
"""

from .base import Discount


class CouponDiscount(Discount):
    # Kupon → indirim oranı (yüzde olarak)
    # Bu tablo başka bir kaynaktan (DB, JSON, env) okunabilir — sepet umursamaz.
    COUPONS = {
        "WELCOME10": 10,
        "BLACKFRIDAY": 25,
        "FREESHIP": 0,  # Sadece kargo etkisi var, indirim yok
    }

    def __init__(self, code: str):
        if code not in self.COUPONS:
            raise ValueError(f"Geçersiz kupon kodu: {code}")
        self.code = code
        self.percent = self.COUPONS[code]

    def apply(self, subtotal: float, items: list = None) -> float:
        return subtotal * (self.percent / 100)

    def describe(self) -> str:
        return f"Kupon: {self.code} (%{self.percent})"
