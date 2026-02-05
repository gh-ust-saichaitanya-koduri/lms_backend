from fastapi import APIRouter, Depends, HTTPException, status
from datetime import datetime
from typing import List

from app.models.users import InternalUser, User
from app.models.loan_applications import LoanApplication
from app.models.enums import (
    UserRole,
    RegistrationStatus,
    LoanStatus
)
from app.schemas.admin_schema import (
    AdminDecisionRequest,
    CustomerListResponse,
    OfficerListResponse,
    LoanApplicationResponse,
    LoanActionRequest
)
from app.core.security import get_current_admin

router = APIRouter(prefix="/admin", tags=["Admin"])

# --------------------------------------------------
# 👤 CUSTOMER MANAGEMENT
# --------------------------------------------------

@router.get("/customers", response_model=List[CustomerListResponse])
async def get_all_customers(admin: InternalUser = Depends(get_current_admin)):
    customers = await User.find(User.is_active == True).to_list()

    return [
        CustomerListResponse(
            id=str(user.id),
            full_name=user.full_name,
            email=user.email,
            pan_number=user.pan_number,
            phone_number=user.phone_number,
            joined_at=user.id.generation_time,
            is_active=user.is_active
        )
        for user in customers
    ]

# --------------------------------------------------
# 👮 OFFICER MANAGEMENT
# --------------------------------------------------

@router.get("/officers", response_model=List[OfficerListResponse])
async def get_all_officers(admin: InternalUser = Depends(get_current_admin)):
    officers = await InternalUser.find(
        InternalUser.role != UserRole.ADMIN
    ).to_list()

    return [
        OfficerListResponse(
            id=str(officer.id),
            full_name=officer.full_name,
            email=officer.email,
            role=officer.role,
            status=officer.status
        )
        for officer in officers
    ]

# 🔥 NEW: Pending officer approval requests
@router.get("/officers/pending", response_model=List[OfficerListResponse])
async def get_pending_officer_requests(
    admin: InternalUser = Depends(get_current_admin)
):
    officers = await InternalUser.find(
        InternalUser.status == RegistrationStatus.PENDING
    ).to_list()

    return [
        OfficerListResponse(
            id=str(officer.id),
            full_name=officer.full_name,
            email=officer.email,
            role=officer.role,
            status=officer.status
        )
        for officer in officers
    ]

# 🔥 NEW: Approve / Reject officer
@router.post("/officers/{officer_id}/decision")
async def decide_officer_registration(
    officer_id: str,
    decision: AdminDecisionRequest,
    admin: InternalUser = Depends(get_current_admin)
):
    officer = await InternalUser.get(officer_id)

    if not officer:
        raise HTTPException(status_code=404, detail="Officer not found")

    if officer.status != RegistrationStatus.PENDING:
        raise HTTPException(
            status_code=400,
            detail=f"Officer already {officer.status}"
        )

    if decision.approved:
        officer.status = RegistrationStatus.APPROVED
    else:
        officer.status = RegistrationStatus.REJECTED

    officer.approved_by = admin.email
    officer.approved_at = datetime.utcnow()

    await officer.save()

    return {
        "officer_id": officer_id,
        "status": officer.status,
        "message": "Officer decision recorded successfully"
    }

# --------------------------------------------------
# 🏦 LOAN MANAGEMENT
# --------------------------------------------------

@router.get("/loans", response_model=List[LoanApplicationResponse])
async def get_all_loans(admin: InternalUser = Depends(get_current_admin)):
    loans = await LoanApplication.find_all().to_list()

    response = []
    for loan in loans:
        user = await User.get(loan.user_id)

        response.append(
            LoanApplicationResponse(
                loan_id=str(loan.id),
                customer_name=user.full_name if user else None,
                customer_email=user.email if user else None,
                loan_type=loan.loan_type,
                amount=loan.loan_amount,
                status=loan.status,
                applied_at=loan.created_at
            )
        )
    return response

@router.post("/loan-applications/{loan_id}/decision")
async def admin_decision(
    loan_id: str,
    decision: AdminDecisionRequest,
    admin: InternalUser = Depends(get_current_admin)
):
    loan = await LoanApplication.get(loan_id)

    if not loan:
        raise HTTPException(status_code=404, detail="Loan not found")

    if loan.status != LoanStatus.ADMIN_REVIEW:
        raise HTTPException(
            status_code=400,
            detail=f"Loan not in ADMIN_REVIEW. Current status: {loan.status}"
        )

    loan.status = (
        LoanStatus.APPROVED if decision.approved else LoanStatus.REJECTED
    )
    loan.admin_decision_by = admin.email
    loan.admin_decision_at = datetime.utcnow()
    loan.admin_remarks = decision.remarks

    await loan.save()

    return {
        "loan_id": loan_id,
        "status": loan.status,
        "message": "Loan decision recorded successfully"
    }
