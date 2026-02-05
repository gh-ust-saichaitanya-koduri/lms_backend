from fastapi import APIRouter, HTTPException
from app.schemas.auth_schema import CustomerRegisterRequest, LoginRequest, OfficerRegisterRequest
from app.services.auth_service import AuthService

router = APIRouter()

@router.post("/register-officer")
async def register_officer(request: OfficerRegisterRequest):
    try:
        new_officer = await AuthService.register_officer(request)
        return {
            "message": "Registration successful. Please wait for Admin approval.",
            "officer_id": str(new_officer.id),
            "status": new_officer.status
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))



@router.post("/register-customer")
async def register_customer(request: CustomerRegisterRequest):
    try:
        user = await AuthService.register_customer(request)
        return {"message": "Customer registered successfully", "id": str(user.id)}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/login")
async def login(request: LoginRequest):
    try:
        return await AuthService.login(request)
    except ValueError as e:
        raise HTTPException(status_code=401, detail=str(e))
