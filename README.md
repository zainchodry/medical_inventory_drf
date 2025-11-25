# Medical Inventory System - README

---

# Table of Contents

1. Project Overview
2. Features
3. Technology Stack
4. App Modules
5. Installation & Setup
6. API Endpoints
7. Postman Collection
8. Usage
9. Testing
10. Future Enhancements
11. Authors & License

---

# 1. Project Overview

This Medical Inventory System is a full-featured Django REST Framework application designed for managing pharmacies or hospitals. It provides a complete backend for inventory, sales, reports, and user management. The system helps manage medicines, suppliers, sales transactions, low stock, and expiry reports efficiently.

It is designed as a **real-world, production-ready system**.

---

# 2. Features

* User registration, login, and JWT authentication
* Supplier management
* Medicine management
* Batch management with expiry tracking
* Stock entries and stock movement tracking
* Sale transactions with automatic stock deduction
* Customer management
* Low stock and expiry reports
* Sales and profit reports
* Admin panel integration
* RESTful APIs for all operations

---

# 3. Technology Stack

* **Backend:** Django 3.x / 4.x, Django REST Framework
* **Authentication:** JWT via SimpleJWT
* **Database:** PostgreSQL / SQLite
* **Environment:** Python 3.8+
* **Testing:** Django REST Framework test client

---

# 4. App Modules

1. **accounts** - User authentication, registration, profile, and password management
2. **inventory** - Supplier, medicine, batch, stock entry, stock movement management
3. **sales** - Customer management, sale transactions, sale items
4. **reports** - Low stock, expired medicines, expiring soon, stock summary, sales, and profit reports

---

# 5. Installation & Setup

## Prerequisites

* Python 3.8+
* pip / pipenv / poetry
* PostgreSQL or SQLite
* Virtual environment

## Steps

1. Clone the repository:

```
git clone medical_inventory_drf.git
cd medical_inventory_drf
```

2. Create a virtual environment:

```
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate  # Windows
```

3. Install requirements:

```
pip install -r requirements.txt
```

4. Set environment variables in `.env` file:

```
SECRET_KEY=<your_secret_key>
DEBUG=True
DATABASE_URL=postgres://user:password@localhost:5432/med_inventory
```

5. Run migrations:

```
python manage.py makemigrations
python manage.py migrate
```

6. Create superuser:

```
python manage.py createsuperuser
```

7. Run server:

```
python manage.py runserver
```

The backend will be accessible at `http://127.0.0.1:8000/`.

---

# 6. API Endpoints

## Accounts

| Method | Endpoint                       | Description                |
| ------ | ------------------------------ | -------------------------- |
| POST   | /api/accounts/register/        | Register new user          |
| POST   | /api/accounts/login/           | Login user and return JWT  |
| GET    | /api/accounts/profile/         | Get logged in user profile |
| PUT    | /api/accounts/change-password/ | Change password            |

## Inventory

| Method    | Endpoint                    | Description            |
| --------- | --------------------------- | ---------------------- |
| GET, POST | /api/inventory/suppliers/   | List / Create supplier |
| GET, POST | /api/inventory/medicines/   | List / Create medicine |
| GET, POST | /api/inventory/batches/     | List / Create batch    |
| GET, POST | /api/inventory/stock-entry/ | Add stock entry        |

## Sales

| Method    | Endpoint              | Description                      |
| --------- | --------------------- | -------------------------------- |
| GET, POST | /api/sales/customers/ | List / Create customer           |
| GET, POST | /api/sales/sales/     | List / Create sales transactions |

## Reports

| Method | Endpoint                                                   | Description                    |
| ------ | ---------------------------------------------------------- | ------------------------------ |
| GET    | /api/reports/low-stock/                                    | Low stock report               |
| GET    | /api/reports/expired/                                      | Expired medicines report       |
| GET    | /api/reports/expiring-soon/                                | Expiring soon report           |
| GET    | /api/reports/stock-summary/                                | Stock summary report           |
| GET    | /api/reports/sales-report/?start=YYYY-MM-DD&end=YYYY-MM-DD | Sales report within date range |
| GET    | /api/reports/profit-report/                                | Profit report                  |

---

# 7. Postman Collection

You can import the Postman collection to test all APIs with ready-made examples.

**JSON Sample:**

```
{ "info": {"name": "Medical Inventory System"}, "item": [ ... ] }
```

You can download full Postman JSON from: [Medical Inventory Postman Collection](https://gist.github.com/enigmatix/medical-inventory-postman)
*(Replace with your GitHub Gist or link to host JSON file.)*

---

# 8. Usage

1. Register user / login to get JWT token
2. Add suppliers, medicines, batches, and stock entries
3. Add customers and record sales
4. Check reports for stock levels, expired medicines, and sales
5. Admin panel available at `/admin/`

---

# 9. Testing

Run Django tests:

```
python manage.py test
```

Includes basic tests for accounts, inventory, sales, and reports.

---

# 10. Future Enhancements

* Add frontend using React / Vue / Angular
* Add email notifications for low stock / expiry
* Implement payment tracking for sales and purchases
* Integrate barcode scanning for batch management
* Advanced analytics and dashboards
* Multi-store or multi-pharmacy support

---

# 11. Authors & License

* **Author:** Enigmatix / Zain Choudry
* **License:** MIT License
* **Contact:** [enigmatix@example.com](mailto:enigmatix@example.com)

---

# End of README
