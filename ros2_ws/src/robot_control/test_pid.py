from pid import PID


def test_proportional_only():
    pid = PID(kp=2.0)
    assert pid.update(10, 0, 0.1) == 20.0


def test_output_saturation():
    pid = PID(kp=100.0, out_max=50.0)
    assert pid.update(10, 0, 0.1) == 50.0


def test_zero_error_gives_zero():
    pid = PID(kp=1.0, ki=1.0, kd=1.0)
    assert pid.update(5, 5, 0.1) == 0.0


def test_anti_windup_limits_integral():
    pid = PID(kp=0.0, ki=1.0, out_max=10.0)
    for _ in range(1000):
        pid.update(100, 0, 0.1)
    assert pid.integral <= 10.0
