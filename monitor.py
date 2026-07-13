# monitor.py � main air quality monitor
from air_helpers import AirSensors
from baseline_model import BaselineModel
from gpiozero import RGBLED, Button
from time import sleep, time
from datetime import datetime
import csv, os

led    = RGBLED(red=17, green=27, blue=22)
button = Button(21, bounce_time=0.05)
sensors = AirSensors()
model   = BaselineModel.load("baseline.json")

LOG = "/home/liyapi/air_log.csv"
new = not os.path.exists(LOG)
with open(LOG, "a", newline="") as f:
    w = csv.writer(f)
    if new:
        w.writerow(["timestamp","gas","temp_c","humidity","status","z_score"])

print("Air Quality Monitor running. Press button for recalibrate reminder.")
print("Warming up MQ-135 (30s)...")
sleep(30)

last_recal_press = 0
while True:
    if button.is_pressed and time() - last_recal_press > 5:
        last_recal_press = time()
        print("  (Re-run calibrate.py to refresh the baseline.)")

    gas      = sensors.read_gas()
    t, h     = sensors.read_climate()
    status, z = model.evaluate(gas)

    if   status == "normal":   led.color = (0, 1, 0)   # Green
    elif status == "elevated": led.color = (1, 1, 0)   # Yellow
    elif status == "alarm":    led.color = (1, 0, 0)   # Red
    else:                      led.color = (0, 0, 1)   # Blue

    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    t_str = f"{t:.1f}" if t else "N/A"
    h_str = f"{h:.1f}" if h else "N/A"
    print(f"[{ts}]  gas={gas}  T={t_str} \u00b0C  H={h_str}%  status={status}  z={z:+.2f}")

    with open(LOG, "a", newline="") as f:
        csv.writer(f).writerow([ts, gas, t_str, h_str, status, f"{z:.2f}"])

    sleep(5)