# Robot Kinematics (`diffdrive`)

[![CI](https://github.com/linuxubuntu957-a11y/robot-kinematics-team/actions/workflows/ci.yml/badge.svg)](https://github.com/linuxubuntu957-a11y/robot-kinematics-team/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.10%20%7C%203.12-blue)
![Ruff](https://img.shields.io/badge/linter-ruff-D7FF64)
![Release](https://img.shields.io/badge/release-v1.1.0-purple)

Pustaka Python **`diffdrive`** untuk perhitungan kinematika dan odometri robot *differential drive*, dikembangkan secara kolaboratif oleh 3 anggota tim dengan alur kerja **GitHub Pull Request, Code Review, Rulesets, dan CI/CD (GitHub Actions)**.

---

## Fitur & Fungsi Utama (`diffdrive/kinematics.py`)

| Fungsi | Deskripsi | Kontributor |
| :--- | :--- | :--- |
| `forward(v_left, v_right, wheel_base)` | Mengubah kecepatan roda kiri/kanan (m/s) menjadi kecepatan linier $v$ (m/s) dan sudut $\omega$ (rad/s) | `linuxubuntu957-a11y` |
| `integrate_pose(x, y, theta, v, w, dt)` | Memperbarui pose robot $(x, y, \theta)$ menggunakan integrasi Euler | `linuxubuntu957-a11y` |
| `inverse(v, w, wheel_base)` | Mengubah perintah kecepatan $(v, \omega)$ menjadi kecepatan roda kiri dan kanan | `trxxyxxrt-arch` (PR #4) |
| `saturate(v_left, v_right, v_max)` | Menskalakan kecepatan roda secara proporsional agar tidak melebihi $v_{\max}$ tanpa mengubah arah belok | `hafismaulana19` (PR #5) |
| `odometry_from_ticks(ticks_l, ticks_r, ticks_per_rev, wheel_radius, wheel_base)` | Menghitung perpindahan jarak $(\Delta s)$ dan perubahan orientasi $(\Delta\theta)$ dari *tick encoder* | `trxxyxxrt-arch` (PR #7) |

---

## Hasil Pengujian & Cakupan Kode

Seluruh unit test diverifikasi otomatis oleh GitHub Actions pada **Python 3.10** dan **Python 3.12** menggunakan `ruff` dan `pytest --cov`:

- **Linting (`ruff check .`)**: `All checks passed!`
- **Unit Test (`pytest -v`)**: **9 / 9 PASSED** (termasuk validasi `wheel_base > 0` dan `ticks_per_rev > 0`)
- **Code Coverage (`pytest --cov=diffdrive`)**: **97%** (laporan `coverage.xml` & `htmlcov/` diunggah sebagai *workflow artifact* `coverage-report`)

![Hasil Pengujian Kinematika dan Cakupan Kode](docs/images/kinematics_test_results.png)

---

## Alur Proses Pengerjaan & Kolaborasi Tim (3 Akun)

Repositori ini dilindungi oleh branch ruleset **`lindungi-main`** (`Required approvals: 1`, wajib lulus check `test (3.10)` & `test (3.12)`, larangan *force push*).

![Alur Kolaborasi Tim 3 Akun dan CI/CD](docs/images/workflow_collaboration.png)

### Ringkasan Riwayat Kolaborasi, Issue, PR, & Rilis

| Tahap | Peran & Akun | Branch / PR | Catatan Proses | Status |
| :--- | :--- | :--- | :--- | :--- |
| Setup & CI | **Anggota A** (`linuxubuntu957-a11y`) | `main` (`b12d9a1`) | Inisialisasi proyek, CI matrix 3.10/3.12, ruleset, Issue `#1` | Closed (`#1`) |
| Inverse Kinematics | **Anggota B** (`trxxyxxrt-arch`) | `feature/2-inverse` → **PR #4** | Implementasi `inverse()` + test; di-*review* & *approve* Anggota A | Merged (`648ed06`), Issue `#2` Closed |
| Saturasi Roda | **Anggota C** (`hafismaulana19`) | `feature/3-saturasi` → **PR #5** | Demo CI gagal (`F401 unused import os`), diperbaiki, & selesaikan konflik `origin/main` | Merged (`75505ec`), Issue `#3` Closed |
| Rilis Pertama | **Anggota A** (`linuxubuntu957-a11y`) | Tag `v1.0.0` | Rilis resmi fitur `forward`, `inverse`, `saturate`, `integrate_pose` | Published (`v1.0.0`) |
| Odometri & Coverage | **Anggota B** (`trxxyxxrt-arch`) | `feature/6-odometry` → **PR #7** | Implementasi `odometry_from_ticks()`, 2 unit test, & job `coverage` artifact | Merged (`5116d01`), Issue `#6` Closed |
| Rilis Kedua | **Anggota A** (`linuxubuntu957-a11y`) | Tag `v1.1.0` | Rilis fitur odometri *tick encoder* & CI *coverage* | Published (`v1.1.0`) |
| Dokumentasi Visual | **Anggota B** (`trxxyxxrt-arch`) | `docs/readme-visuals` → **PR #8** | Tambah `README.md`, grafik pengujian, & diagram kolaborasi | Merged (`f8eedef`) |
| Perapian & Validasi | **Anggota B** (`trxxyxxrt-arch`) | `chore/cleanup-and-validation` → **PR #9** | Rapikan `.gitignore`, samakan `pyproject.toml` (`1.1.0`), validasi `wheel_base > 0` & `ticks_per_rev > 0` | Merged (`9266ab0`), 9 passed (97%) |
| Papan Kanban | **Anggota A** (`linuxubuntu957-a11y`) | [Projects #1](https://github.com/users/linuxubuntu957-a11y/projects/1) | `Robot Kinematics Board` memuat Issue `#1`, `#2`, `#3`, `#6` | Done |

---

## Struktur Proyek & Cara Menjalankan Secara Lokal

```text
robot-kinematics-team/
├── .github/workflows/ci.yml    # Workflow CI: ruff, pytest (3.10 & 3.12), & coverage artifact
├── diffdrive/
│   ├── __init__.py
│   └── kinematics.py           # Implementasi forward, integrate_pose, inverse, saturate, odometry_from_ticks
├── docs/images/                # Dokumentasi visual hasil pengujian & alur kolaborasi
├── tests/
│   └── test_kinematics.py      # 9 unit test kinematika, odometri, & validasi input
├── .gitignore
├── pyproject.toml              # Konfigurasi pytest & ruff (line-length = 100)
├── requirements-dev.txt        # pytest, pytest-cov, ruff
└── README.md
```

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
ruff check .
pytest -v --cov=diffdrive --cov-report=term-missing
```
