from abc import ABC, abstractmethod


class GameObject:
    def __init__(self, object_id, name, x, y):
        self._id = object_id
        self._name = name
        self._x = x
        self._y = y

    def getId(self):
        return self._id

    def getName(self):
        return self._name

    def getX(self):
        return self._x

    def getY(self):
        return self._y


class Unit(GameObject):
    def __init__(self, object_id, name, x, y, hp):
        super().__init__(object_id, name, x, y)
        self._hp = max(0.0, float(hp))

    def isAlive(self):
        return self._hp > 0

    def getHp(self):
        return self._hp

    def receiveDamage(self, damage):
        if damage > 0:
            self._hp = max(0.0, self._hp - damage)


class Attacker(ABC):
    @abstractmethod
    def attack(self, unit):
        raise NotImplementedError


class Moveable(ABC):
    @abstractmethod
    def move(self, x, y):
        raise NotImplementedError


class Archer(Unit, Attacker, Moveable):
    def attack(self, unit):
        if self.isAlive():
            unit.receiveDamage(15.0)

    def move(self, x, y):
        if self.isAlive():
            self._x, self._y = x, y


class Building(GameObject):
    def __init__(self, object_id, name, x, y, built):
        super().__init__(object_id, name, x, y)
        self._built = built

    def isBuilt(self):
        return self._built


class Fort(Building, Attacker):
    def attack(self, unit):
        if self.isBuilt():
            unit.receiveDamage(30.0)


class MobileHouse(Building, Moveable):
    def move(self, x, y):
        if self.isBuilt():
            self._x, self._y = x, y


if __name__ == "__main__":
    archer = Archer(1, "Archer", 0, 0, 50)
    target = Unit(2, "Target", 5, 2, 40)
    fort = Fort(3, "Fort", 2, 2, True)
    house = MobileHouse(4, "Mobile house", 1, 1, True)
    archer.move(3, 2)
    house.move(4, 3)
    archer.attack(target)
    print("HP after archer:", target.getHp())
    fort.attack(target)
    print("HP after fort:", target.getHp(), "Alive:", target.isAlive())
    for movable in (archer, house):
        print(movable.getName(), movable.getX(), movable.getY())
