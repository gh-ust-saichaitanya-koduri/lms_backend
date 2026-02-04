from beanie import Document, Link
from decimal import Decimal
from datetime import datetime
from .applications import Application
from .users import InternalUser

class Repayment(Document):
    application: Link[Application]
    amount: Decimal
    due_date: datetime
    status: str = "DUE"
    class Settings:
        name = "repayments"

class CollectionException(Document):
    repayment: Link[Repayment]
    reason: str
    class Settings:
        name = "collections_exceptions"

class CreditDecisionLog(Document):
    application: Link[Application]
    decision: str
    decider: Link[InternalUser]
    class Settings:
        name = "credit_decision_logs"

