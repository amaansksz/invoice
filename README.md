# Sabir Constructions Invoice Generator (Django)

A fast, practical invoice generator built for a stone crusher company, with SQLite database storage.

## Features
- Store company profile (name, logo text, phone, email, address).
- Create and manage predefined stone types with rates.
- Create invoices with client details: name/company, address, phone, email, GST.
- Add multiple invoice lines and auto-calculate totals.
- Printable invoice layout with company stamp area.
- Print dialog can **Print** or **Save as PDF**.

## Quick Setup
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open:
- Dashboard: http://127.0.0.1:8000/
- Settings (company + stone prices): http://127.0.0.1:8000/settings/
- New invoice: http://127.0.0.1:8000/invoices/new/

## Workflow in 2 hours
1. Open **Settings** and enter Sabir Constructions details.
2. Add stone names and prices once.
3. Create invoice and fill customer details.
4. Add quantities/items and submit.
5. Click **Print / Save as PDF**.
