import re
from typing import Dict, List

# Global dictionary to store contacts, keyed by sanitized name
CONTACTS: Dict[str, Dict[str, str]] = {}

def validate_name(name: str) -> None:
    """
    Validate that the name is a non-empty string.

    Args:
        name: The name to validate.

    Raises:
        ValueError: If name is None, not a string, or empty after stripping.
    """
    if not name or not isinstance(name, str) or name.strip() == "":
        raise ValueError("Name must be a non-empty string")

def validate_email(email: str) -> None:
    """
    Validate that the email has a valid format.

    Args:
        email: The email address to validate.

    Raises:
        ValueError: If email does not match a valid format.
    """
    email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if not re.match(email_pattern, email):
        raise ValueError("Invalid email format")

def validate_contact_values(phone: str, email: str) -> None:
    """
    Validate that phone and email are non-empty strings and email is valid.

    Args:
        phone: The phone number to validate.
        email: The email address to validate.

    Raises:
        ValueError: If any value is None, not a string, empty, or email is invalid.
    """
    for field, value in [("phone", phone), ("email", email)]:
        if not value or not isinstance(value, str):
            raise ValueError(f"{field.capitalize()} must be a non-empty string")
    validate_email(email)

def sanitize_name(name: str) -> str:
    """
    Sanitize a name to create a valid dictionary key by replacing invalid characters.

    Args:
        name: The name to sanitize.

    Returns:
        Sanitized name with invalid characters replaced by underscores.
    """
    return re.sub(r'[<>:"/\\|?*]', '_', name.strip())

def add_contact(name: str, phone: str, email: str) -> Dict[str, str]:
    """
    Add a new contact to the global CONTACTS dictionary.

    Args:
        name: The name of the contact (used as key).
        phone: The phone number of the contact.
        email: The email address of the contact.

    Returns:
        Dictionary with the contact's details (name, phone, email).

    Raises:
        ValueError: If name, phone, or email is invalid.
        KeyError: If a contact with the same name already exists.
    """
    # Validate inputs
    validate_name(name)
    validate_contact_values(phone, email)

    # Sanitize name for dictionary key
    sanitized_name: str = sanitize_name(name)

    # Check if contact already exists
    if sanitized_name in CONTACTS:
        raise KeyError(f"Contact '{name}' already exists.")

    # Store contact details
    contact: Dict[str, str] = {"phone": phone, "email": email}
    CONTACTS[sanitized_name] = contact

    # Return contact details with original name
    return {"name": name, "phone": phone, "email": email}

def get_contact(name: str) -> Dict[str, str]:
    """
    Retrieve a contact's details by name.

    Args:
        name: The name of the contact.

    Returns:
        Dictionary with the contact's details (name, phone, email).

    Raises:
        ValueError: If name is invalid.
        KeyError: If the contact does not exist.
    """
    # Validate input
    validate_name(name)

    # Sanitize name to match dictionary key
    sanitized_name: str = sanitize_name(name)

    # Check if contact exists
    if sanitized_name not in CONTACTS:
        raise KeyError(f"Contact '{name}' not found.")

    # Return contact details with original name
    contact: Dict[str, str] = CONTACTS[sanitized_name]
    return {"name": name, "phone": contact["phone"], "email": contact["email"]}

def update_contact(name: str, phone: str, email: str) -> Dict[str, str]:
    """
    Overwrite a contact's details in the global CONTACTS dictionary.

    Args:
        name: The name of the contact.
        phone: The new phone number.
        email: The new email address.

    Returns:
        Dictionary with the updated contact's details (name, phone, email).

    Raises:
        ValueError: If name, phone, or email is invalid.
        KeyError: If the contact does not exist.
    """
    # Validate inputs
    validate_name(name)
    validate_contact_values(phone, email)

    # Sanitize name to match dictionary key
    sanitized_name: str = sanitize_name(name)

    # Check if contact exists
    if sanitized_name not in CONTACTS:
        raise KeyError(f"Contact '{name}' not found.")

    # Update contact details
    CONTACTS[sanitized_name] = {"phone": phone, "email": email}

    # Return updated contact details with original name
    return {"name": name, "phone": phone, "email": email}

def delete_contact(name: str) -> Dict[str, str]:
    """
    Delete a contact from the global CONTACTS dictionary.

    Args:
        name: The name of the contact.

    Returns:
        Dictionary with the deleted contact's name.

    Raises:
        ValueError: If name is invalid.
        KeyError: If the contact does not exist.
    """
    # Validate input
    validate_name(name)

    # Sanitize name to match dictionary key
    sanitized_name: str = sanitize_name(name)

    # Check if contact exists
    if sanitized_name not in CONTACTS:
        raise KeyError(f"Contact '{name}' not found.")

    # Delete contact
    del CONTACTS[sanitized_name]

    # Return deleted contact's name
    return {"name": name}

def list_contacts() -> List[Dict[str, str]]:
    """
    List all contacts in the global CONTACTS dictionary.

    Returns:
        List of dictionaries, each containing a contact's details (name, phone, email).
    """
    return [
        {"name": name, "phone": contact["phone"], "email": contact["email"]}
        for name, contact in sorted(CONTACTS.items(), key=lambda x: x[0])
    ]