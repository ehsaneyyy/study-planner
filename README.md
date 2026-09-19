# Study Planner

A backend application for creating and managing personal study plans and tasks.

The project provides user authentication, study-plan management, and task management through a REST API built with FastAPI.

## Features

* User registration
* User login
* Password hashing
* JWT-based authentication
* Create study plans
* View personal study plans
* Create tasks inside study plans
* View tasks for a study plan
* Task completion tracking
* Task due dates
* User-specific data access
* Automatic database table creation
* REST API documentation through FastAPI

## Tech Stack

### Backend

* Python
* FastAPI
* SQLAlchemy
* PostgreSQL
* Pydantic
* Uvicorn
* python-dotenv

### Authentication

* JWT
* Password hashing
* Protected API endpoints

### Development

* Git
* GitHub
* REST API
* Swagger UI

## Project Structure

```text
study-planner/
├── app/
│   ├── __init__.py
│   ├── auth.py
│   ├── crud.py
│   ├── database.py
│   ├── dependencies.py
│   ├── main.py
│   ├── models.py
│   └── schemas.py
│
├── requirements.txt
└── .gitignore
```

## API Structure

### Authentication

```text
POST /signup
POST /login
```

### Study Plans

```text
POST /plans
GET /plans
```

### Tasks

```text
POST /plans/{plan_id}/tasks
GET /plans/{plan_id}/tasks
```

Protected endpoints require an authenticated user.

## Data Model

The application currently uses three main entities:

```text
User
 └── Study Plans
       └── Tasks
```

A user can create multiple study plans, and each study plan can contain multiple tasks.

Tasks can include:

* Title
* Completion status
* Due date

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/ehsaneyyy/study-planner.git
cd study-planner
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it.

**Windows:**

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the database

Create the required environment variables for the database connection using your local PostgreSQL configuration.

### 5. Start the API

```bash
uvicorn app.main:app --reload
```

The API will be available locally through the Uvicorn development server.

## API Documentation

FastAPI automatically provides interactive API documentation.

After starting the server, open:

```text
/docs
```

This provides Swagger UI for testing the available endpoints.

## Project Status

This project is a study-management backend focused on learning and implementing:

* REST API development
* Authentication
* Database relationships
* CRUD operations
* Protected endpoints
* FastAPI application structure

## Author

**Mohammed Ehsan**

* GitHub: [ehsaneyyy](https://github.com/ehsaneyyy)
* LinkedIn: [Mohammed Ehsan](https://linkedin.com/in/mohammed-ehsan-85259a371)
