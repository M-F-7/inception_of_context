from .models import Item


class Inventory:
    """Petit stock en mémoire : de quoi chunker, retrouver et patcher."""

    def __init__(self) -> None:
        self._items: dict[str, Item] = {}

    def add(self, item: Item) -> None:
        if item.quantity < 0:
            raise ValueError("quantity must be >= 0")
        existing = self._items.get(item.sku)
        if existing:
            existing.quantity += item.quantity
        else:
            self._items[item.sku] = item

    def remove(self, sku: str, quantity: int) -> None:
        item = self.find(sku)
        if item.quantity < quantity:
            raise ValueError(f"not enough stock for {sku}")
        item.quantity -= quantity

    def find(self, sku: str) -> Item:
        try:
            return self._items[sku]
        except KeyError:
            raise KeyError(f"unknown sku: {sku}") from None

    def total_value(self) -> float:
        return sum(item.value for item in self._items.values())

    def low_stock(self, threshold: int = 5) -> list[Item]:
        return [i for i in self._items.values() if i.quantity <= threshold]
