def calculate_foir(existing_emi: float, new_emi: float, income: float) -> float:

    if income <= 0:
        return 100.0  
    return ((existing_emi + new_emi) / income) * 100


def calculate_foir_score(foir: float) -> float:

    score = 100 - (foir * 2)
    return max(0.0, min(100.0, score))
