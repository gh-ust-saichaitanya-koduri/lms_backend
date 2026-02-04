from typing import List, Optional
from app.models.applications import Application
from app.models.enums import LoanStatus

class LoanRepository:
    @staticmethod
    async def create_loan(application: Application) -> Application:
        """Insert a new loan application into DB"""
        return await application.insert()

    @staticmethod
    async def get_all_loans() -> List[Application]:
        """Fetch all loans (for Admin/Officers)"""
        return await Application.find_all().to_list()

    @staticmethod
    async def get_by_id(loan_id: str) -> Optional[Application]:
        """Fetch a single loan by its ID"""
        return await Application.get(loan_id)

    @staticmethod
    async def get_by_customer_id(customer_id: str) -> List[Application]:
        """Fetch all loans belonging to a specific customer"""
        return await Application.find(Application.customer.id == customer_id).to_list()

    @staticmethod
    async def update_status(loan_id: str, status: LoanStatus) -> Optional[Application]:
        """Update the status of a loan"""
        loan = await Application.get(loan_id)
        if loan:
            loan.status = status
            await loan.save()
        return loan

