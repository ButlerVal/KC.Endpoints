from pydantic import BaseModel
from enum import Enum

class Status(str, Enum):
    OPEN = "Open"
    CLOSED = "Closed"

    @classmethod
    def _missing_(cls, value):
        if isinstance(value, str):
            # Convert input to title case for case-insensitive comparison
            value = value.title()
            for member in cls:
                if member.value == value:
                    return member
        # Raise ValueError if no match is found
        raise ValueError(f"'{value}' is not a valid {cls.__name__}")

class JobApplication(BaseModel):
    """
    Data model for a job application.
    """
    name: str
    company: str
    position: str
    status: Status  # Must be either 'Open' or 'Closed', case-insensitive