"""
DiscountFactory — Indirim nesnelerini yaratmak için merkezi fabrika.

== Factory Method Örüntüsü ==

Bu fabrika, "nesne yaratma" sorumluluğunu istemci koddan (ShoppingCart)
ayırır. Sepet artık "hangi indirim sınıfını instantiate edeceğim?" sorusunu
sormaz — sadece DiscountFactory.create(...) çağırır ve geri dönen soyut
Discount nesnesini polimorfik olarak kullanır.

Kazanımlar:
- OCP: Yeni indirim tipi eklemek ShoppingCart'a dokunmadan yapılır;
        sadece yeni bir Discount alt sınıfı yazılır ve _registry'e eklenir.
- SRP: Sepet sadece sepet işleriyle, fabrika sadece nesne yaratımıyla ilgilenir.
- Tip güvenliği: discount_type artık serbest string değil; bilinmeyen tip
                 ValueError fırlatır (eskiden sessizce yok sayılıyordu).

Not: Bu, klasik GoF "Factory Method"un *Simple Factory* varyantıdır.
Saf Factory Method'da fabrika soyut olur ve alt sınıflar onu override eder.
Burada pragmatik bir tek-fabrika yaklaşımı tercih edildi; çünkü indirim
ailesi kapalı ve değişken parametre setine sahip. Trade-off PATTERNS.md'de
açıklanmıştır.
"""

from typing import Type
from .base import Discount
from .percentage import PercentageDiscount
from .fixed import FixedDiscount
from .coupon import CouponDiscount
from .bogo import BogoDiscount


class DiscountFactory:
    # Tip etiketi → Sınıf eşleştirmesi.
    # Yeni indirim eklemek = buraya bir satır eklemek (sepet dokunulmaz).
    _registry: dict[str, Type[Discount]] = {
        "percentage": PercentageDiscount,
        "fixed": FixedDiscount,
        "coupon": CouponDiscount,
        "bogo": BogoDiscount,
    }

    @classmethod
    def create(cls, discount_type: str, **kwargs) -> Discount:
        """
        İstenen tipte bir Discount nesnesi oluşturur.

        Args:
            discount_type: "percentage" | "fixed" | "coupon" | "bogo"
            **kwargs: İlgili alt sınıfın __init__ parametreleri
                     (örn. percent=10, amount=50, code="WELCOME10")

        Raises:
            ValueError: Bilinmeyen tip verilirse (eskiden sessizce yok sayılıyordu)
        """
        if discount_type not in cls._registry:
            available = ", ".join(cls._registry.keys())
            raise ValueError(
                f"Bilinmeyen indirim tipi: '{discount_type}'. "
                f"Geçerli tipler: {available}"
            )
        discount_class = cls._registry[discount_type]
        return discount_class(**kwargs)

    @classmethod
    def register(cls, discount_type: str, discount_class: Type[Discount]) -> None:
        """
        Çalışma zamanında yeni indirim tipi kaydı (OCP'nin altın madeni).
        Kütüphane/plugin senaryolarında dış kod, sepete dokunmadan yeni
        indirim ekleyebilir.
        """
        cls._registry[discount_type] = discount_class
