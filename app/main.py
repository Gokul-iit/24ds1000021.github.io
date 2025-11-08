from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import uuid

app = FastAPI()

class Student(BaseModel):
    name: str
    age: int
    class_: str
    standard: str

class StudentInDB(Student):
    id: str

students_db = []

@app.post("/students/", response_model=StudentInDB)
def create_student(student: Student):
    student_id = str(uuid.uuid4())
    student_in_db = StudentInDB(**student.dict(), id=student_id)
    students_db.append(student_in_db)
    return student_in_db

@app.get("/students/", response_model=List[StudentInDB])
def get_all_students():
    return students_db

@app.get("/students/{student_id}", response_model=StudentInDB)
def get_student(student_id: str):
    for student in students_db:
        if student.id == student_id:
            return student
    raise HTTPException(status_code=404, detail="Student not found")

@app.delete("/students/{student_id}")
def delete_student(student_id: str):
    for i, student in enumerate(students_db):
        if student.id == student_id:
            students_db.pop(i)
            return {"message": "Student deleted successfully"}
    raise HTTPException(status_code=404, detail="Student not found")

@app.put("/students/{student_id}", response_model=StudentInDB)
def update_student(student_id: str, student_update: Student):
    for i, student in enumerate(students_db):
        if student.id == student_id:
            updated_student = student.copy(update=student_update.dict())
            students_db[i] = updated_student
            return updated_student
    raise HTTPException(status_code=404, detail="Student not found")
