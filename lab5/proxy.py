from typing import Protocol


class WarehouseAccess(Protocol):
    def open(self) -> str:
        ...


class Warehouse:
    def open(self) -> str:
        return "Warehouse opened"


class WarehouseProxy:
    def __init__(self, warehouse: WarehouseAccess, allowed: bool) -> None:
        self._warehouse = warehouse
        self._allowed = allowed

    def open(self) -> str:
        if not self._allowed:
            return "Access denied"
        return self._warehouse.open()


if __name__ == "__main__":
    warehouse = Warehouse()
    for allowed in (False, True):
        print(WarehouseProxy(warehouse, allowed).open())
