from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass
class Item:
    name: str
    price: float


class Order:
    def __init__(self, items=None):
        self.items = items or []

    def add(self, item: Item):
        self.items.append(item)


class OrderCalculator:
    def total(self, order: "Order") -> float:
        return sum(i.price for i in order.items)


class Discount(ABC):
    @abstractmethod
    def apply(self, total: float) -> float:
        pass


class NoDiscount(Discount):
    def apply(self, total: float) -> float:
        return total


class PercentDiscount(Discount):
    def __init__(self, rate: float):
        self.rate = rate

    def apply(self, total: float) -> float:
        return total * (1 - self.rate)


class FixedDiscount(Discount):
    def __init__(self, amount: float):
        self.amount = amount

    def apply(self, total: float) -> float:
        r = total - self.amount
        return r if r > 0 else 0.0


class PaymentProcessor(ABC):
    @abstractmethod
    def pay(self, amount: float) -> None:
        pass


class RefundProcessor(ABC):
    @abstractmethod
    def refund(self, amount: float) -> None:
        pass


class CreditCardProcessor(PaymentProcessor, RefundProcessor):
    def __init__(self, card: str):
        self.card = card

    def pay(self, amount: float) -> None:
        print(f"Pago con tarjeta {self.card}: {amount:.2f}")

    def refund(self, amount: float) -> None:
        print(f"Reembolso a tarjeta {self.card}: {amount:.2f}")


class CashProcessor(PaymentProcessor):
    def pay(self, amount: float) -> None:
        print(f"Pago en efectivo: {amount:.2f}")


class CheckoutService:
    def __init__(self, processor: PaymentProcessor):
        self.processor = processor

    def checkout(self, amount: float) -> None:
        self.processor.pay(amount)


class RefundService:
    def __init__(self, processor: RefundProcessor):
        self.processor = processor

    def process(self, amount: float) -> None:
        self.processor.refund(amount)


class ReceiptFormatter:
    def format(self, order: Order, total: float, final_total: float) -> str:
        lines = [
            f"Items: {', '.join(i.name for i in order.items)}",
            f"Total: {total:.2f}",
            f"Total con descuento: {final_total:.2f}",
        ]
        return "\n".join(lines)


def run():
    order = Order([Item("Libro", 20.0), Item("Lápiz", 2.0)])
    calculator = OrderCalculator()
    total = calculator.total(order)

    discount = PercentDiscount(0.10)
    final_total = discount.apply(total)

    receipt = ReceiptFormatter().format(order, total, final_total)
    print(receipt)

    checkout = CheckoutService(CreditCardProcessor("1234-5678"))
    checkout.checkout(final_total)

    refunds = RefundService(CreditCardProcessor("1234-5678"))
    refunds.process(1.0)

    checkout_cash = CheckoutService(CashProcessor())
    checkout_cash.checkout(final_total)


if __name__ == "__main__":
    run()