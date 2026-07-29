"""Define the database tables.this file is used to define the data 
models for the application.It only describes the table structure.
it's like a The recipe book / ingredients list in restrurent"""

from app.database import Base
from sqlalchemy import Column, Integer, String
class Student(Base):
    __tablename__ = "students"
    student_id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    age = Column(Integer, index=True)
    branch = Column(String, index=True)

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    hashed_password = Column(String)