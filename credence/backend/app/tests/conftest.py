import sys
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, BASE_DIR)

import pytest_asyncio
from httpx import AsyncClient, ASGITransport
from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie
from unittest.mock import patch

from app.main import app
from app.core.config import settings
from app.models.documents import DocumentUpload


@pytest_asyncio.fixture
async def async_client():
    # Test DB
    mongo_client = AsyncIOMotorClient(settings.mongodb_url)
    db = mongo_client[settings.db_name]

    await init_beanie(
        database=db,
        document_models=[DocumentUpload],
    )

    transport = ASGITransport(app=app)

    # ✅ MOCK CLOUDINARY
    with patch("app.services.cloudinary_service.upload_file") as mock_upload:
        mock_upload.return_value = {
            "url": "https://mock.cloudinary.com/test.pdf",
            "public_id": "mock_public_id",
            "resource_type": "raw",
        }

        async with AsyncClient(
            transport=transport,
            base_url="http://test",
        ) as client:
            yield client

    mongo_client.close()
