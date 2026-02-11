from pydantic_settings import BaseSettings
from pydantic import Field
from app.models.enums import LoanType


class Settings(BaseSettings):
    # =========================
    # APP
    # =========================
    app_name: str = "Loan Management System"
    api_prefix: str = "/api/v1"

    # =========================
    # DATABASE
    # =========================
    mongodb_url: str = Field(..., alias="MONGODB_URL")
    db_name: str = Field(..., alias="DB_NAME")

    # =========================
    # SECURITY
    # =========================
    secret_key: str = Field(..., alias="SECRET_KEY")
    algorithm: str = Field(default="HS256", alias="ALGORITHM")
    access_token_expire_minutes: int = Field(
        default=30, alias="ACCESS_TOKEN_EXPIRE_MINUTES"
    )

    # =========================
# FILE STORAGE (Cloudinary)
# =========================
    cloudinary_cloud_name: str = Field(..., alias="CLOUDINARY_CLOUD_NAME")
    cloudinary_api_key: str = Field(..., alias="CLOUDINARY_API_KEY")
    cloudinary_api_secret: str = Field(..., alias="CLOUDINARY_API_SECRET")

        # =========================
    # PAYMENTS (Razorpay)
    # =========================
    razorpay_key_id: str = Field(..., alias="RAZORPAY_KEY_ID")
    razorpay_key_secret: str = Field(..., alias="RAZORPAY_KEY_SECRET")
    razorpay_webhook_secret: str = Field(..., alias="RAZORPAY_WEBHOOK_SECRET")

    # =========================
    # EMAIL (SendGrid)
    # =========================
    sendgrid_api_key: str = Field(..., alias="SENDGRID_API_KEY")
    mail_from: str = Field(..., alias="MAIL_FROM")

    class Config:
        env_file = ".env"
        extra = "forbid"   # 🚨 prevents unknown env vars


settings = Settings() # type: ignore


# =========================
# LOAN PRODUCTS CONFIG
# =========================
LOAN_PRODUCTS = {
    LoanType.PERSONAL: {
        "interest_rate": 14.0,
        "min_amount": 50_000,
        "max_amount": 25_00_000,
        "required_documents": [
            "BANK_STATEMENT_3_MONTHS",
            "PAN_CARD",
            "AADHAR_CARD",
        ],
    },
    LoanType.HOME: {
        "interest_rate": 8.5,
        "min_amount": 5_00_000,
        "max_amount": 2_00_00_000,
        "required_documents": [
            "BANK_STATEMENT_6_MONTHS",
            "PAN_CARD",
            "AADHAR_CARD",
            "PROPERTY_DOCUMENTS",
        ],
    },
    LoanType.CONSUMER_DURABLE: {
        "interest_rate": 16.0,
        "min_amount": 10_000,
        "max_amount": 5_00_000,
        "required_documents": [
            "BANK_STATEMENT_3_MONTHS",
            "PAN_CARD",
        ],
    },
    LoanType.EDUCATION: {
        "interest_rate": 9.5,
        "min_amount": 1_00_000,
        "max_amount": 50_00_000,
        "required_documents": [
            "COLLEGE_ID",
            "BONAFIDE_CERTIFICATE",
            "ADMISSION_LETTER",
        ],
    },
}
