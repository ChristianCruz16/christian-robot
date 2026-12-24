import unittest

from firmware.pid import PIDController


class TestAntiWindup(unittest.TestCase):

    def test_upper_anti_windup(self):
        pid = PIDController(2.0, 1.0, 0.0)

        for _ in range(100):
            output = pid.update(100, 0, 0.1)

        self.assertEqual(output, 100.0)
        self.assertAlmostEqual(pid.integral, 0.0)

    def test_lower_anti_windup(self):
        pid = PIDController(2.0, 1.0, 0.0)

        for _ in range(100):
            output = pid.update(0, 100, 0.1)

        self.assertEqual(output, -100.0)
        self.assertAlmostEqual(pid.integral, 0.0)

    def test_integral_normal(self):
        pid = PIDController(1.0, 1.0, 0.0)

        pid.update(10, 5, 1.0)

        self.assertAlmostEqual(pid.integral, 5.0)

    def test_recovery_after_saturation(self):
        pid = PIDController(2.0, 1.0, 0.0)

        for _ in range(100):
            pid.update(100, 0, 0.1)

        output = pid.update(100, 100, 0.1)

        self.assertAlmostEqual(output, 0.0)


if __name__ == "__main__":
    unittest.main()
