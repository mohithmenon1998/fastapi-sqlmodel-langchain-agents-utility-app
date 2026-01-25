import os
from fastapi import FastAPI
from .api.db import init_db
from contextlib import asynccontextmanager
 

@asynccontextmanager
async def lifespan(app: FastAPI):
    
    init_db()
    yield

app = FastAPI(description= "Agentic app backend tutorial project of coding entrepreneurs", lifespan=lifespan)

@app.get("/")
def read_index():
    return {"message":"welcome to Agentic app backend tutorial project of coding entrepreneurs"}

@app.get("/healthz")
def healthz():
    return {"status": "ok"}
 
