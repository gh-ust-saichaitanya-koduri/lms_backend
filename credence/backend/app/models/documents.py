from beanie import Document, Indexed
from datetime import datetime
from typing import Optional
from typing_extensions import Annotated
from pydantic import Field
 
 
 
 
class DocumentUpload(Document):
 
   
    userId: str
    loanId: str
    documentType: str  
    fileName: str
    fileUrl: str
    publicId: str  
    resourceType: str  
    status: str = "UNDER_REVIEW"  
    uploadedAt: datetime = Field(default_factory=datetime.utcnow)
    verifiedAt: Optional[datetime] = None
    remarks: Optional[str] = None
   
    class Settings:
        name = "documents"