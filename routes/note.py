from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from models.note import Note
from config.db import connection
from schemas.note import note_entity, notes_entity

note = APIRouter()
templates = Jinja2Templates(directory="templates")


@note.get("/", response_class=HTMLResponse)
async def read_item(request: Request):
    docs = connection.notes.notes.find({})
    new_docs = []
    for doc in docs:
        new_docs.append({
            "id": doc["_id"],
            "title": doc["title"],
            "desc": doc["desc"],
            "important": doc["important"],
        })
    return templates.TemplateResponse(request, "index.html", {"docs": new_docs})


@note.post("/")
async def create_note(request: Request):
    form = await request.form()
    form_data = dict(form)
    form_data["important"] = True if form_data.get("important") else False
    connection.notes.notes.insert_one(form_data)
    return {"Success": True}
