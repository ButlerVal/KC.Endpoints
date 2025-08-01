import json
from typing import List, Dict

APPLICATION_FILE = "applications.json"

def load_applications() -> List[Dict]:
    """
    Load all job applications from the JSON file.

    Returns:
        List of job applications (each as a dictionary).
    """
    try:
        with open(APPLICATION_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_applications(applications: List[Dict]) -> None:
    """
    Save the list of job applications to the JSON file.

    Args:
        applications: List of job applications.
    """
    with open(APPLICATION_FILE, "w", encoding="utf-8") as file:
        json.dump(applications, file, indent=4)

def add_application(application: Dict) -> Dict:
    """
    Add a new job application to the file.

    Args:
        application: A single job application dictionary.

    Returns:
        The added job application.
    """
    applications = load_applications()
    applications.append(application)
    save_applications(applications)
    return application

def search_by_status(status: str) -> List[Dict]:
    """
    Search for applications by status (case-insensitive).

    Args:
        status: The status to search for (e.g., 'Open', 'Closed').

    Returns:
        List of matching job applications.
    """
    applications = load_applications()
    return [app for app in applications if app["status"].lower() == status.lower()]

def get_all_applications() -> List[Dict]:
    """
    Retrieve all job applications.

    Returns:
        List of all stored applications.
    """
    return load_applications()
