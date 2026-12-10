from collections import deque
from src.item import InventoryItem
# Deque for queueing 

class OrderQueue:
    # Class to queue incoming inventory orders

    def __init__(self):
        self._queue: deque[InventoryItem] = deque()

    def enqueue(self, item: InventoryItem) -> None:
        # Adds an item to the back of the queue
        self._queue.append(item)

    def dequeue(self) -> InventoryItem:
        # Removes and returns the oldest item to stock it
        if self.is_empty():
            raise IndexError("Cannot dequeue from an empty queue.")
        return self._queue.popleft()

    def peek(self) -> InventoryItem | None:
        # Peeks the next item in the queue without removing it
        return self._queue[0] if not self.is_empty() else None

    def is_empty(self) -> bool:
        return len(self._queue) == 0

    def size(self) -> int:
        return len(self._queue)

    def get_all(self) -> list[InventoryItem]:
        # Returns a list of the queued items
        return list(self._queue)


class StorageStack:
    # Class to stack items for storage

    def __init__(self):
        self._stack: list[InventoryItem] = []

    def push(self, item: InventoryItem) -> None:
        # Puts a newly stocked item onto the top/front of the shelf
        self._stack.append(item)

    def pop(self) -> InventoryItem:
        # Removes and returns the newest stocked item from the shelf
        if self.is_empty():
            raise IndexError("Cannot pop from an empty stack.")
        return self._stack.pop()

    def peek(self) -> InventoryItem | None:
        # Peeks the item at the front/top of the shelf
        return self._stack[-1] if not self.is_empty() else None

    def is_empty(self) -> bool:
        return len(self._stack) == 0

    def size(self) -> int:
        return len(self._stack)

    def get_all(self) -> list[InventoryItem]:
        # Returns a list of all stored items
        return list(self._stack)