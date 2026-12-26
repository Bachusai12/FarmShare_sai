# FarmShare

FarmShare is a Django full-stack equipment sharing and rental platform for farmers.

## Features
- Farmer registration, login, profile and logout
- Equipment categories, listings, search, filtering and image uploads
- Owner-only equipment editing and deletion
- Hourly/daily bookings with cost calculation
- Pending, accepted, rejected, cancelled and completed statuses
- Overlap prevention for confirmed bookings
- Farmer dashboard, incoming requests, booking history and earnings
- Test/cash-on-rental payment records
- Contact messages and reviews
- Django REST Framework APIs and Django admin

## Windows setup
```powershell
cd C:\Users\saiba\OneDrive\Desktop\farmshare
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
```

The project uses SQLite by default. Django creates `farmshare-preview.db` automatically when you run migrations; PostgreSQL and pgAdmin are not required for local development.

Run migrations and start the server:
```powershell
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open `http://127.0.0.1:8000/` and the admin panel at `http://127.0.0.1:8000/admin/`.

## API
- `POST /api/auth/register/`
- `POST /api/auth/token/`
- `/api/equipment/`
- `/api/profiles/`
- `/api/bookings/`

Use the token returned by the registration or token endpoint as:
`Authorization: Token <token>`

## Payment status
The included payment workflow is test-only. It records cash/test rental payments and does not collect real money or claim gateway integration.
