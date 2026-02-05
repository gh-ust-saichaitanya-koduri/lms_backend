from fastapi import APIRouter, Depends, HTTPException
from datetime import datetime

from app.models.users import User, InternalUser
from app.models.loan_applications import LoanApplication
from app.models.repayments import Repayment
from app.models.enums import LoanStatus

from app.schemas.ops_schema import OpsDecisionRequest
from app.core.security import get_current_ops_user
from app.services.repayment_service import create_repayment_schedule
from app.core.config import LOAN_PRODUCTS   


router = APIRouter(prefix="/ops", tags=["Operations"])


@router.get("/loan-applications")
async def list_loan_applications():
    loans = await LoanApplication.find_all().to_list()

    return [
        {
            "loan_id": str(loan.id),
            "user_id": loan.user_id,
            "loan_type": loan.loan_type,
            "loan_amount": loan.loan_amount,
            "credit_score": loan.credit_score,
            "risk_level": loan.risk_level,
            "status": loan.status,
            "created_at": loan.created_at
        }
        for loan in loans
    ]



@router.get("/loan-applications/{loan_id}")
async def get_loan_application(loan_id: str):
    loan = await LoanApplication.get(loan_id)
    if not loan:
        raise HTTPException(status_code=404, detail="Loan not found")

    user = await User.get(loan.user_id)

    return {
        "loan_details": {
            "loan_id": str(loan.id),
            "loan_type": loan.loan_type,
            "loan_amount": loan.loan_amount,
            "tenure_months": loan.tenure_months,
            "emi_amount": loan.emi_amount,
            "interest_rate": loan.interest_rate,
            "status": loan.status,
            "created_at": loan.created_at
        },
        "credit_evaluation": {
            "credit_score": loan.credit_score,
            "risk_level": loan.risk_level,
            "foir": loan.foir
        },
        "documents": loan.documents,
        "customer": {
            "full_name": user.full_name if user else None,
            "email": user.email if user else None,
            "phone": user.phone_number if user else None
        }
    }



@router.post("/loan-applications/{loan_id}/decision")
async def ops_decision(
    loan_id: str,
    decision: OpsDecisionRequest,
    current_user: InternalUser = Depends(get_current_ops_user)
):
    loan = await LoanApplication.get(loan_id)
    if not loan:
        raise HTTPException(status_code=404, detail="Loan not found")

    if not decision.approved:
        loan.status = LoanStatus.OPS_REJECTED
        loan.ops_decision_by = str(current_user.id)
        loan.updated_at = datetime.utcnow()
        await loan.save()

        return {
            "loan_id": loan_id,
            "status": loan.status
        }

 
    if loan.loan_amount > 50_00_000:
        loan.status = LoanStatus.ADMIN_REVIEW
    else:
        loan.status = LoanStatus.OPS_APPROVED

        schedule = create_repayment_schedule(
            principal=loan.loan_amount,
            annual_rate=loan.interest_rate,
            tenure_months=loan.tenure_months,
            emi_amount=loan.emi_amount
        )

        for item in schedule:
            repayment = Repayment(
                loan_id=str(loan.id),
                installment_no=item["installment_no"],
                due_date=item["due_date"],
                emi=item["emi"],
                principal=item["principal"],
                interest=item["interest"],
                outstanding_balance=item["outstanding_balance"]
            )
            await repayment.insert()

    loan.ops_decision_by = str(current_user.id)
    loan.updated_at = datetime.utcnow()
    await loan.save()

    return {
        "loan_id": loan_id,
        "status": loan.status
    }
