from fastapi import FastAPI, APIRouter, Request
from models.note import Note
from config.db import conn
from schemas.note import noteEntity, notesEntity
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates



note = APIRouter()
templates= Jinja2Templates(directory="templates")


@note.get("/", response_class=HTMLResponse)
async def read_item(request:Request):
    docs = conn.notes.notes.find({})
    # print(docs)
    newDocs = []
    for doc in docs:
        print("++++++++++++++++++++++++++++++++",doc)
        newDocs.append({
            "id": doc["_id"],
            "title": doc["title"],
            "desc": doc["desc"],
            "important" : doc["important"]

        })
    return templates.TemplateResponse("index.html", {"request":request, "newDocs":newDocs})


@note.post("/")
async def add_notes(request:Request):
    form = await request.form()
    formDict = dict(form)
    formDict["important"] = True if formDict.get("important") == "on" else False
    note = conn.notes.notes.insert_one(formDict)
    return {"Success": True}