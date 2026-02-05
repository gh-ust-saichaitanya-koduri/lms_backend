import os
from pydantic_settings import BaseSettings
from app.models.enums import LoanType


class Settings(BaseSettings):
  
    APP_NAME: str = "Loan Management System"
    API_PREFIX: str = "/api/v1"

    MONGODB_URL: str = os.getenv("MONGODB_URL", "mongodb://localhost:27017")
    DATABASE_NAME: str = os.getenv("DATABASE_NAME", "loan_system_db")

    SECRET_KEY: str = os.getenv("SECRET_KEY", "super_secret_key_123")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    class Config:
        env_file = ".env"


settings = Settings()




LOAN_PRODUCTS = {
    LoanType.PERSONAL: {
        "interest_rate": 14.0,
        "min_amount": 50_000,
        "max_amount": 25_00_000,
        "required_documents": [
            "BANK_STATEMENT_3_MONTHS",
            "PAN_CARD",
            "AADHAR_CARD"
        ]
    },

    LoanType.HOME: {
        "interest_rate": 8.5,
        "min_amount": 5_00_000,
        "max_amount": 2_00_00_000,
        "required_documents": [
            "BANK_STATEMENT_6_MONTHS",
            "PAN_CARD",
            "AADHAR_CARD",
            "PROPERTY_DOCUMENTS"
        ]
    },

    LoanType.CONSUMER_DURABLE: {
        "interest_rate": 16.0,
        "min_amount": 10_000,
        "max_amount": 5_00_000,
        "required_documents": [
            "BANK_STATEMENT_3_MONTHS",
            "PAN_CARD"
        ]
    },

    LoanType.EDUCATION: {
        "interest_rate": 9.5,
        "min_amount": 1_00_000,
        "max_amount": 50_00_000,
        "required_documents": [
            "COLLEGE_ID",
            "BONAFIDE_CERTIFICATE",
            "ADMISSION_LETTER"
        ]
    }
}
