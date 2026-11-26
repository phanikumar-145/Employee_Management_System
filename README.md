# Employee Management System API

A REST API for managing employee records using FastAPI, SQLAlchemy, and PostgreSQL. The API supports creating, viewing, updating, and deleting employee records.

## Features

- Create a new employee.
- Retrieve all employees.
- Retrieve an employee by ID.
- Update an employee record.
- Delete an employee record.
- Validate request and response data with Pydantic schemas.
- Use SQLAlchemy ORM to communicate with PostgreSQL.
- Explore and test endpoints through the automatically generated FastAPI documentation.

## Technology Stack

- Python
- FastAPI
- SQLAlchemy
- PostgreSQL
- Psycopg2
- Pydantic
- Uvicorn
- python-dotenv

## Project Structure

```text
Employee_Management_System/
├── crud.py
├── database.py
├── main.py
├── models.py
├── schemas.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/employees` | Create an employee |
| GET | `/employees` | Get all employees |
| GET | `/employees/{emp_id}` | Get an employee by ID |
| PUT | `/employees/{emp_id}` | Update an employee |
| DELETE | `/employees/{emp_id}` | Delete an employee |

### Example employee request

```json
{
  "name": "Ananya Rao",
  "email": "ananya@example.com",
  "department": "Engineering"
}
```

The exact required fields and validation rules are defined in `schemas.py`.

## Prerequisites

- Python 3.10 or later.
- PostgreSQL installed and running.
- A PostgreSQL database created for this application.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/phanikumar-145/Employee_Management_System.git
cd Employee_Management_System
```

### 2. Create a virtual environment

**Windows PowerShell**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS/Linux**

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create the PostgreSQL database

Open PostgreSQL or pgAdmin and create a database named:

```sql
CREATE DATABASE employees_db;
```

### 5. Configure the database connection

Copy `.env.example` to a new file named `.env` and update the values for your local PostgreSQL setup.

```env
DATABASE_URL=postgresql://postgres:your_password@localhost:5432/employees_db
```

Do not commit `.env` or publish database passwords.

### 6. Start the API

```bash
uvicorn main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Open the interactive API documentation at:

```text
http://127.0.0.1:8000/docs
```

## How It Works

1. A client sends an HTTP request to a FastAPI endpoint.
2. FastAPI validates incoming data using Pydantic schemas.
3. The endpoint uses a database session supplied through dependency injection.
4. Functions in `crud.py` perform database operations through SQLAlchemy.
5. SQLAlchemy models map employee records to the PostgreSQL table.
6. FastAPI returns the result using the configured response schema.

## Important Notes

- The application creates its database table when the FastAPI application starts, using SQLAlchemy metadata.
- PostgreSQL must be running and the configured database must already exist.
- The database connection is configured through the `DATABASE_URL` environment variable in the updated `database.py`.
- This is a basic learning project. It does not currently include user authentication, role-based access control, pagination, or automated tests.
- Do not use this API with real employee personal information until authentication, authorization, input policies, and deployment security have been implemented.

## Future Improvements

- Add authentication and role-based permissions.
- Add pagination and search/filter options.
- Add automated tests for all CRUD endpoints.
- Add database migrations with Alembic.
- Add structured logging and centralized error handling.
- Add Docker configuration for local development and deployment.
