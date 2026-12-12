from datetime import date, timedelta
from item import InventoryItem
from structures import OrderQueue, StorageStack
from sorting import insertion_sort_by_expiration

def main() -> None:
    inventory_queue = OrderQueue()
    storage = StorageStack()
    today = date.today()

    # Adding items to the OrderQueue
    inventory_queue.enqueue(InventoryItem("Milk", 6, "Dairy", today + timedelta(days=5)))
    inventory_queue.enqueue(InventoryItem("Salmon", 12, "Seafood", today + timedelta(days=2)))
    inventory_queue.enqueue(InventoryItem("Spinach", 8, "Produce", today + timedelta(days=1)))
    inventory_queue.enqueue(InventoryItem("Cheddar Cheese", 10, "Dairy", today + timedelta(days=14)))

    print(f"Ordered items in queue: {inventory_queue.size()}")

    # Stocking items from queue into storage
    while not inventory_queue.is_empty():
        stocked_item = inventory_queue.dequeue()
        storage.push(stocked_item)
        print(f"Stocked: {stocked_item.quantity} {stocked_item.name} (Expires: {stocked_item.expiration_date})")

    # Before sorting the cheese (14 days) is at the front of storage while Spinach (1 day) is in the back
    print(f"\nItem at front of shelf: {storage.peek().name}")

    # Sorts with insertion sort and prints new list of items to be used first
    priority_list = insertion_sort_by_expiration(storage.get_all())
    print("\nItems to use first:")
    i = 1
    for item in priority_list:
        print(
            f"{i}. {item.quantity} {item.name} (Expires: {item.expiration_date}) ({item.days_until_expiration(today)} days left)"
        )
        i = i + 1

if __name__ == "__main__":
    main()