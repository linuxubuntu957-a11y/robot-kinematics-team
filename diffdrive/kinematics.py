"""Kinematika robot differential drive."""

import math


def _validate_positive(name: str, value: float) -> None:
    """Pastikan parameter fisik bernilai positif (> 0)."""
    if value <= 0:
        raise ValueError(f"{name} harus lebih dari 0")


def forward(v_left: float, v_right: float, wheel_base: float) -> tuple[float, float]:
    """Kecepatan roda kiri/kanan (m/s) -> kecepatan linier v (m/s) dan sudut w (rad/s)."""
    _validate_positive("wheel_base", wheel_base)
    v = (v_right + v_left) / 2.0
    w = (v_right - v_left) / wheel_base
    return v, w


def integrate_pose(x: float, y: float, theta: float, v: float, w: float, dt: float):
    """Perbarui pose (x, y, theta) dengan integrasi Euler selama dt detik."""
    x += v * math.cos(theta) * dt
    y += v * math.sin(theta) * dt
    theta = math.atan2(math.sin(theta + w * dt), math.cos(theta + w * dt))
    return x, y, theta


def saturate(v_left: float, v_right: float, v_max: float) -> tuple[float, float]:
    """Skalakan kedua roda secara proporsional agar tidak melebihi v_max.

    Rasio kiri/kanan dipertahankan sehingga arah belok robot tidak berubah.
    """
    peak = max(abs(v_left), abs(v_right))
    if peak <= v_max:
        return v_left, v_right
    k = v_max / peak
    return v_left * k, v_right * k


def inverse(v: float, w: float, wheel_base: float) -> tuple[float, float]:
    """Kecepatan v (m/s) dan w (rad/s) -> kecepatan roda kiri dan kanan (m/s)."""
    _validate_positive("wheel_base", wheel_base)
    v_left = v - w * wheel_base / 2.0
    v_right = v + w * wheel_base / 2.0
    return v_left, v_right


def odometry_from_ticks(
    ticks_l: int,
    ticks_r: int,
    ticks_per_rev: int,
    wheel_radius: float,
    wheel_base: float,
) -> tuple[float, float]:
    """Hitung perpindahan jarak (ds) dan perubahan sudut (dtheta) dari tick encoder."""
    _validate_positive("ticks_per_rev", ticks_per_rev)
    _validate_positive("wheel_base", wheel_base)
    dist_per_tick = (2.0 * math.pi * wheel_radius) / ticks_per_rev
    d_left = ticks_l * dist_per_tick
    d_right = ticks_r * dist_per_tick
    ds = (d_right + d_left) / 2.0
    dtheta = (d_right - d_left) / wheel_base
    return ds, dtheta
