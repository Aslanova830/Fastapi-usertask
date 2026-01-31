from fastapi import FastAPI
from db import create_db_and_tables
import model
app = FastAPI()
@app.on_event("startup")
def on_startup():
    create_db_and_tables()
@app.get("/")
def root():
    return {"message": "FastAPI + SQLModel + SQLite is running"}