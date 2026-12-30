# Microcontroller

Catatan dan project ESP32 DOIT DevKit V1 dengan **MicroPython** di macOS, memakai VS Code, terminal, dan `mpremote`.

## Panduan

| Panduan                                       | Kapan dipakai                                         |
| --------------------------------------------- | ----------------------------------------------------- |
| [Setup Awal](docs/01-SETUP-AWAL.md)           | Komputer baru atau board baru                         |
| [Project Baru](docs/02-PROJECT-BARU.md)       | Membuat project, upload, dan hapus kode               |
| [Project Modular](docs/03-PROJECT-MODULAR.md) | Kode dipisah ke `components` dan `lib` (contoh DHT22) |

## Project

| Folder                                 | Isi                         |
| -------------------------------------- | --------------------------- |
| [esp32-wroom/blink](esp32-wroom/blink) | LED bawaan (GPIO2) berkedip |

## Mulai cepat

Untuk board yang sudah berisi MicroPython dan komputer yang sudah disiapkan:

```bash
cd ~/microcontroller/esp32-wroom/blink
source ~/microcontroller/lib/esp/bin/activate
mpremote devs
mpremote fs cp main.py : + reset
```

Jika ada lebih dari satu perangkat serial, tentukan port-nya:

```bash
mpremote connect /dev/cu.usbserial-10 fs cp main.py : + reset
```

## Catatan

Folder `lib/esp/` berisi environment Python dan firmware. Folder ini hanya ada di komputer lokal dan tidak disimpan di Git. Buat ulang lewat [Setup Awal](docs/01-SETUP-AWAL.md).
