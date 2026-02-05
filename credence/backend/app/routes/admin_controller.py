from fastapi import APIRouter, Depends, HTTPException
from typing import List
from app.models.users import User, InternalUser
from app.models.enums import UserRole, RegistrationStatus
from app.schemas.auth_schema import UserResponse 

router = APIRouter()


async def get_default_admin():
    admin_user = await InternalUser.find_one(InternalUser.email == "admin@bank.com")
    
    if not admin_user:
        raise HTTPException(status_code=500, detail="System Error: Default Admin (admin@bank.com) not found. Restart the server.")
        
    return admin_user



@router.get("/officers/pending")
async def get_pending_officers(current_admin: InternalUser = Depends(get_default_admin)):
    """
    Get a list of all officers (Loan/Account) waiting for approval.
    """
    pending_officers = await InternalUser.find(
        InternalUser.status == RegistrationStatus.PENDING
    ).to_list()
    
    return [
        {
            "id": str(off.id),
            "name": off.full_name,
            "email": off.email,
            "role": off.role,
            "applied_at": off.id.generation_time
        }
        for off in pending_officers
    ]

@router.put("/officers/approve/{officer_id}")
async def approve_officer(
    officer_id: str, 
    current_admin: InternalUser = Depends(get_default_admin)
):
   

    officer = await InternalUser.get(officer_id)
    
    if not officer:
        raise HTTPException(status_code=404, detail="Officer not found")
        
    if officer.status == RegistrationStatus.APPROVED:
        return {"message": "Officer is already approved."}


    officer.status = RegistrationStatus.APPROVED
    await officer.save()

    return {
        "message": f"Officer {officer.full_name} approved successfully.",
        "status": "APPROVED"
    }

@router.get("/officers/all")
async def get_all_officers(current_admin: InternalUser = Depends(get_default_admin)):
    """
    View all internal staff.
    """
    officers = await InternalUser.find_all().to_list()
    return [
        {
            "id": str(o.id),
            "name": o.full_name,
            "role": o.role,
            "status": o.status,
            "email": o.email
        } 
        for o in officers
    ]

@router.get("/customers/all")
async def get_all_customers(current_admin: InternalUser = Depends(get_default_admin)):
    """
    View all registered customers.
    """
    customers = await User.find_all().to_list()
    return [
        {
            "id": str(c.id),
            "name": c.full_name,
            "email": c.email,
            "phone": c.phone_number,
            "cibil": c.cibil_score
        }
        for c in customers
    ]

@router.delete("/users/{user_id}")
async def delete_user(
    user_id: str, 
    current_admin: InternalUser = Depends(get_default_admin)
):
    officer = await InternalUser.get(user_id)
    if officer:
        if officer.email == "admin@bank.com":
            raise HTTPException(status_code=400, detail="Cannot delete the Super Admin.")
        await officer.delete()
        return {"message": "Officer deleted successfully"}


    customer = await User.get(user_id)
    if customer:
        await customer.delete()
        return {"message": "Customer deleted successfully"}

    raise HTTPException(status_code=404, detail="User not found")
