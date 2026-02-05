from bson import ObjectId
from fastapi import APIRouter, Depends, HTTPException, Header
from app.schemas.loan_schema import LoanApplyRequest
from app.services.credit_engine import evaluate_credit
from app.models.users import User
from app.models.loan_applications import LoanApplication
from app.models.enums import KYCStatus
from app.services.repayment_service import create_repayment_schedule
from app.services.emi_calculator import calculate_emi
from app.models.enums import LoanStatus
from app.schemas.loan_preview_schema import LoanPreviewRequest
from app.core.config import LOAN_PRODUCTS
from app.services import foir
from app.services.loan_service import LoanService


router = APIRouter()



async def verify_customer(
    x_user_id: str = Header(..., description="The User ID of the logged-in Customer")
):
    if not ObjectId.is_valid(x_user_id):
        raise HTTPException(status_code=400, detail="Invalid User ID format provided.")
    try:
        user = await User.get(x_user_id)
    except Exception as e:
        print(f"DB Error: {e}")
        raise HTTPException(status_code=500, detail="Database fetch failed")

    if not user:
        raise HTTPException(
            status_code=401, 
            detail="Access Denied: Customer account not found. Officers cannot apply for loans."
        )
    
    return user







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


@router.post("/loans/apply-loan")
async def apply_loan(payload: LoanApplyRequest, user: User = Depends(get_current_user)):

    if user.kyc_status != KYCStatus.VERIFIED:
        raise HTTPException(status_code=403, detail="KYC not verified")

    product = LOAN_PRODUCTS[payload.loan_type]

    emi_amount = calculate_emi(
    principal=payload.loan_amount,
    annual_rate=product["interest_rate"],
    tenure_months=payload.tenure_months
)


    class LoanContext:
        salary_months = payload.salary_months
        avg_balance = payload.avg_balance
        bounce_count = payload.bounce_count
        existing_emi = payload.existing_emi
        new_emi = emi_amount

    credit_score, foir, decision, risk = evaluate_credit(
        user,
        LoanContext
    )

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
        interest_rate=product["interest_rate"],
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


@router.post("/loans/preview")
async def loan_preview(
    payload: LoanPreviewRequest,
    user: User = Depends(get_current_user)
):
    if user.kyc_status != KYCStatus.VERIFIED:
        raise HTTPException(status_code=403, detail="KYC not verified")

    product = LOAN_PRODUCTS[payload.loan_type]

    emi_amount = calculate_emi(
    principal=payload.loan_amount,
    annual_rate=product["interest_rate"],
    tenure_months=payload.tenure_months
)


    class LoanContext:
        salary_months = payload.salary_months
        avg_balance = payload.avg_balance
        bounce_count = payload.bounce_count
        existing_emi = payload.existing_emi
        new_emi = emi_amount


    credit_score, foir, decision, risk = evaluate_credit(
        user,
        LoanContext
    )


@router.get("/{loan_id}")
async def get_loan_details(loan_id: str):
    if not ObjectId.is_valid(loan_id):
        raise HTTPException(status_code=400, detail="Invalid Loan ID")
        
    loan = await LoanService.get_loan_details(loan_id)
    

    eligible = False
    if foir <= 50 and credit_score >= 600:
        eligible = True

    return {
        "emi_amount": emi_amount,
        "credit_score": credit_score,
        "risk_level": risk,
        "foir": foir,
        "eligible": eligible
    }

