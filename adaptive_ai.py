
from sklearn.ensemble import IsolationForest
import numpy as np

class AdaptiveAI:

    def __init__(self):
        self.model = IsolationForest(
            contamination=0.05,
            random_state=42
        )
        self.history = []
        self.trained = False

    def learn(self, cpu, ram):
        self.history.append([cpu, ram])

        # Keep recent 500 readings
        self.history = self.history[-500:]

        # Train after collecting 30 readings
        if len(self.history) >= 30:
            self.model.fit(np.array(self.history))
            self.trained = True

    def detect(self, cpu, ram):
        if not self.trained:
            return {
                "status": "Learning",
                "message": "AI is learning normal system behaviour"
            }

        prediction = self.model.predict([[cpu, ram]])

        if prediction[0] == -1:
            return {
                "status": "Anomaly",
                "message": "Unusual CPU or RAM usage detected"
            }

        return {
            "status": "Normal",
            "message": "System behaviour is normal"
        }


adaptive_ai = AdaptiveAI()
