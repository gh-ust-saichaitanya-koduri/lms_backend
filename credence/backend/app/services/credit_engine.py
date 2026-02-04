from .banking_score import calculate_banking_score
from .foir import calculate_foir, calculate_foir_score
from .stability import calculate_stability_score
from .eligibility import decide

BASE_SCORE = 500

def evaluate_credit(user, loan_data):
    banking_score = calculate_banking_score(
        loan_data.salary_months,
        loan_data.avg_balance,
        user.monthly_income,
        loan_data.bounce_count
    )

    foir = calculate_foir(
        loan_data.existing_emi,
        loan_data.new_emi,
        user.monthly_income
    )

    foir_score = calculate_foir_score(foir)
    stability_score = calculate_stability_score(
        user.employment_type,
        user.employment_years
    )

    credit_score = BASE_SCORE + (
        0.4 * banking_score +
        0.3 * foir_score +
        0.3 * stability_score
    )

    credit_score = max(300, min(750, int(credit_score)))

    decision, risk = decide(credit_score, foir)

    return credit_score, foir, decision, risk
