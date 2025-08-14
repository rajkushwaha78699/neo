from datetime import datetime

class HackingModule:
    """
    Dynamic defense state:
    - scan(inputs) -> threat score
    - status holds current posture
    """

    def __init__(self):
        self.status = {
            "mode": "monitoring",        # monitoring | elevated | lockdown
            "last_scan": None,
            "threat_score": 0,
            "notes": []
        }

    def _score_inputs(self, source_ip: str | None, anomalies: list[str] | None, failed_logins: int | None) -> int:
        score = 0
        if source_ip and any(source_ip.startswith(bad) for bad in ["192.168.0.", "10.0.0."]):
            score += 10              # internal suspicious range example
        if anomalies:
            score += 5 * len(anomalies)
        if failed_logins:
            score += min(failed_logins * 2, 20)
        return score

    def defend(self) -> str:
        # quick status line
        return f"Mode: {self.status['mode']} | Threat: {self.status['threat_score']}"

    def scan(self, source_ip: str | None = None, anomalies: list[str] | None = None, failed_logins: int | None = None):
        score = self._score_inputs(source_ip, anomalies, failed_logins)
        self.status["threat_score"] = score
        self.status["last_scan"] = datetime.utcnow().isoformat()
        self.status["notes"] = anomalies or []

        if score >= 25:
            self.status["mode"] = "lockdown"
        elif score >= 10:
            self.status["mode"] = "elevated"
        else:
            self.status["mode"] = "monitoring"

        return self.status

    def get_status(self):
        return self.status

hacking_module = HackingModule()
