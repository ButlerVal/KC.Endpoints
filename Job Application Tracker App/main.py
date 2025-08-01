from fastapi import FastAPI, HTTPException
from applications import JobApplication
from file_handler import add_application, search_by_status, get_all_applications

app = FastAPI()

@app.post("/applications/")
def create_application(applicant: JobApplication):
    application_data = applicant.model_dump()
    try:
        application_dict = add_application(application_data)
        return {"message": "application added successfully", "Application": application_dict}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    
@app.get("/applications/")
def show_all_applications():
        applications = get_all_applications()
        return{"Applications": applications}

@app.get("/applications/search")
def search_applications(status: str):
    results = search_by_status(status)
    return {"Results": results}

     
     