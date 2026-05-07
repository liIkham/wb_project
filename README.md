# Django Shop API

REST API for a small online shop built with Django REST Framework. The project includes JWT authentication, user profile and balance management, product catalog, cart, and order creation with stock and balance checks inside a transaction.

## Features

- User registration and JWT authentication
- User profile endpoint
- Balance deposit endpoint
- Product catalog with admin-only create/update/delete
- Cart management: add, update quantity, remove, view
- Order creation from cart
- Stock validation during checkout
- Balance validation and deduction during checkout
- Cart cleanup after successful order
- Order notifications through logging and Django console email backend
- OpenAPI schema and Swagger UI with `drf-spectacular`
- Docker and Docker Compose setup
- Basic API tests

## Tech Stack

- Python 3.11+
- Django 4.2
- Django REST Framework
- PostgreSQL
- Simple JWT
- drf-spectacular
- Docker / Docker Compose

## Project Structure

```text
apps/
  users/      Authentication, profile, balance
  products/   Product catalog
  cart/       Cart models, API, services
  orders/     Order models, API, checkout logic
config/       Django settings and root urls
tests/        API tests
```

## API Endpoints

- `POST /api/auth/register/`
- `POST /api/auth/login/`
- `POST /api/auth/refresh/`
- `GET/PATCH /api/auth/profile/`
- `POST /api/auth/deposit/`
- `GET /api/products/`
- `POST /api/products/`
- `GET/PATCH/DELETE /api/products/{id}/`
- `GET /api/cart/`
- `POST /api/cart/items/`
- `PATCH /api/cart/items/{id}/`
- `DELETE /api/cart/items/{id}/`
- `GET /api/orders/`
- `POST /api/orders/create/`

Schema and docs:

- `GET /api/schema/`
- `GET /api/docs/`

## Run with Docker Compose

Make sure Docker Desktop or another Docker daemon is running, then execute:

```bash
docker compose up --build
```

The app will be available at:

- `http://localhost:8000/`
- `http://localhost:8000/api/docs/`
- `http://localhost:8000/admin/`

## Local Run

Windows PowerShell:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Linux / macOS:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

If PostgreSQL environment variables are not provided, the project uses SQLite locally.

## Environment Variables

The repository includes a sample `.env` file with:

```env
DEBUG=True
SECRET_KEY=change-me
ALLOWED_HOSTS=localhost,127.0.0.1
POSTGRES_DB=shop
POSTGRES_USER=shop
POSTGRES_PASSWORD=shop
POSTGRES_HOST=db
POSTGRES_PORT=5432
```

## Tests

Run:

```bash
python manage.py test
```

## Business Logic Notes

- Only admins can create, update, or delete products.
- Checkout is wrapped in a database transaction.
- Product stock is checked before order creation.
- User balance is checked before order creation.
- User balance is deducted only on successful checkout.
- Product stock is deducted only on successful checkout.
- Cart items are removed after successful checkout.
- Successful orders are logged to console and `orders.log`.
