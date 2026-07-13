# baseline_model.py � anomaly detection logic
import json, statistics

class BaselineModel:
    def __init__(self, threshold=10.0):
        self.mean = None
        self.std = None
        self.threshold = threshold

    def calibrate(self, readings):
        if len(readings) < 10:
            raise ValueError("Need at least 10 calibration samples")
        self.mean = statistics.mean(readings)
        self.std  = max(statistics.stdev(readings), 1.0)

    def evaluate(self, value):
        if self.mean is None:
            return ("uncalibrated", 0.0)
        z = (value - self.mean) / self.std
        if z < 1.0:
            return ("normal", z)
        if z < self.threshold:
            return ("elevated", z)
        return ("alarm", z)

    def save(self, path):
        with open(path, "w") as f:
            json.dump({"mean": self.mean, "std": self.std,
                       "threshold": self.threshold}, f)

    @classmethod
    def load(cls, path):
        with open(path) as f:
            d = json.load(f)
        m = cls(threshold=d["threshold"])
        m.mean, m.std = d["mean"], d["std"]
        return m