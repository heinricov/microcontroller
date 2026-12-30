import dht
from machine import Pin
from time import sleep_ms, ticks_ms, ticks_diff

sensor = dht.DHT11(Pin(4))   # ganti DHT11 jika sensornya DHT11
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
            print("Gagal membaca sensor")

    # Kedipkan LED tiap 250 ms jika sensor berfungsi
    if sensor_ok and ticks_diff(sekarang, kedip_terakhir) >= 250:
        kedip_terakhir = sekarang
        led.value(not led.value())

    sleep_ms(10)