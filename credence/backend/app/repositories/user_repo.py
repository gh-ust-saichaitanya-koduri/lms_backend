from app.models.users import InternalUser
from app.models.enums import RegistrationStatus

class UserRepository:
    @staticmethod
    async def create_officer(officer: InternalUser):
        return await officer.insert()
    
    @staticmethod
    async def get_pending_officers():
        return await InternalUser.find(InternalUser.status == RegistrationStatus.PENDING).to_list()
    
    @staticmethod
    async def get_by_email(email: str):
        return await InternalUser.find_one(InternalUser.email == email)

