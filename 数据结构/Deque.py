from typing import Any
class Deque:
    """Deque implementation using list (front = left, rear = right)"""

    def __init__(self) -> None:
        """Create new deque"""
        self._items: list[Any] = []

    def is_empty(self) -> bool:
        """Check if the deque is empty"""
        return not self._items

    def add_front(self, item: Any) -> None:
        """Add an item to the front (left)"""
        self._items.insert(0, item)

    def add_rear(self, item: Any) -> None:
        """Add an item to the rear (right)"""
        self._items.append(item)

    def remove_front(self) -> Any:
        """Remove an item from the front (left)"""
        return self._items.pop(0)

    def remove_rear(self) -> Any:
        """Remove an item from the rear (right)"""
        return self._items.pop()

    def size(self) -> int:
        """Get the number of items in the deque"""
        return len(self._items)