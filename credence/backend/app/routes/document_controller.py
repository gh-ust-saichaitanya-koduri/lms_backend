from fastapi import APIRouter, UploadFile, File, HTTPException, Query
from app.services import cloudinary_service, document_service

router = APIRouter(prefix="/api/documents", tags=["Documents"])


@router.get("/")
async def get_all_documents(
    user_id: str = Query(..., alias="userId"),
    loan_id: str = Query(..., alias="loanId"),
    category: str = Query(None, description="Filter by category: kyc, education, home, consumer")
):
    """Get all documents for a user's loan, optionally filtered by category"""
    
    if category:
        docs = await document_service.get_documents_by_category(user_id, loan_id, category)
    else:
        docs = await document_service.get_user_documents(user_id, loan_id)
    
    # Convert Beanie models to dict
    docs_dict = [doc.dict(by_alias=True) for doc in docs]
    
    return {
        "success": True,
        "documents": docs_dict
    }


@router.get("/eligibility")
async def get_eligibility(
    user_id: str = Query(..., alias="userId"),
    loan_id: str = Query(..., alias="loanId")
):
    """Check loan eligibility for all loan types"""
    
    eligibility = await document_service.get_loan_eligibility(user_id, loan_id)
    
    return {
        "success": True,
        "eligibility": eligibility
    }


@router.get("/kyc-status")
async def get_kyc_status(
    user_id: str = Query(..., alias="userId"),
    loan_id: str = Query(..., alias="loanId")
):
    """Get KYC completion status"""
    
    kyc_status = await document_service.check_kyc_completion(user_id, loan_id)
    
    return {
        "success": True,
        "kycStatus": kyc_status
    }


@router.get("/{doc_type}")
async def get_document(
    doc_type: str,
    user_id: str = Query(..., alias="userId"),
    loan_id: str = Query(..., alias="loanId")
):
    """Get single document"""
    
    doc = await document_service.get_single_document(user_id, loan_id, doc_type.upper())
    
    if not doc:
        raise HTTPException(404, "Document not found")
    
    return {
        "success": True,
        "document": doc.dict(by_alias=True)
    }


@router.post("/{doc_type}/upload")
async def upload_document(
    doc_type: str,
    file: UploadFile = File(...),
    user_id: str = Query(..., alias="userId"),
    loan_id: str = Query(..., alias="loanId")
):
    """Upload document to Cloudinary and save to MongoDB"""
    
    doc_type_upper = doc_type.upper()
    
    # Check if document type is valid
    if doc_type_upper not in document_service.DOC_TYPE_MAP:
        raise HTTPException(400, f"Invalid document type: {doc_type_upper}")
    
    # Get cloudinary folder name
    cloudinary_folder = document_service.DOC_TYPE_MAP[doc_type_upper]
    
    # Check if document already exists
    existing_doc = await document_service.get_single_document(user_id, loan_id, doc_type_upper)
    
    # Upload to Cloudinary
    upload_result = cloudinary_service.upload_file(file, user_id, loan_id, cloudinary_folder)
    
    # Save/Update in MongoDB
    if existing_doc:
        doc = await document_service.update_document(
            user_id, loan_id, doc_type_upper, upload_result, file.filename  # type: ignore
        )
    else:
        doc = await document_service.create_document(
            user_id, loan_id, doc_type_upper, upload_result, file.filename  # type: ignore
        )
    
    return {
        "success": True,
        "message": "Document uploaded successfully",
        "document": doc.dict(by_alias=True)  # type: ignore
    }


@router.delete("/{doc_type}")
async def delete_document(
    doc_type: str,
    user_id: str = Query(..., alias="userId"),
    loan_id: str = Query(..., alias="loanId")
):
    """Delete document from Cloudinary and MongoDB"""
    
    doc_type_upper = doc_type.upper()
    
    # Get document
    doc = await document_service.get_single_document(user_id, loan_id, doc_type_upper)
    
    if not doc:
        raise HTTPException(404, "Document not found")
    
    # Delete from MongoDB
    await document_service.delete_document(user_id, loan_id, doc_type_upper)
    
    return {
        "success": True,
        "message": "Document deleted successfully"
    }


@router.put("/{doc_type}/verify")
async def verify_document(
    doc_type: str,
    user_id: str = Query(..., alias="userId"),
    loan_id: str = Query(..., alias="loanId")
):
    """Verify document (Admin only)"""
    
    doc_type_upper = doc_type.upper()
    
    doc = await document_service.verify_document(user_id, loan_id, doc_type_upper)
    
    if not doc:
        raise HTTPException(404, "Document not found")
    
    return {
        "success": True,
        "message": "Document verified",
        "document": doc.dict(by_alias=True)
    }


@router.put("/{doc_type}/reject")
async def reject_document(
    doc_type: str,
    user_id: str = Query(..., alias="userId"),
    loan_id: str = Query(..., alias="loanId"),
    remarks: str = Query(None)
):
    """Reject document (Admin only)"""
    
    doc_type_upper = doc_type.upper()
    
    doc = await document_service.reject_document(user_id, loan_id, doc_type_upper, remarks)
    
    if not doc:
        raise HTTPException(404, "Document not found")
    
    return {
        "success": True,
        "message": "Document rejected",
        "document": doc.dict(by_alias=True)
    }