import os
from fastapi import FastAPI
from .api.db import init_db
from .api.chat.routing import router as chat_router
from contextlib import asynccontextmanager
 

@asynccontextmanager
async def lifespan(app: FastAPI):
    
    init_db()
    yield

app = FastAPI(description= "Agentic app backend tutorial project of coding entrepreneurs", lifespan=lifespan, title= "Agentic AI system with sqlmodel fastapi langchain")
app.include_router(router=chat_router, prefix="/api/chats")
@app.get("/")
def read_index():
    return {"message":"welcome to Agentic app backend tutorial project of coding entrepreneurs"}

@app.get("/healthz")
def healthz():
    return {"status": "ok"}
 
