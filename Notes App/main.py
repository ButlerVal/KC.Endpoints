from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from utils import save_note, read_note, update_note, delete_note


app = FastAPI()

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

@app.post("/notes/")
def create_note_endpoint(note: NoteCreate):
    """
    Create a new note.

    Args:
        note: JSON body with 'title' and 'content' fields.

    Returns:
        Success message with note details.

    Raises:
        HTTPException: If input is invalid or file operations fail.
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
    
@app.get("/notes/{title}")
def get_note_endpoint(title: str):
    """
    Retrieve a note by its title.

    Args:
        title: The title of the note (path parameter).

    Returns:
        Note details with title and content.

    Raises:
        HTTPException: If the note is not found or reading fails.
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

@app.post("/notes/{title}/update")
def update_note_endpoint(title: str, note: NoteUpdate):
    """
    Append content to an existing note.

    Args:
        title: The title of the note (path parameter).
        note: JSON body with 'content' field to append.

    Returns:
        Success message with note details (original title and appended content).

    Raises:
        HTTPException: If input is invalid, note not found, or file operations fail.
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

@app.post("/notes/{title}/delete")
def delete_note_endpoint(title: str):
    """
    Delete a note.

    Args:
        title: The title of the note (path parameter).

    Returns:
        Success message with the deleted note's title.

    Raises:
        HTTPException: If input is invalid, note not found, or file deletion fails.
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