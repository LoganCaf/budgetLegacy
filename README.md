# Budgeting Web App (Django + Plaid Link)

Public-ready, sanitized version of your budgeting web app:

- Django app with authentication and CRUD flows for banks, categories, and transactions.
- Plaid Link integration via the Plaid Quickstart API server (Node) included in `plaid-api/`.

## Repo Layout

- `backend/` – Django app (SQLite by default; no DB file committed)
- `plaid-api/` – Plaid Quickstart API server (Node/Express)

## Run Locally (dev)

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

## Security Notes

- This repo does not include `db.sqlite3` or any real Plaid tokens/keys.
- The Plaid API server intentionally does **not** return `access_token` to the frontend (it only returns `connected` + `item_id`).
- If any keys/tokens were ever committed in another repo, rotate them and rewrite git history before going public.
