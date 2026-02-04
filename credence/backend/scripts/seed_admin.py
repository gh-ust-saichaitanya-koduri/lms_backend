import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie
from app.models.users import InternalUser
from app.models.enums import UserRole, RegistrationStatus
from passlib.hash import bcrypt

async def main():
    client = AsyncIOMotorClient("mongodb://localhost:27017")
    await init_beanie(database=client.loan_system_db, document_models=[InternalUser])
    
    if not await InternalUser.find_one(InternalUser.role == UserRole.ADMIN):
        await InternalUser(
            full_name="admin",
            email="admin@bank.com",
            password_hash=bcrypt.hash("admin123"),
            role=UserRole.ADMIN,
            status=RegistrationStatus.APPROVED
        ).insert()
        print("✅ Admin created")
    else:
        print("Admin exists")

if __name__ == "__main__":
    asyncio.run(main())

