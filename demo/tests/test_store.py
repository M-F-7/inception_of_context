import unittest

from inventory import Inventory, Item


class InventoryTest(unittest.TestCase):
    def setUp(self):
        self.inv = Inventory()
        self.inv.add(Item("A1", "Keyboard", 10, 50.0))

    def test_add_merges_quantity(self):
        self.inv.add(Item("A1", "Keyboard", 5, 50.0))
        self.assertEqual(self.inv.find("A1").quantity, 15)

    def test_remove_too_much_raises(self):
        with self.assertRaises(ValueError):
            self.inv.remove("A1", 99)

    def test_total_value(self):
        self.assertEqual(self.inv.total_value(), 500.0)

    def test_low_stock(self):
        self.inv.add(Item("C3", "Cable", 2, 5.0))
        self.assertEqual([i.sku for i in self.inv.low_stock()], ["C3"])


if __name__ == "__main__":
    unittest.main()
