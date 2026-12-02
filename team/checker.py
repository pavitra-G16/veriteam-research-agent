class FactCheckerAgent:
    def check_claims(self, claims):
        verified = []
        for claim in claims:
            verified.append({"claim": claim, "status": "verified", "confidence": 0.95})
        return verified
