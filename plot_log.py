# plot_log.py � visualize the last 1 hour of data
import matplotlib.pyplot as plt
import csv
from datetime import datetime, timedelta

cutoff = datetime.now() - timedelta(hours=1)
ts, gas, temp, hum = [], [], [], []

with open("/home/liyapi/air_log.csv") as f:
    next(f)  # skip header
    for row in csv.reader(f):
        t = datetime.strptime(row[0], "%Y-%m-%d %H:%M:%S")
        if t > cutoff:
            ts.append(t)
            gas.append(int(row[1]))
            try:
                temp.append(float(row[2]))
                hum.append(float(row[3]))
            except:
                temp.append(None)
                hum.append(None)

fig, axes = plt.subplots(3, 1, figsize=(10, 8), sharex=True)
axes[0].plot(ts, gas);  axes[0].set_ylabel("Gas (raw)")
axes[1].plot(ts, temp); axes[1].set_ylabel("Temp (\u00b0C)")
axes[2].plot(ts, hum);  axes[2].set_ylabel("Humidity (%)")
plt.tight_layout()
plt.savefig("air_plot.png")
plt.show()
print("Graph saved as air_plot.png")