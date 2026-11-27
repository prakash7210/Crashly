from calendar import monthrange
from datetime import date
from decimal import Decimal
from io import StringIO
import csv
import json
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
from fastapi import Depends, FastAPI, HTTPException, Response, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy import func, select
from sqlalchemy.orm.session import Session
from .core import create_token, hash_password, read_token, settings, verify_password
from .database import Base, engine, get_db
from .models import Budget, Goal, Transaction, User
from .schemas import BudgetInput, GoalInput, LoginInput, RegisterInput, TransactionInput

Base.metadata.create_all(bind=engine)
app = FastAPI(title="Cashly API", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=[settings.frontend_origin], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])
security = HTTPBearer()


def user_from_token(credentials: HTTPAuthorizationCredentials = Depends(security), db: Session = Depends(get_db)) -> User:
    try:
        user_id = read_token(credentials.credentials)
    except ValueError:
        raise HTTPException(status_code=401, detail="Your session has expired. Please sign in again.")
    user = db.get(User, user_id)
    if not user:
        raise HTTPException(status_code=401, detail="Account not found.")
    return user


def transaction_out(item: Transaction):
    return {"id": item.id, "kind": item.kind, "amount": float(item.amount), "category": item.category, "description": item.description, "date": item.date.isoformat()}


@app.get("/health")
def health(): return {"status": "ok"}


@app.post("/auth/register", status_code=201)
def register(data: RegisterInput, db: Session = Depends(get_db)):
    if db.scalar(select(User).where(User.email == data.email.lower())):
        raise HTTPException(409, "An account with this email already exists.")
    user = User(name=data.name.strip(), email=data.email.lower(), password_hash=hash_password(data.password))
    db.add(user); db.commit(); db.refresh(user)
    return {"token": create_token(user.id), "user": {"name": user.name, "email": user.email, "currency": user.currency}}


@app.post("/auth/login")
def login(data: LoginInput, db: Session = Depends(get_db)):
    user = db.scalar(select(User).where(User.email == data.email.lower()))
    if not user or not verify_password(data.password, user.password_hash):
        raise HTTPException(401, "Email or password is incorrect.")
    return {"token": create_token(user.id), "user": {"name": user.name, "email": user.email, "currency": user.currency}}


@app.get("/me")
def me(user: User = Depends(user_from_token)):
    return {"name": user.name, "email": user.email, "currency": user.currency}


@app.get("/transactions")
def list_transactions(kind: str | None = None, query: str = "", db: Session = Depends(get_db), user: User = Depends(user_from_token)):
    statement = select(Transaction).where(Transaction.user_id == user.id)
    if kind in ("income", "expense"): statement = statement.where(Transaction.kind == kind)
    if query.strip(): statement = statement.where((Transaction.description.ilike(f"%{query.strip()}%")) | (Transaction.category.ilike(f"%{query.strip()}%")))
    records = db.scalars(statement.order_by(Transaction.date.desc(), Transaction.id.desc())).all()
    return [transaction_out(row) for row in records]


@app.post("/transactions", status_code=201)
def create_transaction(data: TransactionInput, db: Session = Depends(get_db), user: User = Depends(user_from_token)):
    row = Transaction(user_id=user.id, **data.model_dump())
    db.add(row); db.commit(); db.refresh(row)
    return transaction_out(row)


@app.put("/transactions/{item_id}")
def update_transaction(item_id: int, data: TransactionInput, db: Session = Depends(get_db), user: User = Depends(user_from_token)):
    row = db.scalar(select(Transaction).where(Transaction.id == item_id, Transaction.user_id == user.id))
    if not row: raise HTTPException(404, "Transaction not found.")
    for key, value in data.model_dump().items(): setattr(row, key, value)
    db.commit(); db.refresh(row); return transaction_out(row)


@app.delete("/transactions/{item_id}", status_code=204)
def delete_transaction(item_id: int, db: Session = Depends(get_db), user: User = Depends(user_from_token)):
    row = db.scalar(select(Transaction).where(Transaction.id == item_id, Transaction.user_id == user.id))
    if not row: raise HTTPException(404, "Transaction not found.")
    db.delete(row); db.commit()


@app.get("/budgets")
def list_budgets(db: Session = Depends(get_db), user: User = Depends(user_from_token)):
    budgets = db.scalars(select(Budget).where(Budget.user_id == user.id).order_by(Budget.month.desc())).all()
    output = []
    for budget in budgets:
        start = date.fromisoformat(budget.month + "-01")
        end = date(start.year, start.month, monthrange(start.year, start.month)[1])
        stmt = select(func.coalesce(func.sum(Transaction.amount), 0)).where(Transaction.user_id == user.id, Transaction.kind == "expense", Transaction.date.between(start, end))
        if budget.category: stmt = stmt.where(Transaction.category == budget.category)
        spent = Decimal(db.scalar(stmt) or 0)
        output.append({"id": budget.id, "name": budget.name, "category": budget.category, "month": budget.month, "limit_amount": float(budget.limit_amount), "spent": float(spent)})
    return output


@app.post("/budgets", status_code=201)
def create_budget(data: BudgetInput, db: Session = Depends(get_db), user: User = Depends(user_from_token)):
    row = Budget(user_id=user.id, **data.model_dump()); db.add(row); db.commit(); db.refresh(row)
    return {"id": row.id}


@app.delete("/budgets/{item_id}", status_code=204)
def delete_budget(item_id: int, db: Session = Depends(get_db), user: User = Depends(user_from_token)):
    row = db.scalar(select(Budget).where(Budget.id == item_id, Budget.user_id == user.id))
    if not row: raise HTTPException(404, "Budget not found.")
    db.delete(row); db.commit()


@app.get("/goals")
def list_goals(db: Session = Depends(get_db), user: User = Depends(user_from_token)):
    rows = db.scalars(select(Goal).where(Goal.user_id == user.id, Goal.active == True)).all()
    return [{"id": x.id, "name": x.name, "target_amount": float(x.target_amount), "saved_amount": float(x.saved_amount), "target_date": x.target_date.isoformat() if x.target_date else None} for x in rows]


@app.post("/goals", status_code=201)
def create_goal(data: GoalInput, db: Session = Depends(get_db), user: User = Depends(user_from_token)):
    if data.saved_amount > data.target_amount: raise HTTPException(422, "Saved amount cannot be higher than the target.")
    row = Goal(user_id=user.id, **data.model_dump()); db.add(row); db.commit(); db.refresh(row); return {"id": row.id}


@app.post("/goals/{item_id}/contribute")
def contribute(item_id: int, amount: Decimal, db: Session = Depends(get_db), user: User = Depends(user_from_token)):
    if amount <= 0: raise HTTPException(422, "Contribution must be positive.")
    row = db.scalar(select(Goal).where(Goal.id == item_id, Goal.user_id == user.id))
    if not row: raise HTTPException(404, "Goal not found.")
    row.saved_amount = min(row.target_amount, row.saved_amount + amount); db.commit()
    return {"saved_amount": float(row.saved_amount)}


@app.delete("/goals/{item_id}", status_code=204)
def delete_goal(item_id: int, db: Session = Depends(get_db), user: User = Depends(user_from_token)):
    row = db.scalar(select(Goal).where(Goal.id == item_id, Goal.user_id == user.id))
    if not row: raise HTTPException(404, "Goal not found.")
    db.delete(row); db.commit()


@app.get("/dashboard")
def dashboard(db: Session = Depends(get_db), user: User = Depends(user_from_token)):
    rows = db.scalars(select(Transaction).where(Transaction.user_id == user.id).order_by(Transaction.date.desc())).all()
    income = sum((x.amount for x in rows if x.kind == "income"), Decimal(0))
    expenses = sum((x.amount for x in rows if x.kind == "expense"), Decimal(0))
    categories: dict[str, Decimal] = {}
    for x in rows:
        if x.kind == "expense": categories[x.category] = categories.get(x.category, Decimal(0)) + x.amount
    return {"income": float(income), "expenses": float(expenses), "balance": float(income-expenses), "recent": [transaction_out(x) for x in rows[:5]], "categories": [{"name": k, "amount": float(v)} for k,v in sorted(categories.items(), key=lambda item: item[1], reverse=True)]}


def selected_period(months: str) -> tuple[date | None, str]:
    if months == "all":
        return None, "All history"
    try:
        total_months = int(months)
        if not 1 <= total_months <= 120: raise ValueError
    except ValueError:
        raise HTTPException(422, "Choose a period from 1 to 120 months, or use 'all'.")
    index = date.today().year * 12 + date.today().month - total_months
    start = date(index // 12, index % 12 + 1, 1)
    label = f"{total_months} month" if total_months == 1 else f"{total_months} months"
    if total_months % 12 == 0:
        years = total_months // 12
        label = f"{years} year" if years == 1 else f"{years} years"
    return start, label


@app.get("/insights")
def insights(months: str = "12", db: Session = Depends(get_db), user: User = Depends(user_from_token)):
    """Send only this user's records to the local ML service for analysis."""
    start, period_label = selected_period(months)
    statement = select(Transaction).where(Transaction.user_id == user.id)
    if start: statement = statement.where(Transaction.date >= start)
    transactions = db.scalars(statement).all()
    budgets = db.scalars(select(Budget).where(Budget.user_id == user.id)).all()
    budget_data = []
    for budget in budgets:
        start = date.fromisoformat(budget.month + "-01")
        end = date(start.year, start.month, monthrange(start.year, start.month)[1])
        stmt = select(func.coalesce(func.sum(Transaction.amount), 0)).where(Transaction.user_id == user.id, Transaction.kind == "expense", Transaction.date.between(start, end))
        if budget.category: stmt = stmt.where(Transaction.category == budget.category)
        budget_data.append({"limit_amount": float(budget.limit_amount), "spent": float(db.scalar(stmt) or 0)})
    try:
        payload = json.dumps({"transactions": [transaction_out(x) for x in transactions], "budgets": budget_data, "period_label": period_label}).encode("utf-8")
        request = Request(settings.financial_intelligence_url + "/analyse", data=payload, headers={"Content-Type": "application/json"})
        with urlopen(request, timeout=8) as response:
            return json.loads(response.read().decode("utf-8"))
    except (HTTPError, URLError, TimeoutError, json.JSONDecodeError):
        raise HTTPException(503, "The ML service is not running. Start it with the command in README.md.")


@app.get("/reports/transactions.csv")
def export_csv(db: Session = Depends(get_db), user: User = Depends(user_from_token)):
    rows = db.scalars(select(Transaction).where(Transaction.user_id == user.id).order_by(Transaction.date.desc())).all()
    file = StringIO(); writer = csv.writer(file); writer.writerow(["Date", "Type", "Category", "Description", "Amount"])
    for x in rows: writer.writerow([x.date, x.kind, x.category, x.description, x.amount])
    return Response(file.getvalue(), media_type="text/csv", headers={"Content-Disposition": "attachment; filename=cashly-transactions.csv"})
