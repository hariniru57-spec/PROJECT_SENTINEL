class RecoveryRecommender:

    def recommend(self, causes):
        recommendations = []

        for item in causes:
            cause = item.get("cause", "").lower()

            if "cpu" in cause:
                action = "Investigate high CPU processes and consider scaling resources."

            elif "memory" in cause:
                action = "Identify memory-heavy processes and check for memory leaks."

            elif "disk" in cause:
                action = "Clean unnecessary files and increase available disk capacity."

            elif "latency" in cause:
                action = "Check slow API requests and database query performance."

            elif "database" in cause:
                action = "Check database connectivity and verify database service health."

            else:
                action = "Investigate system logs and monitor service health."

            recommendations.append({
                "cause": item.get("cause"),
                "severity": item.get("severity"),
                "recommended_action": action,
                "requires_approval": True
            })

        return recommendations


if __name__ == "__main__":
    recommender = RecoveryRecommender()

    sample_causes = [
        {"cause": "High CPU usage", "severity": "HIGH"},
        {"cause": "Database connection failure", "severity": "CRITICAL"}
    ]

    for result in recommender.recommend(sample_causes):
        print(result)