from fastapi import FastAPI, HTTPException
from applications import JobApplication, Status
from file_handler import add_application, search_by_status, get_all_applications

app = FastAPI()

@app.post("/applications/")
def create_application(applicant: JobApplication):
    """
    Create a new job application.

    Args:
        applicant: JobApplication object from the request body.

    Returns:
        Success message with application data.

    Raises:
        HTTPException: If data validation fails.
    """
    application_data = applicant.model_dump()
    try:
        application_dict = add_application(application_data)
        return {"message": "Application added successfully", "Application": application_dict}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/applications/")
def show_all_applications():
    """
    Retrieve all job applications.

    Returns:
        List of all stored applications.
    """
    applications = get_all_applications()
    return {"Applications": applications}

@app.get("/applications/search")
def search_applications(status: str):
    """
    Search applications by status (Open/Closed).

    Args:
        status: Status query parameter.

    Returns:
        Filtered applications or error if invalid status.

    Raises:
        HTTPException: If the status is not 'Open' or 'Closed'.
    """
    try:
        # Validate status using Status Enum
        valid_status = Status(status)
    except ValueError:
        raise HTTPException(
            status_code=400,
            detail="Invalid status. Expected 'Open' or 'Closed'."
        )

    results = search_by_status(valid_status.value)
    if not results:
        raise HTTPException(
            status_code=404,
            detail=f"No applications found with status '{valid_status.value}'"
        )
    return {"Results": results}
