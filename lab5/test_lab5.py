import unittest
from unittest.mock import Mock

from adapter import CoordinatesAdapter, LegacyCoordinates, describe_position
from bridge import Castle, IconRenderer, TextRenderer, Tower
from proxy import Warehouse, WarehouseProxy


class ProxyTests(unittest.TestCase):
    def test_denied_request_does_not_reach_warehouse(self):
        warehouse = Mock(spec=Warehouse)
        self.assertEqual(WarehouseProxy(warehouse, False).open(), "Access denied")
        warehouse.open.assert_not_called()

    def test_allowed_request_forwards_result(self):
        warehouse = Mock(spec=Warehouse)
        warehouse.open.return_value = "Warehouse opened"
        self.assertEqual(WarehouseProxy(warehouse, True).open(), "Warehouse opened")
        warehouse.open.assert_called_once_with()


class BridgeTests(unittest.TestCase):
    def test_text_renderer_works_with_both_objects(self):
        renderer = TextRenderer()
        self.assertEqual(Castle(renderer).draw(), "Map: Castle")
        self.assertEqual(Tower(renderer).draw(), "Map: Tower")

    def test_icon_renderer_works_with_both_objects(self):
        renderer = IconRenderer()
        self.assertEqual(Castle(renderer).draw(), "[Castle]")
        self.assertEqual(Tower(renderer).draw(), "[Tower]")


class AdapterTests(unittest.TestCase):
    def test_legacy_coordinates_work_with_map_client(self):
        adapter = CoordinatesAdapter(LegacyCoordinates("4,7"))
        self.assertEqual(describe_position(adapter), "Position: (4, 7)")

    def test_signed_and_zero_coordinates(self):
        adapter = CoordinatesAdapter(LegacyCoordinates(" -4, 0 "))
        self.assertEqual(adapter.get_position(), (-4, 0))

    def test_malformed_coordinates_are_rejected(self):
        for value in ("", "4", "4,7,9", "4,north", "4.5,7"):
            with self.subTest(value=value):
                adapter = CoordinatesAdapter(LegacyCoordinates(value))
                with self.assertRaisesRegex(ValueError, "Expected coordinates"):
                    adapter.get_position()


if __name__ == "__main__":
    unittest.main()
