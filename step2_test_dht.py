# step2_test_dht.py � verify DHT22
import adafruit_dht, board
from time import sleep

dht = adafruit_dht.DHT22(board.D23)

while True:
    try:
        t = dht.temperature
        h = dht.humidity
        print(f"Temp: {t:.1f} \u00b0C    Humidity: {h:.1f}%")
    except RuntimeError as e:
        print(f"  retry: {e}")  # Normal! DHT22 sometimes fails
    sleep(2)