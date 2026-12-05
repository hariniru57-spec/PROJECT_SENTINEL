class RootCauseAnalyzer:

    def analyze(self, metrics, logs):

        causes = []

        cpu = metrics.get("cpu_usage_percent", metrics.get("cpu_usage", 0))
        memory = metrics.get("memory_usage_percent", metrics.get("memory_usage", 0))
        disk = metrics.get("disk_usage_percent", metrics.get("disk_usage", 0))
        response_time = metrics.get("response_time_ms", metrics.get("response_time", 0))



        log_text = " ".join(logs).lower()

        if cpu > 85:
            causes.append({
                "cause": "High CPU usage",
                "evidence": f"CPU usage is {cpu}%",
                "severity": "HIGH"
            })

        if memory > 85:
            causes.append({
                "cause": "High memory usage",
                "evidence": f"Memory usage is {memory}%",
                "severity": "HIGH"
            })

        if disk > 90:
            causes.append({
                "cause": "Disk space overload",
                "evidence": f"Disk usage is {disk}%",
                "severity": "HIGH"
            })

        if response_time > 1000:
            causes.append({
                "cause": "High application latency",
                "evidence": f"Response time is {response_time} ms",
                "severity": "MEDIUM"
            })

        if "database" in log_text and (
            "error" in log_text or "failed" in log_text
        ):
            causes.append({
                "cause": "Database connection failure",
                "evidence": "Database error found in logs",
                "severity": "CRITICAL"
            })

        if not causes:
            causes.append({
                "cause": "No major issue identified",
                "evidence": "Metrics and logs show no configured warning conditions",
                "severity": "LOW"
            })

        return causes


if __name__ == "__main__":

    analyzer = RootCauseAnalyzer()

    sample_metrics = {
        "cpu_usage": 95,
        "memory_usage": 60,
        "disk_usage": 45,
        "response_time": 1500
    }

    sample_logs = [
        "ERROR: Database connection failed"
    ]

    results = analyzer.analyze(sample_metrics, sample_logs)

    for result in results:
        print(result)