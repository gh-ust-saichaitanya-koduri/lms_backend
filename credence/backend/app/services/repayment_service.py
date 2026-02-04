from datetime import datetime
from dateutil.relativedelta import relativedelta
from app.models.repayments import Repayment

async def create_repayment_schedule(
    loan_application_id: str,
    emi_amount: float,
    tenure_months: int
):
    repayments = []

    start_date = datetime.utcnow()

    for i in range(1, tenure_months + 1):
        repayment = Repayment(
            loan_application_id=loan_application_id,
            emi_number=i,
            emi_amount=emi_amount,
            due_date=start_date + relativedelta(months=i)
        )
        repayments.append(repayment)

    await Repayment.insert_many(repayments)
