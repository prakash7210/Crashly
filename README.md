# Cashly

Cashly is a simple personal-finance manager built for learning. It lets each user manage income and expenses, budgets and savings goals in one responsive dashboard.

## Run locally

### 1. Set up MySQL

Start your local MySQL server. In MySQL Workbench, connect using the root credentials that already work in Workbench, open a SQL tab, and run this once:

```sql
CREATE DATABASE IF NOT EXISTS cashly CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER IF NOT EXISTS 'cashly_app'@'localhost' IDENTIFIED BY 'CashlyPass123';
GRANT ALL PRIVILEGES ON cashly.* TO 'cashly_app'@'localhost';
FLUSH PRIVILEGES;
```

Then replace the complete contents of `.env` in the project root with this. You may change `CashlyPass123`, but use the same value in both MySQL Workbench SQL and `.env`.

```env
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_DATABASE=cashly
MYSQL_USER=cashly_app
MYSQL_PASSWORD=CashlyPass123
JWT_SECRET=replace_this_with_a_long_random_private_value
FRONTEND_ORIGIN=http://localhost:5173
```

Do not add quotation marks. Passwords containing `@`, `:`, `#`, spaces, or other special characters work safely because Cashly encodes them automatically.

### 2. Start the API

```powershell
cd backend
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
uvicorn app.main:app --reload
```

The API runs at `http://127.0.0.1:8000`; interactive API documentation is at `/docs`.

### 3. Start the web app

```powershell
cd frontend
npm.cmd install
npm.cmd run dev
```

Open the address Vite prints (normally `http://localhost:5173`). The first registered user can immediately start adding records.

### 4. Start the Financial Intelligence service

Open one more PowerShell terminal:

```powershell
cd ml_service
python -m pip install -r requirements.txt
python -m uvicorn --app-dir ml_service app.main:app --reload --port 8001
```

Open **Financial Intelligence** in Cashly to see five explainable ML features: an expense forecast, smart category suggestions, unusual-spending detection, savings guidance, and a financial health score. Choose this month, 3/6 months, 1–3 years, all history, or enter a custom 1–120 month period. The dashboard calculates the selected period’s totals, monthly averages, next-month forecast, annual forecast, and annual savings target. The service runs locally and receives only the currently signed-in user's records from the backend.

## Configuration

Cashly uses local MySQL only. It does not use SQLite, Redis, or an application cache. Keep `.env` private; it is already excluded from Git. Copy `.env.example` if you need to recreate it.

## Project structure

- `frontend/` — React + TypeScript responsive UI
- `backend/` — FastAPI modular API, database models and security

Money is stored as exact decimal values; production deployments should use PostgreSQL and set a strong `JWT_SECRET`.
