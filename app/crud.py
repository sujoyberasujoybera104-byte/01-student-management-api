"""Define the CRUD operations for interacting with the database
Everything related to Create, Read, Update, Delete belongs here.
it's like a Chef in restrurent. 
"""

from typing import Optional
from sqlalchemy.orm import Session
from app import models, schemas
from sqlalchemy.exc import IntegrityError
def create_student(db: Session, student: schemas.StudentCreate):
    try:
        db_student = models.Student(
            student_id = student.student_id,
            name = student.name,
            age = student.age,
            branch = student.branch
        )
        db.add(db_student)
        db.commit()
        db.refresh(db_student)
        return db_student
    except IntegrityError:
        db.rollback()
        raise 

def get_student_by_id(db: Session, student_id: int):
    student = db.query(models.Student).filter(models.Student.student_id == student_id).first()
    return student


def get_students(
    db: Session,
    branch: Optional[str] = None,
    min_age: Optional[int] = None,
    search: Optional[str] = None,
    sort_by: Optional[str] = None,
    order: str = "asc",
    skip: int = 0,
    limit: int = 10
):
    query = db.query(models.Student)

    if branch is not None:
        query = query.filter(models.Student.branch == branch)

    if min_age is not None:
        query = query.filter(models.Student.age >= min_age)

    if search is not None:
        query = query.filter(models.Student.name.ilike(f"%{search}%"))

    if sort_by is not None:
        column = getattr(models.Student, sort_by, None)
        if column is not None:
            if order == "desc":
                query = query.order_by(column.desc())
            else:
                query = query.order_by(column.asc())

    return query.offset(skip).limit(limit).all()

def update_student(db: Session, student_id: int, student_data: schemas.StudentUpdate):
    db_student = db.query(models.Student).filter(
        models.Student.student_id == student_id
    ).first()
    if db_student is None:
        return None
    
    db_student.name = student_data.name 
    db_student.age = student_data.age
    db_student.branch = student_data.branch

    db.commit()
    db.refresh(db_student)
    return db_student


def delete_student(db: Session, student_id: int):
    db_student = db.query(models.Student).filter(
        models.Student.student_id == student_id
    ).first()

    if db_student is None:
        return None

    db.delete(db_student)
    db.commit()
    return db_student\

def count_students(
    db: Session,
    branch: Optional[str] = None,
    min_age: Optional[int] = None,
    search: Optional[str] = None
):
    query = db.query(models.Student)

    if branch is not None:
        query = query.filter(models.Student.branch == branch)

    if min_age is not None:
        query = query.filter(models.Student.age >= min_age)

    if search is not None:
        query = query.filter(models.Student.name.ilike(f"%{search}%"))

    return query.count()

def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()


def create_user(db: Session, username: str, hashed_password: str):
    db_user = models.User(username=username, hashed_password=hashed_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user