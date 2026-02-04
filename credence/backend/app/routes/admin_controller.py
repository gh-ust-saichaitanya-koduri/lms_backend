from fastapi import APIRouter
from app.repositories.user_repo import UserRepository
from app.schemas.admin_schema import AdminApprovalRequest
from app.models.enums import UserRole
from app.models.users import InternalUser, User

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
    # Only Admin should access this (Security dependency needed here later)
    return await User.find_all().to_list()

@router.get("/users/officers")
async def list_all_officers():
    return await InternalUser.find(InternalUser.role != UserRole.ADMIN).to_list()

