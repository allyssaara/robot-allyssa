# robot-allyssa

Repositori praktikum Version Control dan CI/CD untuk Robotika.
Berisi program kendali PID sederhana (Python) dengan fitur anti-windup,
unit test, dan pipeline CI GitHub Actions.

## Struktur

- hardware/ : skematik dan dokumen perangkat keras
- firmware/ : low level control (mikrokontroler)
- ros2_ws/src/ : mid dan high level (robot_control, robot_navigation, dll.)
- docker/ : lingkungan build
- docs/ : dokumentasi
- .github/workflows/ : definisi pipeline CI

## Menjalankan unit test

    pip install pytest
    cd ros2_ws/src/robot_control
    python3 -m pytest -q

## Versi

Riwayat rilis ada di halaman Releases. Versi mengikuti Semantic Versioning.
