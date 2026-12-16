from typing import Protocol


class PositionSource(Protocol):
    def get_position(self) -> tuple[int, int]:
        ...


class LegacyCoordinates:
    def __init__(self, coordinates: str) -> None:
        self._coordinates = coordinates

    def read(self) -> str:
        return self._coordinates


class CoordinatesAdapter:
    def __init__(self, legacy: LegacyCoordinates) -> None:
        self._legacy = legacy

    def get_position(self) -> tuple[int, int]:
        try:
            x, y = self._legacy.read().split(",")
            return int(x), int(y)
        except ValueError as exc:
            raise ValueError("Expected coordinates in the form x,y") from exc


def describe_position(source: PositionSource) -> str:
    x, y = source.get_position()
    return f"Position: ({x}, {y})"


if __name__ == "__main__":
    print(describe_position(CoordinatesAdapter(LegacyCoordinates("4,7"))))
