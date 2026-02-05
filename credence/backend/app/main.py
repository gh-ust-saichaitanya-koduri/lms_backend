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
        ],
    )

    await create_initial_admin()
    yield


app = FastAPI(title=settings.app_name, lifespan=lifespan)

app.include_router(auth_router, prefix="/auth")
app.include_router(loan_router, prefix="/loans")
app.include_router(ops_router, prefix="/ops")
app.include_router(admin_router, prefix="/admin")
