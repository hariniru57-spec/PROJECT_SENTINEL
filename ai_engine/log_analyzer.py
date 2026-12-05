from datetime import datetime


class LogAnalyzer:

    def analyze_logs(self, logs):
        results = []

        for log in logs:
            text = log.lower()

            if "error" in text or "failed" in text:
                level = "CRITICAL"
                message = "Service error detected"

            elif "warning" in text:
                level = "WARNING"
                message = "Unusual system activity detected"

            else:
                level = "INFO"
                message = "System operating normally"

            results.append({
                "timestamp": datetime.now().isoformat(),
                "log": log,
                "level": level,
                "analysis": message
            })

        return results


if __name__ == "__main__":

    sample_logs = [
        "INFO: Server started successfully",
        "WARNING: High memory usage",
        "ERROR: Database connection failed",
        "INFO: Application running"
    ]

    analyzer = LogAnalyzer()

    for result in analyzer.analyze_logs(sample_logs):
        print(result)