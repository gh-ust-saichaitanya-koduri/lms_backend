from fastapi import HTTPException
from app.models.applications import Application
from app.models.users import User
from app.schemas.loan_schema import LoanApplyRequest
from app.repositories.loan_repo import LoanRepository

class LoanService:
    @staticmethod
    async def apply_for_loan(user: User, loan_data: LoanApplyRequest) -> Application:
        """
        Creates a new loan application.
        """
        # Optional: Check if user already has an active loan
        # existing_loans = await LoanRepository.get_by_customer_id(str(user.id))
        # for loan in existing_loans:
        #     if loan.status in ["SUBMITTED", "APPROVED"]:
        #         raise ValueError("You already have an active loan application.")

        # Create the model instance
        # IMPORTANT: We pass the 'user' OBJECT to 'customer', not the ID string.
        # Beanie automatically handles the Link.
        new_loan = Application(
            customer=user, 
            loan_type=loan_data.loan_type,
            amount=loan_data.amount,
            tenure_months=loan_data.tenure_months
            # status defaults to SUBMITTED via model definition
        )
        
        # Save via Repository
        saved_loan = await LoanRepository.create_loan(new_loan)
        return saved_loan

    @staticmethod
    async def get_loan_details(loan_id: str) -> Application:
        loan = await LoanRepository.get_by_id(loan_id)
        if not loan:
            raise HTTPException(status_code=404, detail="Loan not found")
        return loan
