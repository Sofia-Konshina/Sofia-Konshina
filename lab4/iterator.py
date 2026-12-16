"""Iterator: traverse a game inventory in insertion order."""

from __future__ import annotations

from collections.abc import Iterable


class InventoryIterator:
    def __init__(self, items: tuple[str, ...]) -> None:
        self._items = items
        self._index = 0

    def __iter__(self) -> InventoryIterator:
        return self

    def __next__(self) -> str:
        if self._index >= len(self._items):
            raise StopIteration
        item = self._items[self._index]
        self._index += 1
        return item


class Inventory:
    def __init__(self, items: Iterable[str]) -> None:
        self._items = tuple(items)

    def __iter__(self) -> InventoryIterator:
        return InventoryIterator(self._items)


if __name__ == "__main__":
    inventory = Inventory(["bow", "arrows", "sword"])
    print("Inventory:", ", ".join(inventory))
