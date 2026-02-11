from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI
from contextlib import asynccontextmanager

from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie

from app.core.config import settings
from app.models.users import User, InternalUser
from app.models.loan_applications import LoanApplication
from app.models.repayments import Repayment
from app.models.applications import BankAccount

from app.routes.auth_controller import router as auth_router
from app.routes.loan_controller import router as loan_router
from app.routes.ops_controller import router as ops_router
from app.routes.admin_controller import router as admin_router
from scripts.seed_admin import create_initial_admin
from app.models.documents import DocumentUpload
from app.models.payments import Payment
from app.routes import payment_controller
from app.routes import repayment_controller



from fastapi.middleware.cors import CORSMiddleware

from app.core.database import init_db
from scripts.seed_admin import create_initial_admin
from app.routes import (
    auth_controller,
    admin_controller,
    loan_controller,
    operations_controller,
    document_controller,
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    client = AsyncIOMotorClient(settings.mongodb_url)
    db = client[settings.db_name]

    await init_beanie(
        database=db,
        document_models=[
            User,
            InternalUser,
            LoanApplication,
            Repayment,
            BankAccount,
            DocumentUpload,
            Payment,
        ],
    )

    await create_initial_admin()
    yield



app = FastAPI(title=settings.app_name, lifespan=lifespan)


# ✅ ADD THIS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router, prefix="/auth")
app.include_router(loan_router, prefix="/loans")
app.include_router(ops_router, prefix="/ops")
app.include_router(admin_router, prefix="/admin")
app.include_router(document_controller.router)
app.include_router(payment_controller.router)
app.include_router(repayment_controller.router)

@app.get("/")
async def root():
    return {"message": "Loan Management System API is running"}

