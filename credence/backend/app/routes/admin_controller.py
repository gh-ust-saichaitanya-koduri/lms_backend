from fastapi import APIRouter, HTTPException, Depends
from typing import List
from app.models.users import User, InternalUser
from app.models.loans import Loan, LoanStatus
from app.schemas.admin_schema import CustomerListResponse, LoanApplicationResponse, LoanActionRequest, OfficerListResponse
from app.services.auth_service import get_current_admin 

router = APIRouter()


@router.get("/customers", response_model=List[CustomerListResponse])
async def get_all_customers(admin: dict = Depends(get_current_admin)):
    customers = await User.find({"role": "CUSTOMER"}).to_list()
    
    response = []
    for user in customers:
        response.append(CustomerListResponse(
            id=str(user.id),
            full_name=user.full_name,
            email=user.email,
            pan_number=user.pan_number,
            phone_number=user.phone_number,
            joined_at=user.id.generation_time,
            is_active=user.is_active
        ))
    return response


@router.get("/officers", response_model=List[OfficerListResponse])
async def get_all_officers(admin: dict = Depends(get_current_admin)):
    officers = await InternalUser.find({"role": {"$ne": "ADMIN"}}).to_list()
    
    response = []
    for officer in officers:
        response.append(OfficerListResponse(
            id=str(officer.id),
            full_name=officer.full_name,
            email=officer.email,
            role=officer.role,
            status=officer.status
        ))
    return response


@router.get("/loans", response_model=List[LoanApplicationResponse])
async def get_all_loans(admin: dict = Depends(get_current_admin)):
    loans = await Loan.find_all(fetch_links=True).to_list()
    
    response = []
    for loan in loans:
        if loan.customer:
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


@router.put("/loans/{loan_id}/status")
async def update_loan_status(
    loan_id: str, 
    action: LoanActionRequest,
    admin: dict = Depends(get_current_admin)
):

    loan = await Loan.get(loan_id)
    if not loan:
        raise HTTPException(status_code=404, detail="Loan application not found")

    loan.status = action.status
    loan.admin_comment = action.admin_comment
    await loan.save()
    
    return {"message": f"Loan {action.status.value} successfully", "loan_id": str(loan.id)}
