from app.models.documents import Document
from fastapi import APIRouter, Depends, HTTPException, Query, status
from datetime import datetime
from typing import List, Optional
 
from app.models.users import InternalUser, User
from app.models.loan_applications import LoanApplication
from app.models.enums import (
    UserRole,
    RegistrationStatus,
    LoanStatus,
)
from app.schemas.admin_schema import (
    AdminDecisionRequest,
    CustomerListResponse,
    OfficerListResponse,
    LoanApplicationResponse,
)
from app.core.security import get_current_admin
from app.services.repayment_service import create_repayment_schedule
from app.models.audit import AuditLog
from app.models.repayments import Repayment
 
router = APIRouter(prefix="/admin", tags=["Admin"])
 
 
# -------------------- Customers --------------------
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
            joined_at=user.id.generation_time if user.id else None,
            is_active=user.is_active,
        )
        for user in customers
    ]
 
 
# -------------------- Officers --------------------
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
            status=officer.status,
        )
        for officer in officers
    ]
 
 
@router.get("/officers/pending", response_model=List[OfficerListResponse])
async def get_pending_officer_requests(
    admin: InternalUser = Depends(get_current_admin),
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
            status=officer.status,
        )
        for officer in officers
    ]
 
 
@router.post("/officers/{officer_id}/decision")
async def decide_officer_registration(
    officer_id: str,
    decision: AdminDecisionRequest,
    admin: InternalUser = Depends(get_current_admin),
):
    officer = await InternalUser.get(officer_id)
 
    if not officer:
        raise HTTPException(status_code=404, detail="Officer not found")
 
    if officer.status != RegistrationStatus.PENDING:
        raise HTTPException(
            status_code=400,
            detail=f"Officer already {officer.status}",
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
        "message": "Officer decision recorded successfully",
    }
 
 
# -------------------- Loans: All --------------------
@router.get("/loans", response_model=List[LoanApplicationResponse])
async def get_all_loans(admin: InternalUser = Depends(get_current_admin)):
    loans = await LoanApplication.find_all().to_list()
 
    response = []
    for loan in loans:
        user = await User.get(loan.user_id)
       
        # ✅ FIX: Send the raw status value directly
        # If loan.status is an Enum, use .value to get the string "OPS_APPROVED"
        raw_status = loan.status.value if hasattr(loan.status, "value") else str(loan.status)
 
        response.append(
            LoanApplicationResponse(
                loan_id=str(loan.id),
                customer_name=user.full_name if user else "Unknown",
                customer_email=user.email if user else "Unknown",
                loan_type=loan.loan_type,
                amount=loan.loan_amount,
                status=raw_status,  # ✅ Now sends "OPS_APPROVED", "ADMIN_APPROVED", etc.
                applied_at=loan.created_at
            )
        )
    return response
 
# -------------------- Loans: High Value --------------------
@router.get(
    "/loans/high-amount-loans",
    response_model=List[LoanApplicationResponse],
)
async def get_high_amount_loans(
    admin: InternalUser = Depends(get_current_admin),
):
    high_value_loans = await LoanApplication.find(
        LoanApplication.loan_amount > 50_00_000
    ).to_list()
 
    response = []
    for loan in high_value_loans:
        user = await User.get(loan.user_id)
       
        # ✅ FIX: Same here
        raw_status = loan.status.value if hasattr(loan.status, "value") else str(loan.status)
       
        response.append(
            LoanApplicationResponse(
                loan_id=str(loan.id),
                customer_name=user.full_name if user else "Unknown",
                customer_email=user.email if user else "Unknown",
                loan_type=loan.loan_type,
                amount=loan.loan_amount,
                status=raw_status,
                applied_at=loan.created_at
            )
        )
    return response
 
 
 
# -------------------- Admin decision on high-value loan --------------------
@router.post("/loan-applications/{loan_id}/decision")
async def admin_decision(
    loan_id: str,
    decision: AdminDecisionRequest,
    admin: InternalUser = Depends(get_current_admin),
):
    """
    Admin reviews loans that are in ADMIN_REVIEW (typically > 50L).
    If approved:
      - status becomes OPS_APPROVED (used as final approved state)
      - repayment schedule is generated.
    If rejected:
      - status becomes OPS_REJECTED.
    """
    loan = await LoanApplication.get(loan_id)
 
    if not loan:
        raise HTTPException(status_code=404, detail="Loan not found")
 
    if loan.status != LoanStatus.ADMIN_REVIEW:
        raise HTTPException(
            status_code=400,
            detail=f"Loan not in ADMIN_REVIEW. Current status: {loan.status}",
        )
 
    # ---------- REJECT ----------
    if not decision.approved:
        loan.status = LoanStatus.OPS_REJECTED
        loan.admin_decision_by = admin.email
        loan.admin_decision_at = datetime.utcnow()
        loan.admin_remarks = decision.remarks
        await loan.save()
 
        return {
            "loan_id": loan_id,
            "status": loan.status,
            "message": "High-value loan rejected by Admin.",
        }
 
    # ---------- APPROVE ----------
    loan.status = LoanStatus.ADMIN_APPROVED
    loan.admin_decision_by = admin.email
    loan.admin_decision_at = datetime.utcnow()
    loan.admin_remarks = (
        decision.remarks or "Approved by Admin (High-value loan)"
    )
 
    # Generate repayment schedule after admin approval
    try:
        await create_repayment_schedule(
            loan_id=str(loan.id),
            principal=loan.loan_amount,
            annual_rate=loan.interest_rate,
            tenure_months=loan.tenure_months,
            loan_type=loan.loan_type,
        )
    except Exception as e:
        # Optional: log the error properly
        print(f"[AdminDecision] Error creating repayment schedule: {e}")
        raise HTTPException(
            status_code=500,
            detail="Loan approved but repayment schedule creation failed.",
        )
 
    await loan.save()
 
    return {
        "loan_id": loan_id,
        "status": loan.status,
        "message": "High-value loan approved by Admin and repayment schedule created.",
    }
 
 
# ==================================================================
# 6. AUDIT LOGS (Full System History)
# ==================================================================
@router.get("/audit-logs")
async def get_audit_logs(
    limit: int = Query(100, ge=1, le=1000),
    admin: InternalUser = Depends(get_current_admin)
):
    """
    Complete system audit trail (last 100 actions).
    """
    logs = await AuditLog.find_all().sort(-AuditLog.timestamp).limit(limit).to_list()
   
    return [
        {
            "id": str(log.id),
            "action": log.action,
            "user_id": log.user_id,
            "loan_id": log.loan_id,
            "officer_role": log.officer_role,
            "status_change": f"{log.old_status or 'N/A'} → {log.new_status}",
            "remarks": log.remarks,
            "timestamp": log.timestamp.isoformat()
        }
        for log in logs
    ]
 
 
# ==================================================================
# 7. ALL DOCUMENTS (With Preview Links)
# ==================================================================
@router.get("/documents")
async def get_all_documents(
    status: Optional[str] = Query(None, description="PENDING/VERIFIED/REJECTED"),
    admin: InternalUser = Depends(get_current_admin)
):
    """
    All uploaded documents across all customers/loans.
    """
    query = {}
    if status:
        query["verification_status"] = status
   
    docs = await Document.find(query).sort(-Document.created_at).to_list()
   
    return [
        {
            "doc_id": str(doc.id),
            "user_id": doc.user_id,
            "loan_id": doc.loan_id,
            "type": doc.document_type,
            "filename": doc.file_name,
            "preview_url": doc.preview_url or doc.file_path,  # Frontend image preview
            "status": doc.verification_status,
            "verified_by": doc.verified_by,
            "size_kb": round(doc.file_size / 1024, 1),
            "uploaded_at": doc.created_at.isoformat()
        }
        for doc in docs
    ]
 
 
# ==================================================================
# 8. REPAYMENT OVERVIEW (System-Wide)
# ==================================================================
@router.get("/repayments")
async def get_repayments_overview(
    status: Optional[str] = Query(None, description="PENDING/PAID/OVERDUE"),
    admin: InternalUser = Depends(get_current_admin)
):
    """
    All repayment installments with filters.
    """
    query = {}
    if status:
        query["payment_status"] = status
   
    repayments = await Repayment.find(query).sort(Repayment.due_date).to_list()
   
    return [
        {
            "repayment_id": str(r.id),
            "loan_id": r.loan_id,
            "installment_number": r.installment_number,
            "due_date": r.due_date.isoformat(),
            "total_due": r.total_due,
            "paid_amount": r.paid_amount,
            "status": r.payment_status,
            "paid_at": r.paid_at.isoformat() if r.paid_at else None
        }
        for r in repayments
    ]
 
 
# ==================================================================
# 9. CUSTOMER REPAYMENTS (Specific Customer)
# ==================================================================
@router.get("/customers/{customer_id}/repayments")
async def get_customer_repayments(
    customer_id: str,
    admin: InternalUser = Depends(get_current_admin)
):
    """
    Repayment history for specific customer.
    """
    customer = await User.get(customer_id)
    if not customer:
        raise HTTPException(404, "Customer not found")
   
    # Get customer's loans
    loans = await LoanApplication.find(LoanApplication.user_id == customer_id).to_list()
    loan_ids = [str(loan.id) for loan in loans]
   
    repayments = await Repayment.find(Repayment.loan_id.in_(loan_ids)).to_list()
   
    return [
        {
            "loan_id": r.loan_id,
            "installment": r.installment_number,
            "due_date": r.due_date.isoformat(),
            "total_due": r.total_due,
            "paid": r.paid_amount,
            "status": r.payment_status,
            "paid_at": r.paid_at.isoformat() if r.paid_at else None
        }
        for r in repayments
    ]
 