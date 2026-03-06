import os
from typing import Any, List

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel

load_dotenv()

app = FastAPI(title="ClaseLlm Backend")

# CORS (útil durante desarrollo)
origins = os.getenv("CORS_ORIGINS", "*")
if origins == "*":
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
else:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[o.strip() for o in origins.split(",")],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

# Montar carpeta static si existe
static_dir = os.path.join(os.path.dirname(__file__), "static")
if os.path.isdir(static_dir):
    app.mount("/static", StaticFiles(directory=static_dir), name="static")


@app.get("/")
async def root():
    index_path = os.path.join(static_dir, "index.html")
    if os.path.isfile(index_path):
        return FileResponse(index_path)
    return {"status": "ok"}


class Item(BaseModel):
    id: int | None = None
    name: str
    value: Any | None = None


# Almacenamiento en memoria (ejemplo simple)
items: List[dict] = []
_next_id = 1


@app.get("/items")
async def get_items():
    return items


@app.post("/items", status_code=201)
async def create_item(item: Item):
    global _next_id
    obj = item.dict()
    obj["id"] = _next_id
    _next_id += 1
    items.append(obj)
    return obj


@app.post("/llm")
async def llm_endpoint(payload: dict):
    prompt = payload.get("prompt") or payload.get("text")
    if not prompt:
        raise HTTPException(status_code=400, detail="Missing 'prompt' in body")
    # Placeholder: devuelve un eco. Reemplaza con integración real a LLM si lo deseas.
    return {"response": f"Echo: {prompt}"}




