# ESP32 Pemindai Daftar Wi-Fi (MicroPython)

Memindai dan menampilkan daftar jaringan Wi-Fi 2.4 GHz di sekitar secara berkala (setiap 5 detik) menggunakan ESP32 DOIT DevKit V1. Data jaringan (nama SSID, kekuatan sinyal dBm, dan channel) ditampilkan dalam bentuk tabel di terminal VS Code, dan LED bawaan menyala saat proses pemindaian berlangsung.

## Komponen

- 1x ESP32 DOIT DevKit V1
- 1x Kabel USB data
- Sumber jaringan Wi-Fi 2.4 GHz di sekitar (router atau hotspot HP)

## Koneksi

Tidak ada kabel atau sensor eksternal yang perlu dipasang. Cukup hubungkan ESP32 langsung ke komputer menggunakan kabel USB data.

| Komponen Internal | Fungsi               | Keterangan                      |
| ----------------- | -------------------- | ------------------------------- |
| Chip Wi-Fi        | Pemindai jaringan    | Bawaan di dalam modul ESP-WROOM |
| LED Bawaan        | Indikator pemindaian | Terhubung ke GPIO2 (D2)         |

## Library

Tidak perlu memasang apa pun. Modul `network` sudah bawaan MicroPython.

## Kode (`main.py`)

```python
import network
from machine import Pin
from time import sleep_ms, ticks_ms, ticks_diff

led = Pin(2, Pin.OUT)
wlan = network.WLAN(network.STA_IF)

# Reset status Wi-Fi agar bersih dari error sebelumnya
wlan.active(False)
sleep_ms(500)
wlan.active(True)
sleep_ms(500)

scan_terakhir = 0

while True:
    sekarang = ticks_ms()

    # Lakukan pemindaian setiap 5 detik (5000 ms)
    if scan_terakhir == 0 or ticks_diff(sekarang, scan_terakhir) >= 5000:
        scan_terakhir = sekarang
        led.on()  # LED menyala saat proses scan

        print("\nMemindai jaringan Wi-Fi 2.4 GHz di sekitar...")
        networks = wlan.scan()

        if len(networks) == 0:
            print("Tidak ada Wi-Fi terdeteksi.")
        else:
            # Urutkan dari sinyal terkuat ke terlemah
            networks.sort(key=lambda x: x[3], reverse=True)
            print(f"Ditemukan {len(networks)} jaringan:")
            print(f"{'No':<3} | {'Nama Wi-Fi (SSID)':<25} | {'Sinyal':<9} | {'Channel'}")
            print("-" * 55)

            for i, net in enumerate(networks, 1):
                ssid = net[0].decode('utf-8') or "<Hidden Wi-Fi>"
                channel = net[2]
                rssi = net[3]
                print(f"{i:<3} | {ssid:<25} | {rssi:>4} dBm  | {channel}")

        led.off()  # LED mati setelah selesai scan

    sleep_ms(50)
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
mpremote connect \$PORT fs cp main.py : + reset
```

4. Lihat data:

```bash
mpremote connect \$PORT repl
```

5. Melihat output dan error

```bash
mpremote connect $PORT fs rm :main.py + reset
```

```bash
mpremote connect $PORT fs ls
```

Tekan `Ctrl+D` jika data belum muncul. Keluar dengan `Ctrl+]`.

Contoh output:
