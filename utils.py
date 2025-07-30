import json
from typing import Dict, List, Optional
from students import Student

DATA_FILE = "students.json"

def load_students() -> Dict[str, dict]:
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

def save_students(data: Dict[str, dict]) -> None:
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

def add_student(name: str, subject_scores: Dict[str, float]) -> dict:
    students = load_students()
    if name in students:
        raise ValueError("Student already exists.")
    
    student = Student(name, subject_scores)
    students[name] = student.to_dict()
    save_students(students)
    return students[name]

def get_student(name: str) -> Optional[dict]:
    students = load_students()
    if name in students:
        return students.get(name)
    else:
        return {"Error": f"{name} not in database"}

def get_all_students() -> List[dict]:
    students = load_students()
    return list(students.values())