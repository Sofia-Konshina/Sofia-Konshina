import unittest
from singleton import GameSettings
from factory_method import Archer, Guard, ArcherCamp, GuardCamp
from abstract_factory import ForestFactory, CastleFactory, describe_faction
from builder import Army, ArmyBuilder


class PatternTests(unittest.TestCase):
    def test_identity(self):
        self.assertIs(GameSettings(), GameSettings())

    def test_shared_state(self):
        settings = GameSettings()
        self.addCleanup(setattr, settings, "difficulty", settings.difficulty)
        settings.difficulty = "hard"
        self.assertEqual(GameSettings().difficulty, "hard")

    def test_products(self):
        self.assertIsInstance(ArcherCamp().create_unit(), Archer)
        self.assertIsInstance(GuardCamp().create_unit(), Guard)

    def test_training(self):
        self.assertEqual(ArcherCamp().train(), "Ready: Archer")
        self.assertEqual(GuardCamp().train(), "Ready: Guard")

    def test_forest(self):
        self.assertEqual(describe_faction(ForestFactory()), "Green banner / Oak")

    def test_castle(self):
        self.assertEqual(describe_faction(CastleFactory()), "Blue banner / Tower")

    def test_snapshot(self):
        builder = ArmyBuilder("North").add_archers(4).add_guards(2)
        first = builder.build()
        second = builder.add_guards(1).build()
        self.assertEqual(first, Army("North", 4, 2))
        self.assertEqual(second.guards, 3)

    def test_invalid_count(self):
        builder = ArmyBuilder("North")
        for add in (builder.add_guards, builder.add_archers):
            for count in (-1, 1.5, True):
                with self.assertRaises(ValueError):
                    add(count)
        self.assertEqual(builder.build(), Army("North", 0, 0))


if __name__ == "__main__":
    unittest.main(verbosity=2)
