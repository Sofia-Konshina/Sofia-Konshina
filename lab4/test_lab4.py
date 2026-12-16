import unittest

from chain_of_responsibility import RequestHandler
from iterator import Inventory
from strategy import BowAttack, Fighter, SwordAttack


class StrategyTests(unittest.TestCase):
    def test_strategy_can_be_switched_at_runtime(self):
        fighter = Fighter(BowAttack())
        self.assertEqual(fighter.attack(3), 15)

        fighter.strategy = SwordAttack()
        self.assertEqual(fighter.attack(3), 0)
        self.assertEqual(fighter.attack(1), 25)

    def test_range_boundaries(self):
        for strategy, max_range, damage in (
            (BowAttack(), 5, 15),
            (SwordAttack(), 1, 25),
        ):
            with self.subTest(strategy=type(strategy).__name__):
                fighter = Fighter(strategy)
                self.assertEqual(fighter.attack(0), damage)
                self.assertEqual(fighter.attack(max_range), damage)
                self.assertEqual(fighter.attack(max_range + 1), 0)

    def test_negative_distance_is_rejected(self):
        with self.assertRaises(ValueError):
            Fighter(BowAttack()).attack(-1)


class ChainTests(unittest.TestCase):
    def setUp(self):
        attack = RequestHandler("attack", "Attacking")
        self.chain = RequestHandler("move", "Moving", attack)

    def test_first_handler_responds(self):
        self.assertEqual(self.chain.handle("move"), "Moving")

    def test_request_is_forwarded(self):
        self.assertEqual(self.chain.handle("attack"), "Attacking")

    def test_unknown_action_reaches_end_of_chain(self):
        self.assertEqual(self.chain.handle("build"), "Unknown action")

    def test_first_matching_handler_stops_chain(self):
        second = RequestHandler("move", "Second")
        first = RequestHandler("move", "First", second)
        self.assertEqual(first.handle("move"), "First")


class IteratorTests(unittest.TestCase):
    def test_order_and_repeatable_traversal(self):
        items = ["bow", "arrows", "sword"]
        inventory = Inventory(iter(items))
        self.assertEqual(list(inventory), items)
        self.assertEqual(list(inventory), items)

    def test_iterators_keep_independent_positions(self):
        inventory = Inventory(["bow", "sword"])
        first = iter(inventory)
        second = iter(inventory)
        self.assertIs(iter(first), first)
        self.assertEqual(next(first), "bow")
        self.assertEqual(next(first), "sword")
        self.assertEqual(next(second), "bow")

    def test_exhausted_iterator_stays_exhausted(self):
        iterator = iter(Inventory(["bow"]))
        self.assertEqual(next(iterator), "bow")
        for _ in range(2):
            with self.assertRaises(StopIteration):
                next(iterator)

    def test_empty_inventory(self):
        self.assertEqual(list(Inventory([])), [])


if __name__ == "__main__":
    unittest.main()
