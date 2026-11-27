# Smart Personal Finance Manager

## Complete A-to-Z Full-Stack Project Blueprint

**Project type:** Responsive, interactive, multi-user personal finance
web application\
**Frontend:** React + TypeScript\
**Backend:** Python + FastAPI\
**Architecture:** Microservices-oriented, containerized\
**Database:** PostgreSQL (recommended)\
**Optional analytics store/cache:** Redis\
**Primary audience:** Students, employees, freelancers and individuals
who want to track their money\
**Project level:** Intermediate full-stack project, with optional
advanced features

------------------------------------------------------------------------

# 1. Executive Summary

The **Smart Personal Finance Manager (SPFM)** is a responsive web
application that helps people record income and expenses, create
budgets, monitor savings goals, review spending patterns and generate
financial reports.

Each user has a private account and can only access their own financial
data. The application presents important information through a
dashboard, charts, filters, notifications and downloadable reports.

The first release should focus on reliable financial record-keeping.
Predictive analytics and AI recommendations should be added only after
the core application, calculations, security and tests are working
correctly.

## 1.1 Problem Statement

People often record transactions in notebooks, spreadsheets or multiple
applications. This makes it difficult to see total spending, compare
income with expenses, stay within a budget and measure progress towards
savings goals.

SPFM provides one secure place to manage these activities and understand
personal cash flow.

## 1.2 Project Objectives

1.  Provide a simple way to record income and expenses.
2.  Show current financial position and cash flow.
3.  Help users create monthly and category-wise budgets.
4.  Track progress towards savings goals.
5.  Identify spending patterns using charts and reports.
6.  Provide useful reminders and budget alerts.
7.  Work smoothly on mobile phones, tablets, laptops and desktops.
8.  Protect users' financial data through authentication, authorization
    and secure storage.

## 1.3 Project Scope

### Included in the core release

-   Registration, login, logout and profile management.
-   Income and expense CRUD operations.
-   Categories and transaction history.
-   Dashboard with balance, income and expense summaries.
-   Monthly and category-wise budgets.
-   Savings goals and contributions.
-   Search, sorting, filters and pagination.
-   Charts and date-range reports.
-   In-app notifications.
-   CSV export and accessible responsive UI.

### Optional future scope

-   Recurring transactions.
-   Bill reminders.
-   Multiple wallets or accounts.
-   Multiple currencies.
-   Receipt upload and OCR.
-   Bank statement import.
-   Spending forecasts and unusual-spending flags.
-   AI assistant that answers questions using the user's own records.
-   Progressive Web App (PWA) installation and offline draft entry.

### Explicitly out of scope for the initial student project

-   Direct bank-account access or payment initiation.
-   Investment execution or personalized investment advice.
-   Tax filing or guaranteed tax calculations.
-   Credit scoring or loan approval.
-   Storing bank passwords, card numbers, CVVs or banking PINs.

------------------------------------------------------------------------

# 2. Users and Roles

## 2.1 Roles

  -----------------------------------------------------------------------
  Role                                Permissions
  ----------------------------------- -----------------------------------
  Visitor                             View public landing page, register
                                      or log in

  Registered user                     Manage only their own profile and
                                      financial records

  Support/admin (optional)            Manage application-level settings
                                      and support requests; should not
                                      automatically have access to
                                      private transaction details
  -----------------------------------------------------------------------

For a college project, implement **Visitor** and **Registered user**
first. Add a tightly restricted admin role only if there is a genuine
operational need.

## 2.2 Main User Journey

1.  User opens the application on any device.
2.  User registers or signs in.
3.  User reaches the dashboard.
4.  User adds income and expense transactions.
5.  User creates a monthly budget and savings goal.
6.  Dashboard totals and charts update from saved records.
7.  User reviews a report, filters transactions or exports a CSV.
8.  User receives a budget warning when a configured threshold is
    reached.

------------------------------------------------------------------------

# 3. Technology Stack

The following stack is practical for a student project and supports a
microservices-style design without requiring an unnecessarily
complicated infrastructure.

## 3.1 Recommended Stack

  -----------------------------------------------------------------------
  Layer                   Technology              Why it is used
  ----------------------- ----------------------- -----------------------
  Frontend                React + TypeScript +    Component-based,
                          Vite                    maintainable
                                                  interactive UI

  Routing                 React Router            Client-side page
                                                  navigation

  Server state            TanStack Query          API caching, loading
                                                  states and refetching

  Forms                   React Hook Form + Zod   Form handling and
                                                  validation

  Styling                 Tailwind CSS            Responsive design
                                                  system

  Accessible components   shadcn/ui or Radix UI   Reusable dialogs,
                                                  menus, tabs and
                                                  controls

  Charts                  Recharts                Dashboard charts

  Icons                   Lucide React            Consistent icons

  HTTP client             Axios or Fetch          Communicate with
                                                  backend APIs

  Backend                 Python + FastAPI        Typed, high-performance
                                                  REST APIs

  Data validation         Pydantic                Validate request and
                                                  response data

  ORM                     SQLAlchemy 2.x          Python database access

  Migrations              Alembic                 Version and apply
                                                  schema changes

  Main database           PostgreSQL              Relational financial
                                                  data and transactions

  Cache / message broker  Redis                   Caching, rate limiting
                                                  and lightweight queues

  Background jobs         Celery or ARQ           Scheduled reports and
                          (optional)              reminders

  Authentication          OAuth2 password flow /  Authenticated API
                          JWT                     access

  Password hashing        Argon2id via a          Secure password hashing
                          maintained library      

  API documentation       FastAPI OpenAPI /       Explore and test APIs
                          Swagger UI              

  Testing                 Pytest, HTTPX, Vitest,  Backend, frontend and
                          React Testing Library,  end-to-end tests
                          Playwright              

  Containers              Docker + Docker Compose Reproducible local
                                                  environment

  CI                      GitHub Actions          Automated linting and
                                                  tests

  Frontend hosting        Vercel or static        Publish React app
                          hosting                 

  Backend hosting         Render, Railway or a    Run Python services
                          cloud VM                

  Database hosting        Managed PostgreSQL      Persistent production
                                                  database

  Observability           Structured logs;        Troubleshooting and
                          optional OpenTelemetry  monitoring
  -----------------------------------------------------------------------

**Currency recommendation:** Start with one user-selected currency, such
as INR, and store monetary values as integer minor units (paise) or
exact decimal values. Never use binary floating-point values for money
calculations. Store the currency code with each transaction.

## 3.2 Why PostgreSQL?

-   Strong relational constraints and transaction support.
-   Suitable for users, transactions, budgets and goals.
-   Exact `NUMERIC` values are available when decimal storage is chosen.
-   Supports indexes, date queries and reporting.
-   Can enforce data integrity at the database level.

SQLite is acceptable for a very small prototype, but PostgreSQL is a
better target for a multi-user application.

## 3.3 Suggested Dependencies

### Frontend

-   `react`
-   `react-dom`
-   `typescript`
-   `vite`
-   `react-router-dom`
-   `@tanstack/react-query`
-   `react-hook-form`
-   `zod`
-   `@hookform/resolvers`
-   `axios`
-   `recharts`
-   `tailwindcss`
-   `lucide-react`

### Python services

-   `fastapi`
-   `uvicorn[standard]`
-   `sqlalchemy`
-   `psycopg`
-   `alembic`
-   `pydantic-settings`
-   `python-jose` or another maintained JWT library
-   `argon2-cffi`
-   `httpx`
-   `pytest`
-   `redis` (if Redis is enabled)

Pin tested dependency versions in lock files or requirements files.
Review library maintenance and security advisories before deployment.

------------------------------------------------------------------------

# 4. Architecture: Microservices and Service Boundaries

## 4.1 Important Architecture Decision

Microservices introduce independent deployment, network communication,
monitoring and data consistency challenges. For a first implementation
or college project, the safest path is:

1.  Build a **modular monolith** first: one FastAPI application with
    clearly separated modules.
2.  Keep module boundaries and API contracts clean.
3.  Extract selected modules into separate services only when there is a
    clear reason.
4.  Run the services with Docker Compose locally.

This demonstrates microservices concepts while keeping the project
buildable. Do not split every CRUD feature into a separate service just
to increase the service count.

## 4.2 Target Architecture

``` text
                 MOBILE / TABLET / DESKTOP
                            |
                     React Web App
                            |
                      HTTPS / JSON
                            |
                   API Gateway / Proxy
                    (Nginx or gateway)
                            |
       +--------------------+--------------------+
       |                    |                    |
       v                    v                    v
 Authentication        Finance Service      Analytics Service
 Service                (FastAPI)             (FastAPI)
       |                    |                    |
       v                    v                    v
 Auth Database         Finance Database      Read models/cache
       |                    |                    |
       +--------------------+--------------------+
                            |
                       Event / Queue
                    (Redis / Celery optional)
                            |
                +-----------+-----------+
                |                       |
                v                       v
        Notification Service      Report Worker
                |                       |
                v                       v
         Notification store        CSV / PDF output
```

## 4.3 Suggested Services

  -----------------------------------------------------------------------
  Service                 Responsibility          Own data
  ----------------------- ----------------------- -----------------------
  API Gateway             Routes requests,        No business data
                          applies common limits   
                          and forwards traffic    

  Authentication Service  Registration, login,    Users and credentials
                          refresh/logout, user    
                          identity                

  Finance Service         Income, expenses,       Financial records
                          categories, budgets,    
                          savings goals           

  Analytics Service       Dashboard summaries,    Derived/read-only data
                          aggregates and trends   or cache

  Notification Service    In-app alerts and       Notifications and
                          reminder preferences    preferences

  Report Worker           Generate larger CSV/PDF Temporary job metadata
  (optional)              reports asynchronously  / file metadata
  -----------------------------------------------------------------------

### Service boundary rules

-   A service owns the data it writes.
-   Other services should use its API or published events rather than
    directly modifying its tables.
-   Each service validates the authenticated user identity and resource
    ownership.
-   Use stable, versioned API contracts.
-   For the first version, services may share one PostgreSQL server but
    should use separate schemas or clearly separated tables. A mature
    deployment can move to separate databases.
-   Do not duplicate passwords or credential data in the Finance
    Service.

## 4.4 Synchronous and Asynchronous Communication

**Synchronous REST calls:** Use for login, adding a transaction,
fetching budgets and loading the dashboard.

**Asynchronous events/jobs:** Use for non-blocking tasks such as monthly
report generation, reminders and analytics refresh.

Example event:

``` json
{
  "event_id": "uuid",
  "event_type": "expense.created",
  "user_id": "uuid",
  "transaction_id": "uuid",
  "occurred_at": "2026-11-26T10:30:00Z"
}
```

Consumers should be idempotent: processing the same event twice must not
create duplicate notifications or financial records.

For a small project, Redis-backed jobs are sufficient. A dedicated event
broker such as RabbitMQ can be a later extension.

------------------------------------------------------------------------

# 5. Functional Modules and Features

## 5.1 Authentication and Profile

**Features** - Register with name, email and password. - Login and
logout. - Secure password hashing. - Email verification (optional). -
Password reset flow (optional). - Access token and refresh-token
handling. - Profile details and preferred currency. - Session expiry and
logout from all devices (advanced).

**Validation** - Reject invalid email formats. - Enforce a sensible
password policy. - Never return password hashes from APIs. - Avoid
revealing whether an email is registered during password reset.

## 5.2 Dashboard

Display: - Total income for selected period. - Total expenses for
selected period. - Net cash flow. - Current budget usage. - Savings goal
progress. - Recent transactions. - Expense category breakdown. -
Income-versus-expense trend.

Provide date filters such as This month, Last month, Last 3 months and
Custom range.

**Calculation definitions** - Period income = sum of income transactions
in the selected period. - Period expenses = sum of expense transactions
in the selected period. - Net cash flow = period income − period
expenses. - Budget used % = eligible spending / budget limit × 100. -
Savings goal progress % = saved amount / target amount × 100.

Define whether transfers, refunds and excluded categories affect each
total. Document the rules and use them consistently.

## 5.3 Income Management

Fields: - Amount - Currency - Source/category - Transaction date -
Description - Account/wallet (optional) - Recurring flag (future)

Actions: - Create, view, edit and delete income. - Filter by date and
source. - Search descriptions. - Paginate large transaction lists.

## 5.4 Expense Management

Fields: - Amount - Currency - Category - Date - Merchant/payee
(optional) - Description - Payment method (optional; do not store card
credentials) - Receipt attachment (future)

Actions: - Add, edit, delete and view expenses. - Filter by category and
date range. - Search and sort. - Display category totals.

## 5.5 Categories

Starter income categories: - Salary - Freelance - Business - Interest -
Rental income - Other

Starter expense categories: - Food - Transport - Housing - Utilities -
Education - Healthcare - Shopping - Entertainment - Travel - Other

Allow users to create custom categories. Store category type (income or
expense) so an expense cannot accidentally use an income-only category.

## 5.6 Budget Management

Features: - Create a monthly overall budget. - Create category-specific
budgets. - Edit or archive budgets. - Show spent, remaining and
percentage used. - Warn at configurable thresholds, for example 80% and
100%. - Compare actual spending with budget.

Decide whether the overall budget and category budgets overlap. Do not
add both together when calculating total budget usage.

## 5.7 Savings Goals

Fields: - Goal name - Target amount - Current saved amount - Target date
(optional) - Currency - Status

Actions: - Create, edit and archive goals. - Add or reverse a
contribution. - Show progress and remaining amount. - Estimate required
monthly saving based on remaining time.

Savings contributions should be recorded as goal movements or
contributions, not silently counted as a new income transaction. This
avoids double-counting money.

## 5.8 Transaction History

Features: - Combined income and expense list. - Filters for type,
category and date. - Search by description. - Sort by date or amount. -
Pagination. - View transaction details. - CSV export.

## 5.9 Analytics and Reports

Reports: - Monthly income and expense summary. - Category-wise expense
breakdown. - Cash-flow trend. - Budget versus actual. - Savings-goal
progress. - Yearly overview.

Charts: - Line chart for cash-flow trends. - Bar chart for income versus
expenses. - Doughnut/pie chart for expense categories. - Progress bars
for budgets and goals.

Charts must have text labels or accessible summaries; do not communicate
meaning through color alone.

## 5.10 Notifications and Reminders

Examples: - Budget has reached 80%. - Budget limit has been exceeded. -
Savings goal target date is approaching. - Monthly report is ready. -
User-configured bill reminder.

Use in-app notifications first. Email or push notifications can be
optional extensions and require user consent and proper delivery
configuration.

------------------------------------------------------------------------

# 6. Interactive and Responsive Design

The application must work on **mobile, tablet, laptop and desktop**.
Design mobile-first rather than shrinking a desktop layout.

## 6.1 Responsive Breakpoints

Use Tailwind's defaults as a starting point, then test real layouts:

  ------------------------------------------------------------------------
  Screen                           Approximate width Layout
  --------------------- ---------------------------- ---------------------
  Small mobile                           320--480 px Single column,
                                                     compact cards, bottom
                                                     navigation or drawer

  Large mobile                           481--767 px One or two columns
                                                     where space allows

  Tablet                                768--1023 px Collapsible sidebar,
                                                     two-column dashboard

  Laptop                               1024--1279 px Sidebar and
                                                     multi-column content

  Desktop                          1280 px and above Full dashboard grid
                                                     and expanded tables
  ------------------------------------------------------------------------

Do not rely only on these breakpoints. Test content at intermediate
widths and with browser zoom.

## 6.2 Responsive Navigation

-   Desktop: persistent left sidebar.
-   Tablet: collapsible sidebar.
-   Mobile: hamburger menu or bottom navigation for primary sections.
-   Keep the current page and active navigation state obvious.
-   Ensure menus close after navigation and can be operated by keyboard.

## 6.3 Interactive UI Components

  Component                Interaction
  ------------------------ ------------------------------------------------------
  Summary cards            Click to open the relevant filtered transaction list
  Add transaction button   Opens a modal or dedicated form
  Forms                    Inline validation and clear error messages
  Charts                   Tooltips, legends and date filters
  Budget progress          Updates after transaction changes
  Search                   Debounced search with clear button
  Filters                  Apply, clear and display active filter chips
  Tables                   Sorting, pagination and mobile card layout
  Notifications            Mark as read and open related item
  Theme toggle             Light/dark mode
  Date range               Preset ranges and custom date picker
  Export                   Show progress and success/error state

## 6.4 Design Guidelines

-   Use a consistent spacing scale and typography.
-   Use clear labels and meaningful empty states.
-   Show loading skeletons while data loads.
-   Show success/error toast messages after actions.
-   Confirm destructive actions such as deleting a transaction.
-   Provide undo where practical.
-   Use accessible contrast and visible keyboard focus.
-   Make touch targets comfortably large (around 44 × 44 CSS pixels
    where practical).
-   Respect reduced-motion preferences.
-   Keep forms short and group related fields.
-   Use tables on wide screens and stacked transaction cards on narrow
    screens.

## 6.5 Suggested Visual Direction

A clean financial dashboard can use: - Neutral background. - One primary
brand color. - Green for positive cash flow, red for negative values,
but always include labels/icons. - Cards with clear hierarchy. - Simple
charts with readable legends. - Consistent currency formatting (for
example, ₹12,500.00).

------------------------------------------------------------------------

# 7. Page-by-Page Frontend Specification

  -----------------------------------------------------------------------
  Page                                Main UI elements
  ----------------------------------- -----------------------------------
  Landing                             Product summary, benefits, sign-up
                                      and login buttons

  Register                            Name, email, password, confirmation
                                      and validation

  Login                               Email, password, remember-session
                                      option if implemented

  Dashboard                           Summary cards, charts, recent
                                      transactions, period selector

  Income                              Add income form, filters and income
                                      list

  Expenses                            Add expense form, category
                                      selector, filters and list

  Budgets                             Budget cards, progress indicators,
                                      create/edit dialog

  Savings                             Goal cards, contribution action and
                                      progress

  Transactions                        Search, filters, sorting and
                                      pagination

  Analytics                           Charts, date range and category
                                      comparison

  Reports                             Report selection, preview and
                                      export

  Notifications                       Unread count, notification list and
                                      preferences

  Profile / Settings                  Name, currency, theme, password and
                                      privacy settings
  -----------------------------------------------------------------------

## 7.1 Example Dashboard Wireframe

``` text
+---------------------------------------------------------------+
| Logo       Search                 Notifications   Profile     |
+-------------------+-------------------------------------------+
| Dashboard         | Overview                  [This month v]   |
| Income            |                                           |
| Expenses          | [Income] [Expenses] [Cash flow] [Budget]  |
| Budgets           |                                           |
| Savings goals     | [Income vs Expense chart]                 |
| Transactions      |                                           |
| Analytics         | [Expense category chart] [Budget progress]|
| Reports           |                                           |
| Settings          | Recent transactions                       |
|                   | Date | Category | Type | Amount            |
+-------------------+-------------------------------------------+
```

On mobile, the sidebar becomes a drawer or bottom navigation and
dashboard cards stack vertically.

------------------------------------------------------------------------

# 8. Database Design

Use PostgreSQL. Generate UUID primary keys or use another consistent ID
strategy. Include `created_at` and `updated_at` where useful.

## 8.1 Core Tables

### users

  Column               Type          Notes
  -------------------- ------------- --------------------
  id                   UUID          Primary key
  full_name            VARCHAR       Required
  email                VARCHAR       Unique, normalized
  password_hash        TEXT          Argon2id hash
  preferred_currency   CHAR(3)       Example: INR
  created_at           TIMESTAMPTZ   UTC timestamp
  updated_at           TIMESTAMPTZ   UTC timestamp

### categories

  Column        Type            Notes
  ------------- --------------- ----------------------------
  id            UUID            Primary key
  user_id       UUID nullable   Null for system categories
  name          VARCHAR         Category name
  type          VARCHAR         income or expense
  is_archived   BOOLEAN         Default false

### transactions

  Column             Type          Notes
  ------------------ ------------- --------------------------------
  id                 UUID          Primary key
  user_id            UUID          Owner
  category_id        UUID          Category
  type               VARCHAR       income or expense
  amount_minor       BIGINT        Amount in minor currency units
  currency           CHAR(3)       ISO currency code
  description        TEXT          Optional
  transaction_date   DATE          User-visible transaction date
  created_at         TIMESTAMPTZ   Created timestamp
  updated_at         TIMESTAMPTZ   Updated timestamp

Use `amount_minor` only with a clearly defined currency exponent and
conversion policy. For currencies with different minor-unit rules, use a
currency metadata library or exact `NUMERIC` storage. Never mix
currencies in a total without an explicit conversion rate and timestamp.

### budgets

  Column            Type            Notes
  ----------------- --------------- -------------------------
  id                UUID            Primary key
  user_id           UUID            Owner
  category_id       UUID nullable   Null for overall budget
  amount_minor      BIGINT          Budget limit
  currency          CHAR(3)         Currency
  period_start      DATE            Start date
  period_end        DATE            End date
  alert_threshold   NUMERIC         Example 0.8 for 80%

### savings_goals

  Column         Type            Notes
  -------------- --------------- -----------------------------
  id             UUID            Primary key
  user_id        UUID            Owner
  name           VARCHAR         Goal name
  target_minor   BIGINT          Target
  currency       CHAR(3)         Currency
  target_date    DATE nullable   Optional
  status         VARCHAR         active, completed, archived

### goal_contributions

  Column              Type     Notes
  ------------------- -------- --------------
  id                  UUID     Primary key
  goal_id             UUID     Goal
  user_id             UUID     Owner
  amount_minor        BIGINT   Contribution
  contribution_date   DATE     Date
  note                TEXT     Optional

### notifications

  Column       Type                   Notes
  ------------ ---------------------- -------------------
  id           UUID                   Primary key
  user_id      UUID                   Recipient
  type         VARCHAR                Notification type
  message      TEXT                   Message
  read_at      TIMESTAMPTZ nullable   Null means unread
  created_at   TIMESTAMPTZ            Created timestamp

## 8.2 Relationships

``` text
users 1 -------- * transactions
users 1 -------- * budgets
users 1 -------- * savings_goals
users 1 -------- * notifications
users 1 -------- * categories
categories 1 --- * transactions
savings_goals 1 - * goal_contributions
```

## 8.3 Database Integrity

-   Add foreign keys and appropriate delete behavior.
-   Add unique constraint for normalized user email.
-   Add indexes on `(user_id, transaction_date)`, `(user_id, type)` and
    common filter columns.
-   Validate that a category belongs to the user or is a permitted
    system category.
-   Validate that transaction type matches category type.
-   Validate positive amounts.
-   Use database transactions for multi-step updates.
-   Enforce ownership in every query, not just in the frontend.
-   Use migrations rather than manually changing production tables.

------------------------------------------------------------------------

# 9. REST API Design

Prefix APIs with `/api/v1`. Return consistent JSON and meaningful HTTP
status codes.

## 9.1 Authentication Service

  Method   Endpoint                  Purpose
  -------- ------------------------- ------------------------
  POST     `/api/v1/auth/register`   Create account
  POST     `/api/v1/auth/login`      Authenticate
  POST     `/api/v1/auth/refresh`    Refresh session
  POST     `/api/v1/auth/logout`     Revoke refresh session
  GET      `/api/v1/users/me`        Get current profile
  PATCH    `/api/v1/users/me`        Update profile

## 9.2 Finance Service

  Method   Endpoint                             Purpose
  -------- ------------------------------------ ------------------------
  GET      `/api/v1/transactions`               List transactions
  POST     `/api/v1/transactions`               Create transaction
  GET      `/api/v1/transactions/{id}`          Get transaction
  PATCH    `/api/v1/transactions/{id}`          Update transaction
  DELETE   `/api/v1/transactions/{id}`          Delete transaction
  GET      `/api/v1/categories`                 List categories
  POST     `/api/v1/categories`                 Create custom category
  GET      `/api/v1/budgets`                    List budgets
  POST     `/api/v1/budgets`                    Create budget
  PATCH    `/api/v1/budgets/{id}`               Update budget
  GET      `/api/v1/goals`                      List savings goals
  POST     `/api/v1/goals`                      Create goal
  POST     `/api/v1/goals/{id}/contributions`   Add contribution

A single transactions endpoint with a `type=income` or `type=expense`
filter can support both income and expense screens. Separate endpoints
can also be used if the API design benefits from it.

## 9.3 Analytics and Notification Services

  Method   Endpoint                                 Purpose
  -------- ---------------------------------------- ---------------------
  GET      `/api/v1/analytics/summary`              Dashboard totals
  GET      `/api/v1/analytics/cash-flow`            Cash-flow series
  GET      `/api/v1/analytics/categories`           Category totals
  GET      `/api/v1/analytics/budget-performance`   Budget comparison
  GET      `/api/v1/notifications`                  List notifications
  PATCH    `/api/v1/notifications/{id}/read`        Mark as read
  GET      `/api/v1/reports/monthly`                Monthly report data
  GET      `/api/v1/reports/export.csv`             CSV export

## 9.4 Example Create-Transaction Request

``` json
{
  "type": "expense",
  "amount_minor": 25000,
  "currency": "INR",
  "category_id": "category-uuid",
  "description": "Groceries",
  "transaction_date": "2026-11-26"
}
```

This example represents ₹250.00 if the currency uses two minor-unit
digits. The UI should format the value for the user.

## 9.5 Example Response

``` json
{
  "id": "transaction-uuid",
  "type": "expense",
  "amount_minor": 25000,
  "currency": "INR",
  "category": "Food",
  "description": "Groceries",
  "transaction_date": "2026-11-26"
}
```

## 9.6 API Standards

-   Use `201 Created` for successful creation.
-   Use `200 OK` for successful reads and updates.
-   Use `204 No Content` for successful deletion where appropriate.
-   Use `400` for invalid business requests, `401` for unauthenticated
    requests, `403` for forbidden actions and `404` for missing
    resources.
-   Validate query parameters, pagination and date ranges.
-   Use a consistent error response structure.
-   Add request IDs for tracing.
-   Use idempotency keys for operations where retries could otherwise
    create duplicates.
-   Never trust a `user_id` supplied by the client; derive the user
    identity from the verified access token.

------------------------------------------------------------------------

# 10. Financial Rules and Calculations

Correct financial logic is more important than decorative charts.

## 10.1 Core Formulas

``` text
Net Cash Flow = Total Income - Total Expenses

Budget Remaining = Budget Limit - Eligible Expenses

Budget Used (%) = (Eligible Expenses / Budget Limit) * 100

Savings Goal Remaining = Target Amount - Saved Amount

Goal Progress (%) = (Saved Amount / Target Amount) * 100
```

Handle zero budget limits safely to avoid division by zero.

## 10.2 Important Business Rules

1.  Store money as integer minor units or exact decimal values.
2.  Store a currency code for every monetary record.
3.  Do not add different currencies together without a conversion
    process.
4.  Define how refunds and transfers are represented.
5.  Do not count a savings contribution as new income.
6.  Use the user's chosen timezone for date display and reminder
    schedules.
7.  Store event timestamps in UTC; retain transaction dates as dates
    when they represent local calendar dates.
8.  Define whether budgets use transaction date or posting date.
9.  Recalculate analytics from the source of truth or maintain carefully
    invalidated aggregates.
10. Document rounding rules.

## 10.3 Sample Dashboard Calculation

Assume a user has the following records for a month:

  Item                    Amount
  -------------------- ---------
  Salary income          ₹40,000
  Freelance income       ₹10,000
  Food expenses           ₹5,000
  Transport expenses      ₹2,000
  Shopping expenses       ₹3,000
  Education expenses      ₹5,000

Results: - Total income = ₹50,000. - Total expenses = ₹15,000. - Net
cash flow = ₹35,000.

These figures are illustrative. The dashboard must calculate totals from
the logged-in user's saved transactions and selected date range.

------------------------------------------------------------------------

# 11. Security, Privacy and Reliability

Financial information is sensitive. Treat security as a core
requirement, not a final enhancement.

## 11.1 Authentication and Authorization

-   Hash passwords with Argon2id or another currently recommended
    password-hashing scheme.
-   Use short-lived access tokens.
-   Store refresh tokens securely and support revocation/rotation.
-   For browser applications, consider HttpOnly, Secure, SameSite
    cookies for refresh sessions and configure CSRF protection
    appropriately.
-   Never store passwords or long-lived secrets in local storage.
-   Validate token issuer, audience, expiry and signature.
-   Apply authorization checks on every resource request.

## 11.2 Data Protection

-   Use HTTPS in production.
-   Keep database credentials and secret keys in environment variables
    or a secret manager.
-   Never commit `.env` files.
-   Restrict database network access.
-   Encrypt backups and protect uploaded files.
-   Collect only data required by the application.
-   Provide a clear privacy notice and account deletion process.
-   Avoid logging passwords, tokens, full financial descriptions or
    other sensitive data.

## 11.3 Application Security

-   Validate and sanitize all inputs.
-   Use parameterized ORM/database operations.
-   Configure CORS for known frontend origins only.
-   Add rate limits to login, registration and password reset.
-   Protect against CSRF when cookie-based authentication is used.
-   Set upload size and file-type limits if receipt uploads are added.
-   Keep dependencies updated.
-   Add security headers.
-   Use least-privilege service and database accounts.

## 11.4 Reliability

-   Add database backups and test restoration.
-   Use database transactions for related writes.
-   Make background jobs retry-safe.
-   Add health-check endpoints.
-   Monitor errors and service availability.
-   Use timeouts for service-to-service calls.
-   Avoid exposing stack traces to end users.

**Disclaimer:** This project is a record-keeping and educational
budgeting tool. It should not claim to provide regulated financial, tax,
investment or lending advice.

------------------------------------------------------------------------

# 12. Testing Strategy

## 12.1 Backend Tests

-   Registration and login success/failure.
-   Password hashing and token validation.
-   Create, read, update and delete transactions.
-   Reject negative or invalid amounts.
-   Reject category/type mismatches.
-   Prevent one user from accessing another user's records.
-   Budget threshold calculations.
-   Savings goal calculations.
-   Date-range and currency handling.
-   API pagination and filtering.

## 12.2 Frontend Tests

-   Form validation.
-   Navigation and protected routes.
-   Loading, empty and error states.
-   Dashboard rendering.
-   Filter and search behavior.
-   Responsive navigation.
-   Dialog keyboard behavior.
-   Chart labels and accessible summaries.

## 12.3 End-to-End Tests

Use Playwright to test a complete journey:

1.  Register a test user.
2.  Log in.
3.  Add income.
4.  Add expenses.
5.  Create a budget.
6.  Create a savings goal.
7.  Verify dashboard totals.
8.  Filter transactions.
9.  Export a report.
10. Log out and verify protected pages are inaccessible.

## 12.4 Quality Checklist

-   No console errors.
-   No unhandled API errors.
-   No cross-user data access.
-   Correct currency formatting.
-   Works at 320 px width and larger.
-   Keyboard-accessible primary actions.
-   Charts have accessible labels.
-   Empty states explain what the user can do next.
-   Database migrations run on a clean database.
-   Automated tests pass in CI.

------------------------------------------------------------------------

# 13. Local Development Setup

## 13.1 Prerequisites

Install: - Git - Node.js LTS - Python 3.11+ (or a version supported by
selected dependencies) - PostgreSQL - Docker Desktop (recommended) - VS
Code - Postman (optional)

## 13.2 Create the Project

``` bash
mkdir smart-personal-finance-manager
cd smart-personal-finance-manager

mkdir frontend backend
```

## 13.3 Create React Frontend

``` bash
cd frontend
npm create vite@latest . -- --template react-ts
npm install
npm install react-router-dom axios @tanstack/react-query
npm install react-hook-form zod @hookform/resolvers
npm install recharts lucide-react
```

Configure Tailwind CSS using the current official installation
instructions for the installed Vite/Tailwind versions.

## 13.4 Create FastAPI Backend

``` bash
cd ../backend

python -m venv .venv
```

Activate the environment:

**Windows PowerShell**

``` powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux**

``` bash
source .venv/bin/activate
```

Install core packages:

``` bash
pip install fastapi "uvicorn[standard]" sqlalchemy psycopg alembic pydantic-settings
pip install argon2-cffi httpx pytest
```

Run a starter API:

``` bash
uvicorn app.main:app --reload
```

The exact import path assumes that `backend/app/main.py` exists. Create
that structure before running the command.

## 13.5 Environment Variables

Example `.env.example` (use placeholder values only):

``` env
APP_ENV=development
DATABASE_URL=postgresql+psycopg://app_user:change_me@localhost:5432/finance_db
JWT_SECRET=replace_with_a_long_random_secret
ACCESS_TOKEN_MINUTES=15
FRONTEND_ORIGIN=http://localhost:5173
REDIS_URL=redis://localhost:6379/0
```

Copy this to `.env` for local use and replace every placeholder. Never
commit `.env`.

## 13.6 Run the Frontend

``` bash
cd frontend
npm run dev
```

Open the local Vite URL printed in the terminal.

------------------------------------------------------------------------

# 14. Suggested Repository Structure

``` text
smart-personal-finance-manager/
|
|-- frontend/
|   |-- src/
|   |   |-- app/
|   |   |-- components/
|   |   |-- features/
|   |   |   |-- auth/
|   |   |   |-- dashboard/
|   |   |   |-- transactions/
|   |   |   |-- budgets/
|   |   |   |-- goals/
|   |   |   |-- analytics/
|   |   |-- hooks/
|   |   |-- lib/
|   |   |-- pages/
|   |   |-- services/
|   |   |-- styles/
|   |   |-- App.tsx
|   |   |-- main.tsx
|   |-- public/
|   |-- package.json
|
|-- services/
|   |-- auth_service/
|   |   |-- app/
|   |   |   |-- routers/
|   |   |   |-- models/
|   |   |   |-- schemas/
|   |   |   |-- services/
|   |   |   |-- main.py
|   |   |-- tests/
|   |   |-- Dockerfile
|   |
|   |-- finance_service/
|   |   |-- app/
|   |   |   |-- routers/
|   |   |   |-- models/
|   |   |   |-- schemas/
|   |   |   |-- services/
|   |   |   |-- main.py
|   |   |-- tests/
|   |   |-- Dockerfile
|   |
|   |-- analytics_service/
|   |   |-- app/
|   |   |-- tests/
|   |   |-- Dockerfile
|   |
|   |-- notification_service/
|       |-- app/
|       |-- tests/
|       |-- Dockerfile
|
|-- infra/
|   |-- nginx/
|   |-- docker-compose.yml
|   |-- database/
|
|-- docs/
|   |-- architecture.md
|   |-- api-specification.md
|   |-- database-design.md
|
|-- .env.example
|-- .gitignore
|-- README.md
```

Start with fewer running services if necessary. The folder layout
represents the target architecture, not a requirement to implement every
service on day one.

------------------------------------------------------------------------

# 15. Docker and Deployment Plan

## 15.1 Local Containers

Use Docker Compose to run: - React frontend. - FastAPI service(s). -
PostgreSQL. - Redis (optional). - Nginx gateway (optional).

Each service should have its own Dockerfile. Use health checks and
persistent database volumes. Do not store production secrets in the
Compose file.

## 15.2 Deployment Steps

1.  Create a GitHub repository.
2.  Configure frontend build and environment variables.
3.  Deploy React frontend to Vercel or another static host.
4.  Deploy FastAPI service(s) to a container host.
5.  Provision managed PostgreSQL.
6.  Configure secure database connectivity.
7.  Run Alembic migrations.
8.  Configure allowed CORS origins.
9.  Add HTTPS and domain settings.
10. Configure logs, backups and health checks.
11. Run smoke tests against the deployed application.

For a student demonstration, a single backend deployment with modular
routers is acceptable. Describe the service boundaries honestly; do not
claim independently deployed microservices if the application is
actually one process.

------------------------------------------------------------------------

# 16. Development Roadmap

A practical schedule for one student or a small team:

  Phase   Work                            Deliverable
  ------- ------------------------------- --------------------------------------
  1       Requirements and wireframes     Feature list and page sketches
  2       React setup and design system   Responsive shell and navigation
  3       FastAPI and PostgreSQL setup    Working API and database
  4       Authentication                  Register/login and protected routes
  5       Income and expenses             Working transaction CRUD
  6       Budgets and savings goals       Budget and goal workflows
  7       Dashboard and analytics         Live totals and charts
  8       Notifications and reports       Alerts and CSV export
  9       Tests and security review       Passing test suite
  10      Docker and deployment           Hosted working application
  11      Documentation and demo          README, screenshots and presentation

## 16.1 Minimum Viable Product (MVP)

Build these first: 1. Registration and login. 2. Add, edit, delete and
list income/expenses. 3. Dashboard totals. 4. Category filters. 5. One
monthly budget. 6. Responsive design.

The MVP should be complete and tested before adding advanced features.

## 16.2 Intermediate Version

Add: - Multiple budgets. - Savings goals. - Charts. - Transaction search
and pagination. - CSV reports. - Notifications.

## 16.3 Advanced Version

Add only after the intermediate version is stable: - Microservice
extraction. - Background job queue. - Receipt upload/OCR. -
Forecasting. - Unusual-spending detection. - AI question-answering over
the user's own data. - PWA support.

------------------------------------------------------------------------

# 17. Optional Smart and AI Features

These are optional extensions, not required for a successful full-stack
project.

## 17.1 Spending Insights

Use Python with Pandas to calculate: - Highest spending category. -
Average daily spending. - Month-over-month expense change. - Recurring
expense candidates. - Budget categories likely to exceed their limits.

## 17.2 Expense Categorization

Start with user-selected categories and simple keyword suggestions.
Later, train a classifier using appropriately collected and anonymized
example descriptions. Always let users correct suggestions.

## 17.3 Expense Forecasting

A basic first approach: - Aggregate expenses by month. - Calculate
moving averages. - Compare the current month with previous months. -
Display a forecast with a clear explanation and uncertainty.

Do not present a forecast as guaranteed.

## 17.4 AI Financial Assistant

Example questions: - "What was my largest expense this month?" -
"Compare my food expenses this month and last month." - "How much budget
do I have remaining?" - "Which category increased the most?"

The assistant should call controlled backend analytics functions. It
should not receive unrestricted database access. It must only access the
authenticated user's records and should clearly distinguish calculated
facts from suggestions.

------------------------------------------------------------------------

# 18. Performance and Scalability

-   Paginate transaction lists.
-   Add database indexes for common filters.
-   Avoid loading all transactions into the browser.
-   Use server-side aggregation for dashboard totals.
-   Cache expensive analytics carefully and invalidate cache after
    relevant changes.
-   Use background jobs for long-running exports.
-   Set timeouts and retry policies for service calls.
-   Add request tracing and structured logs.
-   Monitor database connection pools.
-   Use CDN/static hosting for frontend assets.

Do not introduce caching or asynchronous infrastructure until
measurements show a need. Correctness and maintainability come first.

------------------------------------------------------------------------

# 19. Accessibility and Usability

Target WCAG 2.2 AA practices where feasible.

-   Use semantic HTML.
-   Label every form field.
-   Ensure full keyboard navigation.
-   Show visible focus indicators.
-   Provide accessible dialog names and focus management.
-   Ensure sufficient text contrast.
-   Provide text alternatives for charts.
-   Do not rely on color alone for positive/negative amounts.
-   Support browser zoom and reduced motion.
-   Announce form errors and important status updates to assistive
    technologies.

------------------------------------------------------------------------

# 20. Project Documentation and Deliverables

Your final submission should include:

1.  Project title and abstract.
2.  Problem statement and objectives.
3.  Existing-system limitations.
4.  Proposed-system explanation.
5.  Functional and non-functional requirements.
6.  Technology stack.
7.  System architecture diagram.
8.  Use-case diagram.
9.  ER diagram.
10. Database schema.
11. API documentation.
12. UI screenshots for desktop and mobile.
13. Testing plan and test results.
14. Deployment instructions.
15. Limitations and future enhancements.
16. GitHub repository and demo link (if deployed).

## 20.1 Suggested Abstract

The Smart Personal Finance Manager is a responsive full-stack web
application designed to help individuals manage their personal financial
activities. The system enables users to record income and expenses,
create budgets, track savings goals and analyze spending patterns
through interactive dashboards and reports. The frontend is developed
using React and TypeScript, while Python FastAPI provides REST APIs and
PostgreSQL stores financial records. The application uses secure
authentication, user-level authorization, data validation and responsive
interface design to provide a consistent experience across mobile,
tablet and desktop devices. The proposed system aims to improve
financial awareness by presenting clear summaries of cash flow, budget
usage and savings progress.

------------------------------------------------------------------------

# 21. Demonstration Scenario

Use fictional data for the project demo.

1.  Register a demo user.
2.  Add monthly salary income of ₹40,000.
3.  Add freelance income of ₹5,000.
4.  Add food expenses of ₹4,000.
5.  Add transport expenses of ₹1,500.
6.  Add education expenses of ₹3,000.
7.  Create a monthly budget of ₹15,000.
8.  Create a laptop savings goal of ₹50,000.
9.  Open the dashboard and verify the totals.
10. Filter transactions by category.
11. Open the analytics page.
12. Export a monthly CSV report.
13. Resize the browser to mobile width and demonstrate the responsive
    layout.

Expected calculation for the example: - Total income: ₹45,000. - Total
expenses: ₹8,500. - Net cash flow: ₹36,500.

The savings goal is tracked separately; do not subtract a contribution
from cash flow unless it is represented as an actual transfer/expense
under the chosen accounting model.

------------------------------------------------------------------------

# 22. Risks and Mitigations

  -----------------------------------------------------------------------
  Risk                                Mitigation
  ----------------------------------- -----------------------------------
  Incorrect money calculations        Use integer minor units or exact
                                      decimals and automated tests

  Cross-user data exposure            Enforce ownership checks in every
                                      backend query

  Microservices become too complex    Begin with a modular monolith and
                                      extract services gradually

  Dashboard becomes slow              Aggregate on the server, index
                                      queries and paginate

  Duplicate notifications             Use idempotent background jobs and
                                      event IDs

  Currency confusion                  Store currency codes and prevent
                                      unconverted mixed-currency totals

  Lost data                           Automated backups and tested
                                      restoration

  Poor mobile usability               Mobile-first layouts and
                                      device-width testing

  Secrets exposed in Git              `.gitignore`, secret scanning and
                                      environment-based configuration

  Unreliable AI output                Use deterministic analytics for
                                      financial totals; label AI
                                      suggestions clearly
  -----------------------------------------------------------------------

------------------------------------------------------------------------

# 23. Final Feature Checklist

## Core

-   [ ] Registration and login
-   [ ] Secure password hashing
-   [ ] User profile
-   [ ] Income CRUD
-   [ ] Expense CRUD
-   [ ] Categories
-   [ ] Dashboard totals
-   [ ] Transaction history
-   [ ] Search and filters
-   [ ] Responsive navigation

## Intermediate

-   [ ] Monthly budgets
-   [ ] Category budgets
-   [ ] Budget alerts
-   [ ] Savings goals
-   [ ] Goal contributions
-   [ ] Analytics charts
-   [ ] Monthly reports
-   [ ] CSV export
-   [ ] In-app notifications
-   [ ] Light/dark theme

## Advanced

-   [ ] Docker Compose
-   [ ] API gateway
-   [ ] Separate authentication and finance services
-   [ ] Analytics service
-   [ ] Background jobs
-   [ ] CI pipeline
-   [ ] Monitoring and structured logs
-   [ ] PWA support
-   [ ] Expense categorization suggestions
-   [ ] Forecasting or AI assistant

------------------------------------------------------------------------

# 24. Recommended Final Implementation Strategy

For the best balance between learning, project quality and delivery:

**Stage 1 --- Build the working application** - React + TypeScript
frontend. - One FastAPI backend organized into modules. - PostgreSQL
database. - Authentication, transactions, dashboard and responsive
design.

**Stage 2 --- Complete finance workflows** - Budgets, savings goals,
analytics, notifications and reports. - Automated tests and security
checks.

**Stage 3 --- Demonstrate microservices** - Extract authentication or
analytics into a separate FastAPI service. - Add an API gateway and
service-to-service authentication. - Add Redis-backed background jobs if
needed. - Containerize services with Docker Compose.

**Stage 4 --- Polish and deploy** - Test mobile, tablet and desktop
layouts. - Add accessibility and performance checks. - Deploy frontend,
backend and database. - Publish API documentation, screenshots and setup
instructions.

**Final recommendation:** A polished, secure and fully working modular
application is stronger than an unfinished system with many
microservices. Build the core finance workflows first, then demonstrate
microservice architecture through one or two well-defined service
extractions.
