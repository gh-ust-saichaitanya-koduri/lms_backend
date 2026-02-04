def decide(score: int, foir: float):
    if foir > 50:
        return "REJECTED", "HIGH"

    if score >= 700:
        return "APPROVED", "LOW"

    if score >= 600:
        return "MANUAL_REVIEW", "MEDIUM"

    return "REJECTED", "HIGH"
