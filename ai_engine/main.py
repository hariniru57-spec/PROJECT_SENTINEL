from anomaly import AnomalyDetector
from log_analyzer import LogAnalyzer
from root_cause import RootCauseAnalyzer
from recommendations import RecoveryRecommender


def run_sentinel():

    print("\n===== PROJECT SENTINEL AI ENGINE =====")

    # Sample server metrics
    metrics = {
        "cpu_usage": 95,
        "memory_usage": 90,
        "disk_usage": 45,
        "response_time": 1500
    }

    logs = [
        "ERROR: Database connection failed",
        "WARNING: High memory usage",
        "ERROR: Server response delayed"
    ]

    # 1. Anomaly Detection
    detector = AnomalyDetector()
    cpu_results = detector.detect_anomalies([20, 25, 22, 30, 95, 98])

    print("\n1. ANOMALY DETECTION")
    for result in cpu_results:
        print(result)

    # 2. Log Analysis
    log_analyzer = LogAnalyzer()
    log_results = log_analyzer.analyze_logs(logs)

    print("\n2. LOG ANALYSIS")
    for result in log_results:
        print(result)

    # 3. Root Cause Analysis
    root_analyzer = RootCauseAnalyzer()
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


if __name__ == "__main__":
    run_sentinel()