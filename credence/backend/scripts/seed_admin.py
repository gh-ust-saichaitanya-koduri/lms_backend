import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
from passlib.hash import bcrypt
from app.models.users import InternalUser
from app.models.enums import UserRole, RegistrationStatus
from beanie import init_beanie

async def create_initial_admin():
    admin_email = "admin@bank.com"
    existing_admin = await InternalUser.find_one(InternalUser.email == admin_email)
    
    if not existing_admin:
        hashed_pw = bcrypt.hash("admin123")
        await InternalUser(
            full_name="System Default Admin",
            email=admin_email,
            password_hash=hashed_pw,
            role=UserRole.ADMIN,
            status=RegistrationStatus.APPROVED
        ).insert()
        print(f"✅ [SEED] Default Admin ({admin_email}) created successfully.")
    else:
        print(f"ℹ️ [SEED] Default Admin ({admin_email}) already exists. Skipping.")

async def main_standalone():
    client = AsyncIOMotorClient("mongodb://localhost:27017")
  
    await init_beanie(database=client.loan_system_db, document_models=[InternalUser])
    
    await create_initial_admin()

if __name__ == "__main__":
    asyncio.run(main_standalone())
