from bson import ObjectId
from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, Query,status
from datetime import datetime
import random

from app.models.users import User, InternalUser
from app.models.loan_applications import LoanApplication
from app.models.enums import BankAccountStatus, LoanStatus, UserRole
from app.core.security import get_current_ops_user
from app.services.repayment_service import create_repayment_schedule
from app.services.email_service import EmailService
from app.models.applications import BankAccount
from app.schemas.ops_schema import AssignBankAccountRequest
from app.routes.operations_controller import validate_officer
from app.services.banking_service import BankingService

router = APIRouter(prefix="/ops", tags=["Operations"])


# -------------------------------------------------
# GET ALL LOAN APPLICATIONS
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
            "credit_score": loan.credit_score,
            "risk_level": loan.risk_level,
            "status": loan.status,
            "created_at": loan.created_at,
        }
        for loan in loans
    ]


# -------------------------------------------------
# GET SINGLE LOAN APPLICATION DETAILS
# -------------------------------------------------
@router.get("/loan-applications/{loan_id}")
async def get_loan_application(loan_id: str):
    loan = await LoanApplication.get(loan_id)
    if not loan:
        raise HTTPException(status_code=404, detail="Loan not found")

    user = await User.get(loan.user_id)

    return {
        "loan": {
            "loan_id": str(loan.id),
            "loan_type": loan.loan_type,
            "loan_amount": loan.loan_amount,
            "tenure_months": loan.tenure_months,
            "emi_amount": loan.emi_amount,
            "status": loan.status,
        },
        "customer": {
            "name": user.full_name if user else None,
            "email": user.email if user else None,
            "phone": user.phone_number if user else None,
        },
    }


# -------------------------------------------------
# OPS DECISION ON LOAN
# -------------------------------------------------
@router.post("/loan-applications/{loan_id}/decision")
async def ops_decision(
    loan_id: str,
    approved: bool,
    current_user: InternalUser = Depends(get_current_ops_user),
):
    loan = await LoanApplication.get(loan_id)
    if not loan:
        raise HTTPException(status_code=404, detail="Loan not found")

    user = await User.get(loan.user_id)
    if not user:
        raise HTTPException(status_code=404, detail="Customer not found")
    


# --------------------------------------------------
# 3️⃣ ASSIGN BANK ACCOUNT (ONLY ACCOUNT APPROVAL OFFICER)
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
        raise HTTPException(
            403, "Only Account Approval Officer can approve accounts"
        )

    account = await BankingService.approve_account(
        customer_id=customer_id,
        officer=officer,
        background_tasks=background_tasks,
    )

    return {
        "message": "Account approved & email sent",
        "customer_id": customer_id,
        "officer_id": officer_id,
        "account_number": account.account_number,
        "ifsc": account.ifsc_code,
    }
    # -------------------------------
    # IF LOAN REJECTED
    # -------------------------------
    if not approved:
        loan.status = LoanStatus.OPS_REJECTED
        loan.updated_at = datetime.utcnow()
        await loan.save()

        return {
            "loan_id": loan_id,
            "status": loan.status,
        }

    # -------------------------------
    # IF LOAN APPROVED
    # -------------------------------
    if loan.loan_amount > 50_00_000:
        loan.status = LoanStatus.ADMIN_REVIEW
    else:
        loan.status = LoanStatus.OPS_APPROVED

        # Generate repayment schedule only for ops-approved loans
        await create_repayment_schedule(
            loan_id=str(loan.id),
            principal=loan.loan_amount,
            annual_rate=loan.interest_rate,
            tenure_months=loan.tenure_months,
        )

        # Generate bank account details
        account_no = f"ACC{random.randint(10000000, 99999999)}"
        ifsc = "CRDN0001234"

        # Send banking credentials email (SendGrid)
        EmailService.send_account_approval_email(
            to_email=user.email,
            customer_name=user.full_name,
            account_no=account_no,
            ifsc=ifsc,
        )

        # Save audit fields in user
        user.bank_account_number = account_no
        user.ifsc_code = ifsc
        user.account_approved_at = datetime.utcnow()
        user.account_approved_by = current_user.email
        await user.save()

    loan.updated_at = datetime.utcnow()
    await loan.save()

    return {
        "loan_id": loan_id,
        "status": loan.status,
    }
