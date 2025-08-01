import os
import re

NOTES_FOLDER = "notes"

def get_note_path(title: str) -> str:
    """
    Construct the full file path for a given note title.

    Args:
        title: The title of the note (used as filename).

    Returns:
        Full path to the note file.
    """
    return os.path.join(NOTES_FOLDER, f"{title}.txt")

def save_note(title: str, content: str) -> tuple[str, str]:
    """
    Save a new note to the file system with validation and sanitization.

    Args:
        title: The title of the note.
        content: The content of the note.

    Returns:
        Tuple of (title, content) as provided.

    Raises:
        ValueError: If title or content is invalid.
        FileExistsError: If a note with the same title exists.
        OSError: If file operations fail.
    """
    # Validate inputs
    if not title or not isinstance(title, str) or title.strip() == "":
        raise ValueError("Title must be a non-empty string")
    if not content or not isinstance(content, str):
        raise ValueError("Content must be a non-empty string")

    # Sanitize title for filename
    sanitized_title = re.sub(r'[<>:"/\\|?*]', '_', title.strip())

    # Construct file path and ensure directory exists
    os.makedirs(NOTES_FOLDER, exist_ok=True)
    filepath = get_note_path(sanitized_title)

    # Check if note already exists
    if os.path.exists(filepath):
        raise FileExistsError(f"Note '{sanitized_title}' already exists.")

    # Write content to file
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)

    return title, content