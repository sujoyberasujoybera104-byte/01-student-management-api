from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from app.database import get_db
from app import crud, schemas, auth

router = APIRouter(
    prefix="/students",
    tags=["Students"]
)

@router.get("/count")
def get_students_count(
    branch: Optional[str] = None,
    min_age: Optional[int] = None,
    search: Optional[str] = None,
    db: Session = Depends(get_db)
):
    total = crud.count_students(db, branch=branch, min_age=min_age, search=search)
    return {"total": total}


@router.get("", response_model=List[schemas.StudentResponse])
def get_students(
    branch: Optional[str] = None,
    min_age: Optional[int] = None,
    search: Optional[str] = None,
    sort_by: Optional[str] = None,
    order: str = "asc",
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db)
):
    return crud.get_students(
        db, branch=branch, min_age=min_age, search=search,
        sort_by=sort_by, order=order, skip=skip, limit=limit
    )


@router.get("/{student_id}", response_model=schemas.StudentResponse)
def get_student(
    student_id: int,
    db: Session = Depends(get_db)
):
    student = crud.get_student_by_id(db, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student


@router.post("", response_model=schemas.StudentResponse)
def create_student(
    student: schemas.StudentCreate,
    db: Session = Depends(get_db),
    current_user: str = Depends(auth.get_current_user)
):
    try:
        return crud.create_student(db, student)
    except IntegrityError:
        raise HTTPException(status_code=400, detail="Student ID already exists")


@router.put("/{student_id}", response_model=schemas.StudentResponse)
def update_student(
    student_id: int,
    student: schemas.StudentUpdate,
    db: Session = Depends(get_db),
    current_user: str = Depends(auth.get_current_user)
):
    updated_student = crud.update_student(db, student_id, student)
    if updated_student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return updated_student


@router.delete("/{student_id}", response_model=schemas.StudentResponse)
def delete_student(
    student_id: int,
    db: Session = Depends(get_db),
    current_user: str = Depends(auth.get_current_user)
):
    deleted_student = crud.delete_student(db, student_id)
    if deleted_student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return deleted_student