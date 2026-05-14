"""Buy One Get One — en ucuz ürün bedava."""

from .base import Discount


class BogoDiscount(Discount):
    def apply(self, subtotal: float, items: list = None) -> float:
        if not items:
            return 0.0
        prices = [item["price"] for item in items]
        return min(prices) if prices else 0.0

    def describe(self) -> str:
        return "BOGO (en ucuz bedava)"
