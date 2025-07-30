import json
from typing import Dict, List, Optional
from students import Student

DATA_FILE = "students.json"

def load_students() -> Dict[str, dict]:
    """Load student data from students.json.
    
    Returns:
        Dict mapping student names to their data. Returns empty dict if file doesn't exist or is invalid.
    """
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

def save_students(data: Dict[str, dict]) -> None:
    """Save student data to students.json.
    
    Args:
        data: Dict mapping student names to their data.
    """
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

def add_student(name: str, subject_scores: Dict[str, float]) -> dict:
    """Add a new student to students.json with capitalized name.
    
    Args:
        name: Student's name.
        subject_scores: Dict of subject names and scores.
    
    Returns:
        Dict containing the new student's data.
    
    Raises:
        ValueError: If student with the same name (case-insensitive) already exists.
    """
    students = load_students()
    # Normalize name for case-insensitive comparison
    name_normalized = name.lower()
    if any(existing_name.lower() == name_normalized for existing_name in students):
        raise ValueError(f"Student {name} already exists.")
    
    # Capitalize the name for storage
    capitalized_name = name.capitalize()
    student = Student(capitalized_name, subject_scores)
    students[capitalized_name] = student.to_dict()
    save_students(students)
    return students[capitalized_name]

def get_student(name: str) -> dict:
    """Retrieve a student by name (case-insensitive).
    
    Args:
        name: Name of the student to search for.
    
    Returns:
        Dict with student data, or dict with error message if not found.
    """
    students = load_students()
    # Search for case-insensitive match
    for key in students:
        if key.lower() == name.lower():
            return students[key]
    return {"error": f"Student {name} not in database"}

def get_all_students() -> List[dict]:
    """Retrieve all students from students.json.
    
    Returns:
        List of dictionaries containing all student data.
    """
    students = load_students()
    return list(students.values())