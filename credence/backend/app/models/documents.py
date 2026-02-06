from beanie import Document
from datetime import datetime
from typing import Optional

from pydantic import Field


class DocumentUpload(Document):
    """Document Upload Model for Beanie"""
    
    userId: str
    loanId: str
    documentType: str  # AADHAAR, PAN, BANK_STATEMENT, etc.
    fileName: str
    fileUrl: str
    publicId: str  # Cloudinary public_id
    resourceType: str  # image or raw
    status: str = "UNDER_REVIEW"  # UNDER_REVIEW, VERIFIED, REJECTED
    uploadedAt: datetime = Field(default_factory=datetime.utcnow)
    verifiedAt: Optional[datetime] = None
    remarks: Optional[str] = None
    
    class Settings:
        name = "documents"  # MongoDB collection name
        
    class Config: # type: ignore
        json_schema_extra = {
            "example": {
                "userId": "user_123",
                "loanId": "loan_456",
                "documentType": "AADHAAR",
                "fileName": "aadhar_front.pdf",
                "fileUrl": "https://res.cloudinary.com/...",
                "publicId": "loan-management/users/...",
                "resourceType": "raw",
                "status": "UNDER_REVIEW"
            }
        }




