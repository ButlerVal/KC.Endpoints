from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict
from utils import save_note, read_note, update_note, delete_note

app: FastAPI = FastAPI()

class NoteCreate(BaseModel):
    """
    Pydantic model for creating a new note.
    """
    title: str
    content: str

class NoteUpdate(BaseModel):
    """
    Pydantic model for updating a note's content.
    """
    content: str

@app.post("/notes/", response_model=Dict[str, str])
async def create_note_endpoint(note: NoteCreate) -> Dict[str, str]:
    """
    Create a new note.

    Args:
        note: JSON body with 'title' and 'content' fields.

    Returns:
        Dictionary with success message and note details.

    Raises:
        HTTPException: If input is invalid (400), note exists (400), or file operations fail (500).
    """
    try:
        title, content = save_note(note.title, note.content)
        return {
            "message": "Note created",
            "title": title,
            "content": content
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except FileExistsError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except OSError as e:
        raise HTTPException(status_code=500, detail=f"Failed to create note: {str(e)}")

@app.get("/notes/{title}", response_model=Dict[str, str])
async def get_note_endpoint(title: str) -> Dict[str, str]:
    """
    Retrieve a note by its title.

    Args:
        title: The title of the note (path parameter).

    Returns:
        Dictionary with note title and content.

    Raises:
        HTTPException: If title is invalid (400), note not found (404), or reading fails (500).
    """
    try:
        title, content = read_note(title)
        return {
            "title": title,
            "content": content
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except OSError as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/notes/{title}/update", response_model=Dict[str, str])
async def update_note_endpoint(title: str, note: NoteUpdate) -> Dict[str, str]:
    """
    Append content to an existing note.

    Args:
        title: The title of the note (path parameter).
        note: JSON body with 'content' field to append.

    Returns:
        Dictionary with success message and note details (original title and appended content).

    Raises:
        HTTPException: If input is invalid (400), note not found (404), or file operations fail (500).
    """
    try:
        title, content = update_note(title, note.content)
        return {
            "message": "Note appended",
            "title": title,
            "content": content
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except OSError as e:
        raise HTTPException(status_code=500, detail=f"Failed to update note: {str(e)}")

@app.post("/notes/{title}/delete", response_model=Dict[str, str])
async def delete_note_endpoint(title: str) -> Dict[str, str]:
    """
    Delete a note.

    Args:
        title: The title of the note (path parameter).

    Returns:
        Dictionary with success message and deleted note's title.

    Raises:
        HTTPException: If title is invalid (400), note not found (404), or deletion fails (500).
    """
    try:
        title, _ = delete_note(title)
        return {
            "message": "Note deleted",
            "title": title
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except OSError as e:
        raise HTTPException(status_code=500, detail=f"Failed to delete note: {str(e)}")