def calculate_stability_score(employment_type: str, years: int) -> int:
    if employment_type == "SALARIED":
        return 80 if years >= 2 else 60
    return 50
