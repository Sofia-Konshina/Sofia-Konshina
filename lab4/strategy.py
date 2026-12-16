"""Strategy: switch a fighter's attack algorithm at runtime."""

from abc import ABC, abstractmethod


class AttackStrategy(ABC):
    @abstractmethod
    def damage(self, distance: int) -> int:
        """Return the damage dealt at the given distance."""


class BowAttack(AttackStrategy):
    def damage(self, distance: int) -> int:
        return 15 if distance <= 5 else 0


class SwordAttack(AttackStrategy):
    def damage(self, distance: int) -> int:
        return 25 if distance <= 1 else 0


class Fighter:
    def __init__(self, strategy: AttackStrategy) -> None:
        self.strategy = strategy

    def attack(self, distance: int) -> int:
        if distance < 0:
            raise ValueError("distance cannot be negative")
        return self.strategy.damage(distance)


if __name__ == "__main__":
    fighter = Fighter(BowAttack())
    print(f"Bow at distance 3: {fighter.attack(3)}")
    fighter.strategy = SwordAttack()
    print(f"Sword at distance 3: {fighter.attack(3)}")
    print(f"Sword at distance 1: {fighter.attack(1)}")
