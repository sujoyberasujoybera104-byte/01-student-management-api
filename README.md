# Student Management API

A backend REST API built with **FastAPI** and **SQLAlchemy** to manage student records — supporting full CRUD operations, filtering, search, sorting, and pagination.

## Features

- Create, read, update, and delete student records
- Filter students by branch and minimum age
- Search students by name (partial match)
- Sort results by any field, ascending or descending
- Pagination support (skip/limit)
- Get total student count
- Input validation with clear error messages
- Auto-generated interactive API docs (Swagger UI)

## Tech Stack

- **FastAPI** – Web framework
- **SQLAlchemy** – ORM for database operations
- **Pydantic** – Data validation
- **SQLite** – Database
- **Uvicorn** – ASGI server

## Project Structure
app/
├── main.py # App entry point
├── database.py # DB connection & session setup
├── models.py # SQLAlchemy table models
├── schemas.py # Pydantic request/response schemas
├── crud.py # Database operations
└── routers/
└── students.py # Student API routes
## Getting Started

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd 01-student-management-api
```

### 2. Create a virtual environment
```bash
python -m venv venv
venv\Scripts\activate      # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up environment variables
Copy `.env.example` to `.env` and adjust if needed:
```bash
copy .env.example .env
```

### 5. Run the server
```bash
uvicorn app.main:app --reload
```

### 6. Open the docs
Visit: `http://127.0.0.1:8000/docs`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/students` | Create a new student |
| GET | `/students` | List students (filter, search, sort, paginate) |
| GET | `/students/count` | Get total student count |
| GET | `/students/{id}` | Get one student by ID |
| PUT | `/students/{id}` | Update a student |
| DELETE | `/students/{id}` | Delete a student |

## Author

**Sujoy Bera**
AIML Backend Engineer | Brainware University