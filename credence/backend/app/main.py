from dotenv import load_dotenv
import os

load_dotenv()

print(f"DEBUG: Loaded MAIL_USERNAME = {os.getenv('MAIL_USERNAME')}")

from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.core.database import init_db
from scripts.seed_admin import create_initial_admin 
from app.routes import auth_controller, admin_controller, loan_controller, operations_controller

@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    await create_initial_admin()
    yield

app = FastAPI(
    title="Loan Management System",
    lifespan=lifespan
)


app.include_router(auth_controller.router, prefix="/auth", tags=["Auth"])
app.include_router(admin_controller.router, prefix="/admin", tags=["Admin"])
app.include_router(operations_controller.router, prefix="/operations", tags=["Operations"])
app.include_router(loan_controller.router, prefix="/loans", tags=["Loans"])

@app.get("/")
async def root():
    return {"message": "Loan Management System API is running"}
