import datetime
from fastapi import APIRouter, HTTPException, Depends
from typing import List
from app.models.users import User
from app.models.loans import Loan, LoanStatus
from app.schemas.admin_schema import CustomerListResponse, LoanApplicationResponse, LoanActionRequest
from app.services.auth_service import get_current_admin # Assuming you have this protection

router = APIRouter()

# ==========================================
# 1. VIEW ALL CUSTOMERS (History & Data)
# ==========================================
@router.get("/customers", response_model=List[CustomerListResponse])
async def get_all_customers(admin: dict = Depends(get_current_admin)):
    """
    Fetch all registered customers with their join date (History).
    """
    customers = await User.find(User.role == "CUSTOMER").to_list()
    
    response = []
    for user in customers:
        response.append(CustomerListResponse(
            id=str(user.id),
            full_name=user.full_name,
            email=user.email,
            pan_number=user.pan_number,
            phone_number=user.phone_number,
            joined_at=user.id.generation_time, # MongoDB ObjectId contains the creation time automatically!
            is_active=user.is_active
        ))
    return response

# ==========================================
# 2. VIEW ALL LOAN APPLICATIONS
# ==========================================
@router.get("/loans", response_model=List[LoanApplicationResponse])
async def get_all_loans(admin: dict = Depends(get_current_admin)):
    """
    Fetch all loans (Pending, Approved, Rejected) with Customer Details.
    """
    # Fetch all loans and automatically fetch the linked Customer data
    loans = await Loan.find_all(fetch_links=True).to_list()
    
    response = []
    for loan in loans:
        if loan.customer: # Ensure customer exists
            response.append(LoanApplicationResponse(
                loan_id=str(loan.id),
                customer_name=loan.customer.full_name,
                customer_email=loan.customer.email,
                loan_type=loan.loan_type,
                amount=loan.amount,
                status=loan.status,
                applied_at=loan.applied_at
            ))
    return response

# ==========================================
# 3. APPROVE OR REJECT LOAN
# ==========================================
@router.put("/loans/{loan_id}/status")
async def update_loan_status(
    loan_id: str, 
    action: LoanActionRequest,
    admin: dict = Depends(get_current_admin)
):
    """
    Approve or Reject a loan and save the history.
    """
    loan = await Loan.get(loan_id)
    if not loan:
        raise HTTPException(status_code=404, detail="Loan application not found")

    # Update Status
    loan.status = action.status
    loan.admin_comment = action.admin_comment
    loan.updated_at = datetime.utcnow() # Update timestamp for history
    
    await loan.save()
    
    return {"message": f"Loan {action.status.value} successfully", "loan_id": str(loan.id)}
