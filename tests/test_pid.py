import unittest

from firmware.pid import PIDController


class TestPIDController(unittest.TestCase):

    def test_proportional(self):
        pid = PIDController(2.0, 0.0, 0.0)

        output = pid.update(10, 5, 1.0)

        self.assertAlmostEqual(output, 10.0)

    def test_zero_error(self):
        pid = PIDController(1.0, 0.0, 0.0)

        output = pid.update(10, 10, 1.0)

        self.assertEqual(output, 0.0)

    def test_upper_saturation(self):
        pid = PIDController(10.0, 0.0, 0.0)

        output = pid.update(100, 0, 1.0)

        self.assertEqual(output, 100.0)

    def test_lower_saturation(self):
        pid = PIDController(10.0, 0.0, 0.0)

        output = pid.update(0, 100, 1.0)

        self.assertEqual(output, -100.0)

    def test_invalid_dt(self):
        pid = PIDController(1.0, 0.0, 0.0)

        with self.assertRaises(ValueError):
            pid.update(10, 0, 0)


if __name__ == "__main__":
    unittest.main()
