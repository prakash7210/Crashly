from fastapi import FastAPI
from pydantic import BaseModel
from .engine import analyse

app = FastAPI(title="Financial Intelligence Service", version="1.0.0")


class AnalyseRequest(BaseModel):
    transactions: list[dict]
    budgets: list[dict] = []
    period_label: str = "All history"


@app.get("/health")
def health():
    return {"status": "ok", "service": "financial-intelligence"}


@app.post("/analyse")
def run_analysis(data: AnalyseRequest):
    return analyse(data.transactions, data.budgets, data.period_label)
