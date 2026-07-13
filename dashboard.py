from flask import Flask, jsonify, send_file
from air_helpers import AirSensors
from baseline_model import BaselineModel
from gpiozero import RGBLED
from datetime import datetime
import threading
import time
import csv

# Flask application
app = Flask(__name__)

# Initialize sensors, AI model, and RGB LED
sensors = AirSensors()
model = BaselineModel.load("/home/liyapi/air_monitor/baseline.json")
led = RGBLED(red=17, green=27, blue=22)

# Store latest values for dashboard
latest = {}
start_time = time.time()


# Background monitoring loop
def loop():
    while True:
        # Read real sensor values
        gas = sensors.read_gas()
        temp, humidity = sensors.read_climate()

        # Calculate air quality status
        status, z = model.evaluate(gas)

        # Control physical RGB LED
        if status == "normal":
            led.color = (0, 1, 0)       # Green

        elif status == "elevated":
            led.color = (1, 1, 0)       # Yellow

        elif status == "alarm":
            led.color = (1, 0, 0)       # Red

        else:
            led.color = (0, 0, 1)       # Blue (uncalibrated)

        # Update data for dashboard
        latest.update({
            "gas": gas,
            "temp": temp if temp is not None else 0,
            "humidity": humidity if humidity is not None else 0,
            "status": status,
            "z": round(z, 2),
            "uptime": int(time.time() - start_time)
        })

        # Save readings to CSV
        with open("/home/liyapi/air_log.csv", "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                gas,
                temp,
                humidity,
                status,
                f"{z:.2f}"
            ])

        # Update every 2 seconds
        time.sleep(2)


# Start monitoring in the background
threading.Thread(target=loop, daemon=True).start()


# Open dashboard webpage
@app.route("/")
def dashboard():
    return send_file("/home/liyapi/air_monitor/dashboard.html")


# Send live sensor data to dashboard
@app.route("/data")
def data():
    return jsonify(latest)


# Run Flask server
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)