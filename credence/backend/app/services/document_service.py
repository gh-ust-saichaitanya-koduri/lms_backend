from datetime import datetime
from typing import List, Optional
from app.models.documents import DocumentUpload


# =========================
# DOCUMENT TYPE MAPPING
# =========================

DOC_TYPE_MAP = {
    # KYC Documents
    "AADHAAR": "aadhar",
    "PAN": "pan",
    "BANK_STATEMENT": "bank_statement",
    "SALARY_SLIP": "salary_slips",
    "PASSPORT_PHOTO": "passport_photo",

    # Education Loan
    "EDUCATION_CERTIFICATE": "education_certificate",

    # Home Loan
    "SALE_AGREEMENT": "sale_agreement",

    # Consumer Durable Loan
    "PRODUCT_QUOTATION": "product_quotation",
}


CATEGORY_MAP = {
    "AADHAAR": "kyc",
    "PAN": "kyc",
    "BANK_STATEMENT": "kyc",
    "SALARY_SLIP": "kyc",
    "PASSPORT_PHOTO": "kyc",
    "EDUCATION_CERTIFICATE": "education",
    "SALE_AGREEMENT": "home",
    "PRODUCT_QUOTATION": "consumer",
}


# =========================
# READ OPERATIONS
# =========================

async def get_user_documents(user_id: str, loan_id: str) -> List[DocumentUpload]:
    return await DocumentUpload.find(
        {
            "userId": user_id,
            "loanId": loan_id,
        }
    ).to_list()


async def get_single_document(
    user_id: str, loan_id: str, doc_type: str
) -> Optional[DocumentUpload]:
    return await DocumentUpload.find_one(
        {
            "userId": user_id,
            "loanId": loan_id,
            "documentType": doc_type,
        }
    )


async def get_documents_by_category(
    user_id: str, loan_id: str, category: str
) -> List[DocumentUpload]:
    all_docs = await get_user_documents(user_id, loan_id)

    return [
        doc for doc in all_docs
        if CATEGORY_MAP.get(doc.documentType) == category
    ]


# =========================
# CREATE
# =========================

async def create_document(
    user_id: str,
    loan_id: str,
    doc_type: str,
    file_data: dict,
    filename: str,
) -> DocumentUpload:
    doc = DocumentUpload(
        userId=user_id,
        loanId=loan_id,
        documentType=doc_type,
        fileName=filename,
        fileUrl=file_data["url"],
        publicId=file_data["public_id"],
        resourceType=file_data["resource_type"],
        status="UNDER_REVIEW",
        uploadedAt=datetime.utcnow(),
    )

    await doc.insert()
    return doc


# =========================
# UPDATE
# =========================

async def update_document(
    user_id: str,
    loan_id: str,
    doc_type: str,
    file_data: dict,
    filename: str,
) -> Optional[DocumentUpload]:
    doc = await get_single_document(user_id, loan_id, doc_type)
    if not doc:
        return None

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


# =========================
# DELETE
# =========================

async def delete_document(user_id: str, loan_id: str, doc_type: str) -> bool:
    doc = await get_single_document(user_id, loan_id, doc_type)
    if not doc:
        return False

    await doc.delete()
    return True


# =========================
# REVIEW ACTIONS
# =========================

async def verify_document(
    user_id: str, loan_id: str, doc_type: str
) -> Optional[DocumentUpload]:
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
    remarks: Optional[str] = None,
) -> Optional[DocumentUpload]:
    doc = await get_single_document(user_id, loan_id, doc_type)
    if not doc:
        return None

    doc.status = "REJECTED"
    doc.remarks = remarks
    doc.verifiedAt = datetime.utcnow()

    await doc.save()
    return doc


# =========================
# ELIGIBILITY CHECK
# =========================

async def check_kyc_completion(user_id: str, loan_id: str) -> dict:
    kyc_doc_types = [
        "AADHAAR",
        "PAN",
        "BANK_STATEMENT",
        "SALARY_SLIP",
        "PASSPORT_PHOTO",
    ]

    all_docs = await get_user_documents(user_id, loan_id)
    kyc_docs = [
        doc for doc in all_docs
        if doc.documentType in kyc_doc_types
    ]

    verified_count = sum(
        1 for doc in kyc_docs if doc.status == "VERIFIED"
    )

    total_required = len(kyc_doc_types)

    return {
        "total": total_required,
        "verified": verified_count,
        "percentage": round((verified_count / total_required) * 100)
        if total_required > 0 else 0,
        "isComplete": verified_count == total_required,
    }


async def get_loan_eligibility(user_id: str, loan_id: str) -> dict:
    kyc_status = await check_kyc_completion(user_id, loan_id)
    all_docs = await get_user_documents(user_id, loan_id)

    has_education = any(
        doc.documentType == "EDUCATION_CERTIFICATE" and doc.status == "VERIFIED"
        for doc in all_docs
    )

    has_home = any(
        doc.documentType == "SALE_AGREEMENT" and doc.status == "VERIFIED"
        for doc in all_docs
    )

    has_consumer = any(
        doc.documentType == "PRODUCT_QUOTATION" and doc.status == "VERIFIED"
        for doc in all_docs
    )

    return {
        "personalLoan": kyc_status["isComplete"],
        "educationLoan": kyc_status["isComplete"] and has_education,
        "homeLoan": kyc_status["isComplete"] and has_home,
        "consumerLoan": kyc_status["isComplete"] and has_consumer,
        "kycProgress": kyc_status["percentage"],
    }
