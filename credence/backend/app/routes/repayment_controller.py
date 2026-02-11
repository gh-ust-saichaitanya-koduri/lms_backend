from datetime import date, datetime
from typing import List, Optional

from fastapi import APIRouter, HTTPException

from app.models.loan_applications import LoanApplication
from app.models.repayments import Repayment
from app.models.payments import Payment
from app.models.enums import LoanStatus


router = APIRouter(prefix="/api", tags=["Repayments"])


def _format_month_label(due_date: date) -> str:
    return due_date.strftime("%b %Y")


def _schedule_status(emi: Repayment, today: date, is_first_unpaid: bool) -> str:
    if emi.status.upper() == "PAID":
        return "paid"
    if emi.due_date < today:
        return "overdue"
    return "pending" if is_first_unpaid else "upcoming"


@router.get("/loans")
async def get_user_loans():
    loans = await LoanApplication.find_all().to_list()
    response = []

    for loan in loans:
        schedule = (
            await Repayment.find(Repayment.loan_id == str(loan.id))
            .sort(Repayment.installment_no)
            .to_list()
        )

        emi_amount = schedule[0].emi if schedule else 0
        unpaid = [r for r in schedule if r.status.upper() != "PAID"]
        remaining_emis = len(unpaid)

        if unpaid:
            outstanding_amount = unpaid[0].outstanding_balance
        elif schedule:
            outstanding_amount = 0
        else:
            outstanding_amount = loan.loan_amount

        end_date = schedule[-1].due_date.isoformat() if schedule else None

        status_map = {
            LoanStatus.CLOSED: "closed",
        }
        status = status_map.get(loan.status, "active")

        response.append(
            {
                "id": str(loan.id),
                "loanNumber": f"LN-{str(loan.id)[-6:]}",
                "loanType": loan.loan_type,
                "principalAmount": loan.loan_amount,
                "outstandingAmount": outstanding_amount,
                "emiAmount": emi_amount,
                "interestRate": loan.interest_rate,
                "tenure": loan.tenure_months,
                "remainingEmis": remaining_emis,
                "startDate": loan.created_at.isoformat(),
                "endDate": end_date,
                "status": status,
            }
        )

    return {"success": True, "data": response}


@router.get("/loans/{loan_id}")
async def get_loan_by_id(loan_id: str):
    loan = await LoanApplication.get(loan_id)
    if not loan:
        raise HTTPException(status_code=404, detail="Loan not found")

    schedule = (
        await Repayment.find(Repayment.loan_id == str(loan.id))
        .sort(Repayment.installment_no)
        .to_list()
    )
    emi_amount = schedule[0].emi if schedule else 0
    unpaid = [r for r in schedule if r.status.upper() != "PAID"]
    remaining_emis = len(unpaid)
    outstanding_amount = unpaid[0].outstanding_balance if unpaid else 0
    end_date = schedule[-1].due_date.isoformat() if schedule else None

    status_map = {
        LoanStatus.CLOSED: "closed",
    }
    status = status_map.get(loan.status, "active")

    return {
        "success": True,
        "data": {
            "id": str(loan.id),
            "loanNumber": f"LN-{str(loan.id)[-6:]}",
            "loanType": loan.loan_type,
            "principalAmount": loan.loan_amount,
            "outstandingAmount": outstanding_amount,
            "emiAmount": emi_amount,
            "interestRate": loan.interest_rate,
            "tenure": loan.tenure_months,
            "remainingEmis": remaining_emis,
            "startDate": loan.created_at.isoformat(),
            "endDate": end_date,
            "status": status,
        },
    }


@router.get("/repayments/schedule/{loan_id}")
async def get_emi_schedule(loan_id: str):
    schedule = (
        await Repayment.find(Repayment.loan_id == loan_id)
        .sort(Repayment.installment_no)
        .to_list()
    )

    today = date.today()
    first_unpaid_found = False
    response = []

    for emi in schedule:
        is_first_unpaid = False
        if emi.status.upper() != "PAID" and not first_unpaid_found:
            is_first_unpaid = True
            first_unpaid_found = True

        response.append(
            {
                "id": str(emi.id),
                "loanId": emi.loan_id,
                "installmentNumber": emi.installment_no,
                "month": _format_month_label(emi.due_date),
                "dueDate": emi.due_date.isoformat(),
                "emiAmount": emi.emi,
                "principalAmount": emi.principal,
                "interestAmount": emi.interest,
                "status": _schedule_status(emi, today, is_first_unpaid),
                "paidDate": emi.paid_at.isoformat() if emi.paid_at else None,
                "paidAmount": emi.paid_amount,
            }
        )

    return {"success": True, "data": response}


@router.get("/repayments/history/{loan_id}")
async def get_payment_history(loan_id: str):
    payments = (
        await Payment.find(Payment.loan_id == loan_id)
        .sort(-Payment.created_at)
        .to_list()
    )

    response = []
    for payment in payments:
        response.append(
            {
                "id": str(payment.id),
                "loanId": payment.loan_id,
                "transactionId": payment.transaction_id or payment.razorpay_payment_id,
                "razorpayOrderId": payment.razorpay_order_id,
                "razorpayPaymentId": payment.razorpay_payment_id,
                "paymentDate": (payment.payment_date or payment.created_at).isoformat(),
                "amount": payment.amount,
                "paymentMethod": payment.method,
                "status": payment.status.lower(),
                "receiptUrl": payment.receipt_url,
            }
        )

    return {"success": True, "data": response}
