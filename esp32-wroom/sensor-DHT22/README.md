# ESP32 + Sensor DHT22 (MicroPython)

Membaca suhu dan kelembapan dengan sensor DHT22 dan ESP32 DOIT DevKit V1. Data ditampilkan di terminal VS Code, dan LED bawaan berkedip jika sensor terbaca.

![Diagram wiring ESP32 dan sensor DHT](wiring.png)

## Komponen

- 1x ESP32 DOIT DevKit V1
- 1x modul sensor DHT22 3 kaki
- Kabel jumper dan breadboard
- Kabel USB data

## Koneksi

Cabut USB saat memasang kabel. **Ikuti label pada modul**, karena urutan kaki bisa berbeda antar pembuat.

| Label modul        | Fungsi | ESP32      | Warna kabel |
| ------------------ | ------ | ---------- | ----------- |
| `+` atau `VCC`     | Daya   | 3V3        | Merah       |
| `S`, `OUT`, `DATA` | Data   | GPIO4 (D4) | Hijau       |
| `-` atau `GND`     | Ground | GND        | Hitam       |

Modul 3 kaki umumnya sudah memiliki resistor pull-up, jadi tidak perlu resistor tambahan.

## Library

Tidak perlu memasang apa pun. Modul `dht` sudah bawaan MicroPython.

## Kode (`main.py`)

```python
import dht
from machine import Pin
from time import sleep_ms, ticks_ms, ticks_diff

sensor = dht.DHT22(Pin(4))
led = Pin(2, Pin.OUT)

sensor_ok = False
baca_terakhir = ticks_ms()
kedip_terakhir = ticks_ms()

while True:
    sekarang = ticks_ms()

    # Baca sensor tiap 2 detik
    if ticks_diff(sekarang, baca_terakhir) >= 2000:
        baca_terakhir = sekarang
        try:
            sensor.measure()
            sensor_ok = True
            print("Suhu:", sensor.temperature(), "C | Kelembapan:", sensor.humidity(), "%")
        except OSError:
            sensor_ok = False
            led.off()
            print("Gagal membaca sensor DHT22")

    # Kedipkan LED tiap 250 ms jika sensor berfungsi
    if sensor_ok and ticks_diff(sekarang, kedip_terakhir) >= 250:
        kedip_terakhir = sekarang
        led.value(not led.value())

    sleep_ms(10)
```

## Cara menjalankan

Board harus sudah berisi MicroPython. Jalankan dari folder project ini.

1. Aktifkan tool:

```bash
source ~/microcontroller/lib/esp/bin/activate
```

2. Colokkan board, cek port, lalu simpan ke variabel `PORT`:

```bash
mpremote devs
PORT=/dev/cu.usbserial-10
```

3. Upload:

```bash
mpremote connect $PORT fs cp main.py : + reset
```

4. Lihat data:

```bash
mpremote connect $PORT repl
```

Tekan `Ctrl+D` jika data belum muncul. Keluar dengan `Ctrl+]`.

Contoh output:

```
Suhu: 33.4 C | Kelembapan: 60.2 %
```

## Menghentikan dan menghapus

Di REPL, tekan `Ctrl+C` untuk menghentikan program. Untuk menghapus program dari board:

```bash
mpremote connect $PORT fs rm :main.py + reset
```

## Pemecahan masalah

| Masalah                      | Solusi                                                              |
| ---------------------------- | ------------------------------------------------------------------- |
| `Gagal membaca sensor DHT22` | Cek label modul, VCC, GND, dan DATA di GPIO4                        |
| Angka tidak masuk akal       | Tipe sensor salah; DHT22 pakai `dht.DHT22`, DHT11 pakai `dht.DHT11` |
| `SyntaxError`                | Pastikan `main.py` berisi kode Python, bukan kode Arduino (C++)     |
| Port busy                    | Tutup REPL lain, Pymakr, Thonny, atau Serial Monitor                |
| Port tidak muncul            | Ganti kabel atau port USB                                           |
