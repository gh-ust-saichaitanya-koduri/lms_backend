def calculate_foir(existing_emi: float, new_emi: float, income: float) -> float:
    if income == 0:
        return 100
    return ((existing_emi + new_emi) / income) * 100


def calculate_foir_score(foir: float) -> float:
    return max(0, 100 - (foir * 2))
