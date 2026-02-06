import os
import time
import hashlib
import requests
import urllib3
from fastapi import UploadFile, HTTPException

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# ---------- ENV ----------

def _require_env(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Missing environment variable: {name}")
    return value


CLOUD_NAME = _require_env("CLOUDINARY_CLOUD_NAME")
CLOUD_API_KEY = _require_env("CLOUDINARY_API_KEY")
CLOUD_API_SECRET = _require_env("CLOUDINARY_API_SECRET")

CLOUDINARY_BASE_URL = f"https://api.cloudinary.com/v1_1/{CLOUD_NAME}"

ALLOWED_EXTENSIONS = ["pdf", "jpg", "jpeg", "png"]
MAX_FILE_SIZE = 5 * 1024 * 1024  # 5MB


# ---------- VALIDATION ----------

def validate_file(file: UploadFile) -> str:
    if not file or not file.filename:
        raise HTTPException(400, "No file provided")

    ext = file.filename.split(".")[-1].lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            400, f"Only {', '.join(ALLOWED_EXTENSIONS)} files allowed"
        )

    file.file.seek(0, 2)
    size = file.file.tell()
    file.file.seek(0)

    if size > MAX_FILE_SIZE:
        raise HTTPException(400, "File size exceeds 5MB")

    return ext


# ---------- CLOUDINARY UPLOAD ----------

def upload_file(
    file: UploadFile,
    user_id: str,
    loan_id: str,
    doc_type: str,
):
    ext = validate_file(file)

    resource_type = "image" if ext in ["jpg", "jpeg", "png", "pdf"] else "raw"
    upload_url = f"{CLOUDINARY_BASE_URL}/{resource_type}/upload"

    folder = f"loan-management/users/{user_id}/loans/{loan_id}/{doc_type}"
    timestamp = int(time.time())

    # 🔐 SIGNATURE (THIS IS THE KEY)
    string_to_sign = f"folder={folder}&timestamp={timestamp}"
    signature = hashlib.sha1(
        (string_to_sign + CLOUD_API_SECRET).encode()
    ).hexdigest()

    response = requests.post(
        upload_url,
        files={"file": file.file},
        data={
            "api_key": CLOUD_API_KEY,
            "timestamp": timestamp,
            "folder": folder,
            "signature": signature,
            # "access_mode": "public",  
        },
        verify=False,   # ✅ REQUIRED ON UST LAPTOP
        timeout=60,
    )

    if response.status_code != 200:
        raise HTTPException(
            500, f"Cloudinary upload failed: {response.text}"
        )

    result = response.json()

    return {
        "url": result["secure_url"],
        "public_id": result["public_id"],
        "resource_type": resource_type,
        "bytes": result.get("bytes"),
        "format": result.get("format"),
    }
