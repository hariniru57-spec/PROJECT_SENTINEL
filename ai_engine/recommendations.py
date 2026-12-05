class RecoveryRecommender:

    def recommend(self, causes):

        recommendations = []

        for item in causes:
            cause = item["cause"].lower()

            if "cpu" in cause:
                action = "Investigate high CPU processes and consider scaling the service."

            elif "memory" in cause:
                action = "Identify memory-intensive processes and investigate possible memory leaks."

            elif "disk" in cause:
                action = "Check disk usage and remove unnecessary temporary files."

            elif "latency" in cause:
                action = "Check application performance, database queries and network delays."

            elif "database" in cause:
                action = "Check database connectivity, credentials and database service health."

            else:
                action = "Investigate the incident and inspect system logs."

            recommendations.append({
                "issue": item["cause"],
                "severity": item["severity"],
                "recommended_action": action,
                "requires_approval": True
            })

        return recommendations


if __name__ == "__main__":

    sample_causes = [
        {"cause": "High CPU usage", "severity": "HIGH"},
        {"cause": "Database connection failure", "severity": "CRITICAL"},
        {"cause": "High application latency", "severity": "MEDIUM"}
    ]

    recommender = RecoveryRecommender()

    results = recommender.recommend(sample_causes)

    for result in results:
        print(result)
        