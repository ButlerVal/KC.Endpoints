from pydantic import BaseModel
from enum import Enum

class Status(str, Enum):
    """
    Enum for application status. Accepts 'Open' or 'Closed'.
    Uses case-insensitive matching through `_missing_`.
    """
    OPEN = "Open"
    CLOSED = "Closed"

    @classmethod
    def _missing_(cls, value):
        """
        Handle case-insensitive input for status values.
        Converts to Title Case and checks for a match.
        Raises ValueError if invalid.
        """
        if isinstance(value, str):
            value = value.title()
            for member in cls:
                if member.value == value:
                    return member
        raise ValueError(f"'{value}' is not a valid {cls.__name__}")

class JobApplication(BaseModel):
    """
    Data model for a job application.
    """
    name: str
    company: str
    position: str
    status: Status  # Must be 'Open' or 'Closed'; case-insensitive validated
