#!/bin/bash
# Wait for Pi to fully boot
sleep 15

# Go to project folder
cd /home/liyapi/air_monitor

# Auto recalibrate first, then start dashboard
python3 /home/liyapi/air_monitor/auto_start.py