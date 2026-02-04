from enum import StrEnum

class UserRole(StrEnum):
    ADMIN = "ADMIN"               # Login Only
    # The 4 Officer Roles
    LOAN_OFFICER = "LOAN_OFFICER"
    VERIFIER = "VERIFIER"
    DISBURSER = "DISBURSER"
    EMI_MANAGER = "EMI_MANAGER"

class RegistrationStatus(StrEnum):
    PENDING = "PENDING"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"

class LoanStatus(StrEnum):
    SUBMITTED = "SUBMITTED"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"
    DISBURSED = "DISBURSED"

