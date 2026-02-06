from datetime import datetime
from app.models.documents import DocumentUpload
from typing import List, Optional

# Document type mapping
DOC_TYPE_MAP = {
    "AADHAAR": "aadhar",
    "PAN": "pan",
    "BANK_STATEMENT": "bank_statement",
    "SALARY_SLIP": "salary_slips",
    "PASSPORT_PHOTO": "passport_photo",
    "ADDRESS_PROOF": "address_proof"
}


async def get_user_documents(user_id: str, loan_id: str) -> List[DocumentUpload]:
    """Get all documents for a user's loan"""
    docs = await DocumentUpload.find(
        DocumentUpload.userId == user_id,
        DocumentUpload.loanId == loan_id
    ).to_list()
    return docs


async def get_single_document(user_id: str, loan_id: str, doc_type: str) -> Optional[DocumentUpload]:
    """Get single document"""
    doc = await DocumentUpload.find_one(
        DocumentUpload.userId == user_id,
        DocumentUpload.loanId == loan_id,
        DocumentUpload.documentType == doc_type
    )
    return doc


async def create_document(
    user_id: str, 
    loan_id: str, 
    doc_type: str, 
    file_data: dict, 
    filename: str
) -> DocumentUpload:
    """Create new document record"""
    
    doc = DocumentUpload(
        userId=user_id,
        loanId=loan_id,
        documentType=doc_type,
        fileName=filename,
        fileUrl=file_data["url"],
        publicId=file_data["public_id"],
        resourceType=file_data["resource_type"],
        status="UNDER_REVIEW",
        uploadedAt=datetime.utcnow()
    )
    
    await doc.insert()
    return doc


async def update_document(
    user_id: str, 
    loan_id: str, 
    doc_type: str, 
    file_data: dict, 
    filename: str
) -> Optional[DocumentUpload]:
    """Update existing document"""
    
    doc = await get_single_document(user_id, loan_id, doc_type)
    
    if not doc:
        return None
    
    # Update fields
    doc.fileName = filename
    doc.fileUrl = file_data["url"]
    doc.publicId = file_data["public_id"]
    doc.resourceType = file_data["resource_type"]
    doc.status = "UNDER_REVIEW"
    doc.uploadedAt = datetime.utcnow()
    doc.verifiedAt = None
    doc.remarks = None
    
    await doc.save()
    return doc


async def delete_document(user_id: str, loan_id: str, doc_type: str) -> bool:
    """Delete document record"""
    
    doc = await get_single_document(user_id, loan_id, doc_type)
    
    if not doc:
        return False
    
    await doc.delete()
    return True


async def verify_document(user_id: str, loan_id: str, doc_type: str) -> Optional[DocumentUpload]:
    """Mark document as verified"""
    
    doc = await get_single_document(user_id, loan_id, doc_type)
    
    if not doc:
        return None
    
    doc.status = "VERIFIED"
    doc.verifiedAt = datetime.utcnow()
    
    await doc.save()
    return doc


async def reject_document(
    user_id: str, 
    loan_id: str, 
    doc_type: str, 
    remarks: str = None  # type: ignore
) -> Optional[DocumentUpload]:
    """Mark document as rejected"""
    
    doc = await get_single_document(user_id, loan_id, doc_type)
    
    if not doc:
        return None
    
    doc.status = "REJECTED"
    doc.remarks = remarks
    doc.verifiedAt = datetime.utcnow()
    
    await doc.save()
    return doc