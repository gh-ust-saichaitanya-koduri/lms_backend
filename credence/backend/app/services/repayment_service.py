from datetime import date, timedelta
from typing import List
from app.models.repayments import Repayment
from app.core.config import LOAN_PRODUCTS


async def create_repayment_schedule(
    loan_id: str,
    principal: float,
    tenure_months: int,
    loan_type: str,
    annual_rate: float | None
) -> List[Repayment]:

    # ✅ Fallback to config interest rate
    if annual_rate is None:
        annual_rate = LOAN_PRODUCTS[loan_type]["interest_rate"]

    monthly_rate = annual_rate / 12 / 100

    emi = (
        principal
        * monthly_rate
        * (1 + monthly_rate) ** tenure_months
        / ((1 + monthly_rate) ** tenure_months - 1)
    )

    outstanding = principal
    repayments: List[Repayment] = []

    start_date = date.today()

    for month in range(1, tenure_months + 1):
        interest = outstanding * monthly_rate
        principal_component = emi - interest
        outstanding -= principal_component

        repayment = Repayment(
            loan_id=loan_id,
            installment_no=month,
            due_date=start_date + timedelta(days=30 * month),
            emi=round(emi, 2),
            principal=round(principal_component, 2),
            interest=round(interest, 2),
            outstanding_balance=round(max(outstanding, 0), 2),
            status="PENDING"
        )

        await repayment.insert()
        repayments.append(repayment)

    return repayments
