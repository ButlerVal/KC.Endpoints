from pydantic import BaseModel
from enum import Enum

class Status(str, Enum):
    OPEN = "Open"
    CLOSED = "Closed"

class JobApplication(BaseModel):
    """
    Data model for a job application.
    """
    name: str
    company: str
    position: str
    status: Status  # Must be either 'Open' or 'Closed', case-insensitive