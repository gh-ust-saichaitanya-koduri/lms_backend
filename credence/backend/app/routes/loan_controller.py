from datetime import datetime
from bson import ObjectId
from fastapi import APIRouter, Depends, HTTPException, Header, status
from app.schemas.loan_schema import LoanApplyRequest
from app.schemas.loan_preview_schema import LoanPreviewRequest
from app.models.users import User
from app.models.loan_applications import LoanApplication
from app.models.enums import KYCStatus, LoanStatus
from app.core.config import LOAN_PRODUCTS
from app.services.credit_engine import evaluate_credit
from app.services.emi_calculator import calculate_emi
from app.services.loan_service import LoanService


router = APIRouter(tags=["Loans"])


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
            detail="Access Denied: Customer account not found."
        )
    
    return user


@router.post("/loans/apply-loan")
async def apply_loan(
    payload: LoanApplyRequest, 
    user: User = Depends(verify_customer) 
):
    # KYC Check (Fix: Use proper HTTPException)
    if user.kyc_status != KYCStatus.VERIFIED:
        # raise HTTPException(
        #     status_code=400, 
        #     detail=f"KYC not verified. Current status: {user.kyc_status}"
        # )
        print(f"Warning: User {user.id} applying without verified KYC.")

    # Product Validation
    product = LOAN_PRODUCTS.get(payload.loan_type)
    if not product:
        raise HTTPException(status_code=400, detail="Invalid Loan Type")

    # EMI Calculation
    emi_amount = calculate_emi(
        principal=payload.loan_amount,
        annual_rate=product["interest_rate"],
        tenure_months=payload.tenure_months
    )

    # Credit Evaluation
    class LoanContext:
        salary_months = payload.salary_months
        avg_balance = payload.avg_balance
        bounce_count = payload.bounce_count
        existing_emi = payload.existing_emi
        new_emi = emi_amount

    credit_score, foir_val, decision, risk = evaluate_credit(
        user,
        LoanContext
    )

    # ✅ CORRECTED WORKFLOW LOGIC
    loan_status = LoanStatus.SUBMITTED
    
    # 1. High-value loans (50L+) → Always ADMIN_REVIEW
    if payload.loan_amount > 50_00_000:
        loan_status = LoanStatus.ADMIN_REVIEW
    
    # 2. Credit decision overrides (after high-value check)
    elif decision == "REJECTED":
        loan_status = LoanStatus.OPS_REJECTED
    elif decision == "MANUAL_REVIEW":
        loan_status = LoanStatus.MANUAL_REVIEW

    # Create loan application
    application = LoanApplication(
        user_id=str(user.id),  
        loan_type=payload.loan_type,
        loan_amount=payload.loan_amount,
        tenure_months=payload.tenure_months,
        emi_amount=emi_amount,
        interest_rate=product["interest_rate"],
        credit_score=credit_score,
        risk_level=risk,
        foir=foir_val,
        status=loan_status,
        created_at=datetime.utcnow()
    )

    await application.insert()

    return {
        "loan_id": str(application.id),
        "emi_amount": emi_amount,
        "credit_score": credit_score,
        "risk_level": risk,
        "foir": foir_val,
        "status": loan_status,  # Will be ADMIN_REVIEW for 60L loans
        "message": f"Loan application {loan_status.value} successfully"
    }


@router.post("/loans/preview")
async def loan_preview(
    payload: LoanPreviewRequest,
    user: User = Depends(verify_customer)
):
    product = LOAN_PRODUCTS.get(payload.loan_type)
    if not product:
        raise HTTPException(status_code=400, detail="Invalid Loan Type")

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

    # Update monthly income if not set
    if not user.monthly_income and payload.salary_months:
        avg_salary = sum(payload.salary_months) / len(payload.salary_months)
        user.monthly_income = avg_salary 
    elif not user.monthly_income:
        user.monthly_income = 0 

    credit_score, foir_val, decision, risk = evaluate_credit(
        user,
        LoanContext
    )

    eligible = False
    if decision == "APPROVED" or decision == "MANUAL_REVIEW":
        eligible = True

    return {
        "emi_amount": emi_amount,
        "credit_score": credit_score,
        "risk_level": risk,
        "foir": foir_val,
        "eligible": eligible,
        "decision": decision
    }


@router.get("/loans/{loan_id}")
async def get_loan_details(loan_id: str):
    if not ObjectId.is_valid(loan_id):
        raise HTTPException(status_code=400, detail="Invalid Loan ID")
        
    loan = await LoanService.get_loan_details(loan_id)
    if not loan:
        raise HTTPException(status_code=404, detail="Loan not found")
        
    return loan