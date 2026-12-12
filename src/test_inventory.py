import unittest
from datetime import date, timedelta
from item import InventoryItem
from sorting import insertion_sort_by_expiration
from structures import OrderQueue, StorageStack


class TestInventoryItem(unittest.TestCase):
    # Tests InventoryItem for correct calculations and input validation
    def test_days_until_expiration(self) -> None:
        today = date(2026, 12, 12)
        item = InventoryItem("Spinach", 5, "Produce", today + timedelta(days=3))
        self.assertEqual(item.days_until_expiration(today), 3)

    def test_is_expired(self) -> None:
        today = date(2026, 12, 12)
        expired = InventoryItem("Milk", 2, "Dairy", today - timedelta(days=1))
        new = InventoryItem("Cheese", 4, "Dairy", today + timedelta(days=5))
        self.assertTrue(expired.is_expired(today))
        self.assertFalse(new.is_expired(today))

    def test_invalid_inputs_raise_value_error(self) -> None:
        today = date(2026, 12, 12)
        with self.assertRaises(ValueError):
            InventoryItem("", 5, "Produce", today)
        with self.assertRaises(ValueError):
            InventoryItem("Salmon", 0, "Meat", today)


class TestOrderQueue(unittest.TestCase):
    # Tests enqueueing, dequeueing, peeking, and empty error for OrderQueue
    def test_order(self) -> None:
        today = date(2026, 12, 12)
        queue = OrderQueue()
        first = InventoryItem("Milk", 6, "Dairy", today + timedelta(days=5))
        second = InventoryItem("Salmon", 10, "Meat", today + timedelta(days=2))

        queue.enqueue(first)
        queue.enqueue(second)

        self.assertEqual(queue.size(), 2)
        self.assertIs(queue.peek(), first)
        self.assertIs(queue.dequeue(), first)
        self.assertIs(queue.dequeue(), second)
        self.assertTrue(queue.is_empty())

    def test_dequeue_empty_raises_index_error(self) -> None:
        queue = OrderQueue()
        with self.assertRaises(IndexError):
            queue.dequeue()


class TestStorageStack(unittest.TestCase):
    # Tests pushing, popping, peeking, and empty error for StorageStack
    def test_lifo_order(self) -> None:
        today = date(2026, 12, 12)
        stack = StorageStack()
        bottom = InventoryItem("Milk", 6, "Dairy", today + timedelta(days=5))
        top = InventoryItem("Cheese", 8, "Dairy", today + timedelta(days=14))

        stack.push(bottom)
        stack.push(top)

        self.assertEqual(stack.size(), 2)
        self.assertIs(stack.peek(), top)
        self.assertIs(stack.pop(), top)
        self.assertIs(stack.pop(), bottom)
        self.assertTrue(stack.is_empty())

    def test_pop_empty_raises_index_error(self) -> None:
        stack = StorageStack()
        with self.assertRaises(IndexError):
            stack.pop()


class TestInsertionSortByExpiration(unittest.TestCase):
    # Tests sorting order, duplicates, and empty error for insertion sort method
    def test_sorts_earliest_expiration_first(self) -> None:
        today = date(2026, 12, 12)
        milk = InventoryItem("Milk", 6, "Dairy", today + timedelta(days=5))
        salmon = InventoryItem("Salmon", 12, "Meat", today + timedelta(days=2))
        spinach = InventoryItem("Spinach", 8, "Produce", today + timedelta(days=1))
        cheddar = InventoryItem("Cheddar", 10, "Dairy", today + timedelta(days=14))

        original = [milk, salmon, spinach, cheddar]
        sorted_items = insertion_sort_by_expiration(original)

        self.assertEqual(sorted_items, [spinach, salmon, milk, cheddar])
        # Tests if original list was not changed
        self.assertEqual(original, [milk, salmon, spinach, cheddar])

    def test_duplicate_expiration_dates(self) -> None:
        exp_date = date(2026, 12, 15)
        a = InventoryItem("Chicken A", 5, "Meat", exp_date)
        b = InventoryItem("Chicken B", 5, "Meat", exp_date)

        sorted_items = insertion_sort_by_expiration([a, b])
        self.assertEqual(sorted_items, [a, b])

    def test_empty_and_single_item_lists(self) -> None:
        today = date(2026, 12, 12)
        single = [InventoryItem("Apples", 10, "Produce", today + timedelta(days=7))]
        self.assertEqual(insertion_sort_by_expiration([]), [])
        self.assertEqual(insertion_sort_by_expiration(single), single)


if __name__ == "__main__":
    unittest.main()