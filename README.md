# Blink ESP32 DOIT DevKit V1 (MicroPython, macOS)

Membuat LED bawaan (GPIO2) berkedip, hanya dengan VS Code dan terminal.

> Ganti `/dev/cu.usbserial-110` jika nomor port Anda berbeda.

## 1. Persiapan (cukup sekali)

Siapkan kabel USB data, VS Code, dan Python 3.

```bash
mkdir -p ~/microcontroller/lib
python3 -m venv ~/microcontroller/lib/esp
source ~/microcontroller/lib/esp/bin/activate
pip install esptool mpremote
```

Atau

```bash
source ~/microcontroller/lib/esp/bin/activate
python -m pip install --force-reinstall esptool mpremote
```

Lalu Cek :

```bash
which mpremote
mpremote devs
```

> Jika folder `esp` dipindahkan lagi, pasang ulang tool di lokasi barunya (sesuaikan path). Jangan pakai opsi `--clear`, karena file firmware di dalam folder ikut terhapus.

### Pasang MicroPython (hanya untuk board baru)

Lewati jika REPL sudah menampilkan `>>>`.
Unduh firmware `ESP32_GENERIC` (`.bin`) dari https://micropython.org/download/ESP32_GENERIC/ ke folder `~/microcontroller/lib/esp`.

**Peringatan:** `erase_flash` menghapus seluruh isi board dan sesuaikan port nya.

```bash
python -m esptool --chip esp32 --port /dev/cu.usbserial-110 erase_flash
python -m esptool --chip esp32 --port /dev/cu.usbserial-110 --baud 460800 write_flash -z 0x1000 ~/microcontroller/lib/esp/ESP32_GENERIC-20260824-v1.29.0.bin
```

Jika tertahan di `Connecting....`, tahan tombol **BOOT**.

## 2. Membuat project

```bash
mkdir -p ~/microcontroller/esp32-wroom/blink
cd ~/microcontroller/esp32-wroom/blink
code .
```

Buka terminal VS Code (``Ctrl+` ``), lalu aktifkan environment (ulangi di setiap terminal baru):

```bash
source ~/microcontroller/lib/esp/bin/activate
```

## 3. Cek board

```bash
mpremote devs
```

Pastikan ada port `usbserial`.

## 4. Kode program

Buat file `main.py`:

```bash
code main.py
```

```python
from machine import Pin
from time import sleep

led = Pin(2, Pin.OUT)

while True:
    led.value(not led.value())
    sleep(0.5)
```

## 5. Tes dan upload

Tes tanpa menyimpan ke board (berhenti dengan `Ctrl+C`):

**Peringatan:** sesuaikan port nya.

```bash
mpremote connect /dev/cu.usbserial-110 run main.py
```

Upload permanen lalu restart:

```bash
mpremote connect /dev/cu.usbserial-110 fs cp main.py :main.py + reset
```

### Jika kode dipisah ke beberapa file

```
blink/
├── main.py
└── components/
    ├── blink.py
    └── dht_sensor.py
```

Upload folder `components` dan `main.py` sekaligus:

```bash
mpremote connect /dev/cu.usbserial-110 fs cp -r components : + fs cp main.py : + reset
```

Panggil di `main.py` dengan `from components import blink, dht_sensor`. Jangan taruh `while True` di dalam file komponen.

## 6. REPL (melihat output dan error)

```bash
mpremote connect /dev/cu.usbserial-110 repl
```

| Tombol   | Fungsi               |
| -------- | -------------------- |
| `Ctrl+C` | Menghentikan program |
| `Ctrl+D` | Soft reset           |
| `Ctrl+]` | Keluar dari REPL     |

## 7. Reset dan hapus kode

Restart board (kode **tidak** terhapus):

```bash
mpremote connect /dev/cu.usbserial-110 reset
```

Lihat file di board:

```bash
mpremote connect /dev/cu.usbserial-110 fs ls
```

Hapus program utama, lalu restart:

```bash
mpremote connect /dev/cu.usbserial-110 fs rm :main.py + reset
```

Hapus **semua file** di board (tidak bisa dikembalikan, MicroPython tetap terpasang):

```bash
mpremote connect /dev/cu.usbserial-110 fs rm -r :
```

## Jika bermasalah

- **Port busy:** tutup REPL, `screen`, Thonny, Arduino Serial Monitor, atau putuskan Pymakr.
- **Port tidak muncul:** ganti kabel USB, lalu cabut-pasang board.
- **`command not found: mpremote`:** jalankan `source ~/microcontroller/lib/esp/bin/activate`.
