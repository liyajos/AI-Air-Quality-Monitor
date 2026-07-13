# step1_test_ads.py � verify ADS1115 + MQ-135
import board, busio
from adafruit_ads1x15.ads1115 import ADS1115
from adafruit_ads1x15.analog_in import AnalogIn
from time import sleep

i2c = busio.I2C(board.SCL, board.SDA)
ads = ADS1115(i2c)
chan = AnalogIn(ads, 0)

print("Reading ADS1115 channel A0... (wait 30s for MQ-135 warmup)")
while True:
    print(f"raw: {chan.value:6d}    volts: {chan.voltage:.3f} V")
    sleep(1)