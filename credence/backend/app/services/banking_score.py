def calculate_banking_score(
    salary_months: int,
    avg_balance: float,
    income: float,
    bounce_count: int
) -> float:

    salary_score = 100 if salary_months >= 2 else 50

    balance_ratio = avg_balance / income if income else 0
    if balance_ratio >= 1:
        balance_score = 100
    elif balance_ratio >= 0.5:
        balance_score = 70
    else:
        balance_score = 40

    bounce_score = 100 if bounce_count == 0 else 50

    return (
        0.4 * salary_score +
        0.4 * balance_score +
        0.2 * bounce_score
    )
