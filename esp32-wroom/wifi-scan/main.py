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
