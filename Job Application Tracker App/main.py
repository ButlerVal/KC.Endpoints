from fastapi import FastAPI, HTTPException
from applications import JobApplication
from file_handler import add_application, search_by_status

app = FastAPI()

@app.post("/applications/")
def create_application(applicant: JobApplication):
    application_data = applicant.model_dump()
    try:
        application_dict = add_application(application_data["name"])
        return {"message": "application added successfully", "Application": application_dict}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))