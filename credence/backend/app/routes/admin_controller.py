from fastapi import APIRouter
from app.repositories.user_repo import UserRepository
from app.schemas.admin_schema import AdminApprovalRequest
from app.models.enums import UserRole
from app.models.users import InternalUser, User
from fastapi import APIRouter, Depends, HTTPException, status
from datetime import datetime

from app.models.loan_applications import LoanApplication
from app.models.enums import LoanStatus
from app.models.users import InternalUser
from app.schemas.admin_schema import AdminDecisionRequest
from app.core.security import get_current_admin


router = APIRouter()

@router.get("/pending-officers")
async def list_pending():
    return await UserRepository.get_pending_officers()

@router.post("/approve-officer")
async def approve_officer(data: AdminApprovalRequest):
    officer = await UserRepository.get_by_email(data.officer_email)
    if not officer:
        return {"error": "Officer not found"}
    
    officer.status = data.action
    await officer.save()
    return {"message": f"Officer {data.action}"}

@router.get("/users/customers")
async def list_all_customers():
    return await User.find_all().to_list()

@router.get("/users/officers")
async def list_all_officers():
    return await InternalUser.find(InternalUser.role != UserRole.ADMIN).to_list()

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
            detail=f"Loan not in admin review state. Current status: {loan.status}"
        )

    if decision.approved:
        loan.status = LoanStatus.APPROVED
    else:
        loan.status = LoanStatus.REJECTED

    loan.admin_decision_by = admin.email
    loan.admin_decision_at = datetime.utcnow()
    loan.admin_remarks = decision.remarks

    await loan.save()

    return {
        "loan_id": str(loan.id),
        "status": loan.status
    }

@router.get("/admin/loan-applications")
async def list_admin_review_loans():
    return await LoanApplication.find(
        LoanApplication.status == LoanStatus.ADMIN_REVIEW
    ).to_list()
