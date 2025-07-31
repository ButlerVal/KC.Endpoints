from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict
from utils import add_student, get_student, get_all_students

# Initialize FastAPI application
app = FastAPI()

class StudentCreate(BaseModel):
    """Pydantic model for incoming student data."""
    name: str
    subject_scores: Dict[str, float]

@app.post("/students/", response_model=dict)
def create_student(student: StudentCreate):
    """Create a new student and save to students.json.
    
    Args:
        student: StudentCreate model with name and subject scores.
    
    Returns:
        Dict with success message and student data (name, subject_scores, average, grade).
    
    Raises:
        HTTPException: If student already exists.
    """
    student_data = student.model_dump()
    try:
        student_dict = add_student(student_data["name"], student_data["subject_scores"])
        return {"message": "Student added successfully", "student": student_dict}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/students/{name}", response_model=dict)
def search_students(name: str):
    """Retrieve a student by name (case-insensitive).
    
    Args:
        name: Name of the student to search for.
    
    Returns:
        Dict with student data or error message if not found.
    
    Raises:
        HTTPException: If student is not found.
    """
    student = get_student(name)
    if "error" in student:
        raise HTTPException(status_code=404, detail= student["error"])
    return {"message": "Student found", "student": student}

@app.get("/students/", response_model=dict)
def show_students():
    """Retrieve all students from students.json.
    
    Returns:
        Dict with list of all student data.
    """
    students = get_all_students()
    return {"students": students}