# Employee Management System

A backend Employee Management System developed using Python, FastAPI, SQLAlchemy, and PostgreSQL. The application provides REST APIs to manage employee records through Create, Read, Update, and Delete operations.

## Project Overview

Managing employee information manually can be difficult when an organization has multiple employees.

This project provides a simple backend solution for storing and managing employee records in a PostgreSQL database.

The application uses FastAPI to build REST APIs, SQLAlchemy ORM to interact with the database, and Pydantic to validate employee information.

Users can create employee records, retrieve employee details, update existing information, and delete records using API endpoints.

## Key Features

- Create new employee records.
- Retrieve all employees.
- Retrieve an employee using their ID.
- Update existing employee information.
- Delete employee records.
- Store employee information in PostgreSQL.
- Use SQLAlchemy ORM for database operations.
- Validate incoming data using Pydantic.
- Handle database sessions using FastAPI dependencies.
- Return appropriate HTTP responses for missing employee records.
- Test API endpoints using FastAPI Swagger documentation.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| FastAPI | REST API development |
| PostgreSQL | Relational database |
| SQLAlchemy | Database ORM |
| Pydantic | Request and response validation |
| Psycopg2 | PostgreSQL connectivity |
| Uvicorn | Running the FastAPI application |

## Project Architecture

```text
              Client
                |
                |
          HTTP Requests
                |
                |
          FastAPI Backend
                |
                |
         Pydantic Schemas
                |
                |
          CRUD Operations
                |
                |
          SQLAlchemy ORM
                |
                |
            PostgreSQL
                |
                |
        Employee Records
                |
                |
         API Response
                |
                |
             Client
```

## Project Structure

```text
Employee_Management_System/
|
|-- main.py
|-- crud.py
|-- database.py
|-- models.py
|-- schemas.py
|-- requirements.txt
|-- .env
|-- __pycache__/
```

### Main Files

**main.py**

Contains the FastAPI application and API endpoints. It handles employee creation, retrieval, updating, and deletion. It also manages database sessions using FastAPI dependencies.

**crud.py**

Contains the database operations for creating, retrieving, updating, and deleting employee records.

**database.py**

Configures the PostgreSQL database connection using SQLAlchemy. It creates the database engine, session factory, and declarative base.

**models.py**

Defines the SQLAlchemy Employee model and its database table structure.

**schemas.py**

Defines Pydantic models for validating employee input and structuring API responses.

**requirements.txt**

Contains the Python dependencies required to run the application.

## Database Design

The application uses a PostgreSQL database named `employees_db`.

### Employee Table

| Column | Description |
|---|---|
| id | Unique employee identifier |
| name | Employee name |
| email | Employee email address |
| department | Employee department |

### Database Model

The SQLAlchemy Employee model represents the employee table and stores employee information.

The application automatically creates the database table using SQLAlchemy metadata when the FastAPI application starts.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/phanikumar-145/Employee_Management_System.git
```

Navigate to the project directory:

```bash
cd Employee_Management_System
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure PostgreSQL

Make sure PostgreSQL is installed and running.

Create a database named:

```sql
CREATE DATABASE employees_db;
```

The current database configuration uses:

```text
postgresql://postgres:root@localhost:5432/employees_db
```

Update the PostgreSQL username, password, host, and database name according to your local configuration.

### 5. Start the FastAPI Application

Run the following command:

```bash
uvicorn main:app --reload
```

The application will run at:

```text
http://127.0.0.1:8000
```

### 6. Open Swagger Documentation

Visit:

```text
http://127.0.0.1:8000/docs
```

You can test all available API endpoints directly through Swagger UI.

## API Endpoints

The application provides the following REST API endpoints.

### 1. Create Employee

**Method:** POST

**Endpoint:**

```http
/employees
```

Request body:

```json
{
  "name": "Phani Kumar",
  "email": "phani@example.com",
  "department": "AI and ML"
}
```

Creates a new employee record in the PostgreSQL database.

### 2. Get All Employees

**Method:** GET

**Endpoint:**

```http
/employees
```

Retrieves all employee records from the database.

### 3. Get Employee by ID

**Method:** GET

**Endpoint:**

```http
/employees/{emp_id}
```

Example:

```http
/employees/1
```

Retrieves employee details using the employee ID.

If the employee does not exist, the API returns a 404 Not Found response.

### 4. Update Employee

**Method:** PUT

**Endpoint:**

```http
/employees/{emp_id}
```

Request body:

```json
{
  "name": "Phani Kumar",
  "email": "phani@example.com",
  "department": "Data Science"
}
```

Updates the details of an existing employee.

If the employee ID does not exist, the API returns a 404 Not Found response.

### 5. Delete Employee

**Method:** DELETE

**Endpoint:**

```http
/employees/{emp_id}
```

Example:

```http
/employees/1
```

Deletes the employee record from the database.

If the employee does not exist, the API returns a 404 Not Found response.

## CRUD Operations

| Operation | HTTP Method | Endpoint |
|---|---|---|
| Create Employee | POST | `/employees` |
| Read All Employees | GET | `/employees` |
| Read Employee by ID | GET | `/employees/{emp_id}` |
| Update Employee | PUT | `/employees/{emp_id}` |
| Delete Employee | DELETE | `/employees/{emp_id}` |

## How the Application Works

1. The client sends an HTTP request to a FastAPI endpoint.
2. FastAPI receives the request and validates the employee data using Pydantic schemas.
3. The API obtains a database session using the `get_db()` dependency.
4. The CRUD module performs the required database operation.
5. SQLAlchemy communicates with PostgreSQL.
6. The database returns the requested information or operation result.
7. FastAPI sends the response back to the client.

## Important Concepts Demonstrated

### FastAPI

Used to build REST API endpoints for employee management.

### SQLAlchemy ORM

Used to interact with PostgreSQL through Python objects instead of writing SQL queries for every operation.

### Pydantic

Used to validate incoming employee data and define API response structures.

### Dependency Injection

The FastAPI `Depends()` function provides database sessions to API endpoints.

### CRUD Operations

The project demonstrates the four basic database operations:

- Create: Add employee records.
- Read: Retrieve employee information.
- Update: Modify existing employee records.
- Delete: Remove employee records.

## Future Improvements

- Add employee salary and joining date fields.
- Add employee designation and contact information.
- Implement employee search by name and department.
- Add pagination and filtering.
- Implement authentication and authorization.
- Introduce role-based access for administrators and employees.
- Add employee attendance management.
- Add department management.
- Create a Streamlit or React frontend.
- Add automated API testing using Pytest.
- Move database credentials into environment variables.

## Author

**Phani Kumar**

AI/ML and Generative AI Developer

GitHub: https://github.com/phanikumar-145

## Project Purpose

This project demonstrates practical implementation of REST API development, CRUD operations, relational database management, SQLAlchemy ORM, Pydantic validation, and database integration using Python and FastAPI.
