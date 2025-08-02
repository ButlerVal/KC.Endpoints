from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
from typing import Dict, List
from contact_store import add_contact, get_contact, update_contact, delete_contact, list_contacts

app = FastAPI()

class ContactCreate(BaseModel):
    """
    Pydantic model for creating a new contact.
    """
    name: str
    phone: str
    email: str

class ContactUpdate(BaseModel):
    """
    Pydantic model for updating a contact's details.
    """
    phone: str
    email: str

@app.post("/contacts/", response_model=Dict[str, str])
def create_contact_endpoint(contact: ContactCreate) -> Dict[str, str]:
    """
    Create a new contact.

    Args:
        contact: JSON body with 'name', 'phone', and 'email' fields.

    Returns:
        Dictionary with success message and contact details.

    Raises:
        HTTPException: If input is invalid (400), contact exists (400).
    """
    try:
        result = add_contact(contact.name, contact.phone, contact.email)
        return {
            "message": "Contact created",
            "name": result["name"],
            "phone": result["phone"],
            "email": result["email"]
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except KeyError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/contacts/all/", response_model=List[Dict[str, str]])
def list_contacts_endpoint() -> List[Dict[str, str]]:
    """
    List all contacts.

    Returns:
        List of dictionaries with each contact's details (name, phone, email).
    """
    return list_contacts()

@app.get("/contacts/", response_model=Dict[str, str])
def get_contact_endpoint(name: str = Query(...)) -> Dict[str, str]:
    """
    Retrieve a contact by name query parameter.

    Args:
        name: The name of the contact (query parameter).

    Returns:
        Dictionary with contact details (name, phone, email).

    Raises:
        HTTPException: If name is invalid (400) or contact not found (404).
    """
    try:
        return get_contact(name)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except KeyError as e:
        raise HTTPException(status_code=404, detail=str(e))

@app.post("/contacts/{name}", response_model=Dict[str, str])
def update_contact_endpoint(name: str, contact: ContactUpdate) -> Dict[str, str]:
    """
    Update a contact's details by name.

    Args:
        name: The name of the contact (path parameter).
        contact: JSON body with 'phone' and 'email' fields.

    Returns:
        Dictionary with success message and updated contact details.

    Raises:
        HTTPException: If input is invalid (400) or contact not found (404).
    """
    try:
        result = update_contact(name, contact.phone, contact.email)
        return {
            "message": "Contact updated",
            "name": result["name"],
            "phone": result["phone"],
            "email": result["email"]
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except KeyError as e:
        raise HTTPException(status_code=404, detail=str(e))

@app.delete("/contacts/{name}", response_model=Dict[str, str])
def delete_contact_endpoint(name: str) -> Dict[str, str]:
    """
    Delete a contact by name.

    Args:
        name: The name of the contact (path parameter).

    Returns:
        Dictionary with success message and deleted contact's name.

    Raises:
        HTTPException: If name is invalid (400) or contact not found (404).
    """
    try:
        result = delete_contact(name)
        return {
            "message": "Contact deleted",
            "name": result["name"]
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except KeyError as e:
        raise HTTPException(status_code=404, detail=str(e))