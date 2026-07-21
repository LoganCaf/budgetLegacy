# Budgeting Web App (Django + Plaid Link)

A database-backed budgeting application for organizing bank accounts, categories, and transactions. It combines authenticated Django CRUD workflows with a Node/Express service that connects to Plaid Link in Sandbox mode.

## Features

- User authentication and user-scoped financial records.
- Create, update, list, and delete workflows for banks, categories, and transactions.
- Relational Django models and migrations backed by SQLite for local development.
- Plaid Link integration through the Node/Express service in `plaid-api/`.
- Environment-based configuration for Django and Plaid credentials.

## Repo Layout

- `backend/` – Django app (SQLite by default; no DB file committed)
- `plaid-api/` – Plaid Quickstart API server (Node/Express)

## Run Locally

### 1) Start Plaid API server (sandbox)

```
cd plaid-api
cp .env.example .env
# Fill in PLAID_CLIENT_ID and PLAID_SECRET (Plaid dashboard)
npm install
npm start
```

### 2) Start Django

```
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py runserver
```

Then open `http://127.0.0.1:8000/`.

## Security Design

- Local databases and `.env` files are excluded from version control.
- The Plaid service keeps access tokens on the server and returns only connection status and item identifiers to the frontend.
- Plaid Sandbox credentials are sufficient to exercise the integration without connecting a real financial account.
