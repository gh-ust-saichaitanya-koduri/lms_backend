from fastapi import FastAPI
from app.core.database import init_db
from app.routes import auth_controller, admin_controller, loan_controller
from app.routes.ops_controller import router as ops_router
from app.routes.admin_controller import router as admin_router
app = FastAPI(title="Loan Management System")

@app.on_event("startup")
async def start_db():
    await init_db()

app.include_router(auth_controller.router, prefix="/auth", tags=["Auth"])
app.include_router(admin_controller.router, prefix="/admin", tags=["Admin"])
app.include_router(loan_controller.router, prefix="/loans", tags=["Loans"])
app.include_router(ops_router)

app.include_router(admin_router, prefix="/admin", tags=["Admin"])