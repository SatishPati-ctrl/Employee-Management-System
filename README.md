# Employee Management System

A beginner-friendly Django project with employee CRUD, admin login, search, pagination,
and REST API endpoints.

## Features
- Admin login/logout
- Dashboard with employee count
- Add, view, edit, and delete employees
- Search employees by name, email, department, or designation
- Pagination
- Django REST Framework API
- SQLite by default; optional Oracle Database configuration

## 1. Requirements
- Python 3.10+
- pip
- VS Code (recommended)

## 2. Setup (Windows PowerShell)

```powershell
cd employee_management_system
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/ and log in with the superuser account you created.

If PowerShell blocks activation, run:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

## 3. Main pages
- `/` — dashboard
- `/employees/` — employee list and search
- `/employees/add/` — add employee
- `/employees/<id>/` — employee details
- `/employees/<id>/edit/` — edit employee
- `/employees/<id>/delete/` — delete employee
- `/api/employees/` — REST API (login required)
- `/admin/` — Django administration

## 4. Oracle Database (optional)
The project uses SQLite by default so it runs immediately on a normal laptop.
To use Oracle:
1. Install and configure Oracle Database and ensure its listener is running.
2. Set environment variables in PowerShell:
```powershell
$env:DB_ENGINE="oracle"
$env:ORACLE_USER="your_username"
$env:ORACLE_PASSWORD="your_password"
$env:ORACLE_DSN="localhost:1521/FREEPDB1"
```
3. Install the Oracle driver (already listed in requirements):
```powershell
pip install oracledb
```
4. Run:
```powershell
python manage.py migrate
```
The Oracle user must have permission to create tables and indexes. Use a service name in `ORACLE_DSN`, not a guessed SID.

## 5. API examples
After logging in:
- `GET /api/employees/` — list employees
- `POST /api/employees/` — create an employee
- `GET /api/employees/1/` — retrieve employee 1
- `PUT /api/employees/1/` — update employee 1
- `PATCH /api/employees/1/` — partially update employee 1
- `DELETE /api/employees/1/` — delete employee 1

Example JSON:
```json
{
  "employee_id": "EMP001",
  "first_name": "Amit",
  "last_name": "Kumar",
  "email": "amit@example.com",
  "phone": "9876543210",
  "department": "IT",
  "designation": "Junior Developer",
  "date_of_joining": "2026-01-15",
  "salary": "25000.00",
  "status": "Active"
}
```

## 6. Suggested interview explanation
"I developed an Employee Management System using Python and Django. It allows an administrator
to add, view, update, search, and delete employee records. Django handles the backend logic,
Django ORM communicates with the database, and Django REST Framework exposes API endpoints.
I used SQLite for local development and made the database configuration Oracle-compatible."

## Important
This is a starter academic project. Change the secret key for deployment, use HTTPS, configure
production security settings, and do not deploy with DEBUG=True.
