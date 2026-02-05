from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks, Query
from bson import ObjectId
from app.services.banking_service import BankingService
from app.models.users import InternalUser
from app.models.enums import UserRole

router = APIRouter()

async def validate_officer(officer_id: str) -> InternalUser:
    if not ObjectId.is_valid(officer_id):
        raise HTTPException(status_code=400, detail="Invalid Officer ID format")
        
    officer = await InternalUser.get(officer_id)
    
    if not officer:
        raise HTTPException(status_code=404, detail="Officer not found")

    allowed_roles = [UserRole.ACCOUNT_APPROVAL_OFFICER, UserRole.ADMIN]
    if officer.role not in allowed_roles:
        raise HTTPException(status_code=403, detail=f"User '{officer.full_name}' is not authorized to approve accounts.")
        
    return officer


@router.post("/approve-account/{customer_id}")
async def approve_customer_account(
    customer_id: str,
    background_tasks: BackgroundTasks,
    officer_id: str = Query(..., description="The ID of the Account Approval Officer performing this action")
):
    try:
        if not ObjectId.is_valid(customer_id):
            raise HTTPException(status_code=400, detail="Invalid Customer ID format")

        current_officer = await validate_officer(officer_id)

        account = await BankingService.approve_account(
            customer_id, 
            current_officer, 
            background_tasks
        )
        
        return {
            "message": "Account Approved Successfully. Credentials sent via Email.",
            "account_details": {
                "account_number": account.account_number,
                "ifsc_code": account.ifsc_code,
                "status": account.status
            },
            "approved_by": {
                "id": str(current_officer.id),
                "name": current_officer.full_name,
                "role": current_officer.role
            }
        }

    except HTTPException as he:
        raise he
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as e:
        print(f"Server Error: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal Server Error")
