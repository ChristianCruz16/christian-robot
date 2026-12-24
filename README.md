# Robot Christian

Proyek praktikum Version Control System dan CI/CD untuk Robotika.

## Deskripsi
Proyek ini mengimplementasikan PID Controller sederhana
menggunakan Python untuk kendali kecepatan motor robot.

## Struktur Monorepo
- hardware: dokumentasi perangkat keras.
- firmware: program low level control.
- ros2_ws: workspace ROS 2.
- docker: lingkungan pengembangan.
- docs: dokumentasi proyek.
- tests: pengujian program.
- .github/workflows: konfigurasi CI/CD.

## Pengembang
Christian Sitompul

## Teknologi
- Python
- Git
- GitHub
- GitHub Actions

## PID Controller

PID Controller memiliki tiga komponen:
- Proportional: merespons error saat ini.
- Integral: mengakumulasi error terhadap waktu.
- Derivative: merespons perubahan error.

Output PID dibatasi antara -100 dan 100 untuk simulasi.

## Contoh Penggunaan

```python
from firmware.pid import PIDController

pid = PIDController(kp=1.2, ki=0.4, kd=0.1)
output = pid.update(100, 80, 0.1)
print(output)
```

## Menjalankan Unit Test

```bash
python3 -m unittest discover -s tests -v
```
