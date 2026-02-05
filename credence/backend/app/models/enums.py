from enum import StrEnum

class UserRole(StrEnum):
    ADMIN = "ADMIN"              
    # The 4 Officer Roles
    LOAN_OFFICER = "LOAN_OFFICER"
    VERIFIER = "VERIFIER"
    DISBURSER = "DISBURSER"
    EMI_MANAGER = "EMI_MANAGER"

class RegistrationStatus(StrEnum):
    PENDING = "PENDING"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"


class KYCStatus(StrEnum):
    PENDING = "PENDING"
    VERIFIED = "VERIFIED"
    REJECTED = "REJECTED"

class LoanStatus(StrEnum):
    SUBMITTED = "SUBMITTED"
    OPS_APPROVED = "OPS_APPROVED"
    OPS_REJECTED = "OPS_REJECTED"
    MANUAL_REVIEW = "MANUAL_REVIEW"
    ADMIN_REVIEW = "ADMIN_REVIEW"
    DISBURSED = "DISBURSED"




class LoanType(StrEnum):
    PERSONAL = "PERSONAL"
    HOME = "HOME"
    EDUCATION = "EDUCATION"
    CONSUMER_DURABLE = "CONSUMER_DURABLE"
