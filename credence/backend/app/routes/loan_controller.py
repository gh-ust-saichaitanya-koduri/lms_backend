from fastapi import APIRouter, HTTPException, Header, Depends
from bson import ObjectId
from app.schemas.loan_schema import LoanApplyRequest
from app.services.loan_service import LoanService
from app.models.users import User

router = APIRouter()

# ---------------------------------------------------------
# DEPENDENCY: Verify User is a Valid Customer
# ---------------------------------------------------------
async def verify_customer(
    x_user_id: str = Header(..., description="The User ID of the logged-in Customer")
):
    """
    Validates that the request comes from a valid Customer.
    checks 'User' collection (Customers) only.
    """
    # 1. Validate ObjectId Format to prevent crashes
    if not ObjectId.is_valid(x_user_id):
        raise HTTPException(status_code=400, detail="Invalid User ID format provided.")

    # 2. Fetch User from 'users' collection
    # Note: Officers are in 'internal_users', so they will NOT be found here.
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

# ---------------------------------------------------------
# ENDPOINTS
# ---------------------------------------------------------

@router.post("/apply", status_code=201)
async def apply_for_loan(
    request: LoanApplyRequest,
    current_customer: User = Depends(verify_customer)
):
    """
    Apply for a loan.
    Only accessible by users found in the 'User' collection.
    """
    try:
        # Pass the verified customer object to the service
        application = await LoanService.apply_for_loan(current_customer, request)
        
        return {
            "message": "Loan application submitted successfully",
            "application_id": str(application.id),
            "status": application.status
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        print(f"Server Error: {e}") 
        raise HTTPException(status_code=500, detail="Internal Server Error")


@router.get("/my-loans")
async def get_my_loans(
    current_customer: User = Depends(verify_customer)
):
    """
    Get all loans for the logged-in customer.
    """
    from app.repositories.loan_repo import LoanRepository
    loans = await LoanRepository.get_by_customer_id(str(current_customer.id))
    return loans


@router.get("/{loan_id}")
async def get_loan_details(loan_id: str):
    """
    Get details of a specific loan by ID.
    """
    if not ObjectId.is_valid(loan_id):
        raise HTTPException(status_code=400, detail="Invalid Loan ID")
        
    loan = await LoanService.get_loan_details(loan_id)
    return loan
