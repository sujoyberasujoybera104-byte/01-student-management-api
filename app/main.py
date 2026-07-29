from app.database import engine, Base
from fastapi import FastAPI
from app.routers import students, auth

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Student Management API",
    version="1.0.0",
    description="Backend API Built using Fast API for Student Management System"
)

app.include_router(students.router)
app.include_router(auth.router)

@app.get("/")
def home() -> dict:
    return {
        "message": "welcome to Student Management API system",
        "developer": "Sujoy Bera",
        "version": "1.0.0",
        "status": "success"
    }

@app.get("/health")
def health() -> dict:
    return {
        "status": "running",
        "server": "FastAPI",
        "version": "1.0.0"
    }