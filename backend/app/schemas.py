from datetime import date
from decimal import Decimal
from pydantic import BaseModel, EmailStr, Field


class RegisterInput(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    email: EmailStr
    password: str = Field(min_length=8, max_length=72)


class LoginInput(BaseModel):
    email: EmailStr
    password: str


class TransactionInput(BaseModel):
    kind: str = Field(pattern="^(income|expense)$")
    amount: Decimal = Field(gt=0, max_digits=12, decimal_places=2)
    category: str = Field(min_length=2, max_length=60)
    description: str = Field(default="", max_length=160)
    date: date


class BudgetInput(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    limit_amount: Decimal = Field(gt=0, max_digits=12, decimal_places=2)
    category: str | None = Field(default=None, max_length=60)
    month: str = Field(pattern=r"^\d{4}-(0[1-9]|1[0-2])$")


class GoalInput(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    target_amount: Decimal = Field(gt=0, max_digits=12, decimal_places=2)
    saved_amount: Decimal = Field(default=0, ge=0, max_digits=12, decimal_places=2)
    target_date: date | None = None
