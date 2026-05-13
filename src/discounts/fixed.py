"""Sabit tutarlı indirim (örn. 50 TL indirim)."""

from .base import Discount


class FixedDiscount(Discount):
    def __init__(self, amount: float):
        if amount < 0:
            raise ValueError(f"İndirim tutarı negatif olamaz, alınan: {amount}")
        self.amount = amount

    def apply(self, subtotal: float, items: list = None) -> float:
        # İndirim, sepet tutarını geçemez
        return min(self.amount, subtotal)

    def describe(self) -> str:
        return f"{self.amount} TL sabit indirim"
