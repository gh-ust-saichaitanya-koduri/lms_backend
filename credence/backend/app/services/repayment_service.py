from datetime import date
from dateutil.relativedelta import relativedelta


def create_repayment_schedule(
    principal: float,
    annual_rate: float,
    tenure_months: int,
    emi_amount: float
):
    

    monthly_rate = annual_rate / 12 / 100
    outstanding = principal
    schedule = []

    for month in range(1, tenure_months + 1):
        interest_component = outstanding * monthly_rate
        principal_component = emi_amount - interest_component

        outstanding -= principal_component
        outstanding = max(outstanding, 0)

        schedule.append({
            "installment_no": month,
            "due_date": date.today() + relativedelta(months=month),
            "emi": round(emi_amount, 2),
            "principal": round(principal_component, 2),
            "interest": round(interest_component, 2),
            "outstanding_balance": round(outstanding, 2)
        })

    return schedule
