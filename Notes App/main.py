from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from utils import save_note


app = FastAPI()

class NoteCreate(BaseModel):
    """
    Pydantic model for creating a new note.
    """
    title: str
    content: str

@app.post("/notes/")
async def create_note_endpoint(note: NoteCreate):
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