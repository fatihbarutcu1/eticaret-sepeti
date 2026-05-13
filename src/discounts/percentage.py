"""Yüzde tabanlı indirim (örn. %10 indirim)."""

from .base import Discount


class PercentageDiscount(Discount):
    def __init__(self, percent: float):
        if not 0 <= percent <= 100:
            raise ValueError(f"Yüzde 0-100 aralığında olmalı, alınan: {percent}")
        self.percent = percent

    def apply(self, subtotal: float, items: list = None) -> float:
        return subtotal * (self.percent / 100)

    def describe(self) -> str:
        return f"%{self.percent} indirim"
