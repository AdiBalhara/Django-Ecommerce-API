# 🛒 Django E-Commerce REST API

A production-grade, full-featured E-Commerce REST API built with Django and Django REST Framework (DRF). Designed to demonstrate strong backend engineering skills with Django.

## Features

- **Custom User Model**: Roles (Customer, Vendor, Admin), profiles, avatars.
- **JWT Authentication**: Secure stateless authentication using `djangorestframework-simplejwt`.
- **Products Catalog**: Categories, Products, and Reviews.
- **Role-Based Access Control**: Vendors manage their own products; Customers can review purchased products.
- **Shopping Cart & Orders**: Add/remove items, checkout, order tracking.
- **Django Signals**: Automatically decrements stock when an order is placed.
- **Advanced Admin Panel**: Custom admin interfaces with inline models and custom bulk actions.
- **Filtering & Search**: Built with `django-filter` and DRF's search backends.
- **Caching**: Redis caching for performance.
- **OpenAPI Documentation**: Auto-generated Swagger UI using `drf-spectacular`.

## Architecture

- **Django**: Core framework.
- **Django REST Framework (DRF)**: API design (ViewSets, Serializers, Routers).
- **PostgreSQL**: Primary database.
- **Redis**: Caching backend.
- **Docker Compose**: Seamless infrastructure provisioning.

## Quick Start

### 1. Start Infrastructure

```bash
docker-compose up -d
```
*(Starts PostgreSQL on `5432` and Redis on `6379`)*

### 2. Setup Environment

```bash
uv venv
.venv\Scripts\activate
uv pip install -r requirements.txt
cp .env.example .env  # Update variables if needed
```

### 3. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Create Superuser (Admin)

```bash
python manage.py createsuperuser
```

### 5. Run Server

```bash
python manage.py runserver
```

## API Documentation

Once the server is running, visit:
- **Swagger UI**: [http://localhost:8000/api/docs/](http://localhost:8000/api/docs/)
- **Redoc**: [http://localhost:8000/api/redoc/](http://localhost:8000/api/redoc/)
- **Django Admin**: [http://localhost:8000/admin/](http://localhost:8000/admin/)

## Core Endpoints

### Authentication
- `POST /api/auth/register/`
- `POST /api/auth/login/`
- `GET /api/auth/me/`

### Products
- `GET /api/products/categories/`
- `GET /api/products/`
- `POST /api/products/` (Vendors only)
- `GET /api/products/{slug}/reviews/`
- `POST /api/products/{slug}/reviews/`

### Orders
- `GET /api/orders/cart/`
- `POST /api/orders/cart/add-item/`
- `POST /api/orders/` (Checkout)
- `PATCH /api/orders/{id}/update-status/` (Admin only)
