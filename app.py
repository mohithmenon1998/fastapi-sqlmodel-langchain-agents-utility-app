import os
from fastapi import FastAPI

app = FastAPI(description= "Agentic app backend tutorial project of coding entrepreneurs")

@app.get("/")
def read_index():
    return {"message":"welcome to Agentic app backend tutorial project of coding entrepreneurs"}

@app.get("/healthz")
def healthz():
    return {"status": "ok"}

