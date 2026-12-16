from abc import ABC, abstractmethod


class Unit(ABC):
    @abstractmethod
    def introduce(self) -> str:
        pass


class Archer(Unit):
    def introduce(self):
        return "Archer"


class Guard(Unit):
    def introduce(self):
        return "Guard"


class TrainingCamp(ABC):
    @abstractmethod
    def create_unit(self) -> Unit:
        pass

    def train(self):
        unit = self.create_unit()
        return f"Ready: {unit.introduce()}"


class ArcherCamp(TrainingCamp):
    def create_unit(self):
        return Archer()


class GuardCamp(TrainingCamp):
    def create_unit(self):
        return Guard()


if __name__ == "__main__":
    for camp in (ArcherCamp(), GuardCamp()):
        print(camp.train())
