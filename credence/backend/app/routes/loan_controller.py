from fastapi import APIRouter, Depends, HTTPException
from app.schemas.loan_schema import LoanApplyRequest
from app.services.credit_engine import evaluate_credit
from app.models.users import User
from app.models.loan_applications import LoanApplication
from app.models.enums import KYCStatus
from app.services.repayment_service import create_repayment_schedule
from app.services.emi_calculator import calculate_emi
from app.models.enums import LoanStatus


router = APIRouter()

def get_current_user():
   
    return User(
        full_name="Test User",
        email="test@test.com",
        phone_number="9999999999",
        password_hash="x",
        pan_number="ABCDE1234F",
        aadhar_number="123412341234",
        monthly_income=50000,
        employment_type="SALARIED",
        employment_years=3,
        kyc_status=KYCStatus.VERIFIED
    )

ANNUAL_INTEREST_RATE = 12.0
@router.post("/loans/apply-loan")
async def apply_loan(payload: LoanApplyRequest, user: User = Depends(get_current_user)):

    if user.kyc_status != KYCStatus.VERIFIED:
        raise HTTPException(status_code=403, detail="KYC not verified")

    
    emi_amount = calculate_emi(
        principal=payload.loan_amount,
        annual_rate=ANNUAL_INTEREST_RATE,
        tenure_months=payload.tenure_months
    )

   
    credit_score, foir, decision, risk = evaluate_credit(user, payload)

    status = LoanStatus.SUBMITTED
    if payload.loan_amount > 50_00_000:
        status = LoanStatus.ADMIN_REVIEW
    elif decision == "MANUAL_REVIEW":
        status = LoanStatus.MANUAL_REVIEW

   
    application = LoanApplication(
        user_id=str(user.id),
        loan_type=payload.loan_type,
        loan_amount=payload.loan_amount,
        tenure_months=payload.tenure_months,
        emi_amount=emi_amount,
        credit_score=credit_score,
        risk_level=risk,
        foir=foir,
        status=status
    )

    await application.insert()

    return {
        "loan_id": str(application.id),
        "emi_amount": emi_amount,
        "credit_score": credit_score,
        "risk_level": risk,
        "status": status
    }

@router.post("/ops/loan/{loan_id}/decision")
async def ops_decision(loan_id: str, decision: str):
    loan = await LoanApplication.get(loan_id)

    if not loan:
        raise HTTPException(status_code=404, detail="Loan not found")

    if decision == "APPROVED":
        loan.status = "OPS_APPROVED"
        await loan.save()

        await create_repayment_schedule(
            loan_application_id=str(loan.id),
            emi_amount=loan.emi_amount,
            tenure_months=loan.tenure_months
        )

    else:
        loan.status = "OPS_REJECTED"
        await loan.save()

    return {"status": loan.status}