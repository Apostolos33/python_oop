from unittest import TestCase, main

from project.vehicle import Vehicle


class VehicleTest(TestCase):
    fuel = 35.6
    horse_power = 112.5

    def setUp(self):
        self.vehicle = Vehicle(self.fuel, self.horse_power)

    def test_class_attributes_types(self):
        self.assertIsInstance(self.vehicle.DEFAULT_FUEL_CONSUMPTION, float)
        self.assertIsInstance(self.vehicle.fuel_consumption, float)
        self.assertIsInstance(self.vehicle.fuel, float)
        self.assertIsInstance(self.vehicle.capacity, float)
        self.assertIsInstance(self.vehicle.horse_power, float)


    def test_init(self):
        self.assertEqual(self.fuel, self.vehicle.fuel)
        self.assertEqual(self.horse_power, self.vehicle.horse_power)
        self.assertEqual(self.fuel, self.vehicle.capacity)
        self.assertEqual(1.25, self.vehicle.fuel_consumption)

    def test_drive_success(self):
        self.vehicle.drive(5)
        self.assertEqual(29.35, self.vehicle.fuel)

    def test_drive_not_enough_fuel_raises(self):
        self.vehicle.fuel = 1
        with self.assertRaises(Exception) as ex:
            self.vehicle.drive(5)
        self.assertEqual("Not enough fuel", str(ex.exception))
        self.assertEqual(1, self.vehicle.fuel)

    def test_refuel(self):
        self.vehicle.fuel = 1
        self.vehicle.refuel(2.5)
        self.assertEqual(3.5, self.vehicle.fuel)

    def test_refuel_overfill_raises(self):
        self.fuel = 30
        with self.assertRaises(Exception) as ex:
            self.vehicle.refuel(6)
        self.assertEqual("Too much fuel", str(ex.exception))

    def test_str(self):
        expected = f"The vehicle has {self.horse_power} " \
               f"horse power with {self.fuel} fuel left and {self.vehicle.fuel_consumption} fuel consumption"
        self.assertEqual(expected, str(self.vehicle))


if __name__ == '__main__':
    main()