from item import InventoryItem

def insertion_sort_by_expiration(items: list[InventoryItem]) -> list[InventoryItem]:
    sorted_items = list(items)

    for i in range(1, len(sorted_items)):
        current_item = sorted_items[i]
        j = i - 1

        # Shift items with a later expiration date to the right
        while j >= 0 and sorted_items[j].expiration_date > current_item.expiration_date:
            sorted_items[j + 1] = sorted_items[j]
            j -= 1

        sorted_items[j + 1] = current_item

    return sorted_items