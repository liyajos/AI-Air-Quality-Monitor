# auto_start.py
import time
import subprocess

print("=" * 50)
print("  AI AIR QUALITY MONITOR - AUTO START")
print("=" * 50)

# Step 1: Warm up
print("\n[1/3] Warming up MQ-135 sensor (2 minutes)...")
for i in range(12):
    print(f"      {(12-i)*10} seconds remaining...")
    time.sleep(10)
print("      Warmup complete!")

# Step 2: Calibrate using existing calibrate.py
print("\n[2/3] Running calibration...")
subprocess.run(["python3", "/home/liyapi/air_monitor/calibrate.py"])

# Step 3: Launch dashboard
print("\n[3/3] Starting dashboard...")
subprocess.run(["python3", "/home/liyapi/air_monitor/dashboard.py"])