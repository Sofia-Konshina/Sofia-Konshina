from dataclasses import dataclass


@dataclass(frozen=True)
class Army:
    name: str
    archers: int
    guards: int


class ArmyBuilder:
    def __init__(self, name):
        self.name = name
        self.archers = 0
        self.guards = 0

    def add_archers(self, count):
        self._validate(count)
        self.archers += count
        return self

    def add_guards(self, count):
        self._validate(count)
        self.guards += count
        return self

    @staticmethod
    def _validate(count):
        if type(count) is not int or count < 0:
            raise ValueError("Expected a non-negative integer")

    def build(self):
        return Army(self.name, self.archers, self.guards)


if __name__ == "__main__":
    print(ArmyBuilder("North").add_archers(4).add_guards(2).build())
