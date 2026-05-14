"""
Discount soyut taban sınıfı.

Tüm indirim tipleri bu sınıftan türer ve `apply(subtotal)` sözleşmesini uygular.
Sepet, indirim tipinin somut sınıfını bilmek zorunda kalmaz — sadece bu soyut
arayüze bağımlıdır (DIP).
"""

from abc import ABC, abstractmethod


class Discount(ABC):
    """
    Tüm indirim sınıflarının uyması gereken sözleşme.

    Bir indirim, verilen ara toplam üzerinden uygulanır ve **indirilecek tutarı**
    döndürür (toplam tutar değil, indirim miktarı).
    """

    @abstractmethod
    def apply(self, subtotal: float, items: list = None) -> float:
        """
        İndirimi hesaplar ve düşülecek tutarı döndürür.

        Args:
            subtotal: Sepetteki ürünlerin ara toplamı.
            items: BOGO gibi ürün listesine ihtiyaç duyan indirimler için.
                   Diğerleri yok sayabilir.

        Returns:
            Subtotal'dan düşülecek pozitif tutar (TL).
        """
        ...

    def describe(self) -> str:
        """İnsan okur bir açıklama (loglama ve fatura için)."""
        return self.__class__.__name__
