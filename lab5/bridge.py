from abc import ABC, abstractmethod


class Renderer(ABC):
    @abstractmethod
    def render(self, name: str) -> str:
        ...


class TextRenderer(Renderer):
    def render(self, name: str) -> str:
        return f"Map: {name}"


class IconRenderer(Renderer):
    def render(self, name: str) -> str:
        return f"[{name}]"


class MapObject(ABC):
    def __init__(self, renderer: Renderer) -> None:
        self._renderer = renderer

    def draw(self) -> str:
        return self._renderer.render(self.name)

    @property
    @abstractmethod
    def name(self) -> str:
        ...


class Castle(MapObject):
    @property
    def name(self) -> str:
        return "Castle"


class Tower(MapObject):
    @property
    def name(self) -> str:
        return "Tower"


if __name__ == "__main__":
    for renderer in (TextRenderer(), IconRenderer()):
        for object_type in (Castle, Tower):
            print(object_type(renderer).draw())
