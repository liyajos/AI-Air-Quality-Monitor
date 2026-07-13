# calibrate.py � run ONCE in clean air before monitor.py
from air_helpers import AirSensors
from baseline_model import BaselineModel
from time import sleep

sensors = AirSensors()
print("Warming up MQ-135 (30s)...")
sleep(30)

print("Collecting 60 baseline samples over 2 minutes.")
print("Don't breathe on the sensor during this time!")
readings = []
for i in range(60):
    v = sensors.read_gas()
    readings.append(v)
    print(f"  {i+1}/60: {v}")
    sleep(2)

model = BaselineModel()
model.calibrate(readings)
model.save("baseline.json")
print(f"Done! Baseline saved. mean={model.mean:.0f}  std={model.std:.1f}")