class RAGEngine:

    def __init__(self, metrics):
        self.metrics = metrics
        self.score = 100
        self.reasons = []

    def evaluate(self):

        self.evaluate_completion()
        self.evaluate_schedule()
        self.evaluate_risk()
        self.evaluate_critical_tasks()
        self.evaluate_task_rag()
        self.evaluate_variance()
        self.evaluate_on_hold()

        # Ensure score stays between 0 and 100
        self.score = max(0, min(100, self.score))

        # Final RAG
        if self.score >= 80:
            rag = "GREEN"
        elif self.score >= 50:
            rag = "AMBER"
        else:
            rag = "RED"

        # Missing data detection
        missing_fields = []

        if self.metrics.get("budget") is None:
            missing_fields.append("Budget")

        if self.metrics.get("stakeholder_sentiment") is None:
            missing_fields.append("Stakeholder Sentiment")

        if len(self.metrics.get("latest_comments", [])) == 0:
            missing_fields.append("Recent Comments")

        # Confidence
        if len(missing_fields) == 0:
            confidence = "High"
        elif len(missing_fields) <= 2:
            confidence = "Medium"
        else:
            confidence = "Low"

        return {
            "health_score": self.score,
            "rag": rag,
            "confidence": confidence,
            "missing_fields": missing_fields,
            "reasons": self.reasons
        }

    # -------------------------
    # Completion (20 points)
    # -------------------------
    def evaluate_completion(self):

        completion = self.metrics["completion"]

        if completion >= 85:
            self.reasons.append(
                f"Project completion is healthy ({completion:.1f}%)."
            )

        elif completion >= 60:
            self.score -= 10
            self.reasons.append(
                f"Project completion is {completion:.1f}%."
            )

        else:
            self.score -= 20
            self.reasons.append(
                f"Low project completion ({completion:.1f}%)."
            )

    # -------------------------
    # Schedule Health (20 points)
    # -------------------------
    def evaluate_schedule(self):

        health = str(self.metrics["schedule_health"]).lower()

        if "green" in health:
            self.reasons.append("Schedule health is Green.")

        elif "yellow" in health:
            self.score -= 10
            self.reasons.append("Schedule health is Yellow.")

        elif "red" in health:
            self.score -= 20
            self.reasons.append("Schedule health is Red.")

    # -------------------------
    # High Risk (20 points)
    # -------------------------
    def evaluate_risk(self):

        risk = str(self.metrics["at_risk"]).lower()

        if "high" in risk:
            self.score -= 20
            self.reasons.append(
                "Project is marked as High Risk."
            )

        elif "medium" in risk:
            self.score -= 10
            self.reasons.append(
                "Project is marked as Medium Risk."
            )

    # -------------------------
    # Critical Tasks (15 points)
    # -------------------------
    def evaluate_critical_tasks(self):

        critical = self.metrics["critical_tasks"]

        if critical > 20:
            self.score -= 15
            self.reasons.append(
                f"{critical} critical tasks require attention."
            )

        elif critical > 10:
            self.score -= 8
            self.reasons.append(
                f"{critical} critical tasks require monitoring."
            )

    # -------------------------
    # Task RAG (15 points)
    # -------------------------
    def evaluate_task_rag(self):

        rag = self.metrics["rag_distribution"]

        red = rag.get("Red", 0)
        yellow = rag.get("Yellow", 0)

        if red > 75:
            self.score -= 15
            self.reasons.append(
                f"{red} tasks are currently Red."
            )

        elif red > 30:
            self.score -= 8
            self.reasons.append(
                f"{red} tasks are currently Red."
            )

        if yellow > 100:
            self.score -= 5
            self.reasons.append(
                f"{yellow} tasks are currently Yellow."
            )

    # -------------------------
    # Variance (10 points)
    # -------------------------
    def evaluate_variance(self):

        variance = self.metrics["avg_variance"]

        # Negative variance = ahead of schedule
        if variance < 0:
            self.reasons.append(
                f"Average schedule variance is {variance:.1f} days (ahead of schedule)."
            )

        elif variance <= 5:
            self.score -= 3
            self.reasons.append(
                f"Average schedule variance is {variance:.1f} days."
            )

        else:
            self.score -= 10
            self.reasons.append(
                f"High schedule variance ({variance:.1f} days)."
            )

    # -------------------------
    # On Hold Tasks (10 points)
    # -------------------------
    def evaluate_on_hold(self):

        hold = self.metrics["on_hold"]

        if hold > 5:
            self.score -= 10
            self.reasons.append(
                f"{hold} tasks are On Hold."
            )

        elif hold > 0:
            self.score -= 5
            self.reasons.append(
                f"{hold} tasks are On Hold."
            )