import numpy as np
from sklearn.ensemble import IsolationForest


class AnomalyDetector:

    def __init__(self):
        self.model = IsolationForest(
            contamination=0.15,
            random_state=42
        )

    def detect_anomalies(self, metrics):

        data = np.array(metrics).reshape(-1, 1)

        predictions = self.model.fit_predict(data)

        results = []

        for value, prediction in zip(metrics, predictions):
            results.append({
                "value": float(value),
                "anomaly": bool(prediction == -1)
            })

        return results


if __name__ == "__main__":

    cpu_usage = [20, 25, 22, 30, 28, 27, 95, 24, 26, 98]

    detector = AnomalyDetector()

    output = detector.detect_anomalies(cpu_usage)

    for item in output:
        print(item)
        