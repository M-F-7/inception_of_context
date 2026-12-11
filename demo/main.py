from inventory import Inventory, Item
from inventory.report import format_report


def main() -> None:
    inv = Inventory()
    inv.add(Item("A1", "Keyboard", 12, 49.9))
    inv.add(Item("B2", "Mouse", 3, 19.9))
    inv.remove("A1", 2)
    print(format_report(inv))


if __name__ == "__main__":
    main()
