import math

import pytest

from diffdrive.kinematics import forward, integrate_pose, inverse, odometry_from_ticks, saturate

L = 0.30  # jarak antar-roda (m)


def test_maju_lurus():
    v, w = forward(0.5, 0.5, L)
    assert v == pytest.approx(0.5)
    assert w == pytest.approx(0.0)


def test_putar_di_tempat():
    v, w = forward(-0.15, 0.15, L)
    assert v == pytest.approx(0.0)
    assert w == pytest.approx(1.0)


def test_integrasi_seperempat_lingkaran():
    x = y = th = 0.0
    for _ in range(1000):  # w = pi/2 rad/s selama 1 s
        x, y, th = integrate_pose(x, y, th, 0.0, math.pi / 2, 0.001)
    assert th == pytest.approx(math.pi / 2, abs=1e-6)


def test_saturasi_menjaga_rasio():
    vl, vr = saturate(0.5, 1.0, 0.8)
    assert vr == pytest.approx(0.8)
    assert vl / vr == pytest.approx(0.5)


def test_inverse_kebalikan_forward():
    vl, vr = inverse(0.4, 0.8, L)
    v, w = forward(vl, vr, L)
    assert (v, w) == (pytest.approx(0.4), pytest.approx(0.8))


def test_odometry_from_ticks_lurus():
    ds, dtheta = odometry_from_ticks(1000, 1000, ticks_per_rev=1000, wheel_radius=0.05, wheel_base=L)
    assert ds == pytest.approx(2.0 * math.pi * 0.05)
    assert dtheta == pytest.approx(0.0)


def test_odometry_from_ticks_putar_di_tempat():
    ds, dtheta = odometry_from_ticks(-500, 500, ticks_per_rev=1000, wheel_radius=0.05, wheel_base=L)
    expected_arc = math.pi * 0.05
    assert ds == pytest.approx(0.0)
    assert dtheta == pytest.approx((2.0 * expected_arc) / L)


def test_validasi_wheel_base_positif():
    with pytest.raises(ValueError, match="wheel_base"):
        forward(0.5, 0.5, 0.0)
    with pytest.raises(ValueError, match="wheel_base"):
        inverse(0.4, 0.8, -0.3)
    with pytest.raises(ValueError, match="wheel_base"):
        odometry_from_ticks(100, 100, 1000, 0.05, 0.0)


def test_validasi_ticks_per_rev_positif():
    with pytest.raises(ValueError, match="ticks_per_rev"):
        odometry_from_ticks(100, 100, 0, 0.05, L)
