from fastapi import HTTPException
from app.models.applications import Application
from app.models.users import User
from app.schemas.loan_schema import LoanApplyRequest
from app.repositories.loan_repo import LoanRepository

class LoanService:
    @staticmethod
    async def apply_for_loan(user: User, loan_data: LoanApplyRequest) -> Application:
        new_loan = Application(
            customer=user, 
            loan_type=loan_data.loan_type,
            amount=loan_data.amount,
            tenure_months=loan_data.tenure_months
        )
        
        saved_loan = await LoanRepository.create_loan(new_loan)
        return saved_loan

    @staticmethod
    async def get_loan_details(loan_id: str) -> Application:
        loan = await LoanRepository.get_by_id(loan_id)
        if not loan:
            raise HTTPException(status_code=404, detail="Loan not found")
        return loan
