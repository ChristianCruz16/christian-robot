class PIDController:
    def __init__(
        self, kp, ki, kd,
        output_min=-100.0,
        output_max=100.0
    ):
        self.kp = kp
        self.ki = ki
        self.kd = kd

        self.output_min = output_min
        self.output_max = output_max

        self.integral = 0.0
        self.previous_error = 0.0

    def update(self, setpoint, measurement, dt):
        if dt <= 0:
            raise ValueError("dt harus lebih besar dari nol")

        error = setpoint - measurement

        proportional = self.kp * error

        derivative = self.kd * (
            error - self.previous_error
        ) / dt

        # Kandidat nilai integral
        candidate_integral = self.integral + error * dt

        raw_output = (
            proportional
            + self.ki * candidate_integral
            + derivative
        )

        # Conditional integration anti-windup
        upper_windup = (
            raw_output > self.output_max
            and self.ki * error > 0
        )

        lower_windup = (
            raw_output < self.output_min
            and self.ki * error < 0
        )

        if not (upper_windup or lower_windup):
            self.integral = candidate_integral

        output = (
            proportional
            + self.ki * self.integral
            + derivative
        )

        # Saturasi output
        output = max(
            self.output_min,
            min(self.output_max, output)
        )

        self.previous_error = error

        return output
