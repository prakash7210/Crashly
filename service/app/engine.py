"""Explainable local ML helpers for Cashly Financial Intelligence."""
from collections import Counter, defaultdict
from datetime import date
from math import log, sqrt
import re

TRAINING_EXAMPLES = {
    "Food": ["grocery supermarket vegetables fruits restaurant cafe lunch dinner swiggy zomato kitchen bakery"],
    "Shopping": ["amazon flipkart clothes shoes electronics fashion furniture store"],
    "Travel": ["uber ola taxi metro bus train flight fuel petrol parking hotel"],
    "Bills": ["electricity water internet wifi mobile recharge rent gas bill insurance subscription"],
    "Healthcare": ["doctor pharmacy hospital medicine clinic dentist health lab test"],
    "Education": ["course college school book tuition udemy exam stationery"],
    "Entertainment": ["netflix movie game spotify concert theatre streaming"],
}

def words(text: str) -> list[str]: return re.findall(r"[a-z]+", text.lower())

def suggest_category(description: str) -> tuple[str, int]:
    """Classify a description with a multinomial Naive Bayes model."""
    tokens = words(description)
    if not tokens: return "Other", 0
    vocabulary = {token for samples in TRAINING_EXAMPLES.values() for sample in samples for token in words(sample)}
    scores = {}
    for category, samples in TRAINING_EXAMPLES.items():
        counts = Counter(token for sample in samples for token in words(sample))
        total = sum(counts.values())
        scores[category] = sum(log((counts[token] + 1) / (total + len(vocabulary))) for token in tokens)
    winner = max(scores, key=scores.get)
    matches = sum(token in " ".join(TRAINING_EXAMPLES[winner]) for token in tokens)
    return winner, min(99, max(35, round(45 + matches * 18)))

def add_months(start: date, amount: int) -> date:
    index = start.year * 12 + start.month - 1 + amount
    return date(index // 12, index % 12 + 1, 1)

def monthly_expense_series(transactions: list[dict]) -> list[tuple[str, float]]:
    """A continuous monthly series, including zero-spend months."""
    totals: dict[str, float] = defaultdict(float)
    for row in transactions:
        if row["kind"] == "expense": totals[row["date"][:7]] += float(row["amount"])
    if not totals: return []
    first, last = date.fromisoformat(min(totals) + "-01"), date.fromisoformat(max(totals) + "-01")
    series, current = [], first
    while current <= last:
        key = current.isoformat()[:7]
        series.append((key, totals[key]))
        current = add_months(current, 1)
    return series

def predict_next_month(transactions: list[dict]) -> dict:
    """Use a forecast only when enough monthly history supports one."""
    values = [amount for _, amount in monthly_expense_series(transactions)]
    if len(values) < 3:
        return {"available": False, "amount": None, "annual_projection": None, "method": "At least three months with expense records are needed before a forecast is shown.", "months_used": len(values), "confidence": "Insufficient data"}
    x_mean, y_mean = (len(values)-1)/2, sum(values)/len(values)
    slope = sum((i-x_mean)*(value-y_mean) for i,value in enumerate(values)) / (sum((i-x_mean)**2 for i in range(len(values))) or 1)
    trend = max(0, y_mean + slope * len(values))
    recent = values[-3:]
    weights = [1, 2, 3]
    weighted = sum(value*weight for value,weight in zip(recent,weights)) / sum(weights)
    prediction, method = .55*weighted + .45*trend, "A blended weighted-average and linear-regression estimate based on your recorded expenses."
    prediction = round(max(0, prediction), 2)
    average = sum(values) / len(values)
    variation = sqrt(sum((value-average)**2 for value in values) / len(values)) / average if average else 0
    confidence = "Higher" if len(values) >= 9 and variation <= .35 else "Moderate" if len(values) >= 6 and variation <= .65 else "Lower"
    return {"available": True, "amount": prediction, "annual_projection": round(prediction*12, 2), "method": method, "months_used": len(values), "confidence": confidence}

def median(values: list[float]) -> float:
    ordered = sorted(values); middle = len(ordered)//2
    return ordered[middle] if len(ordered)%2 else (ordered[middle-1]+ordered[middle])/2

def detect_anomalies(transactions: list[dict]) -> list[dict]:
    """Robustly compare each expense with prior records in its category."""
    history: dict[str, list[float]] = defaultdict(list); findings = []
    expenses = sorted((row for row in transactions if row["kind"] == "expense"), key=lambda row: row["date"])
    for row in expenses:
        previous, amount = history[row["category"]], float(row["amount"])
        if len(previous) >= 4:
            typical = median(previous); mad = median([abs(value-typical) for value in previous])
            if amount > typical + max(typical*.35, mad*2.5):
                findings.append({"id":row["id"],"category":row["category"],"amount":amount,"reason":f"{amount:,.0f} is above your usual {row['category']} range (typical {typical:,.0f})."})
        previous.append(amount)
    return sorted(findings, key=lambda item:item["amount"], reverse=True)[:5]

def classify_expenses(transactions: list[dict]) -> list[dict]:
    """Return a useful recommendation for every expense in the selected period."""
    output = []
    expenses = sorted((row for row in transactions if row["kind"] == "expense"), key=lambda row: row["date"], reverse=True)
    for row in expenses:
        suggested, confidence = suggest_category(row.get("description", "")); current = row["category"]
        has_evidence = confidence >= 70
        if not row.get("description"):
            suggested, message = None, "No assumption made: add a short description for a recommendation."
        elif not has_evidence:
            suggested, message = None, "No confident recommendation from the available words; keep or review this category manually."
        elif suggested == current:
            message = "The selected category is supported by the transaction description."
        else:
            message = f"Review {suggested}; the description contains words usually linked to that category."
        output.append({"id":row["id"],"description":row.get("description") or "No description","current":current,"suggested":suggested,"confidence":confidence if has_evidence else 0,"message":message,"amount":float(row["amount"]),"date":row["date"]})
    return output

def analyse(transactions: list[dict], budgets: list[dict], period_label: str = "All history") -> dict:
    income = sum(float(row["amount"]) for row in transactions if row["kind"] == "income")
    expenses = sum(float(row["amount"]) for row in transactions if row["kind"] == "expense")
    months = max(1, len(monthly_expense_series(transactions))); surplus = income-expenses
    monthly_income, monthly_expense = income/months, expenses/months
    monthly_surplus = max(0, monthly_income-monthly_expense)
    budget_score = 100
    for budget in budgets:
        if budget["limit_amount"]:
            ratio = budget["spent"]/budget["limit_amount"]
            budget_score -= 18 if ratio > 1 else 8 if ratio > .8 else 0
    savings_rate = surplus/income*100 if income else 0
    score = max(0, min(100, round(35+min(35,max(0,savings_rate))+min(30,budget_score*.3))))
    note = "Great consistency — keep protecting your savings." if score >= 75 else "A few small adjustments can improve your financial balance." if score >= 50 else "Start with one budget and a small monthly saving target."
    has_income = income > 0
    recommended = round(min(monthly_surplus, max(0,monthly_income*.20)), 2) if has_income else None
    quality = "Strong" if months >= 9 and len(transactions) >= 18 else "Developing" if months >= 3 and len(transactions) >= 6 else "Limited"
    return {"period":{"label":period_label,"months_analysed":months,"income":round(income,2),"expenses":round(expenses,2),"net":round(surplus,2),"average_monthly_income":round(monthly_income,2),"average_monthly_expense":round(monthly_expense,2)},"prediction":predict_next_month(transactions),"category_suggestions":classify_expenses(transactions),"anomalies":detect_anomalies(transactions),"savings":{"available":has_income,"recommended":recommended,"annual_recommended":round(recommended*12,2) if recommended is not None else None,"reason":"A monthly target capped at 20% of recorded income and your actual monthly surplus." if has_income else "Add recorded income before a savings target is calculated."},"health":{"score":score,"note":note,"savings_rate":round(savings_rate,1),"scope":"Cash-flow score only; debt, investments, credit, and external accounts are not included."},"data_quality":{"level":quality,"transactions":len(transactions),"message":"More complete descriptions and several months of records make these estimates more reliable."}}
