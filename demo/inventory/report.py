from .store import Inventory


def format_report(inventory: Inventory) -> str:
    lines = [f"Total value: {inventory.total_value():.2f}"]
    low = inventory.low_stock()
    if low:
        lines.append("Low stock: " + ", ".join(i.sku for i in low))
    return "\n".join(lines)
