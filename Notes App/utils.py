import os
import re
from typing import Tuple, Optional

NOTES_FOLDER: str = "notes"

def validate_title(title: str) -> None:
    """
    Validate that the title is a non-empty string.

    Args:
        title: The title to validate.

    Raises:
        ValueError: If title is None, not a string, or empty after stripping.
    """
    if not title or not isinstance(title, str) or title.strip() == "":
        raise ValueError("Title must be a non-empty string")

def validate_content(content: str) -> None:
    """
    Validate that the content is a non-empty string.

    Args:
        content: The content to validate.

    Raises:
        ValueError: If content is None or not a string.
    """
    if not content or not isinstance(content, str):
        raise ValueError("Content must be a non-empty string")

def sanitize_title(title: str) -> str:
    """
    Sanitize a title to create a valid filename by replacing invalid characters.

    Args:
        title: The title to sanitize.

    Returns:
        Sanitized title with invalid characters replaced by underscores.
    """
    return re.sub(r'[<>:"/\\|?*]', '_', title.strip())

def get_note_path(title: str) -> str:
    """
    Construct the full file path for a given note title.

    Args:
        title: The title of the note (used as filename without .txt extension).

    Returns:
        Full path to the note file (e.g., 'notes/title.txt').
    """
    return os.path.join(NOTES_FOLDER, f"{title}.txt")

def save_note(title: str, content: str) -> Tuple[str, str]:
    """
    Save a new note to the file system with validation and sanitization.

    Args:
        title: The title of the note.
        content: The content of the note.

    Returns:
        Tuple of (title, content) as provided.

    Raises:
        ValueError: If title or content is invalid.
        FileExistsError: If a note with the same title already exists.
        OSError: If file creation fails (e.g., permission issues).
    """
    # Validate inputs
    validate_title(title)
    validate_content(content)

    # Sanitize title for filename
    sanitized_title: str = sanitize_title(title)

    # Construct file path and ensure directory exists
    os.makedirs(NOTES_FOLDER, exist_ok=True)
    filepath: str = get_note_path(sanitized_title)

    # Check if note already exists
    if os.path.exists(filepath):
        raise FileExistsError(f"Note '{sanitized_title}' already exists.")

    # Write content to file
    try:
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
    except OSError as e:
        raise OSError(f"Failed to create note: {str(e)}")

    return title, content

def read_note(title: str) -> Tuple[str, str]:
    """
    Read and return the content of a note.

    Args:
        title: The title of the note.

    Returns:
        Tuple of (title, content) of the note.

    Raises:
        ValueError: If title is invalid.
        FileNotFoundError: If the note does not exist.
        OSError: If file reading fails (e.g., permission issues).
    """
    # Validate input
    validate_title(title)

    # Sanitize title to match filename format
    sanitized_title: str = sanitize_title(title)
    filepath: str = get_note_path(sanitized_title)

    # Check if note exists
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Note '{title}' not found.")

    # Read content from file
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            content: str = f.read()
        return title, content
    except OSError as e:
        raise OSError(f"Failed to read note: {str(e)}")

def update_note(title: str, content: str) -> Tuple[str, str]:
    """
    Append new content to an existing note with a newline separator.

    Args:
        title: The title of the note.
        content: The content to append to the note.

    Returns:
        Tuple of (title, content) as provided (content is the appended portion).

    Raises:
        ValueError: If title or content is invalid.
        FileNotFoundError: If the note does not exist.
        OSError: If file reading or writing fails.
    """
    # Validate inputs
    validate_title(title)
    validate_content(content)

    # Sanitize title to match filename format
    sanitized_title: str = sanitize_title(title)
    filepath: str = get_note_path(sanitized_title)

    # Check if note exists
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Note '{title}' not found.")

    # Read existing content
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            existing_content: str = f.read()
    except OSError as e:
        raise OSError(f"Failed to read note: {str(e)}")

    # Append new content with a newline separator
    updated_content: str = existing_content + "\n" + content

    # Write updated content back to file
    try:
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(updated_content)
    except OSError as e:
        raise OSError(f"Failed to update note: {str(e)}")

    return title, content

def delete_note(title: str) -> Tuple[str, None]:
    """
    Delete a note from the file system.

    Args:
        title: The title of the note.

    Returns:
        Tuple of (title, None) to indicate successful deletion.

    Raises:
        ValueError: If title is invalid.
        FileNotFoundError: If the note does not exist.
        OSError: If file deletion fails (e.g., permission issues).
    """
    # Validate input
    validate_title(title)

    # Sanitize title to match filename format
    sanitized_title: str = sanitize_title(title)
    filepath: str = get_note_path(sanitized_title)

    # Check if note exists
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Note '{title}' not found.")

    # Delete the file
    try:
        os.remove(filepath)
        return title, None
    except OSError as e:
        raise OSError(f"Failed to delete note: {str(e)}")