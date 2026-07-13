# air_helpers.py � reads real sensors
import board, busio
import adafruit_dht
from adafruit_ads1x15.ads1115 import ADS1115
from adafruit_ads1x15.analog_in import AnalogIn

class AirSensors:
    def __init__(self):
        i2c = busio.I2C(board.SCL, board.SDA)
        self._ads = ADS1115(i2c)
        self._gas = AnalogIn(self._ads, 0)
        self._dht = adafruit_dht.DHT22(board.D23)

    def read_gas(self):
        """Return raw 16-bit value from MQ-135 via ADS1115. Higher = more gas."""
        return self._gas.value

    def read_climate(self):
        """Return (temp_c, humidity_pct) or (None, None) on failure."""
        try:
            return self._dht.temperature, self._dht.humidity
        except RuntimeError:
            return None, None