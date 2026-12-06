from unittest import TestCase, main

from project.star_system import StarSystem


class TestStarSystem(TestCase):
    def setUp(self):
        self.system = StarSystem("Sol", "Yellow dwarf", "Single", 8, (1, 5))
        self.narrow = StarSystem("Narrow", "Red dwarf", "Binary", 2, (1, 2))
        self.no_zone = StarSystem("Barren", "Red giant", "Triple", 3)

    def test_init(self):
        self.assertEqual("Sol", self.system.name)
        self.assertEqual("Yellow dwarf", self.system.star_type)
        self.assertEqual("Single", self.system.system_type)
        self.assertEqual(8, self.system.num_planets)
        self.assertEqual((1, 5), self.system.habitable_zone_range)
        self.assertIsNone(self.no_zone.habitable_zone_range)

    def test_name_invalid(self):
        with self.assertRaises(ValueError) as ex:
            self.system.name = "   "
        self.assertEqual("Name must be a non-empty string.", str(ex.exception))

    def test_star_type_invalid(self):
        with self.assertRaises(ValueError) as ex:
            self.system.star_type = "White dwarf"
        self.assertEqual(f"Star type must be one of {sorted(StarSystem._STAR_TYPES)}.", str(ex.exception))

    def test_system_type_invalid(self):
        with self.assertRaises(ValueError) as ex:
            self.system.system_type = "Double"
        self.assertEqual(f"System type must be one of {sorted(StarSystem._STAR_SYSTEM_TYPES)}.", str(ex.exception))

    def test_num_planets_invalid(self):
        with self.assertRaises(ValueError) as ex:
            self.system.num_planets = -1
        self.assertEqual("Number of planets must be a non-negative integer.", str(ex.exception))

    def test_habitable_zone_range_invalid(self):
        message = "Habitable zone range must be a tuple of two numbers (start, end) where start < end."
        with self.assertRaises(ValueError) as ex:
            self.system.habitable_zone_range = (5, 1)
        self.assertEqual(message, str(ex.exception))
        with self.assertRaises(ValueError) as ex:
            self.system.habitable_zone_range = (1, 2, 3)
        self.assertEqual(message, str(ex.exception))

    def test_is_habitable(self):
        self.assertTrue(self.system.is_habitable)
        self.assertFalse(self.no_zone.is_habitable)
        self.system.num_planets = 0
        self.assertFalse(self.system.is_habitable)

    def test_gt(self):
        self.assertTrue(self.system > self.narrow)
        self.assertFalse(self.narrow > self.system)
        with self.assertRaises(ValueError) as ex:
            self.system > self.no_zone
        self.assertEqual("Comparison not possible: One or both systems lack a defined habitable zone or planets.",
                         str(ex.exception))

    def test_compare_star_systems(self):
        self.assertEqual("Sol has a wider habitable zone than Narrow.",
                         StarSystem.compare_star_systems(self.system, self.narrow))
        self.assertEqual("Sol has a wider or equal habitable zone compared to Narrow.",
                         StarSystem.compare_star_systems(self.narrow, self.system))
        self.assertEqual("Comparison not possible: One or both systems lack a defined habitable zone or planets.",
                         StarSystem.compare_star_systems(self.system, self.no_zone))


if __name__ == "__main__":
    main()