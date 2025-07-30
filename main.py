from fastapi import FastAPI
from pydantic import BaseModel
from typing import Dict
import utils

app = FastAPI()

do = utils

class StudentCreate(BaseModel):
    name: str
    subject_scores: Dict[str, float]

class StudentOut(StudentCreate):
    average: float
    grade: str

@app.post("/students/")
def create_student(student: StudentCreate):
    student_data = student.model_dump()
    students = do.add_student(student_data["name"], student_data["subject_scores"])
    return {"Message": "Student added successfully", "Student": students}

@app.get("/students/{name}")
def search_students(name):
    student = do.get_student(name)
    return {"Message": student}

@app.get("/students/")
def show_students():
    students = do.get_all_students()
    return {"Students": students}

    



        