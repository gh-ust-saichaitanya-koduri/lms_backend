from bson import ObjectId
from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, Query, status
from datetime import datetime
import random

# Models
from app.models.users import User, InternalUser
from app.models.loan_applications import LoanApplication
from app.models.enums import BankAccountStatus, LoanStatus, UserRole
from app.models.applications import BankAccount

# Core & Auth
from app.core.security import get_current_ops_user
from app.services.repayment_service import create_repayment_schedule
from app.services.email_service import EmailService
from app.services.banking_service import BankingService

router = APIRouter(prefix="/ops", tags=["Operations"])

# -------------------------------------------------
# 1. GET ALL LOAN APPLICATIONS
# -------------------------------------------------
@router.get("/loan-applications")
async def list_loan_applications():
    loans = await LoanApplication.find_all().to_list()
    return [
        {
            "loan_id": str(loan.id),
            "user_id": loan.user_id,
            "loan_type": loan.loan_type,
            "loan_amount": loan.loan_amount,
            "tenure_months": loan.tenure_months,
            "status": loan.status,
            "created_at": loan.created_at,
        }
        for loan in loans
    ]

# -------------------------------------------------
# 2. GET SINGLE LOAN APPLICATION DETAILS
# -------------------------------------------------
@router.get("/loan-applications/{loan_id}")
async def get_loan_application(loan_id: str):
    loan = await LoanApplication.get(loan_id)
    if not loan:
        raise HTTPException(status_code=404, detail="Loan not found")

    user = None
    if loan.user_id and str(loan.user_id).lower() != "none":
         if ObjectId.is_valid(str(loan.user_id)):
             user = await User.get(loan.user_id)

    return {
        "loan": {
            "loan_id": str(loan.id),
            "loan_type": loan.loan_type,
            "loan_amount": loan.loan_amount,
            "status": loan.status,
            "ops_decision_by": loan.ops_decision_by, 
            "admin_decision_by": loan.admin_decision_by
        },
        "customer": {
            "name": user.full_name if user else "Unknown User",
            "email": user.email if user else "No Email",
        },
    }

# -------------------------------------------------
# 3. OPS DECISION (Protected High-Value Logic)
# -------------------------------------------------
@router.post("/loan-applications/{loan_id}/decision")
async def ops_decision(
    loan_id: str,
    approved: bool,
    officer_id: str = Query(..., description="The ID of the Loan Approval Officer"),
    current_user: InternalUser = Depends(get_current_ops_user),
):
    """
    Approve/Reject Loan.
    ✅ STRICT RULE: Officers CANNOT approve loans > 50 Lakhs.
    """
    # 1. Fetch Officer
    if not ObjectId.is_valid(officer_id):
        raise HTTPException(status_code=400, detail="Invalid Officer ID format")
    
    officer = await InternalUser.get(officer_id)
    if not officer:
        raise HTTPException(status_code=404, detail="Officer ID not found")

    # Ensure only Loan Officers or Admin can call this
    allowed_roles = [UserRole.LOAN_APPROVAL_OFFICER, UserRole.ADMIN]
    if officer.role not in allowed_roles:
         raise HTTPException(403, f"Access Denied: {officer.role} cannot approve loans.")

    # 2. Fetch Loan
    loan = await LoanApplication.get(loan_id)
    if not loan:
        raise HTTPException(404, "Loan not found")

    # 3. Fetch Customer
    if not loan.user_id or str(loan.user_id).lower() == "none":
        # Allow rejection even if no user, but block approval
        if not approved:
            loan.status = LoanStatus.OPS_REJECTED
            await loan.save()
            return {"message": "Loan rejected (No customer linked)"}
        raise HTTPException(400, "CRITICAL: No Customer linked.")
    
    user = await User.get(loan.user_id)
    if not user:
        raise HTTPException(404, "Customer not found")
    
    decision_by_role = officer.role.value 

    # ---------------------------------------------------------
    # ✅ CRITICAL SECURITY CHECK (Moved to TOP)
    # ---------------------------------------------------------
    if approved:
        # Force conversion to float to ensure comparison works
        amount_check = float(loan.loan_amount)
        if amount_check > 5000000:  # 50 Lakhs
            print(f"🚫 BLOCKING: Loan {loan.id} amount {amount_check} > 50L. Officer: {officer.email}")
            raise HTTPException(
                status_code=403,
                detail=f"❌ PERMISSION DENIED: You cannot approve loans over ₹50,00,000. Current Amount: ₹{amount_check:,.2f}. This must be approved by ADMIN."
            )

    # --- REJECT ---
    if not approved:
        loan.status = LoanStatus.OPS_REJECTED
        loan.ops_decision_by = decision_by_role
        loan.updated_at = datetime.utcnow()
        await loan.save()
        return {"status": loan.status, "message": "Loan rejected"}

    # --- APPROVE (Only runs if amount <= 50L) ---
    loan.status = LoanStatus.OPS_APPROVED

    # 1. Generate Repayment Schedule
    await create_repayment_schedule(
        loan_id=str(loan.id),
        principal=loan.loan_amount,
        annual_rate=loan.interest_rate,
        tenure_months=loan.tenure_months,
        loan_type=loan.loan_type
    )

    # 2. Check Banking Status (No Email Logic)
    if user.bank_account_number:
        print(f"User {user.email} already has account. Skipping.")
    else:
        account_no = f"ACC{random.randint(10000000, 99999999)}"
        ifsc = "CRDN0001234"
        
        user.bank_account_number = account_no
        user.ifsc_code = ifsc
        user.account_approved_at = datetime.utcnow()
        user.account_approved_by = "Auto-Generated (Loan Approval)"
        await user.save()
        print(f"Auto-generated account {account_no} for {user.email}")

    loan.ops_decision_by = decision_by_role
    loan.updated_at = datetime.utcnow()
    await loan.save()

    return {
        "loan_id": loan_id,
        "status": loan.status,
        "ops_decision_by": decision_by_role,
        "message": f"Loan approved by {officer.full_name}"
    }

# --------------------------------------------------
# 4. ASSIGN BANK ACCOUNT
# --------------------------------------------------
@router.post("/approve-account/{customer_id}")
async def approve_bank_account(
    customer_id: str,
    officer_id: str = Query(...),
    background_tasks: BackgroundTasks = None,
):
    officer = await InternalUser.get(officer_id)
    if not officer:
        raise HTTPException(404, "Officer not found")

    if officer.role != UserRole.ACCOUNT_APPROVAL_OFFICER:
        raise HTTPException(403, "Only Account Approval Officer can approve accounts")

    account = await BankingService.approve_account(
        customer_id=customer_id,
        officer=officer,
        background_tasks=background_tasks,
    )

    return {"message": "Account approved & email sent", "account_number": account.account_number}