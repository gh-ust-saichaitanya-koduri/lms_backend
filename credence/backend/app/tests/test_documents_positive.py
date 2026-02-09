import pytest

USER_ID = "test_user_1"
LOAN_ID = "test_loan_1"


@pytest.mark.asyncio
async def test_upload_document_success(async_client):
    files = {
        "file": ("aadhaar.pdf", b"dummy file content", "application/pdf")
    }

    response = await async_client.post(
        f"/api/documents/AADHAAR/upload?userId={USER_ID}&loanId={LOAN_ID}",
        files=files,
    )

    assert response.status_code in (200, 201)

    body = response.json()
    assert body["success"] is True

    doc = body["document"]
    assert doc["documentType"] == "AADHAAR"
    assert doc["status"] == "UNDER_REVIEW"
    assert doc["userId"] == USER_ID
    assert doc["loanId"] == LOAN_ID


@pytest.mark.asyncio
async def test_get_documents_success(async_client):
    response = await async_client.get(
        f"/api/documents/?userId={USER_ID}&loanId={LOAN_ID}"
    )

    assert response.status_code == 200

    body = response.json()
    assert body["success"] is True
    assert isinstance(body["documents"], list)


@pytest.mark.asyncio
async def test_reupload_document_success(async_client):
    files = {
        "file": ("aadhaar_new.pdf", b"new content", "application/pdf")
    }

    response = await async_client.post(
        f"/api/documents/AADHAAR/upload?userId={USER_ID}&loanId={LOAN_ID}",
        files=files,
    )

    assert response.status_code in (200, 201)

    body = response.json()
    assert body["success"] is True
    assert body["document"]["status"] == "UNDER_REVIEW"
