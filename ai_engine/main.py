import pandas as pd
from pathlib import Path

from anomaly import AnomalyDetector
from log_analyzer import LogAnalyzer
from root_cause import RootCauseAnalyzer
from recommendations import RecoveryRecommender


# Load dataset
csv_path = Path.home() / "Downloads" / "project_sentinel_server_metrics_1000.csv"
df = pd.read_csv(csv_path)

print("\nPROJECT SENTINEL - AI ANALYSIS")
print("=" * 50)

# 1. Anomaly Detection
detector = AnomalyDetector()
anomalies = detector.detect_anomalies(
    df["cpu_usage_percent"].tolist()
)

print("\n1. ANOMALY DETECTION")
print("Anomalies detected:", sum(x["anomaly"] for x in anomalies))

# 2. Log Analysis
log_analyzer = LogAnalyzer()
logs = (
    df["incident_type"].fillna("").astype(str)
    + " "
    + df["service_status"].fillna("").astype(str)
).tolist()

log_results = log_analyzer.analyze_logs(logs)

print("\n2. LOG ANALYSIS")
for result in log_results[:5]:
    print(result)

# 3. Root Cause Analysis
root_analyzer = RootCauseAnalyzer()

metrics = {
    "cpu_usage": df["cpu_usage_percent"].mean(),
    "memory_usage": df["memory_usage_percent"].mean(),
    "disk_usage": df["disk_usage_percent"].mean(),
    "response_time": df["response_time_ms"].mean()
}

causes = root_analyzer.analyze(metrics, logs)

print("\n3. ROOT CAUSE ANALYSIS")
for cause in causes:
    print(cause)

# 4. Recovery Recommendations
recommender = RecoveryRecommender()
recommendations = recommender.recommend(causes)

print("\n4. RECOVERY RECOMMENDATIONS")
for recommendation in recommendations:
    print(recommendation)

print("\nAI ANALYSIS COMPLETED!")